"""Prueba de los flujos sin LLM: python -m pytest test_smartpizza.py (o python test_smartpizza.py)."""
import os, tempfile
from pathlib import Path

os.environ["SMARTPIZZA_DB"] = str(Path(tempfile.mkdtemp()) / "test.db")
os.environ.pop("GROQ_API_KEY", None)
from streamlit.testing.v1 import AppTest

APP = str(Path(__file__).with_name("smartpizza.py"))


def say(at, text):
    at.chat_input[0].set_value(text).run(timeout=30)
    return at.session_state


def test_flujo_completo():
    at = AppTest.from_file(APP)
    at.secrets["GROQ_API_KEY"] = ""  # sin LLM: solo lógica determinista
    at.run(timeout=30)
    s = say(at, "Hola, me llamo Esau")
    assert s.user_profile["nombre"] == "Esau"
    s = say(at, "Quiero un sushi")                       # P4: fuera del menú
    assert "no tenemos sushi" in s.messages[-1]["content"]
    s = say(at, "Quiero una pepperoni")                   # P4: falta tamaño
    assert s.pending_pizza == "pep" and not s.current_order
    s = say(at, "Familiar")
    assert s.current_order == [{"id": "pep", "tamaño": "Familiar"}]
    say(at, "Agrega una inca kola")                       # P3: bajo riesgo, implícito
    s = say(at, "Cancela el pedido")                      # P3: alto riesgo, explícito
    assert s.pending_action and len(s.current_order) == 2
    s = say(at, "no")
    assert len(s.current_order) == 2
    s = say(at, "Eso es todo")                            # pide dirección
    assert s.conversation_stage == "awaiting_address"
    s = say(at, "vivo en Av. Túpac Amaru 210")
    assert s.pedidos_sesion == 1 and s.user_profile["direccion"] == "Av. Túpac Amaru 210"
    say(at, "Reordena mi último pedido")                  # memoria + default de dirección
    s = say(at, "Eso es todo")
    assert s.pedidos_sesion == 2 and s.descuento_bebidas  # recompensa al 2.º pedido

    at3 = AppTest.from_file(APP)                          # tamaño antes del sabor + error de tipeo
    at3.secrets["GROQ_API_KEY"] = ""
    at3.run(timeout=30)
    say(at3, "quiero una familiar")
    s = say(at3, "perone")
    assert s.current_order == [{"id": "pep", "tamaño": "Familiar"}], s.current_order
    s = say(at3, "una coma por favor")                    # "coma" no debe volverse Coca Cola
    assert len(s.current_order) == 1

    at2 = AppTest.from_file(APP)                          # nueva sesión: memoria persistente
    at2.secrets["GROQ_API_KEY"] = ""
    at2.run(timeout=30)
    s = say(at2, "me llamo esau")
    assert s.user_profile["total_pedidos"] == 2 and s.user_profile["direccion"] == "Av. Túpac Amaru 210"


if __name__ == "__main__":
    test_flujo_completo()
    print("OK")
