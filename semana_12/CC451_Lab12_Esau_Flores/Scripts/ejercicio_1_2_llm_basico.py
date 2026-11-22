from vui_core import VUIAssistant
import os
from  config import GROQ_API_KEY, MODELS


# Inicializar asistente
assistant = VUIAssistant(api_key=GROQ_API_KEY, model=MODELS["fast"])

# Diálogo simple de 3 turnos
print("=== Asistente VUI Básico ===")
print("Di 'salir' para terminar\n")

for i in range(3):
    user_text, bot_text = assistant.conversation_turn()
    if user_text and "salir" in user_text.lower():
        break
    print(f"Turno {i+1} completado\n")