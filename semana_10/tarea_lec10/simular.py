"""Simula las conversaciones de la Tarea Lec 10 con DeepSeek.

Uso: python3 simular.py [id ...]   (sin ids corre todos los casos de casos.json)
Los turnos del usuario están fijos en casos.json; el asistente es el LLM con el
prompt de sistema del caso. Guarda las respuestas en resultados.json.
Credenciales: las mismas de semana_5/debate/debate.py.
"""
import json, sys
from pathlib import Path

from dotenv import dotenv_values
from openai import OpenAI

HERE = Path(__file__).parent
env = dotenv_values("/home/esau/SkillOpt/.env.example")
client = OpenAI(api_key=env["DEEPSEEK_CHAT_API_KEY"],
                base_url=env.get("DEEPSEEK_CHAT_URL", "https://api.deepseek.com/v1"))
MODEL = env.get("DEEPSEEK_CHAT_MODEL", "deepseek-chat")

casos = json.loads((HERE / "casos.json").read_text())
out_path = HERE / "resultados.json"
resultados = json.loads(out_path.read_text()) if out_path.exists() else {}

for caso in casos:
    if sys.argv[1:] and caso["id"] not in sys.argv[1:]:
        continue
    hist = [{"role": "system", "content": caso["sistema"]}]
    for msg in caso["turnos"]:
        hist.append({"role": "user", "content": msg})
        r = client.chat.completions.create(model=MODEL, temperature=0.7, messages=hist)
        hist.append({"role": "assistant", "content": r.choices[0].message.content})
    resultados[caso["id"]] = {"modelo": r.model, "conversacion": hist[1:]}
    out_path.write_text(json.dumps(resultados, ensure_ascii=False, indent=2))
    print(f"OK {caso['id']} ({r.model})")
