# Laboratorio 12: Prototipo VUI con Groq (CC451)

Esau Flores · Código de alumno 20151445F

## Qué contiene esta entrega

La carpeta `Scripts/` tiene los ejercicios 1.1 a 1.3 (`ejercicio_1_1_hola_mundo.py`, `ejercicio_1_2_llm_basico.py`, `ejercicio_1_3_tutor.py`), los ejercicios 2.1 y 2.2 (`ejercicio_2_1_vishing.py`, `ejercicio_2_2_feedback.py`), la app de Streamlit (`app_streamlit.py`), los prompts (`prompts.py`), `vui_core.py`, `config.py` y el script de sesiones simuladas (`sesion_simulada.py`). En `evidencias/` están las capturas (`capturas/`), los audios (`audio/`) y los registros de texto de cada sesión (`sesiones/`).

Adapté los ejercicios 2.1 y 2.2 al tema del curso de CyberDojo. El 2.1 es una llamada de vishing simulada, con un banco ficticio ("Banco Andino") y un debrief del sensei al final. El 2.2 pide feedback de UX sobre CyberDojo. `vui_core.py` tiene un cambio: el atributo opcional `audio_dir`, que guarda en disco los mp3 de la voz del asistente para tener evidencia de audio.

## Ejercicios 1.1 a 1.3

El ejercicio 1.1 captura audio del micrófono y responde con síntesis de voz. El 1.2 envía texto al modelo de Groq. El 1.3 usa `TUTOR_PROMPT` (en `prompts.py`) como prompt de sistema, para que el modelo actúe como tutor de Python.

Para ejecutar el 1.2 hace falta la clave de Groq, que se exporta sin escribirla en ningún archivo:

```bash
cd /home/esau/ihc/semana_12/CC451_Lab12_Esau_Flores/Scripts
export GROQ_API_KEY=$(grep -oE 'gsk_[A-Za-z0-9]+' /home/esau/ihc/semana_10/HCI-Lab-10/LAB10/.streamlit/secrets.toml | head -1)
export SSL_CERT_FILE=/etc/ssl/certs/ca-certificates.crt
python ejercicio_1_2_llm_basico.py
```

La variable `SSL_CERT_FILE` evita el error `CERTIFICATE_VERIFY_FAILED` que da Python en el entorno de WSL.

## Interfaz Streamlit

La app se lanza con el script `lanzar_lab12.sh`, que abre la app en el puerto 8600 y una ventana de Chromium dentro de WSL. Lo hice así porque Chrome de Windows no alcanzaba `localhost:8600` desde este equipo. Para lanzarla a mano:

```bash
source /home/esau/ihc/semana_10/HCI-Lab-10/.venv/bin/activate
export GROQ_API_KEY=$(grep -oE 'gsk_[A-Za-z0-9]+' /home/esau/ihc/semana_10/HCI-Lab-10/LAB10/.streamlit/secrets.toml | head -1)
export SSL_CERT_FILE=/etc/ssl/certs/ca-certificates.crt
cd /home/esau/ihc/semana_12/CC451_Lab12_Esau_Flores/Scripts
streamlit run app_streamlit.py --server.port 8600
```

La app ofrece los modos Tutor, Vishing y Sensei, Feedback y chat de texto. En la barra lateral se elige el modo y el modelo, se pulsa "Inicializar" y luego se escribe. Al cambiar de modo hay que volver a pulsar "Inicializar". La clave ya queda cargada desde el `secrets.toml`, así que no hace falta escribirla en la interfaz.

Quité el aviso "Configura tu API Key" de `app_streamlit.py`, porque venía del código de la guía y no aplica al entorno del laboratorio. Lo anoto aquí porque la captura `00_inicio.png` se tomó con ese aviso visible, antes del cambio.

## Evidencias de sesión

Las capturas son `00_inicio.png`, `01_tutor_python.png`, `02_vishing_atacante.png`, `03_sensei_debrief.png` y `04_feedback_cyberdojo.png`. Los mensajes que aparecen en las capturas los escribió el script de prueba, no una persona. Es decir, las capturas muestran el funcionamiento de la interfaz, no una conversación real con un usuario.

Para las sesiones de audio usé `sesion_simulada.py`. El LLM (Groq) y la voz del asistente (edge-tts) son reales. Las respuestas del usuario salieron de un guion, no de un micrófono, y se sintetizaron con una voz neural distinta (es-MX-JorgeNeural). Por eso los archivos `usuario_NN.mp3` son sintéticos. Se generaron con:

```bash
source /home/esau/ihc/semana_10/HCI-Lab-10/.venv/bin/activate
export GROQ_API_KEY=$(grep -oE 'gsk_[A-Za-z0-9]+' /home/esau/ihc/semana_10/HCI-Lab-10/LAB10/.streamlit/secrets.toml | head -1)
export SSL_CERT_FILE=/etc/ssl/certs/ca-certificates.crt
cd /home/esau/ihc/semana_12/CC451_Lab12_Esau_Flores/Scripts
python sesion_simulada.py
```

El resultado son 6 mp3 para la sesión 2.1 (`evidencias/audio/2_1_vishing/`) y 7 mp3 para la 2.2 (`evidencias/audio/2_2_feedback/`), más los JSON de `evidencias/sesiones/`.

Una limitación: en `sesion_2_2_feedback.json` quedó registrado solo el primer intercambio, aunque la carpeta de audio tiene tres turnos del usuario. La guía pide tres turnos, así que el texto y el audio no coinciden en ese caso. No lo corregí.

## Limitaciones

No hubo micrófono, así que no se grabó ninguna sesión real. Todas las respuestas del usuario son del guion. Tampoco se verificó que el micrófono de la máquina del usuario funcione con la app, porque en WSL el dispositivo de audio no está disponible. Solo verifiqué que la app arranca y responde en el navegador.
