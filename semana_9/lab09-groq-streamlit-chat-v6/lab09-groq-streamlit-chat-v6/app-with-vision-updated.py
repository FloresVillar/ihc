import streamlit as st
import os
from groq import Groq
from apikey import groq_apikey
from langchain_classic import LLMChain
from langchain_core.prompts import (
    ChatPromptTemplate,
    HumanMessagePromptTemplate,
    MessagesPlaceholder,
    PromptTemplate,
)
from langchain_core.messages import SystemMessage
from langchain_classic.memory import ConversationBufferWindowMemory
from langchain_groq import ChatGroq

# Set environment variable for API key
os.environ['GROQ_API_KEY'] = groq_apikey

def analyze_image(image_url):
    """
    Analyzes an image using Groq's vision model
    """
    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
    
    try:
        # Make sure to use a vision-capable model
        completion = client.chat.completions.create(
            model="qwen/qwen3.8-27b",  # Corrected vision model
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": "Por favor describe detalladamente lo que ves en esta imagen."
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": image_url
                            }
                        }
                    ]
                }
            ],
            temperature=0.7,
            max_tokens=1024,
            top_p=1,
            stream=False,
            stop=None,
        )
        
        return completion.choices[0].message.content
    except Exception as e:
        return f"Error analyzing image: {str(e)}"

def main():
    """
    Main function for the Streamlit application
    """
    # Get Groq API key
    groq_api_key = os.environ['GROQ_API_KEY']

    # Display Groq logo
    spacer, col = st.columns([5, 1])
    with col:
        st.image('Groq_Logo_v1.jpg')

    # Application title and greeting
    st.title("Chatea con Groq!")
    st.write("Hola! Soy un chatbot amistoso de Groq. Puedo ayudar a responder tus preguntas, analizar imágenes, proveer información, o simplemente chatear. También soy super rápido! Comencemos nuestra conversación!")

    # Sidebar customization
    st.sidebar.title('Personalización')
    system_prompt = st.sidebar.text_input("Prompt del Sistema:")
    model = st.sidebar.selectbox(
        'Escoja un Modelo',
        ["qwen/qwen3.8-27b", "openai/gpt-oss-120b","whisper-large-v3", "openai/gpt-oss-20b"]
    )
    conversational_memory_length = st.sidebar.slider('Longitud de la memoria conversacional:', 1, 10, value=5)

    # Session state for chat history
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []

    memory = ConversationBufferWindowMemory(k=conversational_memory_length, memory_key="chat_history", return_messages=True)
    
    # Load existing chat history into memory
    for message in st.session_state.chat_history:
        memory.save_context(
            {'input': message['human']},
            {'output': message['AI']}
        )

    # Initialize Groq chat
    groq_chat = ChatGroq(
        groq_api_key=groq_api_key,
        model_name=model
    )

    # Add image analysis section
    st.subheader("Análisis de Imágenes")
    
    # Use a form for the image analysis to handle submission and clearing
    with st.form(key="image_form"):
        image_url = st.text_input("Ingrese URL de la imagen para análisis:")
        analyze_button = st.form_submit_button("Analizar Imagen")

    # Handle image analysis when button is clicked
    if analyze_button and image_url:
        try:
            # Display the image
            st.image(image_url, caption="Imagen cargada", use_container_width=True)
            
            # Show a spinner while analyzing
            with st.spinner("Analizando imagen..."):
                analysis = analyze_image(image_url)
            
            st.write("Análisis de la imagen:", analysis)
            
            # Add image analysis to chat history
            message = {'human': f"Analizar imagen: {image_url}", 'AI': analysis}
            st.session_state.chat_history.append(message)
            
            # Also add to conversation memory
            memory.save_context(
                {'input': f"Analizar imagen: {image_url}"},
                {'output': analysis}
            )
        except Exception as e:
            st.error(f"Error al analizar la imagen: {str(e)}")

    # Text input for questions
    st.subheader("Chat General")
    
    # Use a form for the chat input to handle submission and clearing
    with st.form(key="chat_form"):
        user_question = st.text_input("Haga una pregunta:")
        chat_button = st.form_submit_button("Enviar")

    # Handle text chat
    if chat_button and user_question:
        prompt = ChatPromptTemplate.from_messages([
            SystemMessage(content=system_prompt if system_prompt else "Eres un asistente útil y amable."),
            MessagesPlaceholder(variable_name="chat_history"),
            HumanMessagePromptTemplate.from_template("{human_input}")
        ])

        conversation = LLMChain(
            llm=groq_chat,
            prompt=prompt,
            verbose=True,
            memory=memory,
        )

        with st.spinner("Pensando..."):
            response = conversation.predict(human_input=user_question)
        
        message = {'human': user_question, 'AI': response}
        st.session_state.chat_history.append(message)
        
        # Don't use experimental_rerun() as it's deprecated
        # The input field will be cleared on the next interaction

    # Display chat history
    st.subheader("Historial del Chat")
    for message in st.session_state.chat_history:
        st.write("Usuario:", message['human'])
        st.write("Chatbot:", message['AI'])
        st.write("---")

if __name__ == "__main__":
    main()
