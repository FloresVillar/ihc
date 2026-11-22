import asyncio
import os
import tempfile

import edge_tts
import groq
import pyttsx3
import speech_recognition as sr
from gtts import gTTS


class VUIAssistant:
    def __init__(self, api_key, model="openai/gpt-oss-20b"):
        self.client = groq.Groq(api_key=api_key)
        self.model = model
        self.recognizer = sr.Recognizer()
        self.tts_engine = pyttsx3.init()
        self.conversation_history = []
        self.audio_dir = None  # si se define, los mp3 de la voz del asistente se conservan ahí
        self._n_audio = 0

        # Voz offline (pyttsx3) como respaldo
        voices = self.tts_engine.getProperty('voices')
        for voice in voices:
            if 'spanish' in voice.name.lower():
                self.tts_engine.setProperty('voice', voice.id)
                break

    # ========== STT: Voz → Texto ==========
    def listen(self, duration=8, language="es-MX"):
    # duration: segundos máximos de espera a que el usuario EMPIECE a hablar.
    # phrase_time_limit: segundos máximos de grabación una vez que empieza.

        with sr.Microphone() as source:
            print("🎤 Escuchando...")
            self.recognizer.adjust_for_ambient_noise(source, duration=0.8)
            try:
                audio = self.recognizer.listen(
                    source,
                    timeout=duration,
                    phrase_time_limit=15
                )
            except sr.WaitTimeoutError:
                print("⏱️ No se detectó voz a tiempo.")
                return None

        try:
            text = self.recognizer.recognize_google(audio, language=language)
            print(f"👤 Usuario: {text}")
            return text
        except sr.UnknownValueError:
            print("❓ No entendí el audio.")
            return None
        except sr.RequestError:
            print("🌐 Error de conexión con el servicio de reconocimiento.")
            return None
        

    # ========== LLM: Procesamiento (Qwen3 modo no-pensamiento) ==========
    def think(self, user_input, system_prompt=None):
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})

        messages.extend(self.conversation_history)
        messages.append({"role": "user", "content": user_input})

        # Para diálogo natural usamos el modo no-pensamiento de Qwen3:
        # reasoning_effort="none" evita el bloque de razonamiento interno.
        # reasoning_format="hidden" garantiza que solo se devuelva la respuesta final.
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=500,
                temperature=0.7,
                reasoning_effort="low",
                
            )
        except TypeError:
            # Fallback por si la versión de groq-python no reconoce esos parámetros aún.
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=500,
                temperature=0.7,
            )

        reply = response.choices[0].message.content
        self.conversation_history.append({"role": "user", "content": user_input})
        self.conversation_history.append({"role": "assistant", "content": reply})

        if len(self.conversation_history) > 20:
            self.conversation_history = self.conversation_history[-20:]

        print(f"🤖 Asistente: {reply}")
        return reply

    # ========== TTS: Texto → Voz ==========
    def speak(self, text, method="neural"):
        """
        method:
          - "neural": edge-tts con voz es-ES-MX-DaliaNeural (recomendado)
          - "gtts": Google TTS (online, voz sintética)
          - "offline": pyttsx3 (local, voz robótica)
        """
        if method == "offline":
            self.tts_engine.say(text)
            self.tts_engine.runAndWait()

        elif method == "gtts":
            tts = gTTS(text=text, lang='es')
            temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.mp3')
            tts.save(temp_file.name)
            self._play_audio_file(temp_file.name)

        elif method == "neural":
            # edge-tts es asíncrono; lo ejecutamos en un bucle dedicado.
            asyncio.run(self._speak_edge_tts(text, voice="es-MX-DaliaNeural"))

        else:
            raise ValueError(f"Método TTS no soportado: {method}")

    async def _speak_edge_tts(self, text, voice="es-MX-DaliaNeural"):
        """Genera un MP3 temporal con edge-tts y lo reproduce."""
        if self.audio_dir:  # modo evidencia: se guarda audio_NN.mp3 y no se borra
            self._n_audio += 1
            temp_path = os.path.join(self.audio_dir, f"audio_{self._n_audio:02d}.mp3")
        else:
            temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.mp3')
            temp_path = temp_file.name
            temp_file.close()  # Cerramos para que edge-tts pueda escribir sin conflicto.

        try:
            communicate = edge_tts.Communicate(text, voice)
            await communicate.save(temp_path)
            self._play_audio_file(temp_path)
        finally:
            if not self.audio_dir:
                try:
                    os.unlink(temp_path)
                except OSError:
                    pass

    def _play_audio_file(self, path):
        """Reproduce un archivo de audio usando el comando nativo del SO."""
        if os.name == 'nt':  # Windows
            os.system(f'start "" "{path}"')
        elif os.uname().sysname == 'Darwin':  # macOS
            os.system(f'afplay "{path}"')
        else:  # Linux (requiere un reproductor como ffplay, mpg123, etc.)
            os.system(f'ffplay -nodisp -autoexit -loglevel quiet "{path}"')

    # ========== Pipeline Completo ==========
    def conversation_turn(self, system_prompt=None, tts_method="neural"):
        user_input = self.listen()
        if user_input:
            response = self.think(user_input, system_prompt)
            self.speak(response, method=tts_method)
            return user_input, response
        return None, None