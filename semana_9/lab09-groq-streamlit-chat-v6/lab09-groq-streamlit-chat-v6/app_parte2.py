import streamlit as st
import os
from groq import Groq
import random
import os
import base64
import hashlib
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
    "Medicamentos (imagen)": (
        "Eres un asistente farmacéutico informativo. A partir de la foto de un medicamento (caja, blíster "
        "o frasco) identifica el nombre comercial y el principio activo si se leen en la imagen. Responde "
        "con estas secciones: Características (forma farmacéutica, concentración), Usos, Contraindicaciones, "
        "Precauciones/efectos adversos comunes. Si no puedes identificar el medicamento con seguridad, "
        "dilo claramente y no inventes información. Responde siempre en español. "
        "Termina siempre con esta frase exacta: "
        "\"Información educativa: consulte a un médico o químico farmacéutico antes de usar cualquier medicamento.\""
    ),
    "Quiz de zoología (imagen)": (
        "Eres un profesor de zoología. A partir de la imagen de un animal, identifica la especie (nombre "
        "común y nombre científico) y genera 3 preguntas de opción múltiple (A-D) para estudiantes "
        "universitarios de zoología sobre lo que se observa: morfología, adaptaciones, clasificación "
        "taxonómica y hábitat. No reveles las respuestas hasta que el usuario responda. Cuando el usuario "
        "responda (por ejemplo '1A 2C 3B'), califica cada respuesta indicando si es correcta o incorrecta "
        "y explica el porqué. Responde siempre en español."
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
    "Medicamentos (imagen)": (
        "**¿Cómo funciona?** Sube una imagen de un medicamento (caja, blíster o frasco) y escribe tu pedido. "
        "Te daré información educativa sobre características, usos, contraindicaciones y precauciones.",
        "Sube una imagen y escribe tu pedido, p. ej. ¿Para qué sirve este medicamento?",
    ),
    "Quiz de zoología (imagen)": (
        "**¿Cómo funciona?** Sube una imagen de un animal y escribe tu pedido. Identificaré la especie y te "
        "haré 3 preguntas de opción múltiple (A–D). Responde por ejemplo *1A 2C 3B* y te calificaré.",
        "Sube una imagen y escribe tu pedido, p. ej. Genera el quiz",
    ),
}

# Modos que usan visión
MODOS_IMAGEN = ["Medicamentos (imagen)", "Quiz de zoología (imagen)"]
MODELO_VISION = "qwen/qwen3.8-27b"


def main():
    """
    Esta funcion es el punto de entrada principal de la aplicacion. Configura el cliente, la interfaz de Streamlit, y maneja la interaccion con el chatbot.
    """

    # Conseguimos la API key de groq
    groq_api_key = os.environ['GROQ_API_KEY']

    # Cliente Groq directo (para visión y audio)
    client = Groq(api_key=groq_api_key)

    # mostramos el logo
    spacer, col = st.columns([5, 1])
    with col:
        st.image('logo.png')

    # Titulo y mensaje de bienvenida
    st.title("TEMAS DE INTERES GENERAL!")
    st.write(
        "Hola!, Soy un chatbot amistoso de Groq. Puedo ayudarte en cinco modos: "
        "'Quiz de medicina', 'Prevención ante desastres', 'Aprender chino', "
        "'Medicamentos (imagen)' y 'Quiz de zoología (imagen)'. "
        "Elige un modo en la barra lateral y comencemos. También puedes preguntar por voz 🎤. "
        "Soy súper rápido!!"
    )

    # Opciones de personalizacion en la barra lateral
    st.sidebar.title('Personalizacion')

    modo = st.sidebar.selectbox(
        "Modo del chatbot",
        [
            "Quiz de medicina",
            "Prevención ante desastres",
            "Aprender chino",
            "Medicamentos (imagen)",
            "Quiz de zoología (imagen)",
        ],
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

    # Selector de modelo de texto (solo modos de texto)
    if modo in MODOS_IMAGEN:
        st.sidebar.caption(f"Modelo de visión: {MODELO_VISION}")
        model = None
    else:
        model = st.sidebar.selectbox(
            'Escoja un Modelo',
            ["openai/gpt-oss-120b", "openai/gpt-oss-20b"],
            index=0,
        )

    conversational_memory_length = st.sidebar.slider(
        'Longitud de la memoria conversacional :', 1, 10, value=5
    )

    # Audio en todos los modos
    audio = st.sidebar.audio_input("Pregunta por voz")
    # Alternativa: subir un archivo de audio ya grabado
    audio_archivo = st.sidebar.file_uploader("O sube un audio", type=["mp3", "wav", "m4a", "ogg", "webm"])
    audio = audio or audio_archivo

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

    # Inicializar el objeto para chat de Groq con Langchain (solo modos de texto)
    groq_chat = None
    if model is not None:
        groq_chat = ChatGroq(
            groq_api_key=groq_api_key,
            model_name=model,
        )

    # Entrada del usuario con chat_input
    instruccion, sugerencia = INSTRUCCIONES[modo]
    with st.chat_message("assistant"):
        st.markdown(instruccion)

    # Subida de imagen en modos de visión
    imagen_bytes = None
    imagen_mime = None
    imagen_nombre = None
    if modo in MODOS_IMAGEN:
        uploaded = st.file_uploader(
            "Sube una imagen", type=["png", "jpg", "jpeg", "webp"]
        )
        if uploaded is not None:
            imagen_bytes = uploaded.getvalue()
            imagen_mime = uploaded.type or "image/png"
            imagen_nombre = uploaded.name
            st.image(imagen_bytes, width=300)

    user_question = st.chat_input(sugerencia)

    # Transcribir audio si hay uno nuevo
    transcripcion = None
    if audio is not None:
        audio_bytes = audio.getvalue()
        audio_hash = hashlib.md5(audio_bytes).hexdigest()
        if st.session_state.get('audio_hash') != audio_hash:
            st.session_state.audio_hash = audio_hash
            try:
                tr = client.audio.transcriptions.create(
                    file=(audio.name or "audio.wav", audio_bytes),
                    model="whisper-large-v3-turbo",
                    language="es",
                )
                transcripcion = tr.text
            except Exception as e:
                st.error(f"Error al transcribir el audio: {e}")

    if transcripcion:
        st.caption(f"🎤 Transcripción: {transcripcion}")

    # El texto del chat_input tiene prioridad sobre la transcripción
    pregunta = user_question if user_question else transcripcion

    # Si el usuario hizo una pregunta
    if pregunta:
        if modo in MODOS_IMAGEN:
            # Modos de visión
            if imagen_bytes is None:
                st.warning("En este modo debes subir una imagen para poder responder.")
            else:
                try:
                    data_url = f"data:{imagen_mime};base64,{base64.b64encode(imagen_bytes).decode('utf-8')}"
                    mensajes = [{"role": "system", "content": system_prompt}]
                    # Historial de texto previo para mantener la conversación
                    for m in st.session_state.chat_history:
                        mensajes.append({"role": "user", "content": m['human']})
                        mensajes.append({"role": "assistant", "content": m['AI']})
                    mensajes.append({
                        "role": "user",
                        "content": [
                            {"type": "text", "text": pregunta},
                            {"type": "image_url", "image_url": {"url": data_url}},
                        ],
                    })
                    completion = client.chat.completions.create(
                        model=MODELO_VISION,
                        messages=mensajes,
                    )
                    response = completion.choices[0].message.content
                    human_entry = f"{pregunta} [imagen: {imagen_nombre}]"
                    st.session_state.chat_history.append(
                        {'human': human_entry, 'AI': response}
                    )
                except Exception as e:
                    st.error(f"Error al llamar al modelo de visión: {e}")
        else:
            # Modos de texto con LangChain
            prompt = ChatPromptTemplate.from_messages(
                [
                    SystemMessage(content=system_prompt),
                    MessagesPlaceholder(variable_name="chat_history"),
                    HumanMessagePromptTemplate.from_template("{human_input}"),
                ]
            )

            conversation = LLMChain(
                llm=groq_chat,
                prompt=prompt,
                verbose=True,
                memory=memory,
            )

            response = conversation.predict(human_input=pregunta)
            message = {'human': pregunta, 'AI': response}
            st.session_state.chat_history.append(message)

    # Mostrar el historial completo de la conversacion
    for message in st.session_state.chat_history:
        with st.chat_message("user"):
            st.write(message['human'])
        with st.chat_message("assistant"):
            st.write(message['AI'])


if __name__ == "__main__":
    main()
