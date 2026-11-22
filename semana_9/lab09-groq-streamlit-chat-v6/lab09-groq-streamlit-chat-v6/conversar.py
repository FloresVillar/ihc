"""Corre una conversación en app_parte1.py con AppTest y la guarda en Markdown. Uso: conversar.py modo salida.md msg1 msg2 ..."""
import sys
from streamlit.testing.v1 import AppTest
modo, salida, msgs = sys.argv[1], sys.argv[2], sys.argv[3:]
at = AppTest.from_file(__import__("os").path.abspath("app_parte1.py"), default_timeout=180).run()
at.sidebar.selectbox[0].select(modo).run()
for m in msgs:
    __import__("time").sleep(20)  # límite de 8000 tokens/min del plan gratuito
    at.chat_input[0].set_value(m).run()
    assert not at.exception, at.exception
out = [f"# {modo}\n", f"**Prompt de sistema:**\n\n> {at.sidebar.text_area[0].value}\n"]
for c in at.chat_message[1:]:  # el primero son las instrucciones
    out.append(f"**{'Usuario' if c.name == 'user' else 'Chatbot'}:**\n\n{c.markdown[0].value}\n")
open(salida, "w").write("\n".join(out))
print("OK", salida, len(at.chat_message) - 1, "mensajes")
