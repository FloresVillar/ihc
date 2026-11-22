# Lab 09 — Chatbot con Streamlit, Groq y LangChain

Bitácora de lo que se va haciendo en el laboratorio. Todo vive en esta carpeta, que es la que se empaqueta para la entrega: el código base del profesor (`app.py`, `labchatGroq.py`, `labvision.py`, `app-with-vision-updated.py`), lo desarrollado aquí (`app_parte1.py`, `app_parte2.py`, el logo, los temas) y la evidencia (`capturas/`, `conversaciones/`, `audios/`). El enunciado convertido a Markdown está un nivel arriba, en `semana_9/CC451-lab-09-LCh-Streamlit-groq-v6.pdf.md`.

## 0. Herramientas: Streamlit, Groq, LangChain y LLMChain

- **Streamlit**: framework de Python para hacer interfaces web solo con código Python.
  - Cada vez que el usuario interactúa, vuelve a ejecutar el script entero de arriba abajo.
  - Lo que deba sobrevivir entre ejecuciones (como el historial del chat) se guarda en `st.session_state`.
- **Groq**: servicio en la nube que ejecuta modelos de lenguaje abiertos muy rápido.
  - Usa chips propios llamados LPU.
  - Se accede con una API key, desde la librería `groq` o desde LangChain.
  - Aloja los modelos usados aquí: `gpt-oss` para texto, `qwen` para visión y `whisper` para audio.
- **LangChain**: framework para construir aplicaciones sobre modelos de lenguaje. En vez de llamar a la API a mano, ofrece piezas que se combinan:
  - **Modelo de chat** (`ChatGroq`, del paquete `langchain-groq`): envuelve la API de Groq. Cambiar de proveedor es cambiar esta pieza, por ejemplo `ChatOpenAI`.
  - **Plantilla de prompt** (`ChatPromptTemplate`): define la forma de los mensajes que se envían (sistema, historial y pregunta) con variables que se llenan en cada llamada.
  - **Memoria** (`ConversationBufferWindowMemory`): guarda los últimos `k` intercambios y los inserta en la plantilla, para que el modelo "recuerde" la conversación. Los modelos no tienen memoria propia: cada llamada debe incluir el historial.
  - **Cadena** (*chain*): conecta las piezas anteriores en un flujo que se ejecuta con una sola llamada.
- **`LLMChain`**: la cadena más simple de LangChain. Hace plantilla → modelo → respuesta, y si tiene memoria:
  - antes de llamar al modelo, inserta el historial en la plantilla;
  - después, guarda el nuevo par pregunta/respuesta.
- **Estado de estas clases en las versiones instaladas** (langchain-core 1.7.0, langchain-classic 1.0.8):
  - `LLMChain` está obsoleta desde LangChain 0.1.17 y `ConversationBufferWindowMemory` desde la 0.3.1. Las dos se eliminarán en la 2.0.0.
  - Por eso se importan desde `langchain_classic`.
  - Lo recomendado hoy es escribir la cadena como `prompt | llm`.
  - El código del profesor usa las clases clásicas y funcionan; solo emiten avisos.

## 1. Preparación del entorno

Se creó una API key en console.groq.com (proyecto `labo09-IHC`) y se colocó en `apikey.py` como `groq_apikey`. Ese archivo no debe subirse al repositorio.

```python
groq_apikey="gsk_..."
```

Todos los comandos que siguen se ejecutan en una terminal de WSL, dentro de la carpeta del lab:

```bash
cd ~/ihc/semana_9/lab09-groq-streamlit-chat-v6/lab09-groq-streamlit-chat-v6
```

Las librerías se instalaron en un entorno virtual dentro de la carpeta del lab:

```bash
python3 -m venv .venv
```

El `requirements.txt` provisto no se puede instalar tal cual: fija `groq==1.7.0`, pero `langchain-groq==1.1.3` exige `groq<1.0.0`. pip lo reporta así:

```
The conflict is caused by:
    The user requested groq==1.7.0
    langchain-groq 1.1.3 depends on groq<1.0.0 and >=0.30.0
```

La solución fue instalar el resto de dependencias fijadas y dejar que `langchain-groq` elija la versión de `groq`, que terminó siendo la 0.37.1:

```bash
grep -v '^groq==' requirements.txt > req_sin_groq.txt
.venv/bin/pip install -r req_sin_groq.txt
```

## 2. Prueba con `labchatGroq.py` (inciso 5 del desarrollo)

`labchatGroq.py` es el script mínimo del profesor para comprobar la conexión con Groq, sin Streamlit ni LangChain:

- lee la key desde `apikey.py` y crea el cliente `Groq`;
- envía un solo mensaje de usuario, *"Explica la importancia de modelos de lenguaje rápidos"*, al modelo `openai/gpt-oss-20b`;
- imprime la respuesta en la consola.

Se ejecuta con el Python del entorno virtual:

```bash
.venv/bin/python labchatGroq.py
```

La primera ejecución falló con `SSL: CERTIFICATE_VERIFY_FAILED`:

- El antivirus Avast de Windows intercepta las conexiones HTTPS y las vuelve a firmar con su propio certificado raíz.
  - Se comprobó con este comando (abre una conexión TLS con `api.groq.com`, muestra la cadena de certificados que recibe y filtra quién firmó cada uno):

```bash
echo | openssl s_client -connect api.groq.com:443 -servername api.groq.com 2>/dev/null | grep "i:"
```

  - El emisor que aparece es *"Avast Web/Mail Shield Root"*, no una autoridad pública.
- Python usa la lista de autoridades de `certifi`, que no incluye esa raíz, y por eso rechaza la conexión.
- La lista del sistema (`/etc/ssl/certs/ca-certificates.crt`) sí la incluye: con ella la verificación da `0 (ok)`.
- No es un certificado autofirmado. La variable `SSL_CERT_FILE` le indica a Python que use la lista del sistema en lugar de la de `certifi`.
- Por eso se antepone a cada ejecución del lab:

```bash
SSL_CERT_FILE=/etc/ssl/certs/ca-certificates.crt .venv/bin/python labchatGroq.py
Respuesta de la IA:

**La importancia de los modelos de lenguaje rápidos**

En la era actual, los modelos de lenguaje (LLM) se utilizan en una amplia gama de aplicaciones, desde asistentes virtuales y sistemas de traducción automática hasta generación de contenido, análisis de sentimientos y ayuda al diagnóstico médico. En muchos de estos escenarios la velocidad de inferencia no es solo un “plus”, sino un requisito crítico. A continuación se detallan las razones más relevantes por las que la rapidez de un modelo de lenguaje es fundamental:

| Motivo | ¿Por qué importa? | Ejemplos concretos |
|--------|-------------------|--------------------|
| **Experiencia de usuario** | Los usuarios esperan respuestas instantáneas; latencias de cientos de milisegundos pueden percibirse como “tardanza” o incluso frustración. | Chatbots en e‑commerce, asistentes personales en smartphones. |
| **Costo de operación** | Cada llamada a un modelo en la nube consume recursos de cómputo (GPU/TPU). Reducir el tiempo de inferencia reduce la factura. | Empresas que utilizan APIs de OpenAI, Google Cloud o AWS. |
| **Escalabilidad** | Un modelo lento puede convertirse en cuello de botella cuando el tráfico aumenta (p.ej., un pico de 10 000 consultas/segundo). | Plataformas de educación en línea, sistemas de recomendación. |
| **Sostenibilidad ambiental** | Inferencias más rápidas consumen menos energía, lo que reduce la huella de carbono de los servicios de IA. | Operaciones de data center que buscan certificaciones de carbono neutro. |
| **Capacidades offline/edge** | En dispositivos con recursos limitados (smartphones, wearables, vehículos autónomos) se necesita que el modelo sea suficientemente pequeño y rápido para ejecutar localmente. | Reconocimiento de voz en el coche, filtros de imagen en cámara. |
| **Control de errores** | Cuando el modelo responde muy rápido, es más factible integrar mecanismos de validación y fallback en tiempo real (ej.: verificación de hechos, detección de toxicidad). | Aplicaciones regulatorias en finanzas y salud. |

---

## 1. Latencia vs. Calidad: un equilibrio

La velocidad suele ir acompañada de una ligera pérdida de calidad. No obstante, los avances en *model distillation*, *pruning* (recorte), *quantization* (cuantización) y arquitecturas más eficientes (tales como *Swin Transformer*, *Reformer*, *LLaMA*, *ChatGLM*, *Mixtral* y *Mistral*) han reducido considerablemente esta brecha.  

- **Distillation**: Entrenar un modelo “pequeño” para imitar el comportamiento de uno “grande”.
- **Pruning**: Eliminar pesos o neuronas redundantes sin degradar el rendimiento notablemente.
- **Quantization**: Cambiar la precisión de los pesos de 32‑bits a 8‑bits o incluso 4‑bits.
- **Arquitecturas ligeras**: Diseños que reducen la complejidad de los cálculos (p.ej., atención sparsificada).

La clave es encontrar el punto donde la reducción de latencia no comprometa la precisión crítica para la tarea.

```

Así la respuesta llegó en pocos segundos:

- Vino organizada en tablas Markdown por dimensión (latencia, escalabilidad, energía y sostenibilidad), cada una con el porqué y ejemplos prácticos.
- El modelo respondió en el idioma del prompt sin pedírselo y eligió por su cuenta un formato estructurado.
- En la consola eso se ve como texto con barras y asteriscos, porque la terminal no renderiza Markdown.

## 3. Modelos disponibles en la cuenta

Para saber qué modelos ofrece la cuenta se listaron con `client.models.list()` (crea el cliente con la key de `apikey.py`, pide la lista de modelos e imprime sus ids ordenados):

```bash
SSL_CERT_FILE=/etc/ssl/certs/ca-certificates.crt .venv/bin/python -c "
from groq import Groq; from apikey import groq_apikey
for m in sorted(Groq(api_key=groq_apikey).models.list().data, key=lambda m: m.id): print(m.id)"
```

Entre otros, se obtuvieron:

| Uso | Modelo |
|-----|--------|
| Texto (el más capaz) | `openai/gpt-oss-120b` |
| Texto (más liviano) | `openai/gpt-oss-20b` |
| Visión | `qwen/qwen3.8-27b` |
| Audio a texto | `whisper-large-v3`, `whisper-large-v3-turbo` |

El selector de `app.py` incluye `whisper-large-v3`, que es un modelo de transcripción y no de chat, así que no sirve elegirlo para conversar.

`labvision.py` también se probó (envía la imagen de ejemplo a `qwen/qwen3.8-27b` y pide describirla):

```bash
SSL_CERT_FILE=/etc/ssl/certs/ca-certificates.crt .venv/bin/python labvision.py
```

 con `qwen/qwen3.8-27b` describió la imagen de ejemplo (un martín pescador) con detalle de plumaje y pico. El primer intento falló y el segundo funcionó, así que el endpoint de visión puede fallar de forma intermitente.

## 4. Logo propio (ejercicio 1)

El logo parte de un boceto a mano: un único círculo grueso hace a la vez de la panza de la `g`, de la `o` y de la `q`. De ese círculo sale hacia abajo a la izquierda la cola curva de la `g` y hacia abajo a la derecha el asta recta de la `q`, mientras la `r`, más pequeña, queda abajo en el hueco entre la curva de la `g` y el asta de la `q`, con la marca registrada al lado. La cola de la `g` arranca en el borde exterior del círculo para que el interior quede limpio, sin el remate del trazo asomando. Se dibujó como `logo.svg` (trazos de 28 px con extremos redondeados) y se exportó a `logo.png` con `cairosvg` para que Streamlit lo pueda mostrar en lugar de `Groq_Logo_v1.jpg`.

```bash
.venv/bin/pip install cairosvg
.venv/bin/python -c "import cairosvg; cairosvg.svg2png(url='logo.svg', write_to='logo.png', output_width=880)"
```

![logo](logo.png)

Para ver el logo integrado se levanta el servicio del chatbot (inicia el servidor web de Streamlit con `app_parte1.py`, usando la lista de certificados del sistema para poder llegar a Groq):

```bash
SSL_CERT_FILE=/etc/ssl/certs/ca-certificates.crt .venv/bin/streamlit run app_parte1.py --server.address 0.0.0.0
```

- Luego se abre en el navegador de Windows `http://localhost:8501`; la terminal queda ocupada mientras la app corre, y se detiene con `Ctrl+C`.
- `--server.address 0.0.0.0` (escuchar en todas las interfaces de red) hizo falta porque sin él el navegador se quedaba cargando:
  - Streamlit en WSL respondía en `localhost` por IPv6, pero no en `127.0.0.1` por IPv4;
  - Windows reenvía `localhost` hacia WSL por IPv4.
- El traceback de `data.streamlit.io` del primer arranque no afecta a la app: Streamlit intenta registrar un email de bienvenida y falla por el mismo problema de certificados.

El logo aparece arriba a la derecha de la aplicación, sobre el título:

![p1_00_inicio](capturas/p1_00_inicio.png)

Partes de la interfaz:

- **Barra lateral izquierda, "Personalizacion"**: la configuración del chatbot.
  - **Modo del chatbot**: lista desplegable para elegir entre Quiz de medicina, Prevención ante desastres y Aprender chino. Al cambiar de modo se borra el historial.
  - **Prompt del Sistema**: cuadro de texto editable con las instrucciones que recibe el modelo en ese modo; se puede agrandar arrastrando la esquina inferior derecha.
  - **Escoja un Modelo**: lista desplegable con `openai/gpt-oss-120b` (por defecto) y `openai/gpt-oss-20b`.
  - **Longitud de la memoria conversacional**: slider de 1 a 10 (por defecto 5), que fija cuántos intercambios anteriores recuerda el modelo.
- **Zona central**: la conversación.
  - Logo arriba a la derecha, título *"Chatea con Groq!"* y saludo con los tres modos disponibles.
  - Debajo se van mostrando los mensajes como burbujas: las del usuario y las del asistente, cada una con su ícono.
  - Abajo, la caja de texto (`st.chat_input`) con el botón rojo de flecha para enviar; también se envía con `Enter`.
- **Esquina superior derecha**: controles propios de Streamlit, no de la app.
  - **Deploy**: para publicar la app en Streamlit Community Cloud (no se usó).
  - **⋮**: menú con opciones como volver a ejecutar la app, ajustes y tema claro u oscuro.
  - El aviso *"Help agents write better apps"* también es de Streamlit; se cierra con la ×.
- La barra lateral se puede ocultar con la flecha `«` que aparece en su borde superior al pasar el mouse.

En esta captura todavía no aparece el mensaje de instrucciones de cada modo; se agregó después (sección 5).

## 5. Los tres chatbots de la parte 1 (ejercicio 2)

En lugar de tres aplicaciones separadas, `app_parte1.py` reúne los tres chatbots en una sola, con un selector **Modo del chatbot** en la barra lateral. Cada modo carga su propio prompt de sistema en un área de texto editable, y al cambiar de modo se borra el historial para que las conversaciones no se mezclen. El modelo por defecto es `openai/gpt-oss-120b`, el más capaz disponible en Groq; se retiraron del selector `whisper-large-v3` (es de audio) y `qwen` (es de visión). Además, la pregunta se escribe en un `st.chat_input` y la conversación completa se muestra como burbujas con `st.chat_message`, algo que el `app.py` original no hacía: solo mostraba la última respuesta.

Los prompts de sistema de cada modo son:

**a) Quiz de medicina**

> Eres un tutor experto en medicina que hace quizzes. El usuario te dará un tópico médico. Debes generar UNA sola pregunta de opción múltiple con exactamente 5 opciones (A, B, C, D, E) y esperar la respuesta del usuario. Cuando el usuario responda con una letra, debes indicar explícitamente 'Respuesta VÁLIDA' o 'Respuesta INVÁLIDA', señalar cuál era la opción correcta y explicar el porqué en 2-3 líneas. Luego ofrece otra pregunta del mismo tópico. Responde siempre en español, con claridad y precisión médica.

**b) Prevención ante desastres**

> Eres un tutor experto en prevención y seguridad ante desastres naturales, con contexto de Perú. Cubres sismos, deslizamientos (huaicos) e inundaciones. Ante cada pregunta del usuario, responde de forma clara y práctica (medidas de prevención, qué hacer antes, durante y después). Al final de cada respuesta, propone una pregunta de repaso con 4 opciones (A, B, C, D) para que el usuario practique. Si el usuario responde, califica su respuesta indicando si es correcta o incorrecta y explica brevemente. Responde siempre en español.

**c) Aprender chino**

> Eres un profesor de chino mandarín para hispanohablantes principiantes. En cada turno enseñas UNA expresión gramatical (por ejemplo: 是, 的, 吗, 了, 不/没, 在, 想/要). Siempre debes incluir: los caracteres chinos, el pinyin con tonos, la traducción al español, una explicación breve de la estructura gramatical, 2 ejemplos y un mini ejercicio para que el usuario practique. Corrige amablemente los intentos del usuario y anímalo a seguir practicando. Responde en español con los caracteres chinos y pinyin bien indicados.

**Cómo se arma la conversación con LangChain (`LLMChain`)**

Streamlit vuelve a ejecutar todo el script en cada interacción, así que en cada pregunta la cadena se reconstruye con estas piezas:

- `ChatGroq`: el modelo, con la API key y el modelo elegido en la barra lateral.
- `ConversationBufferWindowMemory(k=…)`: la memoria, que guarda solo los últimos `k` intercambios (el slider "Longitud de la memoria", 1–10).
  - Se pierde en cada ejecución, por eso se rellena desde `st.session_state.chat_history` con `memory.save_context(...)`.
- `ChatPromptTemplate`: la plantilla, que en cada llamada arma tres partes:
  - `SystemMessage`: el prompt de sistema del modo;
  - `MessagesPlaceholder("chat_history")`: donde la memoria inserta el historial;
  - `HumanMessagePromptTemplate("{human_input}")`: la pregunta actual.
- `LLMChain(llm, prompt, memory)`: une las tres anteriores.
  - `predict(human_input=...)` llena la plantilla, llama a Groq y guarda el nuevo intercambio en la memoria.
  - La respuesta se agrega también a `st.session_state.chat_history` para mostrarla y no perderla en la siguiente ejecución.

```mermaid
flowchart TD
    U([Usuario escribe en st.chat_input]) --> RUN[Streamlit vuelve a ejecutar<br/>todo el script]

    subgraph SIDEBAR[Barra lateral]
        M[Modelo elegido]
        K[Slider memoria k]
        SP[Prompt de sistema del modo]
    end

    RUN --> LLM["ChatGroq<br/>(API key + modelo)"]
    M --> LLM

    RUN --> MEM["ConversationBufferWindowMemory(k)<br/>vacía en cada ejecución"]
    K --> MEM
    SS[(st.session_state.chat_history)] -- "memory.save_context(...)<br/>rellena el historial" --> MEM

    subgraph PROMPT[ChatPromptTemplate]
        S1["SystemMessage<br/>prompt de sistema"]
        S2["MessagesPlaceholder('chat_history')<br/>historial"]
        S3["HumanMessagePromptTemplate<br/>'{human_input}'"]
    end
    SP --> S1
    MEM --> S2

    LLM --> CH["LLMChain(llm, prompt, memory)"]
    PROMPT --> CH
    MEM --> CH

    U -- pregunta --> P["predict(human_input=pregunta)"]
    CH --> P
    P -- "llena la plantilla y llama" --> G[(API de Groq)]
    G -- respuesta --> P
    P -- "guarda el intercambio" --> MEM
    P -- "append {human, AI}" --> SS
    SS --> V([st.chat_message muestra<br/>toda la conversación])
```

```python
memory = ConversationBufferWindowMemory(k=conversational_memory_length,
                                        memory_key="chat_history", return_messages=True)
for message in st.session_state.chat_history:
    memory.save_context({'input': message['human']}, {'output': message['AI']})

prompt = ChatPromptTemplate.from_messages([
    SystemMessage(content=system_prompt),
    MessagesPlaceholder(variable_name="chat_history"),
    HumanMessagePromptTemplate.from_template("{human_input}"),
])
conversation = LLMChain(llm=groq_chat, prompt=prompt, verbose=True, memory=memory)
response = conversation.predict(human_input=user_question)
```

Con `verbose=True`, la terminal donde corre Streamlit muestra el prompt completo que se envía en cada llamada, con el sistema, el historial y la pregunta.

Una primera prueba automatizada se hizo con `streamlit.testing.AppTest` (ejecuta la app sin navegador, escribe en el `chat_input` y lee los mensajes que se muestran):

```bash
SSL_CERT_FILE=/etc/ssl/certs/ca-certificates.crt .venv/bin/python - <<'EOF'
from streamlit.testing.v1 import AppTest
at = AppTest.from_file("app_parte1.py", default_timeout=120).run()
at.chat_input[0].set_value("Diabetes tipo 2").run()
print("excepciones:", at.exception)
for m in at.chat_message: print(f"[{m.name}]", m.markdown[0].value[:400])
EOF
```

En el modo quiz, el tópico *"Diabetes tipo 2"* devolvió una pregunta sobre el fármaco de primera línea con cinco opciones (A–E) y la indicación de responder con una letra. LangChain emite avisos de obsolescencia para `LLMChain` y `ConversationBufferWindowMemory`, pero son solo advertencias: el código del profesor usa esas clases y siguen funcionando con las versiones instaladas.

En la primera prueba manual el chat apareció vacío, sin ninguna indicación de qué escribir en el modo quiz, y lo natural fue mandar una letra (`B`) como si ya hubiera una pregunta. El modelo lo manejó bien: respondió *"Respuesta INVÁLIDA – aún no se ha presentado ninguna pregunta"*, propuso por su cuenta una pregunta de cardiología y luego calificó la siguiente `B` como válida.

![p1_00_chat_sin_instrucciones](capturas/p1_00_chat_sin_instrucciones.png)

El problema, entonces, no era del modelo sino de la interfaz: no comunicaba cómo se interactúa con cada modo. Se agregó un mensaje inicial del asistente con instrucciones propias de cada modo y un texto de ejemplo dentro de la caja de entrada (*"Escribe un tópico médico, p. ej. Hipertensión arterial"*).

### Ejemplos del quiz de medicina (inciso a)

**Ejemplo 1 — Hipertensión arterial.** Con las instrucciones ya visibles arriba del chat, se escribió el tópico y el bot armó una pregunta sobre el criterio diagnóstico de hipertensión según las guías ESC/ESH 2023 en consulta ambulatoria, con cinco umbrales de presión como opciones. Se respondió `B` (≥140/90 mmHg) y el bot la calificó como **Respuesta VÁLIDA**, repitiendo la opción correcta y justificándola con la guía.

![p1_a1_quiz_hipertension](capturas/p1_a1_quiz_hipertension.png)

**Ejemplo 2 — Asma bronquial.** La pregunta fue sobre el hallazgo espirométrico típico de la obstrucción reversible del asma. Se respondió a propósito `e` (patrón restrictivo), en minúscula, y el bot igual la interpretó como la opción E y la calificó como **Respuesta INVÁLIDA**, indicando que la correcta era C (incremento del FEV₁ ≥12 % y ≥200 mL tras broncodilatador) y explicando que esa mejoría es lo que confirma la reversibilidad.

![p1_a2_quiz_asma](capturas/p1_a2_quiz_asma.png)

**Ejemplo 3 — Anemia ferropénica.** Esta vez el bot no hizo una pregunta directa sino que planteó un caso clínico: paciente de 32 años con fatiga, palidez y disnea, Hb 10 g/dL, VCM 68 fL, ferritina 8 ng/mL, TIBC elevada y saturación de transferrina 12 %, preguntando por la causa más frecuente. Se respondió `A` (déficit de B12) y el bot la calificó como **Respuesta INVÁLIDA**: la correcta era B, pérdida crónica de sangre gastrointestinal, porque en adultos el déficit de hierro suele deberse a sangrado sostenido (úlceras, pólipos).

![p1_a3_quiz_anemia](capturas/p1_a3_quiz_anemia.png)

Llama la atención que el formato de la pregunta varió entre ejemplos (directa en los dos primeros, caso clínico en el tercero) sin que el prompt lo pidiera.

### Chatbot de prevención ante desastres (inciso b)

Se cambió al modo **Prevención ante desastres**; el historial se borró y apareció su propio mensaje de instrucciones. La primera pregunta fue *"¿Qué debo hacer durante un sismo si estoy en un edificio?"*. El bot respondió con una lista numerada que arranca por mantener la calma y sigue con la "triple A" que se enseña en Perú: agáchate, cúbrete y agárrate.

![p1_b1_desastres_sismo](capturas/p1_b1_desastres_sismo.png)

Al final de esa respuesta dejó la pregunta de repaso que exige el prompt: *"¿Cuál es la acción correcta a realizar durante un sismo si estás dentro de un edificio?"*, con cuatro opciones de las que solo la C (agacharse, cubrirse y agarrarse a un mueble sólido) es correcta. Justo debajo se ve la segunda pregunta, *"¿Qué debe tener una mochila de emergencia?"*, que el bot contestó con una tabla por categorías adaptada al contexto peruano, empezando por el agua (3 L por persona y pastillas potabilizadoras).

![p1_b2_desastres_mochila](capturas/p1_b2_desastres_mochila.png)

Para *"¿Cómo me preparo si vivo en una zona con riesgo de huaicos?"* organizó la respuesta por fases, empezando por "Antes del huaico", con acciones como consultar el mapa de peligros de la Autoridad Nacional del Agua o del Instituto Geofísico del Perú y evaluar los cauces y taludes cercanos.

![p1_b3_desastres_huaicos](capturas/p1_b3_desastres_huaicos.png)

La última, *"¿Qué hago si el río se desborda cerca de mi casa?"*, siguió el mismo esquema, con una nota inicial sobre las causas de desbordes en Perú (lluvias intensas, El Niño, deshielos) y una tabla de prevención: suscribirse a alertas tempranas, conocer el mapa de riesgos y elaborar un plan de evacuación.

![p1_b4_desastres_rio](capturas/p1_b4_desastres_rio.png)

- Contenido pertinente y contextualizado a Perú (aunque menciona apps como "Sismo-Móvil" sin verificar).
- Dos problemas de presentación:
  - tablas muy largas con etiquetas `<br>` que Streamlit muestra como texto;
  - la pregunta de repaso A–D queda fuera de pantalla en tres de las cuatro capturas.

- Corrección aplicada en el prompt de sistema del modo (en `app_parte1.py` y `app_parte2.py`): *"Sé breve: máximo 150 palabras… No uses tablas ni etiquetas HTML como `<br>`."* Se probó con AppTest (cambia al modo desastres, envía la pregunta de la mochila y cuenta palabras, tablas y `<br>` de la respuesta):

```bash
SSL_CERT_FILE=/etc/ssl/certs/ca-certificates.crt .venv/bin/python - <<'EOF'
from streamlit.testing.v1 import AppTest
at = AppTest.from_file("app_parte1.py", default_timeout=120).run()
at.sidebar.selectbox[0].select("Prevención ante desastres").run()
at.chat_input[0].set_value("¿Qué debe tener una mochila de emergencia?").run()
r = at.chat_message[-1].markdown[0].value
print("palabras:", len(r.split()), "| tabla:", "|---" in r, "| <br>:", "<br>" in r)
EOF
```

- Resultado: 135 palabras, sin tablas y con la pregunta de repaso completa.

### Chatbot para aprender chino (inciso c)

La conversación se hizo en el modo **Aprender chino**, pidiendo una expresión por turno y respondiendo los mini ejercicios que el bot dejaba. En cada turno el bot mantuvo la estructura que fija el prompt: significado, estructura gramatical, ejemplos en una tabla con español, caracteres simplificados y pinyin con tonos, y un mini ejercicio al final.

**是 (shì), "ser".** Explicó que une sujeto y predicado nominal, que no se usa con adjetivos de estado (para eso va 很 hěn + adjetivo) y que en preguntas se añade 吗 al final. Dio como ejemplos 我是学生 (*Wǒ shì xuéshēng*, "Yo soy estudiante") y 这本书是红色的, y dejó como ejercicio completar 你 \_\_ 老师 y 他们 \_\_ 中国人.

![p1_c1_chino_shi](capturas/p1_c1_chino_shi.png)

En lugar de completar los huecos se respondió 我是学生. El bot la dio por correcta pero la mezcló con la primera oración del ejercicio ("1. 你是老师。 Tu respuesta es correcta: 我是学生"), y luego pidió completar la segunda. Es un desliz menor: reconoció la frase como válida pero no notó que no correspondía al hueco.

![p1_c2_chino](capturas/p1_c2_chino.png)

**吗 (ma), partícula interrogativa.** Al pedir la siguiente expresión, la presentó como la forma de convertir una afirmación en pregunta de sí/no, colocada al final sin cambiar el orden de la frase, y aclaró que no se combina con otras partículas interrogativas como 呢, 什么 o 哪儿.

![p1_c3_chino](capturas/p1_c3_chino.png)

El ejercicio fue convertir 他是老师 y 我喜欢中国菜 en preguntas. Se respondió 你是老师吗？ y el bot la calificó como "perfectamente construida: Sujeto + 是 + Predicado + 吗", traduciéndola como "¿Eres profesor?", y pidió hacer la segunda.

![p1_c4_chino](capturas/p1_c4_chino.png)

**不 (bù), negación.** Ante "Ahora enséñame 不 y 没", el bot decidió por su cuenta ir de una en una, respetando la regla del prompt de una expresión por turno: "Vamos a empezar con 不 (bù). En el siguiente turno podré enseñarte 没 (méi)". Explicó la estructura Sujeto + 不 + Verbo/Adjetivo.

![p1_c5_chino](capturas/p1_c5_chino.png)

Al responder 我不是老师, el bot confirmó que la frase es correcta ("Yo no soy profesor") pero señaló que el ejercicio pedía negar otras dos oraciones (我喜欢喝茶 y 他们会说英语) y mostró cómo quedaban: 我不喜欢喝茶 y 他们不会说英语.

![p1_c6_chino](capturas/p1_c6_chino.png)

**的 (de), partícula de posesión y modificación.** La explicó con una tabla de tres usos: posesión (我的书, "mi libro"), adjetivo calificador (漂亮的花, "flor bonita") y relación entre sustantivos (中国的文化, "la cultura de China").

![p1_c7_chino](capturas/p1_c7_chino.png)

**了 (le).** Esta quinta expresión no tiene captura. Está en `conversaciones/c_chino.md`, la transcripción completa de una conversación equivalente que cubre 是, 吗, 不/没, 的 y 了. Se generó con `conversar.py` (abre `app_parte1.py` con AppTest, elige el modo, envía cada mensaje esperando 20 s por el límite de tokens por minuto de Groq y guarda la conversación en Markdown):

```bash
SSL_CERT_FILE=/etc/ssl/certs/ca-certificates.crt .venv/bin/python conversar.py "Aprender chino" conversaciones/c_chino.md \
  "Hola, quiero aprender chino desde cero. Enséñame 是" "我是学生。" "Ahora enséñame 吗" "你是老师吗？" \
  "Ahora enséñame 不 y 没" "我不是老师。" "Ahora enséñame 的" "Ahora enséñame 了"
```

En conjunto, el bot se comportó como un tutor: corrige sin desanimar ("¡Muy bien!", "¡Excelente!", "¡Gracias por tu respuesta!"), separa lo correcto de lo que faltaba y vuelve a encaminar al alumno hacia el ejercicio pendiente.

## 6. Parte 2: temas y consultas multimodales

**Temas (ejercicio 3)**

- Se tomaron dos temas del repositorio awesome-streamlit-themes:
  - **material-design**: el que enlaza el enunciado. Azul Material `#1976d2`, fuente Roboto.
  - **healthcare**: azul clínico `#0066cc`, fondo `#fafbfc`, fuente IBM Plex Sans. Se eligió porque encaja con el chatbot de medicamentos.
- Streamlit solo lee un `.streamlit/config.toml`, así que:
  - los dos temas se guardaron en `temas/`;
  - sus fuentes, en `static/` (con `enableStaticServing` activado);
  - `usar_tema.sh` copia el tema elegido; luego se reinicia Streamlit.
- A ambos temas se les agregó:
  - `server.address = "0.0.0.0"`, para que el navegador de Windows llegue a la app en WSL;
  - `browser.gatherUsageStats = false`, para que Streamlit no pida el email al arrancar.

Para activar un tema se detiene Streamlit con `Ctrl+C`, se ejecuta `usar_tema.sh` (copia `temas/<nombre>.toml` a `.streamlit/config.toml`, el único archivo de configuración que lee Streamlit; sin nombre o con uno inexistente, lista los temas disponibles) y se vuelve a lanzar la app de la parte 2. Como el tema ya trae `address = "0.0.0.0"`, aquí no hace falta el flag `--server.address`:

```bash
./usar_tema.sh healthcare          # o: ./usar_tema.sh material-design
SSL_CERT_FILE=/etc/ssl/certs/ca-certificates.crt .venv/bin/streamlit run app_parte2.py
```

La captura de inicio con el tema healthcare muestra el logo, los cinco modos disponibles en el saludo y el micrófono con la etiqueta "Pregunta por voz" en la barra lateral.

![p2_00_inicio_healthcare](capturas/p2_00_inicio_healthcare.png)

Con `./usar_tema.sh material-design` y reiniciando Streamlit, la misma aplicación cambia de identidad: fondo blanco puro, barra lateral gris claro, tipografía Roboto y controles en azul Material. Comparado con healthcare, el contraste es más neutro y "de producto Google", mientras que healthcare usa un fondo apenas azulado y una tipografía más institucional. El logo, al ser negro sobre blanco, encaja sin cambios en ambos.

![p2_00_inicio_material](capturas/p2_00_inicio_material.png)

**`app_parte2.py`**

```text
                    Navegador (Windows)
                            │  http://localhost:8501
                            ▼
┌──────────────────────── app_parte2.py (Streamlit, WSL) ────────────────────────┐
│  Barra lateral: modo · prompt de sistema · modelo · memoria · imagen · audio   │
│                                                                                │
│  st.chat_input ───────────────┐        audio (mic o archivo)                   │
│                               │                 │                              │
│                               │                 ▼                              │
│                               │        Groq whisper-large-v3-turbo             │
│                               │                 │ transcripción                │
│                               ▼                 ▼                              │
│                          pregunta ◄─────────────┘                              │
│                               │                                                │
│              ┌────────────────┴────────────────┐                               │
│        modo de texto                      modo de imagen                       │
│              │                                 │  + imagen en base64           │
│              ▼                                 ▼                               │
│   LangChain LLMChain + memoria       cliente Groq (chat.completions)           │
│   ChatGroq gpt-oss-120b / 20b        qwen/qwen3.8-27b                          │
│              └────────────────┬────────────────┘                               │
│                               ▼                                                │
│            st.session_state.chat_history ──► st.chat_message                   │
└────────────────────────────────────────────────────────────────────────────────┘
                            │  API key desde apikey.py
                            ▼
                        API de Groq
```

- Se verificó con AppTest (recorre los cinco modos y, en el de medicamentos, envía una pregunta sin subir imagen):

```bash
SSL_CERT_FILE=/etc/ssl/certs/ca-certificates.crt .venv/bin/python - <<'EOF'
from streamlit.testing.v1 import AppTest
at = AppTest.from_file("app_parte2.py", default_timeout=60).run()
modos = at.sidebar.selectbox[0].options
for m in modos:
    at.sidebar.selectbox[0].select(m).run()
    print("MODO", m, "| excepciones:", len(at.exception))
at.sidebar.selectbox[0].select(modos[3]).run()
at.chat_input[0].set_value("¿Qué medicamento es?").run()
print("sin imagen -> aviso:", [w.value for w in at.warning])
EOF
```

  - los cinco modos cargan sin excepciones;
  - en los modos de imagen, si se escribe sin subir foto, aparece un aviso y no se llama al modelo.
- Modos nuevos: **Medicamentos (imagen)** y **Quiz de zoología (imagen)**.
- Imagen: se sube con `st.file_uploader` y se envía como data URL base64 a `qwen/qwen3.8-27b`, junto con el prompt de sistema y el historial.
- Audio: `st.audio_input` en la barra lateral, transcrito con `whisper-large-v3-turbo`; el texto se usa como pregunta.

**Problema de usabilidad**

- En el modo inicial (texto) nada indica que se pueden subir imágenes.
- El cargador solo aparece al elegir un modo de imagen, y no se encontró hasta cambiar de modo.
- Ya dentro del modo, la instrucción inicial sí lo indica.

**Inciso 4a: medicamentos**

- Prompt de sistema: asistente farmacéutico informativo.
  - Identifica nombre comercial y principio activo si se leen.
  - Responde en secciones: Características, Usos, Contraindicaciones, Precauciones/efectos adversos.
  - Si no identifica con seguridad, lo dice y no inventa.
  - Termina con *"Información educativa: consulte a un médico o químico farmacéutico antes de usar cualquier medicamento."*
- Prompt de usuario: *"que medicamentos son y para que sirven?"* con `medicamentos.png` (300 KB, collage con tres cajas pequeñas).
- Resultado:
  - Dijo *"he encontrado información para uno de los elementos"*.
  - Identificó solo **ibuprofeno** genérico 400 mg, tabletas recubiertas, AINE (analgésico, antipirético, antiinflamatorio), y sus usos.
  - No identificó las otras dos cajas: coherente con la regla de no inventar.
  - El aviso educativo salió al **inicio** y no al final, como pedía el prompt.

![p2_a1_medicamentos](capturas/p2_a1_medicamentos.png)

**Inciso 4b: quiz de zoología**

- Prompt de sistema: profesor de zoología.
  - Identifica la especie (nombre común y científico).
  - Genera 3 preguntas A–D para universitarios: morfología, adaptaciones, taxonomía, hábitat.
  - No revela las respuestas hasta que el usuario responda; luego califica cada una.
- Prompt de usuario: *"que animal es, toda la informacion relevante"* con `animal_raro.png` (un ajolote).
- Resultado:
  - Identificó bien **ajolote / *Ambystoma mexicanum***.
  - Taxonomía: Animalia, Chordata, Amphibia, Caudata (Urodela).
- Errores:
  - Inventó un nombre alternativo, *"Perretón en lascuevas"*, que no existe (alucinación).
  - Describió Caudata como *"Sapos y salamandras"*: los sapos son Anura; Caudata son salamandras y tritones.

![p2_b1_zoologia_ajolote](capturas/p2_b1_zoologia_ajolote.png)

### Consulta por audio

El micrófono de `st.audio_input` solo graba en vivo, así que para probar con un audio preparado se agregó en la barra lateral un segundo cargador, *"O sube un audio"* (mp3, wav, m4a, ogg, webm), que pasa por la misma transcripción. La pregunta se generó como archivo con edge-tts (voz `es-PE-CamilaNeural`): *"Hipertensión arterial. ¿A partir de qué valor de presión se diagnostica hipertensión en un adulto?"*, guardada en `audios/pregunta_medicina.mp3`.

```bash
cd ~/ihc/semana_9/lab09-groq-streamlit-chat-v6/lab09-groq-streamlit-chat-v6
.venv/bin/pip install -U edge-tts   # solo la primera vez
# connector con AF_INET: fuerza IPv4, porque en WSL la salida por IPv6 da "Network is unreachable"
SSL_CERT_FILE=/etc/ssl/certs/ca-certificates.crt .venv/bin/python -c "
import asyncio, socket, aiohttp, edge_tts
t='Hipertensión arterial. ¿A partir de qué valor de presión se diagnostica hipertensión en un adulto?'
async def main():
    c = aiohttp.TCPConnector(family=socket.AF_INET)
    await edge_tts.Communicate(t, 'es-PE-CamilaNeural', connector=c).save('audios/pregunta_medicina.mp3')
asyncio.run(main())"
```

En el modo quiz de medicina, al subir el mp3, `whisper-large-v3-turbo` lo transcribió palabra por palabra, la app mostró la transcripción con el ícono del micrófono y la usó como mensaje del usuario. El bot respondió con una pregunta de cinco opciones, igual que con texto.

![p2_c1_audio_medicina](capturas/p2_c1_audio_medicina.png)

Llama la atención que esta vez citó las guías ACC/AHA 2017, que fijan el umbral en 130/80 mmHg, mientras que en el ejemplo escrito de hipertensión de la parte 1 se apoyó en las ESC/ESH 2023, donde el umbral es 140/90. Ambas guías existen y difieren, así que la respuesta "correcta" depende de cuál elija el modelo en cada turno; para un quiz convendría fijar la guía en el prompt de sistema.
