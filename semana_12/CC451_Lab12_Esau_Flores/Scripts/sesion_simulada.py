"""Corre los ejercicios 2.1 y 2.2 SIN micrófono: las respuestas del usuario salen de un guion
(el STT se reemplaza) y se sintetizan con otra voz neural para tener la sesión completa en audio.
El LLM (Groq) y la voz del asistente (edge-tts) son los reales. No reproduce audio."""
import asyncio
import os
import edge_tts
import pyttsx3

# pyttsx3 (voz offline de respaldo) necesita eSpeak; esta simulación usa solo la voz neural.
pyttsx3.init = lambda *a, **k: type('E', (), {'getProperty': lambda s, k: [], 'setProperty': lambda s, *a: None})()
from vui_core import VUIAssistant
from config import GROQ_API_KEY
import ejercicio_2_1_vishing as e21
import ejercicio_2_2_feedback as e22

GUION = {
    "2_1_vishing": ["Sí, dígame, ¿con quién hablo?",
                    "Mmm, no le puedo dar ese código por teléfono. Voy a colgar y llamar yo al número oficial del banco."],
    "2_2_feedback": ["Me pareció fácil de usar, aunque al inicio no supe dónde tocar para empezar un combate.",
                     "Me sentí un poco nerviosa al fallar, pero el mensaje del sensei no me hizo sentir mal.",
                     "Mejoraría que los subtítulos de la llamada aparezcan más grandes.",
                     "Le daría un ocho."]}
cola, ruta_usuario, n_usuario = [], None, 0


def listen_simulado(self, duration=8, language="es-MX"):
    global n_usuario
    texto = cola.pop(0)
    n_usuario += 1
    print(f" 👤 Usuario (guion): {texto}")
    asyncio.run(edge_tts.Communicate(texto, "es-MX-JorgeNeural").save(
        os.path.join(ruta_usuario, f"usuario_{n_usuario:02d}.mp3")))
    return texto


VUIAssistant.listen = listen_simulado
VUIAssistant._play_audio_file = lambda self, path: None

for clave, run in (("2_1_vishing", lambda: e21.VishingVUI(GROQ_API_KEY).run_session()),
                   ("2_2_feedback", lambda: e22.FeedbackCollector(GROQ_API_KEY).collect())):
    cola[:] = GUION[clave]
    n_usuario = 0
    ruta_usuario = os.path.join(e21.EVID, "audio", clave)
    os.makedirs(ruta_usuario, exist_ok=True)
    run()
