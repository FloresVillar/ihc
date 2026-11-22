# CC451_Lab13_Guia_VUI_IA_v2.pdf

LABORATORIO DIRIGIDO 12

VUI e Interfaces Conversacionales con IA

CC451 – Interacción Humano-Computadora Facultad de Ciencias – Escuela de Ciencia de la Computacion

### 1. Introducción y Objetivos

Este laboratorio introduce el diseño y desarrollo de Interfaces de Usuario por Voz (VUI) integradas con Modelos de Lenguaje de Gran Escala (LLM) de acceso gratuito. El estudiante experimentará el pipeline completo de una aplicación → → conversacional: Speech-to-Text (STT) Procesamiento con LLM Text-to-Speech (TTS).

### 1.1 Objetivo General

Crear aplicaciones de VUI funcionales que integren reconocimiento de voz, procesamiento conversacional con IA generativa y síntesis de voz, mediante una interfaz visual con Streamlit.

### 1.2 Competencias a Desarrollar

### Competencia Descripción Herramienta

STT Captura y transcripción SpeechRecognition + de audio en tiempo real Google API LLM Generación de Groq API (Llama3, respuestas contextuales Mixtral) con IA TTS Síntesis de voz natural pyttsx3 / gTTS para respuestas VUI Design Diseño de diálogos de >2 Python + Streamlit turnos con propósito definido

📌 Importante Todas las APIs utilizadas son de libre acceso con planes gratuitos. Se requiere registro previo en Groq (console.groq.com) para obtener API Key.

### 2. Arquitectura del Sistema VUI

┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ │ USUARIO │─ ▶ │ STT │── ▶ │ LLM │─ ▶ │ TTS │ │ (Habla) │ │ (Voz → Text) │ │ (Procesa) │ │ (Text → Voz) │ └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘ │ │ └────────── ───────────────────┘ STREAMLIT UI

Figura 1: Pipeline completo de la aplicación VUI

### 2.1 Recursos y Herramientas

A continuación se detallan las APIs gratuitas disponibles para el laboratorio:

### Servicio Función Límite Gratuito Registro

Groq LLM (Llama3, 14,400 tokens/min console.groq.com Mixtral) Hugging Face STT (Whisper) Sin límite estricto huggingface.co pyttsx3 TTS Offline Local (sin No requiere internet) gTTS TTS Online ~100 requests/día No requiere API (Google) key

### 2.2 Librerías Python Requeridas

Comando de instalación (ejecutar en terminal):

### pip install streamlit groq pyttsx3 gtts speechrecognition pyaudio requests

📌

### Nota para Windows

La librería pyaudio puede requerir instalación adicional. Alternativa: pip install pipwin && pipwin install pyaudio

3. Configuración Inicial

Antes de comenzar los ejercicios, el estudiante debe configurar el entorno de trabajo y obtener las credenciales necesarias.

https://console.groq.com/home

3.1 Obtención de API Key (Groq)

1. Registro. Registro: Ingresar a https://console.groq.com y crear una cuenta gratuita. 2. Crear API Key. Crear API Key: Navegar a la sección "API Keys" y generar una nueva clave. 3. Guardar. Guardar: Copiar la clave y guardarla de forma segura (no se mostrará nuevamente). 4. Configurar. Configurar: Establecer la variable de entorno GROQ_API_KEY en el sistema.

3.2 Archivo de Configuración (config.py)

Crear un archivo config.py en el directorio de trabajo con un contenido similar a este:

Archivo: config.py

import os # API Keys (obtén las tuyas gratis) GROQ_API_KEY = os.getenv("GROQ_API_KEY", "tu_api_key_de_groq")

# Configuración de audio AUDIO_CONFIG =

```json
{
  "sample_rate": 16000,
  "chunk_size": 1024,
  "channels": 1,
  "format": "int16"
}
```

# Modelos disponibles en Groq (gratis) MODELS =

```json
{ "fast": "openai/gpt-oss-20b", # Rápido, bueno para diálogos "smart": "openai/gpt-oss-120b", # Más capaz, algo más lento "qwen": "qwen/qwen3.8-27b" # Contexto largo }
```

📌 Seguridad NUNCA incluir API keys directamente en el código en producción. Usar variables de entorno o archivos .env.

4. Handouts de Referencia Rápida

Esta sección contiene fragmentos de código listos para copiar y adaptar durante el laboratorio.

4.1 Handout 1: Clase VUIAssistant (Núcleo del Sistema)

Archivo: vui_core.py

import asyncio import os import tempfile

import edge_tts import groq import pyttsx3 import speech_recognition as sr from gtts import gTTS

class VUIAssistant: def __init__(self, api_key, model="openai/gpt-oss-20b"):

self.client = groq.Groq(api_key=api_key) self.model = model self.recognizer = sr.Recognizer() self.tts_engine = pyttsx3.init() self.conversation_history = []

# Voz offline (pyttsx3) como respaldo voices = self.tts_engine.getProperty(’voices’) for voice in voices: if ’spanish’ in voice.name.lower(): self.tts_engine.setProperty(’voice’, voice.id) break

# ========== STT: Voz → Texto ========== def listen(self, duration=8, language="es-MX"): # duration: segundos máximos de espera a que el usuario EMPIECE a hablar. # phrase_time_limit: segundos máximos de grabación una vez que empieza.

with sr.Microphone() as source: print(" 🎤 Escuchando...") self.recognizer.adjust_for_ambient_noise(source, duration=0.8) try:

audio = self.recognizer.listen( source, timeout=duration, phrase_time_limit=15 ) except sr.WaitTimeoutError: ⏱️ print(" No se detectó voz a tiempo.") return None

try: text = self.recognizer.recognize_google(audio, language=language) print(f" 👤 Usuario:

{text}

") return text except sr.UnknownValueError: print(" ❓ No entendí el audio.") return None except sr.RequestError: print(" 🌐 Error de conexión con el servicio de reconocimiento.") return None

# ========== LLM: Procesamiento (Qwen3 modo no-pensamiento) ========== def think(self, user_input, system_prompt=None): messages = []

if system_prompt: messages.append(

```json
{"role": "system", "content": system_prompt}
```

)

messages.extend(self.conversation_history) messages.append(

```json
{"role": "user", "content": user_input}
```

)

# reasoning_effort="low" evita el bloque de razonamiento interno.

try: response = self.client.chat.completions.create( model=self.model, messages=messages, max_tokens=500, temperature=0.7, reasoning_effort="low",

) except TypeError: # Fallback por si la versión de groq-python no reconoce esos parámetros aún. response = self.client.chat.completions.create( model=self.model, messages=messages, max_tokens=500, temperature=0.7, )

reply = response.choices[0].message.content self.conversation_history.append(

```json
{"role": "user", "content": user_input}
```

) self.conversation_history.append(

```json
{"role": "assistant", "content": reply}
```

)

if len(self.conversation_history) > 20: self.conversation_history = self.conversation_history[-20:]

print(f" 🤖 Asistente:

{reply}

") return reply

# ========== TTS: Texto → Voz ========== def speak(self, text, method="neural"): """ method: - "neural": edge-tts con voz es-ES-MX-DaliaNeural (recomendado)

- "gtts": Google TTS (online, voz sintética) - "offline": pyttsx3 (local, voz robótica) """ if method == "offline": self.tts_engine.say(text) self.tts_engine.runAndWait()

elif method == "gtts": tts = gTTS(text=text, lang=’es’) temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=’.mp3’) tts.save(temp_file.name) self._play_audio_file(temp_file.name)

elif method == "neural": # edge-tts es asíncrono; lo ejecutamos en un bucle dedicado. asyncio.run(self._speak_edge_tts(text, voice="es-MX-DaliaNeural"))

else: raise ValueError(f"Método TTS no soportado:

{method}

")

async def _speak_edge_tts(self, text, voice="es-MX-DaliaNeural"):

"""Genera un MP3 temporal con edge-tts y lo reproduce.""" temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=’.mp3’) temp_path = temp_file.name

temp_file.close() # Cerramos para que edge-tts pueda escribir sin conflicto.

try: communicate = edge_tts.Communicate(text, voice) await communicate.save(temp_path) self._play_audio_file(temp_path) finally: # Limpieza best-effort del archivo temporal. try:

os.unlink(temp_path) except OSError: pass

def _play_audio_file(self, path): """Reproduce un archivo de audio usando el comando nativo del SO.""" if os.name == ’nt’: # Windows os.system(f’start "" "

{path}

"’) elif os.uname().sysname == ’Darwin’: # macOS os.system(f’afplay "

{path}

"’) else: # Linux (requiere un reproductor como ffplay, mpg123, etc.) os.system(f’ffplay -nodisp -autoexit -loglevel quiet "

{path}

"’)

# ========== Pipeline Completo ========== def conversation_turn(self, system_prompt=None, tts_method="neural"): user_input = self.listen() if user_input: response = self.think(user_input, system_prompt) self.speak(response, method=tts_method) return user_input, response return None, None

Nota: puede instalar ffmpeg ( que ncluye a ffplay) asi:

sudo apt update

sudo apt install ffmpeg

4.2 Handout 2: Prompts de Sistema para Diferentes

Contextos

Archivo: prompts.py

# prompts.py - Prompts especializados para distintos escenarios

TUTOR_PROMPT = """Eres un tutor experto de programación Python. Tu objetivo es: 1. Explicar conceptos de forma clara y paciente 2. Usar analogías prácticas 3. Verificar comprensión antes de avanzar 4. Mantener un tono amigable y motivador Responde en español de forma concisa (máximo 3 oraciones)."""

SUPPORT_PROMPT = """Eres el soporte técnico de una aplicación de gestión de tareas. Debes ayudar al usuario a: - Crear, editar o eliminar tareas - Configurar recordatorios - Exportar datos Si no entiendes algo, pide amablemente que repita. Responde en español, máximo 2 oraciones."""

FEEDBACK_PROMPT = """Eres un investigador de UX recopilando feedback de usuarios. Tu objetivo es: 1. Hacer preguntas abiertas sobre la experiencia 2. Profundizar en respuestas vagas ("¿podrías contarme más?") 3. Agradecer siempre la participación 4. No defender el producto, solo escuchar Debes mantener la conversación por al menos 3 turnos antes de despedirte."""

# Prompt adicional: Asistente de cocina (ejemplo creativo) CHEF_PROMPT = """Eres un chef asistente virtual. Ayudas al usuario a: - Encontrar recetas según ingredientes disponibles - Dar consejos de cocina y técnicas - Sugerir sustitutos de ingredientes - Calcular tiempos y porciones Sé entusiasta, usa emojis ocasionales y mantén respuestas breves."""

📌 Tip de Diseño Conversacional Los system prompts son CRÍTICOS en VUI. Definen la personalidad, límites de longitud, tono y propósito del asistente. Un buen prompt reduce errores de comprensión en un 40%.

5. Ejercicios Prácticos

El laboratorio se divide en tres bloques temporales. Se recomienda seguir el orden propuesto para garantizar la comprensión progresiva.

Fundamentos y Primer VUI

Ejercicio 1.1: "Hola Mundo VUI" Objetivo: Familiarizarse con la captura de audio y síntesis de voz básica.

Descripción: Crear un script que escuche del micrófono, transcriba el audio a texto y lo repita en voz alta.

Código: ejercicio_1_1_hola_mundo.py

import speech_recognition as sr import pyttsx3

recognizer = sr.Recognizer() tts = pyttsx3.init()

🎤 print(" Di algo...") with sr.Microphone() as source: recognizer.adjust_for_ambient_noise(source) audio = recognizer.listen(source)

try: text = recognizer.recognize_google(audio, language="es-ES") print(f"Escuché:

{text}

") tts.say(f"Dijiste:

{text}

") tts.runAndWait() except sr.UnknownValueError: print("No entendí") except sr.RequestError: print("Error de conexión")

📌 Verificación Si el script funciona correctamente, al hablar al micrófono el sistema debe repetir exactamente lo que dijiste. Esto confirma que STT y TTS están operativos.

Ejercicio 1.2: Asistente con LLM Objetivo: Integrar el modelo de lenguaje para generar respuestas inteligentes.

Descripción: Utilizar la clase VUIAssistant para crear un diálogo de 3 turnos con el usuario.

Código: ejercicio_1_2_llm_basico.py

from vui_core import VUIAssistant import os from config import GROQ_API_KEY, MODELS

# Inicializar asistente assistant = VUIAssistant(api_key="TU_API_KEY")

# Diálogo simple de 3 turnos print("=== Asistente VUI Básico ===") print("Di 'salir' para terminar\n")

for i in range(3): user_text, bot_text = assistant.conversation_turn() if user_text and "salir" in user_text.lower(): break print(f"Turno

{i+1}

completado\n")

Ejercicio 1.3: Sistema de Tutoría de Python Objetivo: Aplicar un system prompt especializado para contextualizar las respuestas del LLM.

Código: ejercicio_1_3_tutor.py

from vui_core import VUIAssistant from prompts import TUTOR_PROMPT

assistant = VUIAssistant(api_key="TU_API_KEY")

print("=== Tutor de Python VUI ===") print("Hazme preguntas sobre Python (3 turnos mínimo)\n")

turnos = 0 while turnos <3: user_text, bot_text = assistant.conversation_turn(system_prompt=TUTOR_PROMPT) if user_text: turnos += 1 print(f"--- Turno

{turnos}

---") 📌 Pregunta de Reflexión ¿Cómo cambió la calidad de las respuestas al usar TUTOR_PROMPT vs. no usar ningún system prompt? Documenta tu observación en el informe.

Aplicaciones Contextuales

Ejercicio 2.1: Simulador de Soporte Técnico Objetivo: Diseñar un flujo conversacional estructurado para soporte técnico de una aplicación.

Descripción: Implementar una clase SupportVUI que guíe al usuario a través de un problema técnico en al menos 3 turnos.

Código: ejercicio_2_1_soporte.py

from vui_core import VUIAssistant from prompts import SUPPORT_PROMPT

class SupportVUI: def __init__(self, api_key): self.assistant = VUIAssistant(api_key) self.scenarios =

```json
{
  "crear tarea": "Guía para crear una nueva tarea",
  "recordatorio": "Configuración de recordatorios",
  "exportar": "Exportación de datos a CSV"
}
```

def run_support_session(self): print("=== Soporte Técnico VUI ===") print("Opciones: crear tarea, recordatorio, exportar\n")

# Turno 1: Identificar problema user_text, bot_text = self.assistant.conversation_turn( system_prompt=SUPPORT_PROMPT + "\nInicia saludando y preguntando en qué puedes ayudar." )

# Turno 2: Profundizar user_text, bot_text = self.assistant.conversation_turn( system_prompt=SUPPORT_PROMPT + "\nEl usuario mencionó: " + user_text + ". Pide más detalles." )

# Turno 3: Resolver o escalar user_text, bot_text = self.assistant.conversation_turn( system_prompt=SUPPORT_PROMPT + "\nOfrece una solución concreta o indica que crearás un ticket." )

✅ print("\n Sesión de soporte completada")

# Ejecutar support = SupportVUI("TU_API_KEY") support.run_support_session()

Ejercicio 2.2: Recolector de Feedback Objetivo: Diseñar un agente conversacional que recopile impresiones de usuario de forma estructurada.

Descripción: Implementar un FeedbackCollector que mantenga la conversación por al menos 3 turnos y guarde el historial.

Código: ejercicio_2_2_feedback.py

from vui_core import VUIAssistant from prompts import FEEDBACK_PROMPT

class FeedbackCollector: def __init__(self, api_key, app_name="TaskMaster"): self.assistant = VUIAssistant(api_key) self.app_name = app_name self.feedback_data = []

def collect(self): print(f"=== Feedback de

{self.app_name}

===") print("Gracias por participar en nuestra encuesta de voz\n")

# Turno 1: Introducción _, response = self.assistant.conversation_turn( system_prompt=FEEDBACK_PROMPT + f"\nPresenta la encuesta sobre

{self.app_name}

y pregunta: " "¿Qué te pareció la facilidad de uso?" )

# Turno 2: Profundizar _, response = self.assistant.conversation_turn( system_prompt=FEEDBACK_PROMPT + "\nPregunta: ¿Qué característica te gustaría agregar o mejorar?" )

# Turno 3: Cierre _, response = self.assistant.conversation_turn( system_prompt=FEEDBACK_PROMPT + "\nAgradece y pregunta si recomendaría la app del 1 al 10." )

# Guardar historial self.feedback_data = self.assistant.conversation_history self.save_feedback() print("\n ✅ Feedback recopilado y guardado")

def save_feedback(self): import json

with open("feedback_session.json", "w", encoding="utf-8") as f: json.dump(self.feedback_data, f, ensure_ascii=False, indent=2)

# Ejecutar collector = FeedbackCollector("TU_API_KEY") collector.collect()

📌 Diseño Conversacional Observa cómo en cada turno se inyecta contexto adicional al system prompt. Esta técnica de "prompt chaining" mantiene la coherencia sin depender exclusivamente del historial del modelo.

## Interfaz Visual y Entrega

### Ejercicio 3.1: Dashboard con Streamlit

Objetivo: Crear una interfaz web que demuestre la aplicación VUI de forma visual.

Descripción: Implementar una aplicación Streamlit con múltiples modos de operación.

### Archivo: app_streamlit.py

import streamlit as st from vui_core import VUIAssistant import tempfile import os

# Configuración 🎙️ st.set_page_config(page_title="VUI Lab", page_icon=" ", layout="centered")

# Estado de sesión if 'messages' not in st.session_state: st.session_state.messages = [] if 'assistant' not in st.session_state: st.session_state.assistant = None

🎙️ st.title(" Laboratorio VUI - CC451") st.markdown("**Interfaz de Voz con IA Generativa**")

# Sidebar with st.sidebar: st.header(" ⚙️ Configuración") api_key = st.text_input("Groq API Key", type="password") model = st.selectbox("Modelo", ["openai/gpt-oss-20b", "openai/gpt-oss-120b"])

st.divider() 🎯 st.header(" Modo") mode = st.radio("Selecciona:", [ 💬 " Chat de Texto", " 📚 Tutor Python", " 🎧 Feedback App" ])

🚀 if st.button(" Inicializar") and api_key: st.session_state.assistant = VUIAssistant(api_key, model) st.success("¡Listo!")

# Área principal if st.session_state.assistant is None: st.info(" 👈 Configura tu API Key para comenzar") else: assistant = st.session_state.assistant

# Mostrar historial for msg in st.session_state.messages: with st.chat_message(msg["role"]): st.markdown(msg["content"])

# Input if prompt := st.chat_input("Escribe tu mensaje..."):

st.session_state.messages.append(

```json
{"role": "user", "content": prompt}
```

) with st.chat_message("user"): st.markdown(prompt)

with st.chat_message("assistant"): with st.spinner("Pensando..."): system_p = None if "Tutor" in mode: from prompts import TUTOR_PROMPT system_p = TUTOR_PROMPT elif "Feedback" in mode: from prompts import FEEDBACK_PROMPT system_p = FEEDBACK_PROMPT

response = assistant.think(prompt, system_p) st.markdown(response)

st.session_state.messages.append(

```json
{"role": "assistant", "content": response}
```

) st.rerun()

st.divider() st.caption("CC451 - Laboratorio 12 | VUI con Python y LLMs Gratuitos")

Comando de ejecución:

### streamlit run app_streamlit.py

### Ejercicio 3.2: Documentación y Screenshots

Objetivo: Documentar el funcionamiento de la aplicación mediante evidencias visuales.

 Ejecutar streamlit run app_streamlit.py Probar al menos 2 modos diferentes (Tutor y Feedback)   Capturar 3-5 screenshots de la interfaz en funcionamiento  Grabar 1 sesión de audio de 3 turnos (usar ejercicio 2.1 o 2.2)  Guardar los archivos de audio generados

Tips:

Si el micrófono no funciona : Usa el modo texto de Streamlit o simula inputs

 Si pyttsx3 suena robótico : Cambia a method="neural" para usar

### edge_tts

(mejor calidad) Para debugging : Revisa los archivos generados  session_*.json

 Límites de API : Groq permite 14,400 tokens/minuto. Si llegas al límite, espera 1 minuto Presente en un zip el Doc con los screenshots de la versión final de sus  prototipos de voz corriendo, asi como los archivos de voz y texto generados.  Suba un archivo (CC451_Lab12_<Nombre_apellido>.zip) al repositorio del curso.
