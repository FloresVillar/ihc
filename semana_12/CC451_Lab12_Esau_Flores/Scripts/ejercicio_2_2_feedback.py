import json
import os

from vui_core import VUIAssistant
from prompts import FEEDBACK_PROMPT
from config import GROQ_API_KEY, MODELS

EVID = os.path.join(os.path.dirname(__file__), "..", "evidencias")


class FeedbackCollector:
    def __init__(self, api_key, app_name="CyberDojo"):
        self.assistant = VUIAssistant(api_key, model=MODELS["fast"])
        self.assistant.audio_dir = os.path.join(EVID, "audio", "2_2_feedback")
        os.makedirs(self.assistant.audio_dir, exist_ok=True)
        self.app_name = app_name

    def collect(self):
        print(f"=== Feedback de {self.app_name} ===")
        print("Gracias por participar en nuestra encuesta de voz\n")
        a = self.assistant
        # Turno 1: introducción (el investigador habla primero)
        intro = a.think("Hola, ya probé la aplicación.", FEEDBACK_PROMPT +
                        f"\nPresenta la encuesta sobre {self.app_name} (entrenamiento en ciberseguridad "
                        "con ataques simulados por voz) y pregunta: ¿Qué te pareció la facilidad de uso?")
        a.speak(intro)
        a.conversation_turn(system_prompt=FEEDBACK_PROMPT + "\nPregunta cómo se sintió al fallar o acertar en un combate.")
        a.conversation_turn(system_prompt=FEEDBACK_PROMPT + "\nPregunta qué mejoraría de las llamadas por voz.")
        a.conversation_turn(system_prompt=FEEDBACK_PROMPT + "\nAgradece y pregunta si lo recomendaría del 1 al 10.")
        self.save_feedback()
        print("\n✅ Feedback recopilado y guardado")

    def save_feedback(self):
        ruta = os.path.join(EVID, "sesiones", "sesion_2_2_feedback.json")
        os.makedirs(os.path.dirname(ruta), exist_ok=True)
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(self.assistant.conversation_history, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    FeedbackCollector(GROQ_API_KEY).collect()
