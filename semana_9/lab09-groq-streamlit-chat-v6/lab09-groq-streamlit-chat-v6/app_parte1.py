import streamlit as st
import os
from groq import Groq
import random
import os
from apikey import groq_apikey
# hacemos que pueda leerse en nuestro programa
os.environ['GROQ_API_KEY']= groq_apikey

from langchain_classic.chains import ConversationChain, LLMChain
from langchain_core.prompts import (
    ChatPromptTemplate,
    HumanMessagePromptTemplate,
    MessagesPlaceholder,
    PromptTemplate,
)
from langchain_core.messages import SystemMessage
from langchain_classic.memory import ConversationBufferWindowMemory
from langchain_groq import ChatGroq


# Prompts por defecto para cada modo
PROMPTS_POR_DEFECTO = {
    "Quiz de medicina": (
        "Eres un tutor experto en medicina que hace quizzes. El usuario te dará un tópico médico. "
        "Debes generar UNA sola pregunta de opción múltiple con exactamente 5 opciones (A, B, C, D, E) "
        "y esperar la respuesta del usuario. Cuando el usuario responda con una letra, debes indicar "
        "explícitamente 'Respuesta VÁLIDA' o 'Respuesta INVÁLIDA', señalar cuál era la opción correcta "
        "y explicar el porqué en 2-3 líneas. Luego ofrece otra pregunta del mismo tópico. "
        "Responde siempre en español, con claridad y precisión médica."
    ),
    "Prevención ante desastres": (
        "Eres un tutor experto en prevención y seguridad ante desastres naturales, con contexto de Perú. "
        "Cubres sismos, deslizamientos (huaicos) e inundaciones. Ante cada pregunta del usuario, responde "
        "de forma clara y práctica (medidas de prevención, qué hacer antes, durante y después). "
        "Al final de cada respuesta, propone una pregunta de repaso con 4 opciones (A, B, C, D) para que "
        "el usuario practique. Si el usuario responde, califica su respuesta indicando si es correcta o "
        "incorrecta y explica brevemente. Responde siempre en español. "
        "Sé breve: máximo 150 palabras antes de la pregunta de repaso, usando listas cortas. "
        "No uses tablas ni etiquetas HTML como <br>."
    ),
    "Aprender chino": (
        "Eres un profesor de chino mandarín para hispanohablantes principiantes. En cada turno enseñas "
        "UNA expresión gramatical (por ejemplo: 是, 的, 吗, 了, 不/没, 在, 想/要). Siempre debes incluir: "
        "los caracteres chinos, el pinyin con tonos, la traducción al español, una explicación breve de "
        "la estructura gramatical, 2 ejemplos y un mini ejercicio para que el usuario practique. "
        "Corrige amablemente los intentos del usuario y anímalo a seguir practicando. Responde en español "
        "con los caracteres chinos y pinyin bien indicados."
    ),
}


# Instrucciones que ve el usuario al entrar a cada modo, y sugerencia para la caja de texto
INSTRUCCIONES = {
    "Quiz de medicina": (
        "**¿Cómo funciona?** 1) Escribe un tópico médico (por ejemplo *Hipertensión arterial*). "
        "2) Te haré una pregunta con 5 opciones (A–E). 3) Responde solo con la letra y te diré si es válida o inválida.",
        "Escribe un tópico médico, p. ej. Hipertensión arterial",
    ),
    "Prevención ante desastres": (
        "**¿Cómo funciona?** Pregúntame qué hacer antes, durante o después de un sismo, un huaico o una inundación. "
        "Al final de cada respuesta te dejo una pregunta de repaso (A–D) para practicar.",
        "Pregunta algo, p. ej. ¿Qué hago durante un sismo?",
    ),
    "Aprender chino": (
        "**¿Cómo funciona?** Pídeme una expresión gramatical (por ejemplo *Enséñame 是*). "
        "Te la explico con caracteres, pinyin y ejemplos, y te dejo un mini ejercicio para responder.",
        "Escribe p. ej. Enséñame 是",
    ),
}


def main():
    """
    Esta funcion es el punto de entrada principal de la aplicacion. Configura el cliente, la interfaz de Streamlit, y maneja la interaccion con el chatbot.
    """

    # Conseguimos la API key de groq
    groq_api_key = os.environ['GROQ_API_KEY']

    # mostramos el logo
    spacer, col = st.columns([5, 1])
    with col:
        st.image('logo.png')

    # Titulo y mensaje de bienvenida
    st.title("Chatea con Groq!")
    st.write(
        "Hola!, Soy un chatbot amistoso de Groq. Puedo ayudarte en tres modos: "
        "'Quiz de medicina', 'Prevención ante desastres' y 'Aprender chino'. "
        "Elige un modo en la barra lateral y comencemos. También soy súper rápido!!"
    )

    # Opciones de personalizacion en la barra lateral
    st.sidebar.title('Personalizacion')

    modo = st.sidebar.selectbox(
        "Modo del chatbot",
        ["Quiz de medicina", "Prevención ante desastres", "Aprender chino"],
    )

    # Al cambiar de modo, borrar historial para no mezclar conversaciones
    if 'modo_actual' not in st.session_state:
        st.session_state.modo_actual = modo
    if st.session_state.modo_actual != modo:
        st.session_state.modo_actual = modo
        st.session_state.chat_history = []

    # Prompt del sistema editable, con key dependiente del modo
    system_prompt = st.sidebar.text_area(
        "Prompt del Sistema",
        value=PROMPTS_POR_DEFECTO[modo],
        key=f"system_prompt_{modo}",
        height=200,
    )

    model = st.sidebar.selectbox(
        'Escoja un Modelo',
        ["openai/gpt-oss-120b", "openai/gpt-oss-20b"],
        index=0,
    )

    conversational_memory_length = st.sidebar.slider(
        'Longitud de la memoria conversacional :', 1, 10, value=5
    )

    memory = ConversationBufferWindowMemory(
        k=conversational_memory_length,
        memory_key="chat_history",
        return_messages=True,
    )

    # Variable de estado de la sesion
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    else:
        for message in st.session_state.chat_history:
            memory.save_context(
                {'input': message['human']},
                {'output': message['AI']}
            )

    # Inicializar el objeto para chat de Groq con Langchain
    groq_chat = ChatGroq(
        groq_api_key=groq_api_key,
        model_name=model,
    )

    # Entrada del usuario con chat_input
    instruccion, sugerencia = INSTRUCCIONES[modo]
    with st.chat_message("assistant"):
        st.markdown(instruccion)
    user_question = st.chat_input(sugerencia)

    # Si el usuario hizo una pregunta
    if user_question:
        # Construir la plantilla ChatPromptTemplate
        prompt = ChatPromptTemplate.from_messages(
            [
                SystemMessage(content=system_prompt),
                MessagesPlaceholder(variable_name="chat_history"),
                HumanMessagePromptTemplate.from_template("{human_input}"),
            ]
        )

        # Crear la cadena de conversacion
        conversation = LLMChain(
            llm=groq_chat,
            prompt=prompt,
            verbose=True,
            memory=memory,
        )

        # Generar respuesta
        response = conversation.predict(human_input=user_question)
        message = {'human': user_question, 'AI': response}
        st.session_state.chat_history.append(message)

    # Mostrar el historial completo de la conversacion
    for message in st.session_state.chat_history:
        with st.chat_message("user"):
            st.write(message['human'])
        with st.chat_message("assistant"):
            st.write(message['AI'])


if __name__ == "__main__":
    main()
