# pip install groq python-dotenv
import os
from groq import Groq
# Si quieres usar la mejor práctica, descomenta las dos líneas siguientes y crea un archivo .env
# from dotenv import load_dotenv
# load_dotenv()

from apikey import groq_apikey

# Definimos constantes para facilitar cambios futuros
MODELO = "openai/gpt-oss-20b"
PROMPT = "Explica la importancia de modelos de lenguaje rápidos"

# Inicializamos el cliente pasando la clave directamente
client = Groq(api_key=groq_apikey)

try:
    # Realizamos la petición a la API
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": PROMPT,
            }
        ],
        model=MODELO,
    )
    
    # Imprimimos la respuesta
    print("Respuesta de la IA:\n")
    print(chat_completion.choices[0].message.content)

except Exception as e:
    # Capturamos cualquier error (ej. problemas de red, clave inválida)
    print(f"Ocurrió un error al conectar con la API: {e}")