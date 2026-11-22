// llm-client.js - Cliente LLM con una capa de proveedor intercambiable.
// La app solo usa LLMClient.chat(); el proveedor (Gemini por REST u Ollama local)
// se elige en config.js. Funciona en el navegador y en Node 18+ (usa fetch).

const REINTENTOS = 3;           // ante 429 y 5xx, que suelen ser transitorios
const MAX_HISTORIAL = 20;       // 10 turnos (usuario + modelo)

const esperar = ms => new Promise(r => setTimeout(r, ms));

class LLMError extends Error {
  constructor(mensaje, { codigo, transitorio = false } = {}) {
    super(mensaje);
    this.codigo = codigo;
    this.transitorio = transitorio;
  }
}

const proveedores = {
  async gemini({ apiKey, model, baseUrl, thinkingConfig }, systemPrompt, historial, temperature, maxTokens) {
    if (!apiKey) throw new LLMError('Falta la API key de Gemini en js/config.js.');
    const url = `${baseUrl || 'https://generativelanguage.googleapis.com/v1beta/models'}/${model}:generateContent`;
    const res = await fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'x-goog-api-key': apiKey },
      body: JSON.stringify({
        systemInstruction: { parts: [{ text: systemPrompt }] },
        contents: historial.map(m => ({ role: m.rol === 'usuario' ? 'user' : 'model', parts: [{ text: m.texto }] })),
        generationConfig: {
          temperature, maxOutputTokens: maxTokens, topP: 0.9,
          // En modelos con razonamiento, los tokens de "pensar" salen del mismo cupo
          ...(thinkingConfig && { thinkingConfig })
        }
      })
    });
    if (!res.ok) {
      const cuerpo = await res.json().catch(() => ({}));
      throw new LLMError(`Gemini ${res.status}: ${cuerpo.error?.message || res.statusText}`,
        { codigo: res.status, transitorio: res.status === 429 || res.status >= 500 });
    }
    const data = await res.json();
    const candidato = data.candidates?.[0];
    // Las partes marcadas como `thought` son razonamiento interno, no la respuesta
    // Gemma 4 a veces deja la palabra "thought" al inicio de la parte visible
    const texto = candidato?.content?.parts?.filter(p => !p.thought).map(p => p.text || '').join('').trim()
      .replace(/^thought\s*/i, '');
    if (!texto) {
      const motivo = data.promptFeedback?.blockReason || candidato?.finishReason || 'respuesta vacía';
      throw new LLMError(`Gemini no devolvió texto (${motivo}).`);
    }
    return texto;
  },

  // Groq expone una API compatible con OpenAI (chat/completions)
  async groq({ apiKey, model }, systemPrompt, historial, temperature, maxTokens) {
    if (!apiKey) throw new LLMError('Falta la API key de Groq en js/config.js.');
    const res = await fetch('https://api.groq.com/openai/v1/chat/completions', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${apiKey}` },
      body: JSON.stringify({
        model,
        temperature,
        max_tokens: maxTokens,
        messages: [
          { role: 'system', content: systemPrompt },
          ...historial.map(m => ({ role: m.rol === 'usuario' ? 'user' : 'assistant', content: m.texto }))
        ]
      })
    });
    if (!res.ok) {
      const cuerpo = await res.json().catch(() => ({}));
      throw new LLMError(`Groq ${res.status}: ${cuerpo.error?.message || res.statusText}`,
        { codigo: res.status, transitorio: res.status === 429 || res.status >= 500 });
    }
    const data = await res.json();
    const texto = data.choices?.[0]?.message?.content?.trim();
    if (!texto) throw new LLMError('Groq no devolvió texto.');
    return texto;
  },

  async ollama({ host, model }, systemPrompt, historial, temperature, maxTokens) {
    const res = await fetch(`${host || 'http://localhost:11434'}/api/chat`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        model,
        stream: false,
        messages: [
          { role: 'system', content: systemPrompt },
          ...historial.map(m => ({ role: m.rol === 'usuario' ? 'user' : 'assistant', content: m.texto }))
        ],
        options: { temperature, num_predict: maxTokens }
      })
    });
    if (!res.ok) {
      throw new LLMError(`Ollama ${res.status}: ${await res.text()}`,
        { codigo: res.status, transitorio: res.status >= 500 });
    }
    const data = await res.json();
    return data.message?.content?.trim() || '';
  }
};

export class LLMClient {
  /**
   * @param {object} config  { provider: 'gemini'|'ollama', apiKey, model, host, maxTokens }
   */
  constructor(config) {
    this.config = config;
    this.temperature = config.temperature ?? 0.7;
    this.historiales = new Map();   // una memoria por personaje
  }

  get proveedor() {
    const fn = proveedores[this.config.provider];
    if (!fn) throw new LLMError(`Proveedor desconocido: ${this.config.provider}`);
    return fn;
  }

  historial(id) {
    if (!this.historiales.has(id)) this.historiales.set(id, []);
    return this.historiales.get(id);
  }

  /**
   * Envía un mensaje en la conversación del personaje `id`. El historial solo se
   * actualiza si la respuesta llega, para no dejar turnos huérfanos tras un error.
   */
  async chat(id, mensaje, systemPrompt, temperature = this.temperature) {
    const previo = this.historial(id);
    const turnos = [...previo, { rol: 'usuario', texto: mensaje }];
    let ultimoError;
    for (let intento = 0; intento <= REINTENTOS; intento++) {
      try {
        const respuesta = await this.proveedor(this.config, systemPrompt, turnos, temperature,
          this.config.maxTokens ?? 512);
        previo.push({ rol: 'usuario', texto: mensaje }, { rol: 'modelo', texto: respuesta });
        if (previo.length > MAX_HISTORIAL) previo.splice(0, previo.length - MAX_HISTORIAL);
        return respuesta;
      } catch (e) {
        ultimoError = e instanceof LLMError ? e : new LLMError(`Sin conexión con el proveedor: ${e.message}`, { transitorio: true });
        if (!ultimoError.transitorio || intento === REINTENTOS) break;
        // Si la API indica cuánto esperar (cuota por minuto), se respeta ese tiempo
        const sugerido = ultimoError.message.match(/retry in ([\d.]+)s/i);
        await esperar(sugerido ? (Number(sugerido[1]) + 1) * 1000 : 1500 * 2 ** intento);
      }
    }
    throw ultimoError;
  }

  clearHistory(id) {
    if (id) this.historiales.delete(id);
    else this.historiales.clear();
  }

  setTemperature(value) {
    this.temperature = Math.max(0, Math.min(2, value));
  }
}
