from vui_core import VUIAssistant
from prompts import TUTOR_PROMPT
from config import GROQ_API_KEY, MODELS

assistant = VUIAssistant(api_key=GROQ_API_KEY, model=MODELS["fast"])

print("=== Tutor de Python VUI ===")
print("Hazme preguntas sobre Python (3 turnos mínimo)\n")

turnos = 0
while turnos < 3:
    user_text, bot_text = assistant.conversation_turn(system_prompt=TUTOR_PROMPT)
    if user_text:
        turnos += 1
        print(f"--- Turno {turnos} ---")
