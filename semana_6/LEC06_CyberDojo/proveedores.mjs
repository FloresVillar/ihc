// proveedores.mjs - LEC06: corre los mismos prompts optimizados en dos proveedores de IA
// generativa (Gemini API con Gemma 4 y Groq con gpt-oss-120b) y guarda las respuestas
// para compararlas. Uso: GEMINI_API_KEY=... GROQ_API_KEY=... node proveedores.mjs
import { writeFileSync } from 'node:fs';

const CONTEXTO = `Proyecto del curso CC451 Interacción Humano-Computadora (UNI, 2026-2): "CyberDojo", concientización en ciberseguridad para empleados de una empresa.
Problema: las capacitaciones en seguridad son aburridas y poco efectivas.
GUI no convencional: dojo narrativo donde el usuario enfrenta "ataques" simulados (phishing, ingeniería social) por voz y chat, y una constelación 3D con la historia de la ciberseguridad donde se conversa con "senseis" históricos (Turing, Mitnick, Stoll...).
Voz: llamadas simuladas de vishing que hay que detectar (Web Speech API / Whisper y TTS).
LLM: genera escenarios simulados adaptados al rol (contador, desarrollador, recepción) con una capa de abstracción para cambiar de proveedor (Gemini, Groq, Ollama). Nunca genera instrucciones de ataque reales.
Personalización: dificultad según los puntos débiles detectados (perfil persistente con errores, tiempos de respuesta y temas).
Multiusuario: torneos por equipos y tablero de "cinturones" (backend ligero tipo Supabase o WebSockets).
Diseño emocional (Norman: visceral, conductual, reflexivo): aprendizaje sin culpa y con humor.
Plataforma: PWA. Ayuda contextual. MVP: 15 escenarios y evaluación de progreso, con datos simulados.`;

const SISTEMA = `Eres analista de requerimientos y especialista en UX con experiencia en accesibilidad (WCAG 2.2) y en concientización de seguridad para empresas en el Perú.
Reglas:
- Trabajas solo sobre el proyecto descrito; no inventes funciones fuera del marco.
- Cada requerimiento debe poder ser automatizado o verificado por la aplicación (nada que dependa de una persona humana para cumplirse).
- Escribe en español, sin introducciones ni conclusiones de relleno.
- Usa exactamente el formato pedido (tablas Markdown) para poder compararlo con otros proveedores.`;

const TAREAS = {
  stakeholders: `${CONTEXTO}

Tarea: lista completa de stakeholders de la aplicación. Incluye usuarios directos, indirectos, institucionales y técnicos, los roles de empleado (contador, desarrollador, recepción), y al menos 4 perfiles de usuarios con discapacidad (visual, auditiva, motriz y cognitiva/neurodivergente) y adultos mayores.
Formato: una tabla Markdown con columnas: Stakeholder | Tipo (directo/indirecto/institucional/técnico) | Interés o necesidad principal | Funcionalidad que lo atiende.
Después, una segunda tabla solo para usuarios con discapacidad con columnas: Perfil | Barrera en una visita cultural | Funcionalidad necesaria | Cómo se verifica automáticamente.`,

  requerimientos: `${CONTEXTO}

Tarea: lista completa de requerimientos funcionales (RF) y no funcionales (RNF) por stakeholder principal (empleado contador, empleado desarrollador, empleado de recepción, capitán de equipo, responsable de seguridad/CISO, RR.HH./capacitación, usuario con discapacidad visual, auditiva, motriz y cognitiva, administrador).
Formato: una tabla Markdown con columnas: ID | Stakeholder | Tipo (RF/RNF) | Requerimiento (verbo + objeto + condición medible) | Prioridad (Alta/Media/Baja) | Cómo se automatiza o verifica.
Al menos 24 RF y 12 RNF. Los RNF deben tener métricas (tiempo, porcentaje, nivel WCAG, tamaño).`,

  historias: `${CONTEXTO}

Tarea: historias de usuario con criterios de aceptación en formato Gherkin en español (Dado / Cuando / Entonces), al menos 2 escenarios por historia (uno exitoso y uno de error o borde).
Cubre: escenario de phishing por correo/chat adaptado al rol, llamada simulada de vishing por voz, retroalimentación sin culpa y con humor, dificultad adaptativa según puntos débiles, torneo por equipos, tablero de cinturones, conversación con un sensei histórico, ayuda contextual, modo para persona ciega, subtítulos para persona sorda en las llamadas, modo de lectura fácil, panel del responsable de seguridad, rechazo a generar ataques reales.
Formato por historia: "HU-XX: Título", "Como <rol> quiero <acción> para <beneficio>", luego los escenarios.`
};

const PROVEEDORES = {
  gemini: async (prompt) => {
    const res = await fetch('https://generativelanguage.googleapis.com/v1beta/models/gemma-4-26b-a4b-it:generateContent', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'x-goog-api-key': process.env.GEMINI_API_KEY },
      body: JSON.stringify({
        systemInstruction: { parts: [{ text: SISTEMA }] },
        contents: [{ role: 'user', parts: [{ text: prompt }] }],
        generationConfig: { temperature: 0.3, maxOutputTokens: 8192, thinkingConfig: { thinkingLevel: 'minimal' } }
      })
    });
    const d = await res.json();
    if (!res.ok) throw new Error(d.error?.message);
    return d.candidates[0].content.parts.filter(p => !p.thought).map(p => p.text).join('');
  },
  groq: async (prompt) => {
    const res = await fetch('https://api.groq.com/openai/v1/chat/completions', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${process.env.GROQ_API_KEY}` },
      body: JSON.stringify({
        model: 'openai/gpt-oss-120b', temperature: 0.3, max_tokens: 8192,
        messages: [{ role: 'system', content: SISTEMA }, { role: 'user', content: prompt }]
      })
    });
    const d = await res.json();
    if (!res.ok) throw new Error(d.error?.message);
    return d.choices[0].message.content;
  }
};

writeFileSync(new URL('./resultados/prompts.md', import.meta.url),
  `# Prompts usados\n\n## System prompt\n\n\`\`\`\n${SISTEMA}\n\`\`\`\n\n` +
  Object.entries(TAREAS).map(([k, v]) => `## ${k}\n\n\`\`\`\n${v}\n\`\`\``).join('\n\n'));

for (const [tarea, prompt] of Object.entries(TAREAS)) {
  for (const [nombre, fn] of Object.entries(PROVEEDORES)) {
    const inicio = Date.now();
    try {
      const texto = await fn(prompt);
      writeFileSync(new URL(`./resultados/${tarea}_${nombre}.md`, import.meta.url), texto);
      console.log(`${tarea} · ${nombre}: ${texto.length} caracteres en ${(Date.now() - inicio) / 1000}s`);
    } catch (e) {
      console.log(`${tarea} · ${nombre}: ERROR ${e.message}`);
    }
  }
}
