# Notas para retomar el Lab12 (VUI con Groq)

Fuera de la carpeta de entrega a propósito: no va en el zip.

## Estado (2026-11-18)

- Guía convertida: `CC451_Lab13_Guia_VUI_IA_v2.pdf.md` (dice "Laboratorio Dirigido 12"; el zip de entrega se llama `CC451_Lab12_<Nombre_apellido>.zip`).
- Carpeta de trabajo: `CC451_Lab12_Esau_Flores/` con `Scripts/` y `evidencias/{audio,capturas,sesiones}`.
- `Scripts/`: los 4 archivos del zip del curso + `prompts.py`, `ejercicio_1_3_tutor.py`, `ejercicio_2_1_vishing.py`, `ejercicio_2_2_feedback.py`, `app_streamlit.py`, `sesion_simulada.py`.
- `vui_core.py` se modificó: atributo opcional `audio_dir` para conservar los mp3 de la voz del asistente.
- 2.1 y 2.2 adaptados a CyberDojo (vishing del "Banco Andino", escenario E03, debrief del sensei; feedback de CyberDojo).
- La app de Streamlit arranca sin errores (probada con AppTest y en un puerto temporal).

## Capturas de la app (hechas con Playwright en WSL, 2026-11-18)

- `evidencias/capturas/`: `00_inicio`, `01_tutor_python`, `02_vishing_atacante`, `03_sensei_debrief`, `04_feedback_cyberdojo`.
- Los mensajes de las capturas los escribió el script (no el usuario): decirlo en el informe.
- `00_inicio.png` se tomó con el aviso "Configura tu API Key" que luego se quitó: repetirla antes del zip. Sin revisar una por una: 01, 02, 03.

## Evidencia ya generada (con `sesion_simulada.py`)

- `evidencias/audio/2_1_vishing/` y `2_2_feedback/`: 14 mp3 y 2 JSON en `evidencias/sesiones/`.
- LLM (Groq) y voz del asistente (edge-tts): reales.
- Respuestas del usuario: de un GUION, sin micrófono. Sus mp3 (`usuario_NN.mp3`) son sintéticos (es-MX-JorgeNeural). Decirlo en el informe.
- En 2.2 la nota 1-10 se pregunta al final, pero esa respuesta no queda registrada (la guía da 3 turnos).

## Clave de Groq

- No hay `GROQ_API_KEY` en el entorno. El usuario autorizó usar una de las claves ya guardadas en el repo (sin commitear):
  - `semana_10/HCI-Lab-10/LAB10/.streamlit/secrets.toml` (la que funciona; probada)
  - `semana_9/lab09-groq-streamlit-chat-v6/lab09-groq-streamlit-chat-v6/apikey.py` (no probada)
- Pasarla solo por variable de entorno; nunca escribirla en archivos de la entrega. Antes de zipear: `grep -r gsk_ semana_12/CC451_Lab12_Esau_Flores` debe salir vacío.
- Python en un entorno nuevo falla con `CERTIFICATE_VERIFY_FAILED`: usar `SSL_CERT_FILE=/etc/ssl/certs/ca-certificates.crt`.
- `pyttsx3.init()` falla sin eSpeak (solo en el sandbox); en la máquina del usuario no hace falta tocarlo.

## Entorno

- Entorno con groq: `semana_10/HCI-Lab-10/.venv`. Falta `edge-tts gtts pyttsx3 speechrecognition streamlit`.
- No hay micrófono en WSL (`/dev/snd` solo `timer`). Playwright MCP no conectó.

## El problema de localhost

- La app responde dentro de WSL; Chrome en Windows da `ERR_CONNECTION_RESET` en `localhost:8501/8600`.
- Diagnóstico: modo de red `virtioproxy` (WSL 2.7.12); el puente de Windows (`dllhost.exe`) solo escucha en IPv6 y no entrega la conexión. Causa no verificada del todo.
- Se había creado `C:\Users\esauf\.wslconfig` con `networkingMode=mirrored`, pero hoy el archivo dice `virtioproxy` (y `wslinfo --networking-mode` también): el cambio no quedó. No se volvió a tocar sin permiso del usuario.
- Probadas sin éxito desde Chrome de Windows: `localhost`, `127.0.0.1`, la IP de WSL (192.168.101.11) y la IPv6.
- Solución en uso (plan B): Chromium de Playwright dentro de WSL con ventana visible (WSLg), vía `lanzar_lab12.sh`.

## Cómo ejecutar (comandos para copiar)

El lab tiene 2 partes. La web (Streamlit) es SOLO texto y da las capturas; el audio vive en los scripts de consola (ejercicios 2.1 y 2.2), que dan los mp3.

### Parte 1: web (capturas)

Un solo comando, abre la app y una ventana de Chromium (WSLg); Ctrl+C cierra todo:

```bash
bash /home/esau/ihc/semana_12/lanzar_lab12.sh
```

Se puede pegar desde cualquier carpeta (el script hace su propio `cd`). Equivalente entrando antes: `cd /home/esau/ihc/semana_12 && bash lanzar_lab12.sh`.
Si el puerto 8600 está ocupado por una sesión anterior ("Port 8600 is already in use"), cerrarla antes: `kill $(pgrep -f "[b]in/streamlit run app_streamlit")`.

La clave ya viene puesta (la lee del `secrets.toml`); solo hay que elegir modo, pulsar "Inicializar" y escribir. Al cambiar de modo, "Inicializar" otra vez. La guía pide probar Tutor y Feedback (Vishing y Sensei son extras de CyberDojo).
Chrome de Windows no llega a `localhost:8600` (ver "El problema de localhost"); por eso se usa el Chromium de WSL.
`lanzar_lab12.sh` usa un sustituto vacío de `pyttsx3` (solo en ese proceso) porque sin eSpeak falla `VUIAssistant.__init__`. Se quitó el aviso "Configura tu API Key" de `app_streamlit.py` (venía del código de la guía; anotarlo en el informe).

### Parte 2: voz (mp3)

Pegar el bloque completo, en orden, desde cualquier carpeta (el `cd /home/esau/ihc` del inicio ya lo ubica; el `cd` de `Scripts` está al final):

```bash
cd /home/esau/ihc
source semana_10/HCI-Lab-10/.venv/bin/activate
export GROQ_API_KEY=$(grep -oE 'gsk_[A-Za-z0-9]+' semana_10/HCI-Lab-10/LAB10/.streamlit/secrets.toml | head -1)
export SSL_CERT_FILE=/etc/ssl/certs/ca-certificates.crt PULSE_SERVER=unix:/mnt/wslg/PulseServer
cd semana_12/CC451_Lab12_Esau_Flores/Scripts
python ejercicio_2_2_feedback.py 2>/dev/null   # o ejercicio_2_1_vishing.py
```

Requisitos en WSL (una sola vez, con sudo):
- `sudo apt install -y espeak-ng` (error `This means you probably do not have eSpeak...`).
- `sudo apt install -y portaudio19-dev python3-dev` y `pip install pyaudio` en el venv.
- `sudo apt install -y libasound2-plugins` y `printf 'pcm.!default pulse\nctl.!default pulse\n' > ~/.asoundrc` (error `No Default Input Device Available`: ALSA no ve el micrófono, que llega por PulseAudio/WSLg como `RDPSource`).

Estado (2026-11-18): con espeak y pyaudio instalados el script llegó a hablar el asistente y falló al abrir el micrófono. NO verificado: que el micrófono grabe (RDPSource aparecía SUSPENDED), el permiso de micrófono de Windows y que se oiga el audio del asistente. Si no funciona, la guía permite simular entradas: ya hay evidencia con guion (`sesion_simulada.py`).

## Pendiente

1. Tras reiniciar: `source semana_10/HCI-Lab-10/.venv/bin/activate`, instalar lo que falta, exportar la clave, `cd semana_12/CC451_Lab12_Esau_Flores/Scripts`, `streamlit run app_streamlit.py --server.port 8600`, abrir `http://localhost:8600`.
2. Probar al menos 2 modos (Tutor y Vishing/Sensei); 3 a 5 capturas en `evidencias/capturas/`.
3. Si hay micrófono: grabar una sesión real de 3 turnos con 2.1 o 2.2.
4. Informe en .md (narrativa con los comandos dentro, sin secciones sintéticas) + Google Doc en la cuenta uni.
5. Zip `CC451_Lab12_Esau_Flores.zip` con el doc, capturas, audios y JSON. Sin claves, sin commits.
