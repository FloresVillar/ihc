import asyncio
import json
import os
import tempfile
from datetime import datetime

import edge_tts
import streamlit as st

from config import GROQ_API_KEY, MODELS
from prompts import TUTOR_PROMPT, FEEDBACK_PROMPT, ATACANTE_PROMPT, SENSEI_PROMPT
from vui_core import VUIAssistant

st.set_page_config(page_title="VUI Lab", page_icon="🎙️", layout="centered")

if "messages" not in st.session_state:
    st.session_state.messages = []
if "assistant" not in st.session_state:
    st.session_state.assistant = None

st.title("🎙️ Laboratorio VUI - CC451")
st.markdown("**Interfaz de voz con IA generativa** · proyecto CyberDojo")

MODOS = {
    "💬 Chat de texto": None,
    "📚 Tutor Python": TUTOR_PROMPT,
    "🎧 Feedback CyberDojo": FEEDBACK_PROMPT,
    "☎️ Vishing (atacante)": ATACANTE_PROMPT,
    "🥋 Sensei (debrief)": SENSEI_PROMPT,
}

with st.sidebar:
    st.header("⚙️ Configuración")
    # Si la clave viene del entorno no se muestra ni se rellena el campo
    api_key = GROQ_API_KEY if GROQ_API_KEY.startswith("gsk_") else st.text_input("Groq API Key", type="password")
    model = st.selectbox("Modelo", [MODELS["fast"], MODELS["smart"]])
    st.divider()
    st.header("🎯 Modo")
    mode = st.radio("Selecciona:", list(MODOS))
    if st.button("🚀 Inicializar") and api_key:
        st.session_state.assistant = VUIAssistant(api_key, model)
        st.session_state.messages = []
        st.session_state.abrir = True
        st.success("¡Listo!")
    if st.session_state.messages and st.button("💾 Guardar sesión"):
        ruta = os.path.join("evidencias", "sesiones", f"session_{datetime.now():%H%M%S}.json")
        os.makedirs(os.path.dirname(ruta), exist_ok=True)
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(st.session_state.messages, f, ensure_ascii=False, indent=2)
        st.success(f"Guardado en {ruta}")

def pensar(assistant, texto, system_prompt):
    """think() con reintento: gpt-oss a veces responde 'I'm sorry, I can't help' en inglés."""
    for _ in range(5):
        r = assistant.think(texto, system_prompt)
        if not r.lower().replace("’", "'").startswith(("i'm sorry", "sorry", "lo siento, pero no puedo")):
            return r
        del assistant.conversation_history[-2:]  # think() guarda la negativa; si no, el modelo la imita
    return "Perdona, se cortó la llamada un momento. ¿Puedes repetirlo?"


def a_voz(texto):
    """TTS: texto -> bytes mp3 con edge-tts (la misma voz que vui_core)."""
    ruta = tempfile.mktemp(suffix=".mp3")
    asyncio.run(edge_tts.Communicate(texto, "es-MX-DaliaNeural").save(ruta))
    with open(ruta, "rb") as f:
        return f.read()


def a_texto(assistant, audio_bytes):
    """STT: audio del navegador -> texto con Whisper de Groq."""
    r = assistant.client.audio.transcriptions.create(
        file=("voz.wav", audio_bytes), model="whisper-large-v3-turbo", language="es")
    return r.text.strip()


if st.session_state.assistant is not None:
    assistant = st.session_state.assistant
    st.session_state.setdefault("mic", 0)

    # El asistente abre la llamada (en el modo de chat de texto no)
    if st.session_state.pop("abrir", False) and MODOS[mode]:
        with st.spinner("Llamando..."):
            r = pensar(assistant, "(Comienza tú la conversación ahora, hablando con el usuario.)", MODOS[mode])
            st.session_state.messages.append({"role": "assistant", "content": r})
            st.session_state.sonar = a_voz(r)

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
    if st.session_state.get("sonar"):
        st.audio(st.session_state.pop("sonar"), format="audio/mp3", autoplay=True)

    voz = st.audio_input("🎤 Pulsa y habla; vuelve a pulsar para enviar", key=f"mic{st.session_state.mic}")
    prompt = st.chat_input("...o escribe tu mensaje")
    if voz is not None and not prompt:
        with st.spinner("Transcribiendo..."):
            prompt = a_texto(assistant, voz.getvalue())
    if prompt:
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.spinner("Pensando..."):
            response = pensar(assistant, prompt, MODOS[mode])
        st.session_state.messages.append({"role": "assistant", "content": response})
        st.session_state.sonar = a_voz(response)
        st.session_state.mic += 1  # reinicia el grabador para no reenviar la misma voz
        st.rerun()

st.divider()
st.caption("CC451 - Laboratorio 12 | VUI con Python y LLMs gratuitos")
