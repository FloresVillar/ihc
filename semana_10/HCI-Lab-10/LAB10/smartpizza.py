"""
CC451 — Laboratorio VUI con Groq + Streamlit
SmartPizza VUI — solución con los 6 principios VUI + extensión obligatoria
(memoria persistente en SQLite, recompensa al segundo pedido, estados de voz).

El estado del pedido lo lleva el código, no el LLM: el LLM solo redacta la
respuesta de Pepper a partir del contexto, así no puede inventar productos ni
precios.
"""
import difflib
import html
import json
import os
import re
import sqlite3
import ssl
import time
from pathlib import Path

import httpx
import streamlit as st
from groq import Groq

# =============================================================================
# CONFIGURACIÓN DE PÁGINA
# =============================================================================
st.set_page_config(page_title="SmartPizza VUI", page_icon="🍕", layout="wide")

# =============================================================================
# TODO 1: CONFIGURAR CLIENTE GROQ
# =============================================================================
def _secret(name):
    try:
        return st.secrets.get(name) or os.getenv(name)
    except Exception:  # sin .streamlit/secrets.toml
        return os.getenv(name)


GROQ_API_KEY = _secret("GROQ_API_KEY")
GROQ_MODEL = _secret("GROQ_MODEL") or "openai/gpt-oss-120b"  # llama-3.3 ya no está en Groq (nov 2026)
WHISPER_MODEL = _secret("GROQ_WHISPER_MODEL") or "whisper-large-v3-turbo"
# Usa los certificados del sistema: con antivirus que inspeccionan HTTPS (p. ej. Avast) el bundle
# propio de httpx no trae su CA raíz y Groq falla con APIConnectionError.
client = Groq(api_key=GROQ_API_KEY, http_client=httpx.Client(verify=ssl.create_default_context())) if GROQ_API_KEY else None

# =============================================================================
# ESTADO DE SESIÓN (Memoria conversacional inmediata)
# =============================================================================
DEFAULTS = {
    "messages": [],
    "user_profile": {"nombre": None, "ultimo_pedido": None, "direccion": None, "total_pedidos": 0},
    "conversation_stage": "welcome",
    "current_order": [],
    "pending_pizza": None,        # pizza pedida sin tamaño, esperando clarificación
    "pending_size": None,         # tamaño dicho antes que el sabor ("una familiar")
    "pending_action": None,       # acción de alto riesgo esperando "confirmo"
    "pedidos_sesion": 0,          # pedidos cerrados en esta conversación
    "descuento_bebidas": False,   # recompensa activada al segundo pedido
    "queued_input": None,         # texto enviado por un botón rápido
    "last_audio": None,           # hash del último audio transcrito (st.audio_input persiste entre reruns)
}
for k, v in DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = json.loads(json.dumps(v))

# =============================================================================
# MENÚ REAL (Para prevenir alucinaciones del LLM)
# =============================================================================
MENU = {
    "pizzas": [
        {"id": "pep", "nombre": "Pepperoni", "precio": 35.0, "emoji": "🍕"},
        {"id": "haw", "nombre": "Hawaiana", "precio": 33.0, "emoji": "🍍🍕"},
        {"id": "veg", "nombre": "Vegetariana", "precio": 30.0, "emoji": "🥬🍕"},
        {"id": "bbq", "nombre": "BBQ Chicken", "precio": 37.0, "emoji": "🍗🍕"},
    ],
    "tamaños": ["Personal", "Mediana", "Familiar"],
    "bebidas": [
        {"id": "inc", "nombre": "Inca Kola", "precio": 8.0, "emoji": "🥤"},
        {"id": "coc", "nombre": "Coca Cola", "precio": 8.0, "emoji": "🥤"},
        {"id": "lim", "nombre": "Limonada", "precio": 10.0, "emoji": "🍋"},
    ],
    "extras": [
        {"id": "alq", "nombre": "Alquiler de película", "precio": 15.0, "emoji": "🎬"},
    ]
}
# Cómo lo dice la gente → id del menú
ALIASES = {
    "pepperoni": "pep", "peperoni": "pep", "hawaiana": "haw", "vegetariana": "veg",
    "bbq": "bbq", "barbacoa": "bbq", "inca kola": "inc", "inka kola": "inc", "inca": "inc",
    "coca cola": "coc", "coca": "coc", "limonada": "lim", "película": "alq", "pelicula": "alq",
}
ITEMS = {i["id"]: dict(i, categoria=c) for c in ("pizzas", "bebidas", "extras") for i in MENU[c]}
TAMAÑOS = [t.lower() for t in MENU["tamaños"]]

# =============================================================================
# EXTENSIÓN: MEMORIA PERSISTENTE (SQLite)
# =============================================================================
DB_PATH = Path(os.getenv("SMARTPIZZA_DB", Path(__file__).with_name("smartpizza_vui.db")))


def db():
    con = sqlite3.connect(DB_PATH)
    con.execute("""CREATE TABLE IF NOT EXISTS users (
        user_id TEXT PRIMARY KEY, nombre TEXT, direccion TEXT, ultimo_pedido TEXT,
        total_pedidos INTEGER DEFAULT 0, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)""")
    con.execute("""CREATE TABLE IF NOT EXISTS pedidos (
        id INTEGER PRIMARY KEY AUTOINCREMENT, user_id TEXT, items TEXT, total REAL,
        direccion TEXT, fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP)""")
    return con


def load_user(nombre):
    """Carga el perfil guardado en sesiones anteriores. Retorna True si ya existía."""
    with db() as con:
        row = con.execute("SELECT direccion, ultimo_pedido, total_pedidos FROM users WHERE user_id=?",
                          (nombre.lower(),)).fetchone()
        if not row:
            con.execute("INSERT INTO users (user_id, nombre) VALUES (?, ?)", (nombre.lower(), nombre))
            return False
    p = st.session_state.user_profile
    p["direccion"], p["total_pedidos"] = row[0], row[2]
    p["ultimo_pedido"] = json.loads(row[1]) if row[1] else None
    return True


def save_user():
    p = st.session_state.user_profile
    if not p["nombre"]:
        return
    with db() as con:
        con.execute("UPDATE users SET direccion=?, ultimo_pedido=?, total_pedidos=? WHERE user_id=?",
                    (p["direccion"], json.dumps(p["ultimo_pedido"], ensure_ascii=False) if p["ultimo_pedido"] else None,
                     p["total_pedidos"], p["nombre"].lower()))


def save_order(order, total):
    p = st.session_state.user_profile
    with db() as con:
        con.execute("INSERT INTO pedidos (user_id, items, total, direccion) VALUES (?, ?, ?, ?)",
                    ((p["nombre"] or "anonimo").lower(), json.dumps(order, ensure_ascii=False), total, p["direccion"]))

# =============================================================================
# UTILIDADES DEL PEDIDO
# =============================================================================
def find_items(text):
    """Ítems del menú mencionados en el texto, en orden de aparición."""
    t = text.lower()
    hits = sorted((m.start(), iid) for alias, iid in ALIASES.items() for m in re.finditer(rf"\b{alias}\b", t))
    # Errores de tipeo o de transcripción ("perone", "vejetariana"): solo palabras largas contra
    # nombres largos, para no confundir "coma" con "coca".
    largos = [a for a in ALIASES if len(a) >= 6 and " " not in a]
    for m in re.finditer(r"[a-záéíóúñ]{5,}", t):
        if not any(p <= m.start() < p + 12 for p, _ in hits):
            match = difflib.get_close_matches(m.group(), largos, n=1, cutoff=0.7)
            if match:
                hits.append((m.start(), ALIASES[match[0]]))
    hits.sort()
    out = []
    for _, iid in hits:  # "inca kola" también contiene "inca": no duplicar
        if not out or out[-1] != iid:
            out.append(iid)
    return out


def find_size(text):
    return next((s.capitalize() for s in TAMAÑOS if s in text.lower()), None)


def price(line):
    p = ITEMS[line["id"]]["precio"]
    if st.session_state.descuento_bebidas and ITEMS[line["id"]]["categoria"] == "bebidas":
        p *= 0.8
    return round(p, 2)


def order_text(order):
    if not order:
        return "vacío"
    parts = [ITEMS[l["id"]]["nombre"] + (f" {l['tamaño']}" if l.get("tamaño") else "") for l in order]
    return ", ".join(parts)


def order_total(order):
    return round(sum(price(l) for l in order), 2)

# =============================================================================
# TODO 2: DISEÑO DE PERSONALIDAD (Principio #1)
# =============================================================================
SYSTEM_PROMPT = """
Eres Pepper, el asistente de voz de SmartPizza.
Personalidad: cordial, atenta y eficiente, como el encargado de una pizzería
que recuerda a sus clientes. Hablas en español neutro y claro, sin jerga ni
modismos regionales. Tratas de "tú" con respeto y usas el nombre del cliente
si lo sabes.
Tus respuestas se escuchan por voz: máximo 3 frases cortas, sin listas largas
ni tablas. Puedes usar un emoji como mucho.

Reglas que nunca rompes:
- Solo ofreces lo que está en el MENÚ que te da el sistema. Si piden algo que no
  está, lo dices con amabilidad y sugieres algo parecido del menú. Nunca
  inventas productos, tamaños, precios ni promociones.
- El PEDIDO ACTUAL y el TOTAL los calcula el sistema: repítelos tal cual, no los
  recalcules.
- Nunca confirmas cancelaciones ni cambios por tu cuenta: eso lo maneja el sistema.
- Solo dices que agregaste algo si la NOTA DEL SISTEMA dice "Agregado". Si no
  lo dice, no se agregó nada: si el cliente nombró algo que no reconoces,
  pregúntale qué quiso pedir.
- Si la NOTA DEL SISTEMA dice que algo se agregó, lo mencionas de pasada
  (confirmación implícita) y sigues: "Listo, una Pepperoni Familiar. ¿Algo de tomar?".
"""

# =============================================================================
# TODO 3: FUNCIÓN LLM CON MEMORIA CONVERSACIONAL (Principio #5)
# =============================================================================
def build_context(nota=""):
    p = st.session_state.user_profile
    menu = "; ".join(f"{i['nombre']} S/ {i['precio']:.2f}" for c in ("pizzas", "bebidas", "extras") for i in MENU[c])
    order = st.session_state.current_order
    return (
        f"MENÚ: {menu}. Tamaños de pizza: {', '.join(MENU['tamaños'])}.\n"
        f"CLIENTE: nombre={p['nombre'] or 'desconocido'}, dirección={p['direccion'] or 'desconocida'}, "
        f"último pedido={order_text(p['ultimo_pedido']) if p['ultimo_pedido'] else 'ninguno'}, "
        f"pedidos históricos={p['total_pedidos']}.\n"
        f"ETAPA: {st.session_state.conversation_stage}.\n"
        f"PEDIDO ACTUAL: {order_text(order)}. TOTAL: S/ {order_total(order):.2f}"
        f"{' (bebidas con 20% de descuento)' if st.session_state.descuento_bebidas else ''}.\n"
        f"NOTA DEL SISTEMA: {nota or 'ninguna'}"
    )


def get_llm_response(user_input: str, context_info: str = "") -> str:
    """SYSTEM_PROMPT + contexto (menú, perfil, etapa) + últimos 5 mensajes + mensaje actual."""
    messages = [{"role": "system", "content": SYSTEM_PROMPT},
                {"role": "system", "content": context_info}]
    messages += st.session_state.messages[-5:]
    messages.append({"role": "user", "content": user_input})
    if client is None:
        reply = "No puedo responder en este momento: falta configurar GROQ_API_KEY en .streamlit/secrets.toml."
    else:
        try:
            # gpt-oss razona antes de responder: con esfuerzo alto el razonamiento se come max_tokens
            extra = {"reasoning_effort": "low"} if "gpt-oss" in GROQ_MODEL else {}
            r = client.chat.completions.create(model=GROQ_MODEL, messages=messages, temperature=0.6,
                                               max_tokens=400, **extra)
            reply = r.choices[0].message.content
        except Exception as e:
            reply = f"Disculpa, tuve un problema de conexión ({type(e).__name__}). ¿Puedes repetirlo?"
    remember(user_input, reply)
    return reply


def remember(user_input, reply):
    st.session_state.messages.append({"role": "user", "content": user_input})
    st.session_state.messages.append({"role": "assistant", "content": reply})

# =============================================================================
# TODO 4: PREVENCIÓN DE ERRORES (Principio #4)
# =============================================================================
NO_VENDEMOS = ["hamburguesa", "sushi", "hot dog", "salchipapa", "pollo a la brasa", "ceviche",
               "pasta", "lasaña", "alitas", "cerveza", "taco", "chifa"]


def validate_order_input(text: str):
    """Retorna (is_valid, error_message). Bloquea ítems fuera del menú y pizzas sin tamaño."""
    text_lower = text.lower()

    # 4a: ítems fuera del menú → corregir con una alternativa real
    invalid = next((x for x in NO_VENDEMOS if x in text_lower), None)
    if invalid:
        return False, (f"Lo siento, no tenemos {invalid}. Nuestras pizzas son Pepperoni, Hawaiana, "
                       "Vegetariana y BBQ Chicken. ¿Te gustaría alguna?")

    # 4b: pizza sin tamaño → clarificación proactiva (se guarda la pizza para no volver a pedirla)
    pizzas = [i for i in find_items(text) if ITEMS[i]["categoria"] == "pizzas"]
    if pizzas and not find_size(text) and not st.session_state.pending_size:
        st.session_state.pending_pizza = pizzas[0]
        return False, f"Perfecto, una {ITEMS[pizzas[0]]['nombre']}. ¿De qué tamaño: Personal, Mediana o Familiar?"

    return True, ""

# =============================================================================
# TODO 5: CONFIRMACIONES INTELIGENTES (Principio #3)
# =============================================================================
HIGH_RISK = ["cancela", "borra", "elimina", "quita", "modifica", "cambia"]
LOW_RISK = ["agrega", "añade", "quiero", "dame", "pon", "también"]
CONFIRM = ["confirmo", "sí", "si", "dale", "ok", "de acuerdo"]


def check_confirmation_needed(text: str):
    """Retorna (risk_level, warning_message)."""
    text_lower = text.lower()
    if any(w in text_lower for w in HIGH_RISK):
        return "high", (f"⚠️ Ojo, esto cambia tu pedido actual ({order_text(st.session_state.current_order)}). "
                        "Para hacerlo di **confirmo**; si no, sigo como estaba.")
    if any(w in text_lower for w in LOW_RISK):
        return "low", None
    return "medium", None


def apply_high_risk(text):
    """Ejecuta una acción de alto riesgo ya confirmada. Retorna la nota para Pepper."""
    t, order = text.lower(), st.session_state.current_order
    if "cancela" in t or "borra" in t and not find_items(t):
        order.clear()
        st.session_state.conversation_stage = "welcome"
        return "El cliente confirmó: pedido cancelado y vaciado."
    if "cambia" in t or "modifica" in t:  # "cambia la hawaiana por una vegetariana"
        antes, _, despues = t.partition(" por ")
        quitar, poner = find_items(antes), find_items(despues)
    else:  # quita / elimina / borra <ítem>
        quitar, poner = find_items(t), []
    for iid in quitar:
        for l in order:
            if l["id"] == iid:
                order.remove(l)
                break
    size = find_size(despues) if poner else None
    order.extend({"id": i, "tamaño": size if ITEMS[i]["categoria"] == "pizzas" else None} for i in poner)
    return (f"El cliente confirmó el cambio. Quitado: {', '.join(ITEMS[i]['nombre'] for i in quitar) or 'nada'}. "
            f"Agregado: {', '.join(ITEMS[i]['nombre'] for i in poner) or 'nada'}.")

# =============================================================================
# TODO 6: MULTIMODALIDAD INTELIGENTE (Principio #6)
# =============================================================================
def render_multimodal_menu(category="pizzas"):
    """Menú en tarjetas: lo que se compara (precios) va en pantalla; la voz solo resume."""
    items = MENU.get(category, [])
    st.markdown(f"<div class='pp-label'>{'Del horno' if category == 'pizzas' else 'Para acompañar'}</div>",
                unsafe_allow_html=True)
    cols = st.columns(len(items))
    for i, item in enumerate(items):
        with cols[i]:
            st.markdown(f"<div class='pp-card'><div class='e'>{item['emoji']}</div>"
                        f"<div class='n'>{item['nombre']}</div>"
                        f"<div class='p'>S/ {price({'id': item['id']}):.2f}</div></div>", unsafe_allow_html=True)
            st.button("＋ Agregar", key=f"add_{category}_{item['id']}", on_click=queue,
                      args=(f"Quiero una {item['nombre']}",), use_container_width=True)


def queue(text):
    st.session_state.queued_input = text

# =============================================================================
# TODO 7: PROGRESSIVE DISCLOSURE (Principio #2)
# =============================================================================
def render_welcome():
    """Solo 3 opciones al inicio; el menú aparece recién al elegir 'Hacer pedido'."""
    nombre = st.session_state.user_profile["nombre"]
    saludo = f"¡Hola de nuevo, {html.escape(nombre)}!" if nombre else "¡Hola! ¿Qué se te antoja hoy?"
    st.markdown(f"<div class='pp-welcome'>{saludo}<span>Elige una opción en el panel de la derecha, háblame o escríbeme.</span></div>",
                unsafe_allow_html=True)


def render_opciones():
    """Las 3 opciones principales, apiladas a la derecha del chat: fuera de la conversación y siempre a mano."""
    st.markdown("<p class='pp-side'>¿Qué quieres hacer?</p>", unsafe_allow_html=True)
    st.button("🛒  Hacer pedido", key="op_pedido", on_click=queue, args=("Quiero hacer un pedido",),
              use_container_width=True)
    st.button("🎁  Promociones", key="op_promo", on_click=queue, args=("¿Qué promociones tienen?",),
              use_container_width=True)
    st.button("🔄  Lo de siempre", key="op_reorden", on_click=queue, args=("Reordena mi último pedido",),
              use_container_width=True)

# =============================================================================
# EXTRACCIÓN DE PERFIL (memoria de sesión + persistente)
# =============================================================================
def extract_profile_info(text: str):
    """Extrae nombre y dirección. Retorna una nota para Pepper si algo cambió."""
    p, notas = st.session_state.user_profile, []
    m = re.search(r"me llamo\s+([a-záéíóúñ]+)", text, re.I)
    if m:
        p["nombre"] = m.group(1).capitalize()
        if load_user(p["nombre"]):
            notas.append(f"Cliente que vuelve ({p['total_pedidos']} pedidos previos, "
                         f"último: {order_text(p['ultimo_pedido']) if p['ultimo_pedido'] else 'ninguno'}). Salúdalo como a un conocido.")
        else:
            notas.append("Cliente nuevo: dale la bienvenida.")
    m = re.search(r"(?:vivo en|mi direcci[oó]n es|env[ií]a(?:lo)? a)\s+(.+)", text, re.I)
    if m:
        p["direccion"] = m.group(1).strip(" .")
        notas.append(f"Dirección guardada: {p['direccion']}.")
    save_user()
    return " ".join(notas)

# =============================================================================
# TODO 8 + 9: INTEGRACIÓN Y MÁQUINA DE ESTADOS
# =============================================================================
CIERRE = ["eso es todo", "confirmar pedido", "confirma el pedido", "finalizar", "nada más", "nada mas"]


def close_order():
    """Cierra el pedido usando la última dirección conocida como default inteligente."""
    s, p = st.session_state, st.session_state.user_profile
    order, total = list(s.current_order), order_total(s.current_order)
    save_order(order, total)
    p["ultimo_pedido"], p["total_pedidos"] = order, p["total_pedidos"] + 1
    save_user()
    s.current_order, s.pedidos_sesion, s.conversation_stage = [], s.pedidos_sesion + 1, "done"
    nota = (f"Pedido cerrado: {order_text(order)}, total S/ {total:.2f}, se envía a {p['direccion']} "
            "(dilo como confirmación implícita: 'lo enviamos a ...'). Despídete con cordialidad.")
    if s.pedidos_sesion == 2 and not s.descuento_bebidas:  # recompensa al segundo pedido de la conversación
        s.descuento_bebidas = True
        st.toast("🎉 ¡Llevas 2 pedidos! Tienes 20% de descuento en bebidas")
        nota += " Es su SEGUNDO pedido en esta conversación: anúnciale que gana 20% de descuento en bebidas desde ya."
    return nota


def handle_input(text):
    """Decide la respuesta. Retorna (respuesta_fija | None, nota_para_llm)."""
    s, t = st.session_state, text.lower()
    nota = extract_profile_info(text)

    # Confirmación explícita pendiente (Principio #3)
    if s.pending_action:
        accion, s.pending_action = s.pending_action, None
        if any(re.search(rf"\b{w}\b", t) for w in CONFIRM):
            return None, apply_high_risk(accion)
        return "Entendido, no hice ningún cambio. Tu pedido sigue igual.", ""

    # Clarificación de tamaño pendiente (Principio #4)
    if s.pending_pizza and find_size(text):
        s.current_order.append({"id": s.pending_pizza, "tamaño": find_size(text)})
        s.pending_pizza, s.conversation_stage = None, "ordering"
        return None, f"Agregado (confirmación implícita): {order_text(s.current_order[-1:])}."

    if find_size(text) and not s.pending_pizza and not any(ITEMS[i]["categoria"] == "pizzas" for i in find_items(text)):
        s.pending_size = find_size(text)  # se usa cuando diga el sabor

    valid, error = validate_order_input(text)
    if not valid:
        return error, ""

    risk, warning = check_confirmation_needed(text)
    if risk == "high" and s.current_order:
        s.pending_action, s.conversation_stage = text, "confirming"
        return warning, ""

    if "reordena" in t:
        if not s.user_profile["ultimo_pedido"]:
            return "Aún no tienes pedidos guardados. Si ya pediste antes, dime tu nombre con \"me llamo...\" y lo busco.", ""
        s.current_order.extend(dict(l) for l in s.user_profile["ultimo_pedido"])
        s.conversation_stage = "ordering"
        return None, f"Se repitió su último pedido: {order_text(s.current_order)}. Pregunta si lo cierra así."

    if any(c in t for c in CIERRE):
        if not s.current_order:
            return "Todavía no hay nada en tu pedido. ¿Qué pizza te gustaría?", ""
        if not s.user_profile["direccion"]:
            s.conversation_stage = "awaiting_address"
            return "Ya casi terminamos. ¿A qué dirección lo enviamos? (dime \"vivo en ...\")", ""
        return None, close_order()

    if s.conversation_stage == "awaiting_address" and s.user_profile["direccion"]:
        return None, nota + " " + close_order()

    added = find_items(text)
    if added:
        size = find_size(text) or s.pending_size
        s.pending_size = None
        s.current_order.extend({"id": i, "tamaño": size if ITEMS[i]["categoria"] == "pizzas" else None} for i in added)
        s.conversation_stage = "ordering"
        nota += f" Agregado (confirmación implícita): {', '.join(ITEMS[i]['nombre'] for i in added)}."
    elif any(w in t for w in ["pedido", "pedir", "ordenar"]):
        s.conversation_stage = "ordering"
        nota += " El cliente quiere pedir: ofrécele solo las 4 pizzas por nombre y pregunta cuál quiere."
    if not added:
        nota += " En este turno NO se agregó nada al pedido."
    elif "promo" in t:
        nota += (" Promoción vigente: 20% en bebidas a partir del segundo pedido en la misma conversación. "
                 "No hay otras promociones.")
    return None, nota


def transcribe(audio):
    """ASR real: el audio del micrófono se transcribe con Whisper en Groq."""
    if client is None:
        st.error("Para usar el micrófono configura GROQ_API_KEY en .streamlit/secrets.toml.")
        return None
    try:
        r = client.audio.transcriptions.create(file=("audio.wav", audio.getvalue()),
                                               model=WHISPER_MODEL, language="es")
        return r.text.strip() or None
    except Exception as e:
        st.error(f"No pude transcribir el audio ({type(e).__name__}). Inténtalo de nuevo o escribe.")
        return None


def speak(text):
    """Simula el TTS: muestra la respuesta palabra por palabra mientras 'habla'."""
    for w in text.split(" "):
        yield w + " "
        time.sleep(0.03)

# =============================================================================
# INTERFAZ
# =============================================================================
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,800&family=DM+Sans:wght@400;600&display=swap');
html, body, p, li, label, button, input, textarea {font-family: 'DM Sans', sans-serif;}
[data-testid="stSidebar"] {background: #15181B; border-right: 1px solid #262A2F;}
.pp-side {font-family: 'Fraunces', serif; font-size: 1.35rem; color: #E0A458; margin: 0 0 2px;}
.pp-side-sub {font-size: .85rem; opacity: .65; margin-bottom: 14px;}
.block-container {padding-top: 4rem; max-width: 1200px;}
.pp-hero {background: linear-gradient(120deg, #9E3B22 0%, #5E2516 60%, #1E1A18 100%); border-radius: 20px;
  padding: 22px 26px; color: #FFF4E6; display: flex; justify-content: space-between; align-items: center;
  gap: 16px; flex-wrap: wrap; margin-bottom: 20px;}
.pp-brand {font-family: 'Fraunces', serif; font-size: 2.2rem; font-weight: 800; line-height: 1; margin: 0;}
.pp-sub {opacity: .85; margin-top: 6px; font-size: .95rem;}
.pp-pill {background: rgba(0,0,0,.28); border: 1px solid rgba(255,244,230,.35); border-radius: 999px;
  padding: 7px 16px; font-weight: 600; white-space: nowrap;}
.pp-label {font-family: 'Fraunces', serif; font-size: 1.15rem; color: #E0A458; margin: 14px 0 8px;}
.pp-welcome {font-family: 'Fraunces', serif; font-size: 1.5rem; margin: 6px 0 14px;}
.pp-welcome span {display: block; font-family: 'DM Sans', sans-serif; font-size: .95rem; opacity: .7; margin-top: 4px;}
.pp-card {background: #1A1D21; border: 1px solid #2C3137; border-radius: 16px; padding: 14px 8px 10px;
  text-align: center; margin-bottom: 6px;}
.pp-card .e {font-size: 2.1rem;} .pp-card .n {font-weight: 600; margin-top: 4px;}
.pp-card .p {font-family: 'Fraunces', serif; color: #E0A458; font-size: 1.25rem;}
.pp-ticket {background: #E9E4DC; color: #1E1E1E; border-radius: 6px; padding: 16px 18px 12px;
  font-family: 'Courier New', monospace; font-size: .92rem; box-shadow: 0 4px 0 #B9B2A7; margin-bottom: 14px;}
.pp-ticket h4 {font-family: 'Fraunces', serif; margin: 0 0 6px; color: #B33A1B; letter-spacing: .04em;}
.pp-ticket hr {border: none; border-top: 1px dashed #8A7660; margin: 8px 0;}
.pp-row {display: flex; justify-content: space-between; gap: 8px;}
.pp-muted {color: #7A6652;}
.pp-total {font-weight: 700; font-size: 1.05rem;}
.pp-promo {background: #1F3324; color: #BFDDC4; border-radius: 10px; padding: 8px 12px; font-size: .9rem; margin-bottom: 10px;}
</style>
"""
ESTADOS = {"welcome": "😴 En espera", "ordering": "🍕 Armando pedido", "confirming": "⚠️ Esperando confirmación",
           "awaiting_address": "📍 Esperando dirección", "done": "✅ Pedido enviado"}


def hero(estado):
    st.markdown(f"<div class='pp-hero'><div><p class='pp-brand'>SmartPizza · Pepper</p>"
                f"<div class='pp-sub'>Tu pizzero por voz. Habla, escribe o toca.</div></div>"
                f"<div class='pp-pill'>{estado}</div></div>", unsafe_allow_html=True)


def render_ticket():
    """Comanda siempre visible: el estado del pedido no depende de recordar lo que dijo la voz."""
    s, p = st.session_state, st.session_state.user_profile
    filas = "".join(f"<div class='pp-row'><span>{ITEMS[l['id']]['nombre']}"
                    f"{' · ' + l['tamaño'] if l.get('tamaño') else ''}</span><span>{price(l):.2f}</span></div>"
                    for l in s.current_order) or "<div class='pp-muted'>Aún no hay nada en la comanda.</div>"
    cliente = html.escape(p["nombre"]) if p["nombre"] else "—"
    direccion = html.escape(p["direccion"]) if p["direccion"] else "por confirmar"
    st.markdown(f"<div class='pp-ticket'><h4>COMANDA</h4>"
                f"<div class='pp-row pp-muted'><span>Cliente</span><span>{cliente}</span></div>"
                f"<div class='pp-row pp-muted'><span>Entrega</span><span>{direccion}</span></div><hr>{filas}<hr>"
                f"<div class='pp-row pp-total'><span>TOTAL S/</span><span>{order_total(s.current_order):.2f}</span></div>"
                f"<div class='pp-muted' style='margin-top:6px'>Pedidos: {p['total_pedidos']}"
                f"{' · último: ' + html.escape(order_text(p['ultimo_pedido'])) if p['ultimo_pedido'] else ''}</div></div>",
                unsafe_allow_html=True)
    if s.descuento_bebidas:
        st.markdown("<div class='pp-promo'>🎁 20% de descuento en bebidas activo</div>", unsafe_allow_html=True)


def main():
    s = st.session_state
    st.markdown(CSS, unsafe_allow_html=True)
    estado = st.empty()
    with estado:
        hero(ESTADOS.get(s.conversation_stage, "🍕"))

    lado = st.sidebar
    chat, pila = st.columns([3, 1], gap="large")
    with pila:
        render_opciones()

    with lado:
        st.markdown("<p class='pp-side'>🧑‍🍳 Tu comanda</p><div class='pp-side-sub'>Lo que Pepper está preparando</div>",
                    unsafe_allow_html=True)
        render_ticket()
        st.button("✅ Cerrar pedido", on_click=queue, args=("Eso es todo",), use_container_width=True, type="primary")
        ver_menu = st.toggle("Ver carta completa")
        if st.button("🗑️ Empezar de cero", use_container_width=True):
            for k in ("messages", "current_order", "pending_pizza", "pending_size", "pending_action"):
                s[k] = json.loads(json.dumps(DEFAULTS[k]))
            s.conversation_stage = "welcome"
            st.rerun()

    with chat:
        # Progressive disclosure: 3 opciones al inicio; el menú solo mientras se pide o si se pide la carta
        if not s.messages:
            render_welcome()
        if s.conversation_stage == "ordering" or ver_menu:
            render_multimodal_menu("pizzas")
        if ver_menu:
            render_multimodal_menu("bebidas")

        for msg in s.messages:
            with st.chat_message(msg["role"], avatar="🧑‍🍳" if msg["role"] == "assistant" else "🙂"):
                st.write(msg["content"])

        if s.pending_pizza:  # clarificación de tamaño: se responde tocando, hablando o escribiendo
            st.markdown(f"<div class='pp-label'>¿De qué tamaño quieres tu {ITEMS[s.pending_pizza]['nombre']}?</div>",
                        unsafe_allow_html=True)
            for col, tam in zip(st.columns(3), MENU["tamaños"]):
                col.button(tam, key=f"tam_{tam}", on_click=queue, args=(tam,), use_container_width=True, type="primary")
        audio = st.audio_input("🎙️ Háblale a Pepper", key="mic")
        user_input = st.chat_input("⌨️ O escríbele...") or s.queued_input
        s.queued_input = None
        if audio is not None and hash(audio.getvalue()) != s.last_audio:
            s.last_audio = hash(audio.getvalue())
            with estado:
                hero("🎙️ Escuchando...")
            user_input = transcribe(audio) or user_input

        if user_input:
            st.toast("🎙️ Escuchando...")
            with st.chat_message("user", avatar="🙂"):
                st.write(user_input)
            with estado:
                hero("⚙️ Procesando...")
            with st.spinner("Pepper está pensando..."):
                fija, nota = handle_input(user_input)
                if fija is None:
                    respuesta = get_llm_response(user_input, context_info=build_context(nota))
                else:
                    respuesta = fija
                    remember(user_input, respuesta)
            with estado:
                hero("🔊 Hablando...")
            with st.chat_message("assistant", avatar="🧑‍🍳"):
                st.write_stream(speak(respuesta))
            st.rerun()


if __name__ == "__main__":
    main()
