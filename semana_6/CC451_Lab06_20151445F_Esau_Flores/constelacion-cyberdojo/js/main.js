// main.js - Integra la constelación 3D, los controles de búsqueda/filtro y el chat con el LLM.
import * as d3 from 'd3';
import { ConstellationSpiral, colorCategoria } from './constellation.js';
import { LLMClient } from './llm-client.js';
import { historicalData, CONEXIONES, CATEGORIAS, ROLES } from './data.js';
import { buildSystemPrompt } from './prompts.js';

const SALUDO = 'Preséntate brevemente ante quien llega a entrenar contigo y dile qué ataque o defensa le puedes enseñar.';
const $ = id => document.getElementById(id);

const normalizar = s => String(s).normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();

async function cargarConfig() {
  try {
    return { config: (await import('./config.js')).CONFIG, ejemplo: false };
  } catch {
    return { config: (await import('./config.example.js')).CONFIG, ejemplo: true };
  }
}

class HistoricalConstellationsApp {
  constructor(config) {
    this.constellation = new ConstellationSpiral($('canvas-container'));
    this.llm = new LLMClient(config);
    this.currentCharacter = null;
    this.hover = null;
    this.fijado = null;      // nodo cuyo tooltip queda fijo tras un clic
    this.categorias = new Set(CATEGORIAS.map(c => c.id));
    this.rol = 'general';

    this.initData();
    this.setupInteraction();
    this.setupControles();
    this.setupChatUI();
    this.constellation.animate(() => this.seguirTooltipFijado());
  }

  initData() {
    historicalData.events.forEach(e => this.constellation.addNode(e));
    this.constellation.addCausalConnections(CONEXIONES);
  }

  // ---------- Interacción con la escena ----------

  setupInteraction() {
    const canvas = this.constellation.renderer.domElement;
    let abajo = null;
    canvas.addEventListener('pointerdown', e => { abajo = { x: e.clientX, y: e.clientY }; });
    canvas.addEventListener('pointerup', e => {
      // Un arrastre de órbita no cuenta como clic
      if (!abajo || Math.hypot(e.clientX - abajo.x, e.clientY - abajo.y) > 5) return;
      const nodo = this.constellation.pick(e.clientX, e.clientY);
      if (nodo) this.onNodeClick(nodo);
      else this.soltarFijado();
    });
    canvas.addEventListener('pointermove', e => {
      const nodo = this.constellation.pick(e.clientX, e.clientY);
      canvas.style.cursor = nodo ? 'pointer' : 'default';
      if (this.fijado) return;
      this.hover = nodo;
      this.constellation.resaltar(nodo);
      if (nodo) this.mostrarTooltip(nodo.userData, e.clientX, e.clientY);
      else $('tooltip').hidden = true;
    });
  }

  mostrarTooltip(d, x, y, detalle = false) {
    const cat = CATEGORIAS.find(c => c.id === d.categoria);
    const tip = $('tooltip');
    let html = `<strong>${d.nombre}</strong><div class="meta">${d.año} · ${cat.nombre} · ${d.lugar}</div>${d.resumen}`;
    if (detalle) {
      const nodo = this.constellation.nodes.find(n => n.userData.id === d.id);
      const conexiones = this.constellation.conexionesDe(nodo);
      if (conexiones.length) {
        html += '<div class="meta" style="margin-top:6px">Conexiones causales:</div>' + conexiones.map(c => {
          const otro = c.source === nodo ? `→ ${c.target.userData.nombre}` : `← ${c.source.userData.nombre}`;
          return `<div style="font-size:0.74rem">${otro}: ${c.razon}</div>`;
        }).join('');
      }
    }
    html += `<div class="accion">${d.personaje ? 'Clic para entrenar con este sensei' : 'Clic para ver sus conexiones'}</div>`;
    tip.innerHTML = html;
    tip.hidden = false;
    const ancho = tip.offsetWidth, alto = tip.offsetHeight;
    tip.style.left = `${Math.min(x + 16, window.innerWidth - ancho - 8)}px`;
    tip.style.top = `${Math.min(y + 16, window.innerHeight - alto - 8)}px`;
  }

  // Mantiene el tooltip fijado pegado al nodo mientras la cámara se mueve
  seguirTooltipFijado() {
    if (!this.fijado) return;
    const v = this.fijado.position.clone().project(this.constellation.camera);
    const rect = this.constellation.renderer.domElement.getBoundingClientRect();
    const x = (v.x + 1) / 2 * rect.width, y = (1 - v.y) / 2 * rect.height;
    const tip = $('tooltip');
    tip.style.left = `${Math.min(x + 18, window.innerWidth - tip.offsetWidth - 8)}px`;
    tip.style.top = `${Math.min(y + 18, window.innerHeight - tip.offsetHeight - 8)}px`;
  }

  soltarFijado() {
    this.fijado = null;
    this.constellation.resaltar(null);
    $('tooltip').hidden = true;
  }

  onNodeClick(nodo) {
    if (nodo.userData.personaje) {
      this.soltarFijado();
      this.constellation.resaltar(nodo);
      this.openCharacterChat(nodo.userData);
    } else {
      this.showEventInfo(nodo);
    }
  }

  showEventInfo(nodo) {
    this.fijado = nodo;
    this.constellation.resaltar(nodo);
    this.mostrarTooltip(nodo.userData, 0, 0, true);
    this.seguirTooltipFijado();
  }

  // ---------- Búsqueda, filtros y modo de conexiones ----------

  setupControles() {
    const actualizarFiltros = () => {
      d3.select('#filtros').selectAll('button')
        .data(CATEGORIAS, c => c.id)
        .join('button')
        .attr('class', 'chip')
        .attr('type', 'button')
        .attr('aria-pressed', c => this.categorias.has(c.id))
        .style('--color', c => colorCategoria(c.id))
        .text(c => c.nombre)
        .on('click', (_, c) => {
          if (this.categorias.has(c.id)) this.categorias.delete(c.id);
          else this.categorias.add(c.id);
          this.constellation.setCategoriasVisibles(this.categorias);
          actualizarFiltros();
        });
    };
    actualizarFiltros();

    const lista = $('resultados-busqueda');
    $('buscar').addEventListener('input', e => {
      const q = normalizar(e.target.value.trim());
      if (!q) { lista.hidden = true; return; }
      const hallados = this.constellation.nodes.filter(n => {
        const d = n.userData;
        return [d.nombre, d.año, d.resumen, d.lugar, d.categoria].some(v => normalizar(v).includes(q));
      });
      d3.select(lista).selectAll('li')
        .data(hallados.length ? hallados : [null])
        .join('li')
        .attr('tabindex', 0)
        .html(n => n ? `${n.userData.personaje ? '★ ' : ''}${n.userData.nombre} <small>${n.userData.año} · ${n.userData.lugar}</small>` : '<small>Sin resultados</small>')
        .on('click keydown', (ev, n) => {
          if (!n || (ev.type === 'keydown' && ev.key !== 'Enter')) return;
          this.irANodo(n);
        });
      lista.hidden = false;
    });
    $('buscar').addEventListener('keydown', e => {
      if (e.key !== 'Enter') return;
      const primero = lista.querySelector('li');
      const datum = primero && d3.select(primero).datum();
      if (datum) this.irANodo(datum);
    });

    $('toggle-conexiones').addEventListener('click', e => {
      this.constellation.mostrarTodas = !this.constellation.mostrarTodas;
      e.currentTarget.setAttribute('aria-pressed', this.constellation.mostrarTodas);
      e.currentTarget.textContent = this.constellation.mostrarTodas ? 'Revelar conexiones por zoom' : 'Mostrar todas las conexiones';
    });
    $('reset-camara').addEventListener('click', () => {
      this.soltarFijado();
      this.constellation.volarA(null);
    });
  }

  irANodo(nodo) {
    if (!this.categorias.has(nodo.userData.categoria)) {
      this.categorias.add(nodo.userData.categoria);
      this.constellation.setCategoriasVisibles(this.categorias);
      d3.selectAll('#filtros .chip').attr('aria-pressed', c => this.categorias.has(c.id));
    }
    $('resultados-busqueda').hidden = true;
    this.constellation.volarA(nodo);
    this.showEventInfo(nodo);
  }

  // ---------- Chat con personajes ----------

  openCharacterChat(characterData) {
    this.currentCharacter = characterData;
    $('chat-avatar').textContent = characterData.nombre.split(' ').filter(p => p[0] === p[0].toUpperCase()).slice(0, 2).map(p => p[0]).join('');
    $('chat-avatar').style.background = characterData.avatarColor;
    $('chat-name').textContent = characterData.nombre;
    $('chat-sub').textContent = `${characterData.año} · ${characterData.lugar}`;

    const messages = $('chat-messages');
    messages.innerHTML = '';
    this.addMessageToChat('system', `Entrenas con ${characterData.nombre} tal como era en ${characterData.año}. ${characterData.resumen}`);
    $('chat-panel').classList.add('active');

    // Si ya hubo conversación con este personaje se recupera; si no, saluda
    const previo = this.llm.historial(characterData.id);
    if (previo.length) {
      previo.forEach((m, i) => {
        if (i === 0 && m.texto === SALUDO) return;
        this.addMessageToChat(m.rol === 'usuario' ? 'user' : 'character', m.texto);
      });
    } else {
      this.sendToLLM(SALUDO);
    }
    $('chat-input').focus();
  }

  async sendToLLM(message) {
    const personaje = this.currentCharacter;
    const loading = this.addMessageToChat('loading', `${personaje.nombre} está pensando…`);
    $('chat-send').disabled = true;
    try {
      // El prompt se arma en cada envío porque el rol del usuario puede cambiar
      const respuesta = await this.llm.chat(personaje.id, message, buildSystemPrompt(personaje, this.rol));
      loading.remove();
      if (this.currentCharacter !== personaje) return;   // el usuario cambió de personaje
      this.addMessageToChat('character', respuesta);
      this.hablar(respuesta);
    } catch (error) {
      loading.remove();
      console.error(error);
      this.addMessageToChat('error', `No pude comunicarme con ${personaje.nombre}. ${error.message}`);
    } finally {
      $('chat-send').disabled = false;
    }
  }

  addMessageToChat(sender, text) {
    const div = document.createElement('div');
    div.className = `message ${sender}`;
    if (sender === 'character') {
      // El modelo marca la "lección del dojo" con **negrita**: se escapa el texto y solo se interpreta eso
      const seguro = text.replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
      div.innerHTML = seguro.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>').replace(/\*(.+?)\*/g, '<em>$1</em>');
    } else {
      div.textContent = text;
    }
    $('chat-messages').appendChild(div);
    $('chat-messages').scrollTop = $('chat-messages').scrollHeight;
    return div;
  }

  hablar(texto) {
    if (!$('tts-toggle').checked || !('speechSynthesis' in window)) return;
    speechSynthesis.cancel();
    const u = new SpeechSynthesisUtterance(texto.replace(/[*_#]/g, ''));
    const voces = speechSynthesis.getVoices();
    u.voice = voces.find(v => v.lang === 'es-PE') || voces.find(v => v.lang.startsWith('es')) || null;
    u.lang = u.voice?.lang || 'es-ES';
    u.rate = 0.95;
    speechSynthesis.speak(u);
  }

  setupChatUI() {
    $('chat-form').addEventListener('submit', e => {
      e.preventDefault();
      const text = $('chat-input').value.trim();
      if (!text || !this.currentCharacter || $('chat-send').disabled) return;
      this.addMessageToChat('user', text);
      $('chat-input').value = '';
      this.sendToLLM(text);
    });
    $('chat-close').addEventListener('click', () => {
      $('chat-panel').classList.remove('active');
      if ('speechSynthesis' in window) speechSynthesis.cancel();
      this.currentCharacter = null;
      this.constellation.resaltar(null);
    });
    d3.select('#rol').selectAll('option').data(ROLES).join('option')
      .attr('value', r => r.id).text(r => r.nombre);
    $('rol').addEventListener('change', e => { this.rol = e.target.value; });
    $('temp').value = this.llm.temperature;
    $('temp-val').textContent = this.llm.temperature;
    $('temp').addEventListener('input', e => {
      this.llm.setTemperature(Number(e.target.value));
      $('temp-val').textContent = e.target.value;
    });

    // Dictado por voz (Web Speech API); si el navegador no lo soporta se desactiva el botón
    const Reconocimiento = window.SpeechRecognition || window.webkitSpeechRecognition;
    const mic = $('chat-mic');
    if (!Reconocimiento) {
      mic.disabled = true;
      mic.title = 'Tu navegador no soporta dictado por voz';
      return;
    }
    const rec = new Reconocimiento();
    rec.lang = 'es-PE';
    rec.interimResults = false;
    rec.onresult = e => {
      $('chat-input').value = e.results[0][0].transcript;
      $('chat-form').requestSubmit();
    };
    rec.onend = () => mic.classList.remove('escuchando');
    mic.addEventListener('click', () => {
      mic.classList.add('escuchando');
      rec.start();
    });
  }
}

document.addEventListener('DOMContentLoaded', async () => {
  const { config, ejemplo } = await cargarConfig();
  if (ejemplo || (config.provider === 'gemini' && !config.apiKey)) {
    $('aviso').hidden = false;
    $('aviso').textContent = 'No hay js/config.js con API key: la constelación funciona, pero los senseis no podrán responder. Copia config.example.js como config.js y agrega tu clave.';
  }
  window.app = new HistoricalConstellationsApp(config);
});
