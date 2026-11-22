"""Le pasa a Gemini la lectura de clase (pdf.md) y la Tarea Lec 11 y guarda su respuesta.

Uso: python3 resolver_tarea_gemini.py
Credencial: la misma de semana_5/debate/debate.py.
"""
import sys
from pathlib import Path

from dotenv import dotenv_values
from google import genai
from google.genai import errors

HERE = Path(__file__).parent
MODELS = ["gemini-3.8-flash", "gemini-flash-latest", "gemini-flash-lite-latest"]

lectura = (HERE / "Diseño de VUI con IA_ Flujos, Herramientas.pdf.md").read_text()
tarea = (HERE / "Tarea_Lec_11_v5.txt").read_text()

prompt = f"""Eres un estudiante del curso CC451 Interacción Humano-Computadora (UNI).
Resuelve la tarea de abajo usando la lectura de clase como base teórica.

Proyecto del curso del estudiante: "CyberDojo", una plataforma de concientización
en ciberseguridad (entrenamiento ante phishing, contraseñas, ingeniería social).
La TAREA 01 debe usar un asistente de voz de CyberDojo. La TAREA 02 usa los
3 escenarios que fija el enunciado.

Requisitos de la respuesta (en español, formato Markdown):
- Justifica qué principios del framework "The Wharton Blueprint for Effective AI
  Chatbots" aplican en cada caso y cómo se implementan.
- TAREA 01: escribe el prompt parametrizado con los 6 rasgos (0-10), luego 3
  versiones del mismo diálogo de 4-5 frases con 3 configuraciones distintas,
  mostrando el prompt con valores usados en cada una, y elige el mejor prompt
  justificando por qué produce la personalidad más definida.
- TAREA 02: prompt del asistente que cambia de personalidad según las respuestas
  del usuario; un diálogo por escenario (en el 2 y el 3, sus subcasos), indicando
  en cada turno qué rasgos cambian y por qué, y qué principios VUI (los 6 del
  enunciado) se usan. Explica cómo se llegó a cada personalidad.
- Cita conceptos de la lectura cuando los uses. No inventes datos de la lectura.

=== LECTURA DE CLASE ===
{lectura}

=== ENUNCIADO DE LA TAREA ===
{tarea}
"""

key = dotenv_values("/home/esau/ihc/matching_pipeline/.env")["GEMINI_API_KEY"]
client = genai.Client(api_key=key)
for model in MODELS:
    try:
        r = client.models.generate_content(model=model, contents=prompt)
        break
    except (errors.ServerError, errors.ClientError) as e:
        print(f"[{model}: {e.code}, probando el siguiente]", file=sys.stderr)
else:
    raise SystemExit("Gemini no disponible")

out = HERE / "tarea-personalidades-Flores.md"
out.write_text(r.text)
u = r.usage_metadata
print(f"OK {out} | modelo {r.model_version or model} | tokens entrada {u.prompt_token_count}, salida {u.candidates_token_count}")
