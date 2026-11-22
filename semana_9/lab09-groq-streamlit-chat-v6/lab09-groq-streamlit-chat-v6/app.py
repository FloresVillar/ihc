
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


def main():
    """
    Esta funcion es el punto de entrada principal de la aplicacion. COnfigura el cliente, La interfase de the Streamlit, y maneja la interaccion con el chatbot.
    """
    
    # Conseguimos la  API key de groq
    groq_api_key = os.environ['GROQ_API_KEY']

    # mostramos el logo de groq
    spacer, col = st.columns([5, 1])  
    with col:  
        st.image('Groq_Logo_v1.jpg')

    # The title and greeting message of the Streamlit application
    st.title("Chatea con Groq!")
    st.write("Hola!, Soy un chatbot amistoso de Groq. Puedo ayudar a responder tus preguntas, proveer informacion, o simplemente chatear. Tambien soy super rapido !!. Comencemos nuestra conversacion!")

    # Add customization options to the sidebar
    st.sidebar.title('Personalizacion')
    system_prompt = st.sidebar.text_input("Prompt del Sistema:")
    model = st.sidebar.selectbox(
        'Escoja un Modelo',
        ["qwen/qwen3.8-27b", "openai/gpt-oss-120b","whisper-large-v3", "openai/gpt-oss-20b"]
    )
    conversational_memory_length = st.sidebar.slider('Longitud de la memoria conversacional :', 1, 10, value = 5)

    memory = ConversationBufferWindowMemory(k=conversational_memory_length, memory_key="chat_history", return_messages=True)

    user_question = st.text_input("Haga una pregunta:")

    # variable de estado de la sesion
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history=[]
    else:
        for message in st.session_state.chat_history:
            memory.save_context(
                {'input':message['human']},
                {'output':message['AI']}
                )


    # Inicializar el objeto  para chat de Groq con Langchain 
    groq_chat = ChatGroq(
            groq_api_key=groq_api_key, 
            model_name=model
    )


    # Si el Usuario Hizo Una pregunta,
    if user_question:

        # Construir una plantilla ChatPromptTemplate usando varios componentes
        prompt = ChatPromptTemplate.from_messages(
            [
                SystemMessage(
                    content=system_prompt
                ),  # Este es el Prompt del sistema que es persistente y siempre se incluye al inicio del chat 

                MessagesPlaceholder(
                    variable_name="chat_history"
                ),  # Este placeholder sera reemplazado con la historia real del chat durante la conversacion. Ayuda a mantener el contexto.

                HumanMessagePromptTemplate.from_template(
                    "{human_input}"
                ),  # Esta plantilla es donde la entrada del usuario será incluida en el prompt.
            ]
        )

        # Crear una cadena de conversacion usando  LLMChain 
        conversation = LLMChain(
            llm=groq_chat,  # El Objeto de chat de langchain para Groq que fue inicializado antes.
            prompt=prompt,  # La plantilla construida para el prompt.
            verbose=True,   # Permite una salida mas explicita, que es util para depurar errores.
            memory=memory,  # El objeto de memoria conversacional que almacena y controla la historia de la  conversacion.
        )
        
        # La respuesta del chatbot se genera enviando todo el prompt a la API de Groq.
        response = conversation.predict(human_input=user_question)
        message = {'human':user_question,'AI':response}
        st.session_state.chat_history.append(message)
        st.write("Chatbot:", response)

if __name__ == "__main__":
    main()
