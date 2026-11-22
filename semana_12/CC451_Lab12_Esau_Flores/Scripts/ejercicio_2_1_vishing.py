"""Ejercicio 2.1 adaptado a CyberDojo: en lugar del soporte técnico de la guía,
una llamada de vishing simulada (3 turnos) con debrief del sensei.
Guarda audio_NN.mp3 de la voz del atacante y sesion_2_1.json."""
import json
import os

from vui_core import VUIAssistant
from prompts import ATACANTE_PROMPT, SENSEI_PROMPT
from config import GROQ_API_KEY, MODELS

EVID = os.path.join(os.path.dirname(__file__), "..", "evidencias")


class VishingVUI:
    def __init__(self, api_key):
        self.assistant = VUIAssistant(api_key, model=MODELS["fast"])
        self.assistant.audio_dir = os.path.join(EVID, "audio", "2_1_vishing")
        os.makedirs(self.assistant.audio_dir, exist_ok=True)

    def run_session(self):
        print("=== CyberDojo: llamada entrante (SIMULACIÓN) ===")
        print("Contesta como lo harías en tu trabajo. Cuelga diciendo 'cuelgo'.\n")
        a = self.assistant
        # Turno 1: el atacante abre la llamada. No hay voz del usuario todavía.
        apertura = a.think("(suena el teléfono, la persona contesta) ¿Aló?",
                           ATACANTE_PROMPT + "\nInicia la llamada presentándote y creando urgencia.")
        a.speak(apertura)
        # Turnos 2 y 3: responde el usuario y el atacante insiste o cede
        for instruccion in ("\nEl usuario respondió. Pide el código de 6 dígitos del SMS.",
                            "\nInsiste una vez más o cierra la llamada según cómo respondió."):
            user_text, _ = a.conversation_turn(system_prompt=ATACANTE_PROMPT + instruccion)
            if user_text and "cuelgo" in user_text.lower():
                break
        # Debrief del sensei con el transcript completo
        transcript = "\n".join(f"{m['role']}: {m['content']}" for m in a.conversation_history)
        debrief = a.think("Transcripción de la llamada:\n" + transcript, SENSEI_PROMPT)
        a.speak(debrief)
        self.save()
        print("\n✅ Sesión terminada")

    def save(self):
        ruta = os.path.join(EVID, "sesiones", "sesion_2_1.json")
        os.makedirs(os.path.dirname(ruta), exist_ok=True)
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(self.assistant.conversation_history, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    VishingVUI(GROQ_API_KEY).run_session()
