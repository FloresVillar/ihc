# Survey de repaso: examen final CC451 IHC (semanas 9 a 13)

Este documento no sigue el orden de las diapositivas. Organiza los temas por bloques, los compara entre sí y señala qué ideas se repiten de una semana a otra. Al final hay preguntas de autoevaluación con respuesta y una lista de cifras para memorizar.

Lo marcado como **[complemento]** no está en el material del curso: lo agregué para que el tema cierre. Lo marcado como **[sugerido]** es una respuesta propuesta a una pregunta que las diapositivas dejan abierta.

---

## Glosario de siglas y términos

Las definiciones son de apoyo para repasar y no todas están escritas así en el material **[complemento]**.

### Siglas

| Sigla | Significa | En sencillo |
|---|---|---|
| AEC | Acoustic Echo Cancellation (cancelación de eco acústico) | Evita que el micrófono capte la voz del propio asistente |
| API | Application Programming Interface (interfaz de programación de aplicaciones) | Forma en que un programa pide servicios a otro, por ejemplo a un modelo de IA |
| AR | Augmented Reality (realidad aumentada) | Información digital superpuesta sobre el mundo real |
| ARIA | Accessible Rich Internet Applications (aplicaciones web enriquecidas accesibles) | Atributos HTML que describen los elementos a los lectores de pantalla |
| ASQ | After-Scenario Questionnaire (cuestionario tras el escenario) | Tres preguntas que se responden después de cada tarea |
| ASR | Automatic Speech Recognition (reconocimiento automático del habla) | Convierte la voz en texto |
| BCI | Brain-Computer Interface (interfaz cerebro-computadora) | Control de un equipo con señales del cerebro |
| BD | Base de datos | En RAG, la base de datos vectorial guarda los embeddings |
| BERT | Bidirectional Encoder Representations from Transformers (representaciones de codificador bidireccional de transformers) | Modelo de lenguaje que mejoró la comprensión del contexto; el curso lo ubica en la 2.ª generación de VUI |
| CCPA | California Consumer Privacy Act (Ley de Privacidad del Consumidor de California) | Ley de privacidad de datos del estado de California (EE. UU.) |
| CHI | Conference on Human Factors in Computing Systems (conferencia sobre factores humanos en sistemas de computación) | Congreso internacional de interacción humano-computadora; aparece como referencia de un estudio |
| DECIDE | Determine, Explore, Choose, Identify, Decide, Evaluate (determinar, explorar, escoger, identificar, decidir, evaluar) | Marco de seis pasos para planificar una evaluación con usuarios |
| DM | Dialog Manager (gestor de diálogo) | Lleva el contexto de la conversación y decide el siguiente paso |
| EAA | European Accessibility Act (Ley Europea de Accesibilidad) | Norma europea que exige accesibilidad en productos y servicios digitales |
| EDGE | Enhanced Data rates for GSM Evolution (tasas de datos mejoradas para la evolución de GSM) | Red móvil antigua y lenta (2G mejorada) |
| GDPR | General Data Protection Regulation (Reglamento General de Protección de Datos) | Reglamento europeo de protección de datos personales; es una norma, no un organismo |
| GPS | Global Positioning System (sistema de posicionamiento global) | Sistema satelital que da la ubicación del dispositivo |
| GPT | Generative Pre-trained Transformer (transformer generativo preentrenado) | Familia de LLM de OpenAI |
| GSR | Galvanic Skin Response (respuesta galvánica de la piel) | Mide la conductancia de la piel, que cambia con la sudoración y la emoción |
| GUI | Graphical User Interface (interfaz gráfica de usuario) | Interfaz con ventanas, botones e íconos |
| HMI | Human-Machine Interface (interfaz humano-máquina) | Forma en que la persona interactúa con una máquina, por ejemplo un coche |
| IA | Inteligencia Artificial | Sistemas que realizan tareas que requieren razonamiento o aprendizaje |
| IARPA | Intelligence Advanced Research Projects Activity (actividad de proyectos de investigación avanzada de inteligencia) | Agencia de EE. UU. que impulsó el dataset Babel |
| IHC | Interacción Humano-Computador | El nombre del curso |
| INFOQUAL | Information Quality (calidad de la información) | Subescala del PSSUQ: ítems 7 a 12 |
| INTERQUAL | Interface Quality (calidad de la interfaz) | Subescala del PSSUQ: ítems 13 a 15 (el PDF del curso dice 13 a 16) |
| LLM | Large Language Model (modelo de lenguaje de gran tamaño) | Modelo de IA entrenado con enormes cantidades de texto para generar lenguaje |
| MIT | Massachusetts Institute of Technology (Instituto Tecnológico de Massachusetts) | Universidad estadounidense donde se ubican los MIT Living Labs |
| NA | No aplica | Opción del PSSUQ que no entra en el promedio |
| NASA-TLX | NASA Task Load Index (índice de carga de tarea de la NASA) | Cuestionario que mide la carga mental percibida |
| NLG | Natural Language Generation (generación de lenguaje natural) | Convierte la información en una respuesta en lenguaje natural |
| NLU | Natural Language Understanding (comprensión del lenguaje natural) | Extrae el significado de lo que dice el usuario: intención y datos |
| NPS | Net Promoter Score (puntuación neta de promotores) | Pregunta de 0 a 10 sobre recomendar; se restan detractores a promotores |
| NVDA | NonVisual Desktop Access | Lector de pantalla gratuito para Windows |
| OCEAN | Openness, Conscientiousness, Extraversion, Agreeableness, Neuroticism (apertura, escrupulosidad, extroversión, amabilidad, neuroticismo) | Los cinco rasgos del modelo Big Five |
| PC | Práctica Calificada | PC4 es la cuarta práctica calificada |
| PRD | Product Requirements Document (documento de requisitos del producto) | Documento que describe qué debe hacer el producto |
| PSSUQ | Post-Study System Usability Questionnaire (cuestionario de usabilidad del sistema tras el estudio) | Cuestionario de satisfacción que se responde al final de las tareas |
| PWA | Progressive Web App (aplicación web progresiva) | Página web que se instala y se usa como una app en el móvil |
| RAG | Retrieval Augmented Generation (generación aumentada por recuperación) | Busca información externa y se la entrega al LLM antes de que responda |
| SMS | Short Message Service (servicio de mensajes cortos) | Mensajes de texto del teléfono móvil |
| SSML | Speech Synthesis Markup Language (lenguaje de marcado para síntesis de voz) | Etiquetas dentro del texto para controlar pausas, énfasis y entonación del TTS |
| STT | Speech-to-Text (voz a texto) | Convierte la voz en texto; en el Lab12 es la primera etapa |
| SUS | System Usability Scale (escala de usabilidad del sistema) | Cuestionario con puntaje de 0 a 100; aquí más alto es mejor |
| SYSUSE | System Usefulness (utilidad del sistema) | Subescala del PSSUQ: ítems 1 a 6 |
| TTS | Text-to-Speech (texto a voz) | Convierte el texto de la respuesta en audio |
| UI | User Interface (interfaz de usuario) | Lo que el usuario ve y toca |
| UMTS | Universal Mobile Telecommunications System (sistema universal de telecomunicaciones móviles) | Red móvil de tercera generación (3G) |
| UX | User Experience (experiencia de usuario) | Todo lo que siente la persona al usar un producto |
| VAD | Voice Activity Detection (detección de actividad de voz) | Detecta cuándo hay voz y cuándo hay silencio |
| VR | Virtual Reality (realidad virtual) | Entorno digital completo en el que la persona se sumerge |
| VUI | Voice User Interface (interfaz de usuario de voz) | Interfaz que se usa hablando y escuchando |
| W3C | World Wide Web Consortium (consorcio internacional que define los estándares de la web) | Organismo que publica las pautas WCAG |
| WCAG | Web Content Accessibility Guidelines (pautas de accesibilidad web) | Reglas para que las webs sean accesibles; niveles A, AA y AAA |

### Términos

| Término | Qué es |
|---|---|
| Agente (LLM) | Modelo de lenguaje que decide por sí mismo qué paso seguir y qué herramienta usar |
| Alucinación | Respuesta inventada que suena segura pero no es cierta |
| axe-core | Librería de código abierto que revisa una página contra WCAG; detecta solo una parte de los problemas |
| Barge-in | El usuario interrumpe al asistente mientras habla; el sistema detiene el TTS y vuelve a escuchar |
| Big Five | Modelo de personalidad con cinco rasgos (OCEAN) |
| Carga cognitiva | Esfuerzo mental que exige una interfaz; si es alto, el usuario se cansa o se equivoca |
| Chunk (fragmento) | Trozo de un documento que se indexa para RAG |
| Cifrado en tránsito y en reposo | Proteger los datos mientras viajan por la red y mientras están guardados |
| Cocktail party (problema del) | Dificultad para separar la voz de una persona entre varias voces y ruido |
| Code-switching | Cambiar de idioma dentro de una misma frase o conversación |
| Confiabilidad | Si el método da el mismo resultado cuando se repite |
| Consentimiento informado | Aceptación voluntaria de participar, después de explicar qué se hará con los datos |
| Crowdsourcing | Pedir tareas a muchas personas por internet, de forma rápida y barata |
| Dataset | Conjunto de grabaciones con su transcripción, para entrenar o evaluar un ASR |
| Diagrama C4 | Forma de dibujar la arquitectura en cuatro niveles: contexto, contenedores, componentes y código |
| Diseño emocional (Norman) | Tres niveles de respuesta al producto: visceral (impresión inmediata), conductual (uso) y reflexivo (significado y recuerdo) |
| Efecto Hawthorne | Las personas cambian su conducta porque saben que las observan |
| Embeddings | Representación numérica de un texto; los textos de significado parecido quedan cerca, lo que permite buscar por similitud (top-k: los k más parecidos) |
| Escala Likert | Escala de respuesta (por ejemplo, de 1 a 7) para indicar el grado de acuerdo |
| Falso positivo | Alerta que parece un problema y no lo es |
| Fine-tuning | Reentrenar un modelo ya hecho con datos propios para cambiar sus pesos; RAG no hace esto |
| Function calling | El modelo pide ejecutar una función externa (por ejemplo, consultar el clima) y usa el resultado en su respuesta |
| Groq | Servicio (API) que ejecuta modelos de lenguaje de código abierto con respuesta muy rápida |
| Guardrails | Reglas o filtros que limitan lo que el sistema puede decir o hacer |
| Heurística de usabilidad | Regla general de buen diseño (por ejemplo, las de Nielsen) que un experto revisa sin usuarios |
| In the wild | Estudio en el entorno real de uso, fuera del laboratorio |
| Inferencia | Usar un modelo ya entrenado para generar respuestas, sin entrenarlo otra vez |
| Intent | Lo que quiere el usuario, elegido de una lista cerrada que define el diseñador (por ejemplo, pedir_pizza) |
| Intent router | Componente que manda cada petición por la vía correcta: rápida (intents) o LLM |
| LangChain | Framework para construir aplicaciones con LLM; el Lab09 lo nombra, aunque el código usa directamente el cliente de Groq |
| Latencia | Tiempo entre la acción del usuario y la respuesta del sistema |
| Ley 29733 | Ley peruana de protección de datos personales |
| Ley de Fitts | El tiempo para llegar a un objetivo depende de la distancia y del tamaño del objetivo |
| Ley de Hick | El tiempo para decidir crece con el número de opciones (de forma logarítmica) |
| Límite de contexto | Cantidad máxima de texto (en tokens) que el modelo puede leer en una llamada |
| Living lab | Entorno de vida real con sensores o registros para evaluar el uso cotidiano; el curso lo incluye en la evaluación controlada con usuarios |
| Mapa de calor (heatmap) | Imagen que muestra con colores dónde miran o hacen clic los usuarios |
| Memoria conversacional | Recordar lo dicho: inmediata (1 a 5 turnos), de sesión o persistente (entre sesiones). El LLM no recuerda solo; la memoria se logra reenviando el historial |
| Multimodalidad | Combinar voz, pantalla, texto, imagen o audio en una misma interacción |
| Opt-out | Opción de no participar o de no guardar los datos |
| Pipeline | Cadena de etapas en la que la salida de una es la entrada de la siguiente |
| Productor-consumidor | Una etapa produce datos y otra los consume al mismo tiempo, sin esperarla |
| Progressive disclosure | Mostrar solo lo necesario al principio y revelar más opciones según se necesiten |
| Prompt chaining | Agregar contexto nuevo al system prompt en cada turno para guiar un flujo |
| Prompt engineering | Diseñar las instrucciones (prompts) para obtener mejores respuestas del modelo |
| Prosodia | Entonación, ritmo, pausas y énfasis de la voz |
| Prueba de usabilidad | Sesión con usuarios reales que hacen tareas mientras se observa y se mide |
| Reprompt | Volver a pedir un dato cuando el usuario no respondió o no se entendió |
| Roles (system, user, assistant) | En un chat con LLM: system define al asistente, user es la persona y assistant son las respuestas previas |
| Severidad | Qué tan grave es un problema de usabilidad |
| Slot | Dato concreto dentro de un intent (tamaño, ingrediente, ciudad) |
| Streaming | Enviar o mostrar datos por partes mientras se generan, sin esperar a que termine todo |
| Streamlit | Librería de Python para construir la interfaz web sin escribir HTML |
| System prompt | Instrucciones fijas que el diseñador da al LLM antes de la conversación: personalidad, límites y propósito |
| Test A/B | Comparar dos versiones con usuarios reales para ver cuál funciona mejor |
| Tokens | Unidad de texto que procesa el modelo (aprox. una palabra o parte de una); los límites de uso se cuentan en tokens |
| Tomar turnos | Dejar claro quién habla en cada momento; respuestas cortas y preguntas que ceden el turno |
| Transformers | Arquitectura de red neuronal en la que se basan BERT y los LLM actuales |
| Usabilidad | Qué tan fácil, eficiente y satisfactorio resulta usar algo |
| Utterance | Lo que dice el usuario en una vuelta, transcrito a texto |
| Validez | Si el método mide lo que dice medir |
| Validez ecológica | Si el entorno de la evaluación no distorsiona los resultados (qué tan parecido es a la vida real) |
| Voiceprint | Huella de voz que identifica a una persona; es un dato biométrico |
| Wake word | Palabra de activación (por ejemplo, "Oye, asistente") que despierta al dispositivo; se detecta en el propio dispositivo |
| Whisper | Modelo de reconocimiento de voz de OpenAI, usado como ASR en el caso Pizza Express |
| Zero-shot | Clonar una voz con un fragmento de referencia, sin entrenar el modelo para esa voz |

---

## 0. Fuentes y límites

| Semana | Teoría | Laboratorio | Tarea / PC |
|---|---|---|---|
| 9 | No hay md de teoría | Lab09: chatbot con Streamlit + Groq (`semana_9/CC451-lab-09-LCh-Streamlit-groq-v6.pdf.md`) | — |
| 10 | *Interfaces de Voz y IA*, Sesión 1: Fundamentos y Tecnología (`semana_10/vui_sesion01-v2.pdf.md`) | Lab VUI "SmartPizza" (`semana_10/HCI-Lab-10/CC451_Lab_VUI_Groq_Guia.pdf.md`) | Tarea Lec 10 (`semana_10/TareaLC10.txt`) |
| 11 | *Diseño de VUI con IA: Flujos, Herramientas* (`semana_11/Diseño de VUI con IA_ Flujos, Herramientas.pdf.md`) | — | Tarea Lec-LAB 11, personalidades (`semana_11/Tarea_Lec_11_v5.txt`) |
| 12 | Lección 12: *Introducción a la Evaluación* (`semana_12/L12_Introduccion_a_la_evaluacion_V7.pdf`: **no tenía md, lo extraje del PDF**) | Lab12: VUI STT → LLM → TTS (`semana_12/CC451_Lab13_Guia_VUI_IA_v2.pdf.md`: el archivo dice "Lab13", pero el contenido es el "Laboratorio Dirigido 12") | Materiales de prueba con usuarios (`semana_12/MATERIALES/`) |
| 13 | *Evaluación UX con IA: Métodos Modernos* (`semana_13/Evaluación UX con IA_ Métodos_Modernos-2.pdf.md`) | Lab13: medición de usabilidad con ASQ y PSSUQ (`semana_13/labo13/CC451-lab13-V5.pdf`, **extraído del PDF**) y el cuestionario `05a-2011.02.15-ASQ_and_PSSUQ_Questionnaires-no_supplements-v4.0.pdf` | Tarea Lec 14 (`semana_13/tarea-lec-14-v4.pdf.md`), PC4 (`cc451-IHC-grupo15-cyberdojo/CC451-2026-2-PC4.pdf`) |

**Límites del material:** varias diapositivas son solo imagen y no tienen texto. Es el caso de los datasets de ASR, el gráfico del modelo OCEAN, "Personalidad y el tono de voz", el ejemplo de ChatGPT-4o, los gráficos del juego inmersivo y los componentes del sistema e-skiing. Si en clase se explicaron, repásalos en el PDF. **Actualización:** los datasets de ASR, el gráfico OCEAN, el tono de voz, las gráficas del juego inmersivo y los componentes de e-skiing ya están transcritos (secciones 3.5, 5.1, 5.2 y 9.4).

---

## 1. Mapa del curso

```
 CONSTRUIR              HABLAR                 DISEÑAR LA CONVERSACIÓN        EVALUAR
 (sem 9, labs 10/12)    (sem 10)               (sem 10-11)                    (sem 12-13)
 ─────────────────      ──────────────────     ──────────────────────────     ──────────────────────────
 Groq + Streamlit       Pipeline de 8 etapas   6 principios VUI modernos      ¿Por qué, qué, dónde, cuándo?
 system prompt          ASR · NLU · DM/LLM     6 principios conversacionales  3 tipos de evaluación
 historial / memoria    NLG · TTS · barge-in   Personalidad (Big 5, rasgos)   DECIDE · ética · validez
 STT → LLM → TTS        Latencia < 700 ms      Híbridos · RAG · Voiceflow     ASQ · PSSUQ · métricas
                        TTS neural             Wharton (4 situaciones)        Evaluación UX con IA
                                               Ética de la voz                Lighthouse · WAVE · axe
```

**Tres ideas que atraviesan todo el bloque** (útiles para preguntas abiertas):

1. **Hibridar según el riesgo.** Intents (intenciones: una lista cerrada de acciones que el diseñador define de antemano, como `pedir_pizza` o `cancelar_pedido`; el sistema clasifica lo que dice el usuario en una de ellas y ejecuta siempre la misma respuesta programada) deterministas más LLM (arquitectura híbrida). Confirmación implícita o explícita según el riesgo. Las 4 situaciones de Wharton, de IA sola a solo humanos (framework que decide cuánta IA usar en atención al cliente según el riesgo; detalle en la sección 7):
   - **1) Chatbot de IA solo:** tareas repetitivas de bajo riesgo, como el seguimiento de pedidos.
   - **2) IA con ligera supervisión humana:** la IA redacta o atiende y un humano revisa (el radiólogo aprueba el informe que preparó la IA).
   - **3) Humanos con la IA como asistente:** atiende el humano; la IA lo vigila en tiempo real y le sugiere (asesoría financiera).
   - **4) Solo humanos:** la IA solo revisa las conversaciones después (sectores legales o muy regulados).

   Evaluación IA + experto humano. Accesibilidad con axe-core (librería de código abierto que revisa automáticamente una página contra las pautas de accesibilidad WCAG —Web Content Accessibility Guidelines: pautas de accesibilidad web del W3C, World Wide Web Consortium, el consorcio internacional que define los estándares de la web, con niveles de conformidad A, AA y AAA—; detecta solo una parte de los problemas) + NVDA (lector de pantalla gratuito para Windows: lee la interfaz en voz alta; sirve para probar la accesibilidad a mano) + IA. Severidad ponderada por "riesgo de dominio" (cuánto daño puede causar un error según el área de la app: pesa más en una app médica que en un juego; interpretación nuestra, el PDF de la semana 13 lo nombra en p. 5 pero no lo define). En todos los casos, lo automático se encarga del volumen y lo humano o determinista de lo crítico.
2. **Reducir la carga cognitiva.** Progressive disclosure (2 o 3 opciones), restringir la entrada ("¿personal, mediana o familiar?"), ley de Hick (más opciones, más tiempo de decisión; T = b · log₂(n + 1), con n = número de opciones y b = constante empírica **[complemento]**), revelación progresiva con IA (Nielsen 2024), carga mental con NASA-TLX.
3. **El humano en el bucle y la ética.** Avisar que se habla con una IA, consentimiento granular, GDPR (Reglamento General de Protección de Datos de la Unión Europea: es una norma, no un organismo) y Ley 29733, derechos de los participantes (DECIDE), consentimiento informado en las pruebas, auditoría de sesgos (ASR —reconocimiento automático del habla: convierte la voz en texto— por género o acento, personas sintéticas) y el rol humano como "curador".

---

## 2. Construir apps conversacionales con LLM (labs 9, 10 y 12)

### 2.1 El stack

| Pieza | Qué es (según las guías) | Rol |
|---|---|---|
| **Groq** | API con acceso a modelos de lenguaje de código abierto, de respuesta muy rápida | Inferencia del LLM |
| **LangChain** | Framework para desarrollar aplicaciones basadas en modelos de lenguaje | Orquestación (el Lab09 la nombra en el objetivo, pero el código usa el cliente `groq` directo) |
| **Streamlit** | Construir la UI con Python | Interfaz web: `st.chat_input`, `st.chat_message`, `st.session_state`, `st.spinner`, `st.toast`, `st.columns`, `st.metric` |

Modelos que aparecen: `openai/gpt-oss-20b` (Lab09 y "fast" en Lab12), `openai/gpt-oss-120b` ("smart") y `qwen/qwen3.8-27b` (contexto largo). La tabla del Lab12 todavía menciona "Llama3, Mixtral": es texto antiguo de la guía.

### 2.2 Anatomía de una llamada (lo que podrían pedirte explicar)

```python
client = Groq(api_key=...)
r = client.chat.completions.create(
    model=MODELO,
    messages=[{"role": "system", "content": SYSTEM_PROMPT},   # personalidad, límites, propósito
              *historial,                                     # memoria (user/assistant alternados)
              {"role": "user", "content": texto}],
    max_tokens=500, temperature=0.7)                          # valores del Lab12
respuesta = r.choices[0].message.content
```

- **Roles:** `system` define quién es el asistente, `user` es la persona y `assistant` son las respuestas previas, que se reenvían como memoria.
- **Memoria = reenviar el historial.** El LLM no recuerda nada entre llamadas. El Lab12 recorta a los últimos 20 mensajes y el Lab10 pide enviar los últimos 5 turnos. Se recorta por costo y por límite de contexto.
- **Prompt chaining (Lab12, ejercicios 2.1 y 2.2):** en cada turno se agrega contexto al system prompt ("El usuario mencionó: …. Pide más detalles."). Así se guía un flujo de 3 turnos (identificar, profundizar, resolver o escalar) sin depender solo del historial.
- **El system prompt es una herramienta de diseño.** La guía del Lab12 dice que define personalidad, límites de longitud, tono y propósito, y que "un buen prompt reduce errores de comprensión en un 40 %". Ejemplos de la guía: `TUTOR_PROMPT` (paciente, analogías, máximo 3 oraciones), `SUPPORT_PROMPT` (máximo 2 oraciones, pedir que repita si no entiende), `FEEDBACK_PROMPT` (preguntas abiertas, no defender el producto, al menos 3 turnos) y `CHEF_PROMPT`. Respuestas cortas = buena práctica en voz, porque el oído no puede "releer".
- **Claves de API:** van en una variable de entorno, `.env` o `.streamlit/secrets.toml`. Nunca en el código en producción. Límite gratuito de Groq: **14,400 tokens/min**.

### 2.3 Pipeline del Lab12: STT → LLM → TTS

| Etapa | Herramienta | Detalle que conviene recordar |
|---|---|---|
| STT | `speech_recognition` + Google API (`recognize_google`, `language="es-MX"`) | `adjust_for_ambient_noise` (calibra el ruido, como una reducción de ruido básica). `timeout`: segundos que espera a que el usuario **empiece** a hablar. `phrase_time_limit`: máximo de grabación una vez que empezó |
| LLM | Groq | `reasoning_effort="low"` evita el bloque de razonamiento interno, lo que reduce la latencia |
| TTS | `pyttsx3` (offline, voz robótica), `gTTS` (online, ~100 requests/día, sin API key), `edge-tts` (neural, `es-MX-DaliaNeural`, recomendado) | Muestra la evolución del TTS: de una voz robótica a una neural (ver 3.4) |

Excepciones del STT y su equivalente en diseño VUI:

| Excepción | Qué pasó | Principio VUI que toca |
|---|---|---|
| `WaitTimeoutError` | El usuario no habló a tiempo | Tomar turnos, reprompt |
| `UnknownValueError` | ASR no entendió | Manejo de errores ("¿me repites?") |
| `RequestError` | Falla de red del servicio | Degradación: alternativa por texto |

Valores que usa el código del Lab12:
- `sample_rate` 16000, `chunk_size` 1024, 1 canal, formato `int16`.
- `listen(duration=8, language="es-MX")`: espera hasta 8 s a que el usuario empiece a hablar (la tabla de arriba lo llama `timeout`).
- `adjust_for_ambient_noise(duration=0.8)`.
- `phrase_time_limit=15`: graba como máximo 15 s.

### 2.4 SmartPizza (Lab10): cada principio se convierte en una función

| # | Principio | Implementación pedida |
|---|---|---|
| 1 | Personalidad | `SYSTEM_PROMPT` de "Pepper": casual, amigable, español neutro o peruano moderado; **nunca inventa productos fuera del menú** |
| 2 | Progressive disclosure | Bienvenida en `main()` con solo 2 o 3 opciones (Hacer pedido / Ver promociones / Reordenar último); las subopciones aparecen después |
| 3 | Confirmaciones inteligentes | `check_confirmation_needed(text)`: palabras de alto riesgo ("cancela", "borra", "modifica") llevan confirmación **explícita**; las de bajo riesgo ("agrega", "quiero") llevan confirmación **implícita** |
| 4 | Prevención de errores | `validate_order_input(text)`: rechaza ítems fuera del menú (hamburguesa, sushi), aclara el tamaño de forma proactiva y usa por defecto la última dirección conocida |
| 5 | Memoria conversacional | `get_llm_response()` envía los últimos 5 turnos; guarda el nombre si el usuario dice "me llamo …" |
| 6 | Multimodalidad | `render_multimodal_menu()` con `st.columns()` y `st.metric()`, más botones rápidos |

El Lab10 pide implementar **mínimo 4 de los 6 principios** sobre un pipeline simplificado: **ASR simulado → LLM → NLG visual**.

Extensión obligatoria: **sqlite3** para memoria persistente (perfil e historial entre sesiones), **recompensa** al detectar el segundo pedido ("20 % en bebidas") y **estados VUI simulados** ("Escuchando", "Procesando", "Hablando") con `st.spinner`, `st.toast` y emojis.

### 2.5 Lab09: personalizar con el system prompt

Tres bots con el mismo código y distinto prompt: un quiz de medicina (5 opciones, califica válida o inválida), un bot de prevención de desastres (sismos, deslizamientos, inundaciones) y un tutor de idioma que no sea inglés (5 expresiones gramaticales). Parte 2: temas de Streamlit (material design) y entrada **multimodal** con imágenes (medicamentos: características, usos y contraindicaciones; quiz de zoología a partir de una imagen). La guía pide que la entrada multimodal incluya imágenes **y audios** que el modelo pueda entender.

> **Idea clave del bloque:** el mismo motor (LLM) produce productos distintos según el system prompt, el historial y la UI. Diseñar la interacción es diseñar esas tres capas.

---

## 3. Fundamentos de VUI (semana 10)

### 3.1 Tres generaciones

| Gen. | Años | Base técnica | Ejemplos | Limitación |
|---|---|---|---|---|
| 1.ª | 2011–2019 | Intents y slots (entities: los datos concretos que se extraen de la frase para completar la acción, como tamaño o ciudad; no son bloques de código) para comandos estructurados | Siri inicial, Alexa Skills básicas | Poca flexibilidad con las variaciones lingüísticas |
| 2.ª | 2020–2023 | NLU avanzado con BERT y Transformers, mejor comprensión del contexto | Alexa Skill Flows, Google Assistant Continued Conversation | Personalización limitada |
| 3.ª | 2023–2026 | LLMs e IA generativa: conversación natural, contexto profundo, razonamiento | ChatGPT Voice, Claude, Gemini Live | Costo, latencia y alucinaciones (de ahí los híbridos) |

> Frase para citar: **"No estamos reemplazando VUI tradicionales, sino expandiendo capacidades. Los sistemas modernos combinan ambos enfoques."**

### 3.2 Pipeline moderno en 8 etapas (objetivo: menos de 700 ms)

```mermaid
flowchart TD
    A["1. Captura y preprocesamiento<br/>AEC · VAD · reducción de ruido"] --> B["2. Wake word<br/>detección local"]
    B --> C["3. ASR<br/>voz a texto (streaming)"]
    C --> D["4. NLU<br/>intent + slots"]
    D --> E
    subgraph M["Con un LLM, DM y NLG se fusionan"]
        E["5. DM + agente LLM<br/>contexto y decisión"] --> F["6. NLG<br/>respuesta en texto"]
    end
    E <-->|function calling| H["Herramientas<br/>API del clima, reproductor"]
    F --> G["7. TTS<br/>texto a voz (streaming)"]
    G --> I["8. Reproducción"]
    I -->|"barge-in: corta el TTS y reactiva el ASR"| C
```

| # | Etapa | Qué hace | Palabras clave |
|---|---|---|---|
| 1 | Captura y preprocesamiento | Entrega una señal limpia y segmentada | **AEC** (cancelación de eco acústico: que el micrófono no capte la propia voz del asistente), **VAD** (detecta cuándo habla y cuándo hay silencio), reducción de ruido |
| 2 | Wake word | Mantiene el dispositivo en bajo consumo hasta oír la frase ("Oye, asistente", "Okay Nabu") | **Local**: privacidad y velocidad |
| 3 | ASR | Voz a texto | **Streaming**: transcripción parcial mientras el usuario habla, lo que baja la latencia percibida |
| 4 | NLU | Extrae el significado del *utterance* | **Intent** (qué quiere: `reproducir_musica`) + **slots** (con qué detalles: canción, ciudad) |
| 5 | DM + agente LLM | "Capa de pensamiento": mantiene el contexto de los turnos y decide el siguiente paso | Razona, decide si invoca una **herramienta** (API del clima, reproductor) y genera la respuesta |
| 6 | NLG | Formula la respuesta textual final | Con LLM, **NLG y DM están fusionadas** |
| 7 | TTS | Texto a voz | **Streaming**: empieza a sonar antes de que el LLM termine de escribir |
| 8 | Reproducción + **barge-in** | Reproduce el audio | Si el usuario interrumpe, **detiene el TTS y reactiva el ASR** |

- **El secreto de que suene "humano": la latencia.** Lo que importa es el tiempo hasta el **primer audio**. Por eso el pipeline es asíncrono, tipo productor-consumidor: ninguna etapa bloquea a la siguiente. La meta es que pasen menos de **700 ms** entre que el usuario termina de hablar y oye la primera palabra.
- **Disyuntiva clave:** un LLM puede reemplazar las etapas 4 a 6 (NLU, DM y NLG; la diapositiva dice "pasos 2-4" porque usa una lista de 5 pasos: ASR, NLU, diálogo, NLG y TTS) en un solo modelo, pero **mantener componentes separados da más control y menor costo**.

### 3.3 NLU tradicional frente a NLU con LLM

| | Tradicional (intents) | Moderno (LLM) |
|---|---|---|
| Ejemplo | "Quiero una pizza grande de pepperoni" → `Intent: OrderPizza`, `{size: 'grande', topping: 'pepperoni'}` | "Dos pizzas familiares, una con todo excepto anchoas": procesa varios parámetros y exclusiones, y **detecta la información que falta** |
| Ventajas | Determinista, rápido y barato | Lenguaje natural sin restricciones, contexto de varios turnos, razona sobre la ambigüedad, se adapta **sin reentrenar**, *function calling* |
| Limitaciones | Hay que definir los intents por adelantado, mantenimiento costoso, le cuestan las consultas complejas, poca flexibilidad | Costo a escala, **latencia de 500 ms a 2 s**, no determinista, alucinaciones |

**Arquitectura híbrida** (la solución): lo **tradicional** para flujos transaccionales simples con respuestas exactas y el **LLM** para consultas complejas, quejas y personalización. Ejemplo de la semana 11: "cancelar orden" va al intent router (rápido y barato); "¿qué me recomiendas para una cena romántica?" va al LLM.

El diagrama de la diapositiva 16 (*Hybrid VUI Architecture*, arquitectura VUI híbrida) tiene estas piezas:

```mermaid
flowchart TD
    U(["El usuario habla o escribe"]) --> HC{{"Capa de control híbrida"}}
    HC -->|"flujo simple y transaccional"| T
    HC -->|"consulta compleja, queja o personalización"| L
    subgraph T["Gestor de diálogo tradicional"]
        T1["Reconocer la intención"] --> T2["Llenar los slots"] --> T3["Seguir el estado"]
    end
    subgraph L["Pipeline del LLM"]
        L1["Reconocer y generar el prompt"] --> L2["Comprender el contexto"] --> L3["Generar la respuesta"]
    end
    T -.->|"no puede resolver"| F["Respaldo generativo y reparación"]
    F -.-> L
    T --> S(["Respuesta por voz o texto"])
    L --> S
```

- **Gestor de diálogo tradicional** (*Traditional Dialog Manager*): reconocimiento de intención, llenado de *slots* (los datos del pedido) y seguimiento del estado.
- **Pipeline del LLM:** reconocimiento y generación del prompt, generación de la respuesta, síntesis y comprensión del contexto.
- **Capa de control híbrida** (*hybrid control layer*): está en el centro y conecta los dos bloques.
- **Respaldo generativo y reparación** (*generative fallback & repair*): el LLM entra cuando lo tradicional no resuelve y ayuda a reparar el error **[complemento]**.
- La entrada del usuario y la respuesta del sistema pasan por la interfaz de voz o texto.

### 3.4 TTS de nueva generación

- **Evolución:** concatenativo (2000s) → paramétrico (2010s) → neural (2015+) → clonación (2023+).
- **Características:** prosodia natural (entonación contextual, pausas, énfasis), expresividad (emociones, estilos como noticiero o asistente), multilingüismo (el mismo voice ID en varios idiomas, *code-switching*) y personalización (voces de marca, velocidad y tono).
- **Quinta característica: conocimiento del contexto** (incorpora el contexto para crear interacciones significativas).
- **Tecnologías:** ElevenLabs (clonación con 1 min de audio, 29+ idiomas), Google WaveNet (220+ voces, control **SSML**) y VALL-E (clonación *zero-shot*).
- Modelos de 2026 que aparecen en la diapositiva: GPT-Live, Gemini Audio, AssemblyAI, Claude Opus 4.7 y Qwen 3.6 Max-Preview.
  - **GPT-Live:** modelos de voz en tiempo real (Realtime 2.0 API) y traducción.
  - **Claude Opus 4.7:** acepta dictado por voz como entrada, sin salida de voz nativa.
  - **Gemini Audio:** nativamente multimodal, con entrada y salida de audio.
  - **AssemblyAI:** TTS y STT.
  - **Qwen 3.6 Max-Preview:** especializado en interacciones de voz, con streaming en tiempo real.
- **Capacidades clave** (diapositiva 15):
  1. Comprensión contextual profunda.
  2. Conversaciones naturales de varios turnos.
  3. Manejo inteligente de la ambigüedad.
  4. Razonamiento y sugerencias contextuales.
- **Ventajas para VUI:**
  1. Adaptación de tono y personalidad.
  2. Memoria conversacional persistente.
  3. *Function calling* (que el modelo llame funciones) para ejecutar acciones.
  4. Recuperación inteligente de errores.

### 3.5 Datasets de ASR (diapositiva 13)

| Dataset | Idiomas | Horas | Origen y rasgo |
|---|---|---|---|
| **Common Voice** (Mozilla) | más de 80 | 20,000+ validadas | voluntarios (*crowdsourcing*), abierto y gratuito, con metadatos demográficos |
| **VoxPopuli** | 15 europeos | ~1,800 | grabaciones del Parlamento Europeo; alineaciones entre idiomas |
| **MLS** (*Multilingual LibriSpeech*) | 8 (inglés, alemán, neerlandés, español, francés, italiano, portugués, polaco) | ~6,000 | audiolibros de LibriVox; control de calidad cuidadoso |
| **Babel** (IARPA) | ~25 de pocos recursos (zulú, swahili, bengalí) | ~80 por idioma | conversaciones telefónicas |
| **M-AILABS** | 9 | ~1,000 | audiolibros de dominio público |
| **MediaSpeech** | 8 | ~80 por idioma | noticieros; habla profesional |
| **CoVoST** (Mozilla) | 11 idiomas → inglés; inglés → 15 | — | traducción de voz a texto, sobre grabaciones de Common Voice |

---

## 4. Principios de diseño VUI: hay dos listas de seis

Es la confusión más probable en el examen. Son **dos listas distintas**:

| Lista A: "6 principios de VUI modernas" (Sesión 1, Lab10, Tarea 10) | Lista B: "principios de VUI" de la Tarea 11 (desarrollados en la semana 11) |
|---|---|
| 1. Diseño de personalidad | 1. Reconocer la intención |
| 2. Progressive disclosure | 2. Aprovechar el contexto |
| 3. Confirmaciones inteligentes | 3. Cooperar y responder |
| 4. Error prevention > error handling | 4. Divulgación progresiva |
| 5. Memoria conversacional | 5. Variedad |
| 6. Multimodalidad inteligente | 6. Tomar turnos |

Lo que comparten: **progressive disclosure** está en las dos, la **personalidad** está en A y también se desarrolla en la semana 11, y "aprovechar el contexto" en B se parece a la **memoria conversacional** de A.

**Contextos que pide la Tarea 10** (ejemplos de al menos 4 turnos para cada principio de la lista A):
1. Asistente de una clínica, con dos usuarios: un médico en emergencias y un paciente de la tercera edad.
2. Asistente de la app del proyecto, con dos tipos de usuario.

En cada caso se presenta el contexto, el system prompt, las respuestas y por qué se cumple el principio.

### 4.1 Lista A en detalle

**1. Personalidad:** consistente y adecuada al contexto. Se define por el tono, el vocabulario, el humor y el nivel de empatía.

| | Banco (formal) | Pizza (casual) |
|---|---|---|
| Saludo | "Buenos días, banca digital." | "¡Hola! ¿Listo para algo delicioso?" |
| Confirmación | "Confirmo transferencia de 500 soles." | "¡Genial! Tu pizza está en camino." |
| Error | "No puedo procesar esa transacción." | "¡Ups! No entendí, ¿me repites?" |

**2. Progressive disclosure:**
- Mal: "Puedes ordenar pizza, pasta, ensaladas, bebidas, postres, ver tu historial, modificar tu información, hablar con soporte, ver promociones o consultar alérgenos."
- Bien: "¿Quieres ordenar algo o prefieres ver las promociones?" y luego seguir según la elección.
- Cuatro pasos: **empezar con 2 o 3 opciones → revelar subopciones → permitir interrupciones → ofrecer una salida.**

**3. Confirmaciones inteligentes:** se gradúan según dos ejes.

| | Alta confianza del sistema | Baja confianza del sistema |
|---|---|---|
| **Bajo riesgo** | Implícita: "Ok, un helado de chocolate" | Implícita o una aclaración breve |
| **Alto riesgo** | Explícita: "¿Confirmas cancelar pedido #1234?" | **Explícita, repetida y verbal** |

Objetivo: reducir la fricción sin sacrificar la seguridad.

**4. Prevenir es mejor que corregir:** en voz, corregir cuesta más que en una GUI porque la interacción es **secuencial**.
- Mal: entrada abierta ("¿Cuál es tu dirección?"), con respuestas variables y difíciles de validar.
- Bien: **restringir la entrada** ("¿En qué distrito te encuentras?").
- Tres estrategias: **defaults inteligentes** ("Enviando a Jr. Las Flores 123 [tu última dirección]"), **validación en tiempo real** ("Máximo 10 pizzas por pedido online"; ante "quiero 50 pizzas", avisar del límite y ofrecer un asesor) y **aclaración proactiva** ("¿Tamaño personal, mediana o familiar?").

**5. Memoria conversacional:**

| Tipo | Alcance | Ejemplo |
|---|---|---|
| Inmediata | 1 a 5 turnos | U: "Cancela eso" → "¿Cancelo tu pizza mediana de pepperoni?" |
| De sesión | Toda la conversación actual | U: "Los mismos de la anterior" |
| Persistente | Entre sesiones, cumpliendo el GDPR | "¡Hola María! ¿Lo de siempre?" |

Más memoria implica más costo. El GDPR exige poder borrar los datos y ser transparente.

**6. Multimodalidad inteligente:** la **voz** sirve para la entrada rápida y manos libres; lo **visual**, para información densa y selección múltiple. Patrones: voz + pantalla (Alexa Show, Google Hub: "Estas son las 3 más populares" mientras muestra fotos, y U: "La del medio"), voz → app móvil ("Te envié el recibo a tu app") y app → voz (cambio a voz cuando la tarea se complica). GPT-4o y Gemini son nativamente multimodales.

> Cierre de la Sesión 1: **"La IA generativa no reemplaza el diseño conversacional, sino que lo potencia."**

### 4.2 Lista B en detalle (semana 11 y Tarea 11)

- **Reconocer la intención** **[complemento: la diapositiva no lo desarrolla]**: identificar qué quiere el usuario aunque lo diga de muchas formas. Es el trabajo del NLU (intent + slots) o del LLM.
- **Aprovechar el contexto:** tres tipos.
  - **Físico:** ¿dónde está?, ¿qué está haciendo?
  - **Conversacional:** ¿de qué estaba hablando?, ¿seguimos con lo mismo o cambió el tema?
  - **Emocional:** ¿cuál es su estado de ánimo?, ¿hay un problema que el asistente pueda resolver en ese momento?
- **Cooperar y responder:** saber más del interlocutor y construir confianza, una "relación". Tres formas de responder:
  1. Si la pregunta es vaga, pedir más detalles.
  2. Si la respuesta es "no", sugerir una alternativa.
  3. Dar más de lo esperado, sin soltar cada dato que se tenga.
- **Divulgación progresiva:** mantener el foco de atención y reducir el desorden, la confusión y la carga cognitiva, presentando solo lo mínimo para la tarea. Ejemplo: "Max, ¿qué puedes hacer por mí?" → "Puedo programar alarmas. También puedo establecer recordatorios. ¿Quieres escuchar algunas cosas más que puedo hacer?"
- **Variedad:** "los humanos son quizás la única especie con el concepto de aburrimiento". Responder siempre "estoy bien" aburre; mejor alternar respuestas y conectarlas con el contexto ("estoy feliz porque disfrutaste tu viaje a Arequipa").
- **Tomar turnos** **[complemento]**: dejar claro quién habla. Respuestas cortas, terminar con una pregunta concreta que ceda el turno, permitir el barge-in y no monopolizar.

---

## 5. Personalidad del asistente (semana 11 y Tarea 11)

- **Por qué importa:** los humanos proyectamos una personalidad en lo que interactúa con nosotros para "leerlo" (es instinto de supervivencia). Ante una voz desconocida por teléfono armamos una persona: primero el género, luego la edad, la altura y el peso. Lo mismo pasa con un asistente.
- **Modelo Big Five (OCEAN):** apertura, escrupulosidad, extroversión, amabilidad y neuroticismo (Openness, Conscientiousness, Extraversion, Agreeableness, Neuroticism).
- **Guía de voz documentada:** nivel de humor, reacciones empáticas y estilo visual. Mantiene la coherencia entre desarrolladores y versiones.
- **Dónde se nota más:** en el **saludo**, que debe diseñarse con cuidado para mostrar los valores y rasgos buscados.
- **Tarea 11:** seis rasgos graduables de 0 a 10 dentro del prompt: amabilidad, formalidad, humor, entusiasmo, empatía y paciencia. La segunda parte pide una personalidad **adaptativa**, que cambie según cómo se expresa el usuario y su situación (por ejemplo, una emergencia médica frente a una cita de rutina, o una matrícula con poco tiempo frente a orientación lúdica).
  - Relación aproximada con OCEAN **[complemento]**: amabilidad y empatía con *Agreeableness*; entusiasmo y humor con *Extraversion*; formalidad con *Conscientiousness*; paciencia con un neuroticismo bajo.
- **Quejas con empatía:** al detectar frustración, hablar **más lento**, usar palabras empáticas y ofrecer **soluciones concretas**. Evitar las excusas corporativas y enfocarse en la reparación ("Lamento que tu pizza haya llegado fría. Te envío una nueva sin cargo o reembolso completo. Tu ticket es C789."). Agregar un cupón y la opción de hablar con un humano si siguen los insultos. Medir el **NPS** después ("del 0 al 10, ¿qué tan probable es que recomiendes…?").
  - Cálculo del NPS **[complemento]**: % de promotores (9–10) menos % de detractores (0–6).

### 5.1 OCEAN, definiciones (semana 11, diapositiva 18)

| Rasgo | Qué mide |
|---|---|
| **Openness** (apertura) | qué tan dispuesta está la persona a probar cosas nuevas |
| **Conscientiousness** (escrupulosidad) | deseo de ser cuidadoso y diligente |
| **Extroversion** (extroversión) | qué tan enérgica y sociable es |
| **Agreeableness** (amabilidad) | cómo interactúa con los demás |
| **Neuroticism** (neuroticismo) | qué tan probable es que experimente emociones negativas |

### 5.2 Tono de voz: *Equalization Model* (modelo de ecualización, diapositiva 20)

Cuatro dimensiones, cada una graduada en 7 niveles. Los dos extremos aparecen en rojo (indeseables). En negrita, el nivel marcado en la diapositiva.

1. **Willingness** (disposición): severe (severo) · serious (serio) · **cautious (prudente)** · moderate (moderado) · friendly (amigable) · funny (gracioso) · inappropriate (inapropiado).
2. **Style** (estilo): rigid (rígido) · formal (formal) · **polite (cortés)** · moderate · relaxed (relajado) · casual (informal) · inattentive (descuidado).
3. **Manner** (modales): brazen (descarado) · irreverent (irreverente) · thoughtless (desconsiderado) · moderate · **considerate (considerado)** · respectful (respetuoso) · servile (servil).
4. **Mood** (ánimo): apathetic (apático) · cold (frío) · indifferent (indiferente) · moderate · **cheerful (alegre)** · enthusiastic (entusiasta) · ecstatic (eufórico).

### 5.3 Qué pide la Tarea 11

- **Tarea 01:** un diálogo de 4 o 5 frases con **3 personalidades distintas**, y elegir el prompt que define la personalidad más marcada.
- **Tarea 02:** que la personalidad cambie según el usuario y su situación, en tres escenarios:
  1. Qué cursos estudiar para aprender una habilidad (backend o front end), de manera amena y lúdica.
  2. En qué cursos matricularse (prerrequisitos y cupo), con apremio de tiempo.
  3. Asistencia médica: en una cita de rutina y en una llamada de emergencia.

---

## 6. Arquitecturas, RAG y herramientas (semana 11)

### 6.1 RAG (Retrieval Augmented Generation)

**Definición:** agrega información externa al contexto del LLM en tiempo real, para que responda con hechos y alucine menos.

```
INDEXACIÓN (offline):   documentos → fragmentar (chunks) → embeddings → base de datos vectorial
CONSULTA (en vivo):     pregunta → embedding → recuperar los k fragmentos más similares
                        → ordenarlos e insertarlos en el prompt con instrucciones → el LLM genera → TTS
```

**Por qué es clave en VUI empresariales:** actualiza el conocimiento **sin reentrenar**, permite **citar fuentes** (confianza y precisión) y resuelve consultas propias de la empresa. Ejemplo: política de devoluciones → fragmentos del manual.

> Pregunta típica: *¿RAG y fine-tuning son lo mismo?* No. RAG **no cambia los pesos** del modelo; inyecta contexto en cada consulta. **[complemento]**

### 6.2 Caso Pizza Express

- **Arquitectura:** Whisper (ASR) → **intent router** → dialog manager para las órdenes simples; las consultas abiertas van a **GPT-4 con RAG sobre el menú**.
- **Resultados:** la orden baja de **4 minutos a 90 segundos**, **95 %** de comprensión, **78 %** de éxito sin intervención humana y **30 %** de ahorro operativo.
- **Claves:** entrenar el RAG con FAQs reales, revisar logs continuamente para ajustar el router y usar un TTS con voz local (conexión cultural).

### 6.3 Plataformas

- **Voiceflow:** lidera el diseño visual. Bloques **Speak, Capture, If, API y AI**; conecta con GPT-4 o Claude sin código, permite subir documentos para RAG y probar los flujos en el canvas.
- **Alternativas:** **Botpress** (open source), **Dialogflow CX** (empresarial), **Amazon Lex V2** (Alexa). Se elige según el **control, el presupuesto y el canal de despliegue**.

### 6.4 Testing conversacional real

- Evaluar con usuarios reales **en un entorno ruidoso**.
- **Métricas:** tasa de éxito de la tarea, tiempo promedio, **turnos por diálogo** y satisfacción después de la llamada.
- **Test A/B** de las frases de confirmación.
- **Logs de fallos categorizados por tipo: ASR, NLU o lógica**, y priorizados.

Esto conecta con el Lab13: la tasa de éxito y el tiempo son las mismas métricas de efectividad y eficiencia.

---

## 7. Framework de Wharton: ¿deberías usar un chatbot? (semana 11 y Tarea 11)

Paper: *Reimagining Customer Service Journeys with LLMs: A Framework for Chatbot Design and Workflow Integration*. La pregunta previa a todo: **antes de optimizar tu chatbot, ¿seguro que deberías usar uno?** La Tarea 11 lo llama *The Wharton Blueprint for Effective AI Chatbots*.

| Situación | Quién atiende | Cuándo | Ejemplos | Cómo funciona |
|---|---|---|---|---|
| **1** | Chatbot de IA solo | Alto volumen, tareas repetitivas, **bajo riesgo** (viajes, retail, logística, hostelería) | Facturación, equipaje, vuelos, estado de reembolsos, seguimiento de pedidos | La IA opera sola, con **auditorías humanas ocasionales** |
| **2** | IA con **ligera supervisión humana** | Historiales médicos, informes financieros, e-commerce, banca en línea, atención gubernamental | La IA prepara el informe inicial de imágenes y el radiólogo lo aprueba; chat de pedidos con humanos para lo complejo; soporte de TI que deriva lo no resuelto | La IA redacta o gestiona; el humano revisa **antes de enviar** o supervisa en tiempo real |
| **3** | **Humanos con la IA como asistente** | Consultas médicas, asesoría financiera, call centers complejos, seguros, revisión legal, disputas | La IA detecta en vivo un error de la enfermera sobre el copago; vigila el cumplimiento de las políticas de inversión; sugiere indemnizaciones y el perito decide | La IA **monitoriza en tiempo real y sugiere**; el humano tiene la decisión final |
| **4** | **Solo humanos** | Legal, regulación estricta, donde la precisión es fundamental | Enfermeras que responden preguntas preoperatorias; bufetes de abogados | Los humanos atienden todo; la IA **revisa después** para encontrar errores y tendencias, sin intervenir en tiempo real |

**Regla para recordarlo:** cuanto más riesgo y regulación, más humano. La IA pasa de *hacer* (1) a *hacer con revisión* (2), a *sugerir* (3) y a *auditar después* (4).

---

## 8. Ética, privacidad y futuro de la VUI (semana 11)

**Checklist de diseño ético:**
1. **Transparencia y consentimiento:** ¿el usuario sabe que habla con una IA?, ¿puede borrar sus grabaciones?, ¿hay un **indicador visual** de micrófono activo?, ¿se evita recolectar datos sensibles sin consentimiento? Consentimiento **granular** y retención de datos **mínima**.
2. **Auditoría de sesgos:** ¿se audita el sesgo del ASR por **género o acento**? Documentarlo en una política de privacidad clara.
3. **La voz es biométrica:** puede revelar emociones, estado de salud y origen. Riesgos: *voiceprint* sin consentimiento, micrófonos siempre activos, filtración de conversaciones ambientales.
4. **Mitigación:** cifrar el audio en tránsito y en reposo, indicador de grabación, opt-out de almacenamiento, logs anónimos, auditoría de sesgos, cumplir **GDPR/CCPA** y la **Ley 29733** (protección de datos personales en Perú).

**Tendencias 2025–2027:** VUI **ambientales proactivas** (ayudan sin que se les pida: "te estás vistiendo, afuera hace X grados"), **inteligencia emocional** (detectan frustración, urgencia o satisfacción en el tono) y **conversaciones continuas** (sin wake word; saben cuándo les hablas a ellas y cuándo a otra persona).

**Desafíos pendientes:** el **problema del cocktail party** (separar varias voces y el ruido), la comprensión de conversaciones largas (recordar detalles después de 30 min), los matices culturales (humor e ironía locales), la confianza (verificar sin degradar la UX) y una regulación más lenta que la tecnología.

---

## 9. Introducción a la evaluación (Lección 12)

### 9.1 Por qué, qué, dónde y cuándo

| | Respuesta del curso |
|---|---|
| **Por qué** | Para verificar que se cumplen los requisitos y que los usuarios pueden usar el producto y les gusta |
| **Qué** | Un modelo conceptual, los primeros prototipos y luego prototipos más completos |
| **Dónde** | En entornos naturales y de laboratorio |
| **Cuándo** | A lo largo de todo el diseño. Los productos terminados también se evalúan, para informar productos nuevos |

> **Tognazzini:** "El diseño iterativo, con su ciclo repetitivo de diseño y pruebas, es la única metodología validada que existe que producirá consistentemente resultados exitosos. Si no tiene pruebas de usuario como parte integral de su proceso de diseño, va a tirar cubos de dinero por el desagüe."

### 9.2 Tres tipos de evaluación

| | **Controlada con usuarios** | **Natural con usuarios** | **Sin usuarios** |
|---|---|---|---|
| Ejemplos | Pruebas de usabilidad, experimentos en laboratorio, *living labs* | Estudios de campo, estudios "en la naturaleza" (*in the wild*), comunidades en línea, lugares públicos | Inspecciones, heurísticas (Nielsen, Tahir), recorridos guiados, análisis de datos registrados, modelos (Fitts, Hick) |
| Control | Alto | Poco o ninguno | No aplica (juicio de expertos) |
| Sirve para | Verificar características concretas del diseño | Ver cómo se usa de verdad, encontrar oportunidades para tecnologías nuevas, levantar requisitos, introducir tecnología en contextos nuevos | Predecir y modelar el comportamiento, encontrar problemas de usabilidad |
| A favor | Medición precisa | Buena **validez ecológica** | **Costo bajo** |
| En contra | Ambiente artificial | **Caro y difícil de conducir** | **Puede pasar por alto problemas impredecibles y aspectos sutiles de la UX** |

- **Métodos en entornos naturales:** observación y registro; estudios en la naturaleza; ambientes virtuales y reales.
- **Laboratorio de usabilidad:** ambiente controlado que combina experimentos, observación, entrevistas y cuestionarios.
- **Living labs:** sirven para evaluar el uso cotidiano, algo demasiado difícil de hacer en un laboratorio de usabilidad. Ejemplos: **Aware Home** (casa con una red de sensores y grabación de audio y video) y los **MIT Living Labs** (gestión de datos personales o "small data", datos del campus y datos externos; su objetivo es establecer políticas de privacidad y sistemas que las implementen).
- **Ley de Fitts:** modela la velocidad y la precisión al **apuntar** a un objetivo. **Ley de Hick:** el tiempo de decisión **crece logarítmicamente** con el número de opciones.
  - Fórmula de Hick **[complemento]**: T = b · log₂(n + 1).
  - Hick explica por qué funciona la progressive disclosure.

**Campo y usabilidad se complementan (ciclo):** estudio de campo (ideas iniciales, retroalimentación temprana) → cambios → test de usabilidad (verificar características concretas) → estudio de campo (uso en ambiente natural) → cambios…

**Evaluaciones oportunistas:** al inicio del diseño, informales y baratas. Ayudan a decidir si una idea se modifica o se abandona.

### 9.3 Métodos frente a entornos

| Método | Controlado | Natural | Sin usuarios |
|---|:-:|:-:|:-:|
| Observación | x | x | |
| Consulta a usuarios | x | x | |
| Consulta a expertos | | x | x |
| Pruebas | x | | |
| Modelamiento | | | x |

### 9.4 Casos de estudio

- **Juego inmersivo colaborativo:** se usaron **mediciones fisiológicas**. Los jugadores estaban **más comprometidos jugando contra otra persona que contra la computadora**. Hubo un cuestionario de satisfacción con escala de 5 puntos y 10 jugadores (aburrida, desafiante, fácil, atractiva, emocionante, frustrante, divertida). Una **media alta** indica una identificación fuerte con ese estado. Una **desviación estándar baja** indica poca variación entre los participantes; una alta, mucha.
  - ¿Qué configuración se usó? Un experimento **controlado** de laboratorio.
  - ¿Cuánto control hubo? Alto.
  - ¿Qué se registró y cuándo? Señales fisiológicas durante el juego y el cuestionario después.
  - ¿Qué precauciones tomaron? **[sugerido]** Medir una línea base fisiológica, mantener las mismas condiciones en las dos versiones (contra persona y contra computadora), contrabalancear el orden y pedir consentimiento.
  - **Qué señal midieron:** GSR (*Galvanic Skin Response*, respuesta galvánica de la piel: su conductancia cambia con la sudoración e indica activación emocional **[complemento]**). Estudio de Mandryk e Inkpen (2004).
  - **Lo que muestran las gráficas** (diapositivas 21 a 24):
    1. GSR contra un amigo frente a contra la computadora: mayor contra el amigo en **9 de 10** participantes (la excepción es el 6).
    2. Al marcar un gol (participante 2): contra el amigo sube de golpe (≈0.8 → ≈1.55) y luego baja; contra la computadora casi no cambia.
    3. Durante una pelea del juego (participante 9): contra el amigo sube (≈2.27 → ≈2.5); contra la computadora queda plana (≈2.3).
    4. *Fun and GSR* (diversión y GSR normalizadas por participante): en general suben juntas.
- **Esquiadores (e-skiing):** estudio *in the wild*.
  - **Qué se registra** (Jambon y colegas, CHI 2009): casco con **acelerómetro y minicámara** para evaluar el desempeño, y un **smartphone** que da retroalimentación al esquiador con visualizaciones.
  - **Componentes del sistema:**
    1. En el esquiador: smartphone, Trident, GPS y cámara de video (Bluetooth).
    2. Portátiles: CEA (Trident y GPS) y MultiCom (video).
    3. Red celular y puerta de enlace a internet (EDGE, UMTS).
    4. Plataforma SMS y servidor de información.
  - **Puntos de recolección de datos:** videos, trazas GPS, registros de SMS y registros de descargas.
- **Crowdsourcing:** experimentos por internet rápidos y baratos (ClickWorker, Prolific).
- **Lo que enseñan los casos:** cómo observar en entornos naturales, que *in the wild* aparecen hallazgos inesperados, que objetivos de UX como el desafío o el compromiso necesitan técnicas propias de recolección y análisis, y que el crowdsourcing abarata.

### 9.5 Marco DECIDE

| Letra | Paso | Qué implica |
|---|---|---|
| **D** | *Determine*: determinar los objetivos | Objetivos de alto nivel, quién los necesita y por qué. **Los objetivos influyen en los métodos.** Ejemplos: mejor metáfora, ¿se cumplen los requisitos?, consistencia, impacto en prácticas de trabajo, mejorar un producto existente |
| **E** | *Explore*: explorar las preguntas | Bajar el objetivo a subpreguntas. Ejemplo: ¿por qué prefieren boletos de avión físicos? → ¿qué actitud tienen ante los electrónicos?, ¿les preocupa la seguridad?, ¿la interfaz es pobre? |
| **C** | *Choose*: escoger los métodos | El método define cómo se recolectan, analizan y presentan los datos. Un estudio de campo usa observación y entrevistas en el ambiente natural, sin pruebas controladas, y da **datos cualitativos** |
| **I** | *Identify*: identificar problemas prácticos | Seleccionar usuarios y evaluadores, equipamiento, presupuesto y cronograma |
| **D** | *Decide*: decidir cómo tratar la ética | **Consentimiento informado.** Derechos del participante: conocer los objetivos, saber qué pasará con los resultados, privacidad, **abandonar cuando quiera** y trato amable |
| **E** | *Evaluate*: evaluar, interpretar y presentar | Confiabilidad, validez, sesgos, alcance y validez ecológica (ver 9.6) |

Sobre la **D**: el formulario de consentimiento, el proceso de evaluación, el análisis y el almacenamiento de los datos suelen aprobarlos una alta autoridad institucional.

Ejercicio de clase, *Great Wall* de MultiTouch (pared multitáctil de 14 LCD de 46", más de 10 personas a la vez):
- Meta **[sugerido]**: verificar que varios usuarios a la vez pueden interactuar sin estorbarse.
- Preguntas **[sugerido]**: ¿el sistema atribuye bien cada gesto a cada persona?, ¿qué pasa si dos personas tocan el mismo objeto?, ¿los transeúntes descubren solos que es táctil?, ¿cuánto tiempo se quedan?

### 9.6 Interpretar los datos

| Concepto | Pregunta | Ejemplo para no confundirse |
|---|---|---|
| **Confiabilidad** (fiabilidad) | ¿El método da los mismos resultados en otra ocasión? ¿El estudio se puede replicar? | El mismo cuestionario dos veces da puntajes muy distintos: poco confiable |
| **Validez** | ¿Mide lo que dice medir? | Medir "satisfacción" contando clics: poco válido |
| **Validez ecológica** | ¿El entorno de la evaluación distorsiona los resultados? | **Efecto Hawthorne**: las personas cambian su conducta porque saben que las observan |
| **Sesgos** | ¿El proceso distorsiona los resultados? | El moderador "ayuda" sin darse cuenta |
| **Alcance** | ¿Cuánto se pueden generalizar los resultados? | Probar solo con estudiantes de computación |

Una medición puede ser **confiable y no válida**: mide siempre lo mismo, pero mide otra cosa.

### 9.7 Los 11 pasos prácticos (cierre de la Lección 12)

1. Definir los objetivos
2. Elegir los métodos (combinarlos)
3. Identificar a los usuarios objetivo (demografía, competencia técnica)
4. Reclutar participantes diversos y definir el tamaño de la muestra
5. Diseñar tareas y escenarios realistas que cubran varias funciones
6. Hacer las pruebas de usabilidad: tasa de finalización, tiempo en la tarea, errores, satisfacción
7. Recoger comentarios con encuestas, entrevistas y grupos focales; priorizar por **impacto y frecuencia**
8. Pedir revisiones de expertos
9. Analizar patrones, fortalezas y debilidades
10. Preparar el informe con recomendaciones
11. Evaluar e iterar

Detalles de los pasos que trae la lección:
- Paso 4: el tamaño de la muestra depende de la escala de la aplicación y de los métodos.
- Paso 6: se monta un laboratorio de usabilidad o se usa una plataforma de prueba remota.
- Paso 7: con preguntas abiertas.
- Paso 10: el informe se comparte con desarrollo, gerencia y quienes toman decisiones.
- Paso 11: evaluaciones de seguimiento para medir el impacto de los cambios y detectar problemas nuevos.

**Idea central:** la evaluación y el diseño están muy integrados. En la evaluación se usan algunos de los mismos métodos que para levantar requisitos: observación, entrevistas y cuestionarios.

---

## 10. Medir la usabilidad: Lab13 y protocolo de prueba

### 10.1 Protocolo de una sesión con usuarios (materiales de la semana 12)

Cinco documentos, en este orden:
1. **Guía del moderador:** guion de bienvenida ("no se le está evaluando; si algo confunde, la falla es de la aplicación"), tareas y preguntas finales.
2. **Cuestionario demográfico:** todo opcional; permite segmentar los resultados.
3. **Consentimiento informado:** qué hará, cuánto dura, grabación opcional con casillas, participación voluntaria, confidencialidad.
4. **Guía para tomar notas:** inicio y fin de cada tarea, si la completó, cuántas ayudas pidió y las citas textuales.
5. **Agradecimiento / hoja informativa:** cierre y contacto.

**Ojo:** la lista de arriba sale de las versiones adaptadas (`.md`). Las **plantillas originales del docente** (PDF) dicen:
1. **Guía del moderador** (pruebas por videoconferencia; entrevista de unos 15 minutos):
   - Descripción de la sesión (2 min): consentimiento y cuestionario demográfico. "Recuerde que no se le está evaluando de ninguna manera".
   - Tareas (hasta 10 min): no enseñar a usar el material hasta el final; el participante trata al moderador como a un compañero de oficina.
   - Qué observar: con qué facilidad encontró datos y campos, problemas al ingresar, detalles insuficientes, campos omitidos, preguntas, y si encontró y leyó las instrucciones.
   - Cierre (5 a 15 min), con preguntas abiertas: dos cosas que le gustaron, dos por mejorar, tamaño de la letra, comparación con la última vez y qué ayuda necesitarían otros.
2. **Cuestionario demográfico:** edad, raza u origen étnico, género, limitaciones físicas, dificultades (aprender o recordar, vestirse, salir de casa, trabajar) y experiencia previa con el proceso.
3. **Consentimiento:** propósito; qué hará (responder preguntas, probar material, conversar); unos [20 minutos]; participación voluntaria (puede no participar, omitir o detenerse); confidencialidad; contactos; firma y fecha.
4. **Guía para tomar notas:** casillas de facilidad ("de inmediato, sin dudar", "buscó más de unos segundos", "pidió ayuda al moderador"), tipos de problemas al ingresar datos, instrucciones y si sabía corregir un error.
5. **Agradecimiento:** para qué se usará lo aprendido, "no será identificado en ningún documento" y contacto.

Esto es la "D" de DECIDE (ética) y la "I" (problemas prácticos) llevadas a documentos concretos.

### 10.2 Las tres dimensiones de la usabilidad que pide el Lab13

| Dimensión | Métrica | Cómo se calcula |
|---|---|---|
| **Efectividad** | Tasa de finalización y número de errores | Tasa = tareas completadas / intentos × 100, por participante y en total |
| **Eficiencia** | Tiempo en segundos para completar la tarea | Por participante y el promedio total |
| **Satisfacción** | ASQ después de cada tarea y PSSUQ al final | Promedios (ver 10.3 y 10.4) |

Preparación: cronómetro y grabación de pantalla. En Android hay que activar las opciones de desarrollador (tocar el **número de compilación** 5 a 7 veces) y luego "**Mostrar toques**" o "Ubicación del puntero", para ver las interacciones en la grabación. La app de prueba del lab es *Read Along*. Para el proyecto, dos grupos se evalúan mutuamente con **2 tareas no triviales**.

### 10.3 ASQ (After-Scenario Questionnaire, Lewis 1995)

- Se aplica **después de cada escenario o tarea**.
- Tiene **3 ítems** con escala de 7 puntos, donde 1 es "totalmente de acuerdo" y 7 "totalmente en desacuerdo". **Cuanto más bajo, mejor.**
  1. Satisfecho con la **facilidad** para completar la tarea.
  2. Satisfecho con el **tiempo** que tomó.
  3. Satisfecho con la **información de soporte** (ayuda, mensajes, documentación).
- **Puntaje:** el promedio de los 3 ítems. Si se salta uno, se promedian los que quedan.

### 10.4 PSSUQ v3 (Post-Study System Usability Questionnaire)

- Se aplica **al final**, cuando el participante ya hizo todas las tareas.
- Tiene **16 ítems** con escala Likert de 7 puntos más la opción **NA**. **Cuanto más bajo, mejor**: el rango va de 1 (mejor) a 7 (peor).

| Escala | Ítems | Qué mide | Referencia de Sauro y Lewis (2016), 21 estudios y 210 participantes |
|---|---|---|---|
| **SYSUSE** | 1–6 | Utilidad del sistema (fácil, sencillo, efectivo, cómodo, fácil de aprender, productivo) | **2.80** |
| **INFOQUAL** | 7–12 | Calidad de la información (mensajes de error, recuperación, claridad, encontrar información, organización) | **3.02** |
| **INTERQUAL** | 13–15 | Calidad de la interfaz (agradable, me gustó, tiene las funciones esperadas) | **2.49** |
| **General** | 1–16 | Satisfacción global (el ítem 16 solo cuenta aquí) | **2.82** |

> ⚠️ **Contradicción en el material:** el enunciado del Lab13 dice INTERQUAL = 13–15 (la versión 3 oficial) y el cuestionario PDF dice INTERQUAL = 13–16. En el examen, usa **13–15** y menciona la diferencia si te preguntan.

Ítem 11 (INFOQUAL): "La información fue efectiva para ayudarme a completar las tareas y escenarios".

- **NA:** se descarta del promedio de ese participante.
- **Puntaje final del estudio:** el promedio de los participantes, para cada métrica.
- Una media general cercana a 2.82 es el promedio; un 1.98 está "por encima del promedio" y un 2.6 se ha calificado como "bueno". Lo más sólido es comparar con referencias de la industria o con versiones anteriores del mismo sistema.

**Ejemplo resuelto** (un participante):

```
Ítems 1-6   (SYSUSE):    2 2 1 2 3 2   → 12/6  = 2.00   (< 2.80 ✓)
Ítems 7-12  (INFOQUAL):  3 4 2 3 2 2   → 16/6  = 2.67   (< 3.02 ✓)
Ítems 13-15 (INTERQUAL): 2 1 2         →  5/3  = 1.67   (< 2.49 ✓)
Ítem 16:                 2
GENERAL: (12+16+5+2)/16 = 35/16 = 2.19                  (< 2.82 ✓, mejor que el promedio)

Si el ítem 14 fuera NA:  INTERQUAL = (2+2)/2 = 2.00 ;  GENERAL = 34/15 = 2.27
ASQ de una tarea con respuestas 2, 3, 1 → 6/3 = 2.00 ; si omite la 3.ª → (2+3)/2 = 2.50
```

**Ejemplo de efectividad y eficiencia:** 5 participantes y 4 completan la T1, así que la tasa de finalización es 4/5 = **80 %**. Con tiempos de 45, 60, 38 y 52 s, la eficiencia promedio es 195/4 = **48.75 s**. Conviene aclarar que el tiempo promedio se calcula solo sobre quienes completaron.

> ⚠️ **Trampa:** en ASQ y PSSUQ **más bajo es mejor**. En el SUS es al revés (0 a 100, más alto es mejor). **[complemento]**

### 10.5 Estructura del informe (Lab13, también para el proyecto)

1. Resumen ejecutivo
2. Tiempo y éxito por tarea (con una discusión de **qué tan confiables** son los resultados)
3. Satisfacción: cuestionario usado, **fórmulas**, **mínimo y máximo teóricos**, resultados por tarea y fórmula de la satisfacción general
4. Resultados cuantitativos (efectividad, finalización, errores, eficiencia)
5. Resultados cualitativos
6. Número de participantes, cómo se seleccionaron y sus perfiles
7. Conclusiones y recomendaciones **concretas**

---

## 11. Evaluación UX con IA (semana 13)

### 11.1 Tres métodos que se combinan

| Método | Sirve para |
|---|---|
| **Inspección** | Transparencia algorítmica |
| **Simulación con IA** | Consistencia visual |
| **Pruebas con usuarios** | Impacto emocional |

Juntos forman el **enfoque híbrido: automatización + experto humano**, que garantiza el cumplimiento normativo (salud, finanzas), acelera los ciclos y reduce los sesgos. Son "capas de una misma infraestructura de calidad".

### 11.2 Proceso híbrido de evaluación (IA + humano)

1. **Pre-filtrado con IA:** plugins como UIGenie o ChatGPT-Vision detectan las violaciones iniciales. La diapositiva dice "90 min".
2. **Revisión humana** (la diapositiva dice "10 min"): el experto **descarta falsos positivos** y aporta los matices culturales y emocionales.
3. **Recálculo de la severidad** con una fórmula ponderada por **impacto, frecuencia, riesgo de dominio (cuánto daño puede causar un error según el área de la app: pesa más en una app médica que en un juego; interpretación nuestra, el PDF de la semana 13 lo nombra en p. 5 pero no lo define) y confianza del modelo**.

### 11.3 Métodos de evaluación con IA

| Método | Cómo funciona |
|---|---|
| **Perfiles sintéticos** con datos de analytics | La IA genera perfiles a partir de datos reales de Microsoft Clarity o Hotjar, **en lugar de personas escritas a mano** |
| **Simulación de caminos cognitivos** con un LLM | Un LLM alimentado con datos de esas herramientas **simula la navegación y la toma de decisiones** del usuario |
| **Carga mental** en Miro | La IA calcula la carga mental (**NASA-TLX**) relacionando pantallas y objetivos |

### 11.4 Visibilidad de la interacción con IA (qué revisar en una interfaz con LLM)

| Pregunta | Ejemplos de solución |
|---|---|
| **¿El usuario nota que puede actuar con la IA?** | Indicador de escritura, botón "Regenerar" |
| **¿Entiende las respuestas ambiguas del LLM?** | Citar la fuente, opciones de aclaración |
| **¿Reconoce si el objetivo se logró solo en parte?** | Estado de progreso, resultados parciales |

Hay que verificar la visibilidad de las funciones invisibles, como el autocompletado.

### 11.5 Otras prácticas

- **Nielsen 2024, tendencias UX + IA.** Tres grupos: estados y modelos predictivos, sistemas y adaptabilidad, asistencia y recuperación inteligente. Incluyen estados predictivos (anticipar necesidades), sugerencias contextuales (ayuda proactiva), **deshacer con IA** (poder revertir acciones automatizadas), revelación progresiva con IA, consistencia de los sistemas de diseño, modelos mentales multiplataforma, UI adaptable, recuperación guiada por un LLM, **guardrails predictivos** y ayuda interactiva tipo Copilot. Aplicaciones: chatbots, AR/VR y apps móviles.
- **Ética en experiencias de IA:**
  - Confianza y transparencia: **revelar que se interactúa con una IA** y verificar la identidad del modelo.
  - Previsibilidad y control: consistencia, "semilla de consistencia" y modo silencio para las interrupciones.
  - Privacidad y gestión: opt-out claros, sin pop-ups agresivos.
- **Sesión asíncrona con stakeholders:** (1) grabar el recorrido → (2) comentarios en **Loom** → (3) moderación con IA → (4) votación en **Slack**. Suma perspectivas multidisciplinarias, acelera el consenso y reduce costos y riesgos logísticos.
- **Accesibilidad híbrida:** (1) automatización con **axe-core** (librería de código abierto que revisa automáticamente una página contra las pautas de accesibilidad WCAG; detecta solo una parte de los problemas), que detecta **cerca del 40 %** de los problemas comunes de forma rápida; (2) validación experta con **NVDA** (lector de pantalla gratuito para Windows: lee la interfaz en voz alta; sirve para probar la accesibilidad a mano) (orden de foco, control por voz, navegación por *switch*), una revisión humana profunda para los elementos dinámicos; (3) asistencia con IA para auditar el contenido (texto alternativo) y el cumplimiento de **WCAG 2.2 (Web Content Accessibility Guidelines: pautas de accesibilidad web del W3C —World Wide Web Consortium, el consorcio internacional que define los estándares de la web—, con niveles de conformidad A, AA y AAA) y la EAA** (Ley Europea de Accesibilidad).
- **Auditoría del sistema de diseño:** exportar desde Figma (API) → análisis con un LLM frente a **Material Design 3** → resultados (tipo de violación, ID del componente, severidad, código de corrección con tokens) → integración con Storybook / Chromatic / Zeroheight. Permite auditar a escala.
- **Flujo de trabajo en 4 fases:**
  - Planificación: Notion AI genera el plan a partir del PRD, con objetivos y métricas.
  - Ejecución: Figma con los plugins Clarity y Stark (escaneo heurístico y accesibilidad), BrowserStack (más de 3,000 dispositivos reales), ChatGPT-Vision (analiza capturas).
  - Análisis: Miro AI agrupa los hallazgos; Airtable sugiere la severidad.
  - Reporte: Gamma arma la presentación; Jira genera los tickets con los fixes priorizados.
- **Flujo de 5 días:**
  - Día 1: preparación (cargar el prototipo en Maze, pre-escaneo con IA).
  - Días 2 y 3: evaluación de expertos.
  - Día 4: consenso (debate de la severidad, resumen con Otter.ai).
  - Día 5: reporte y acción (1 h con stakeholders, registrar los fixes en Linear).
  - Permite trabajar distribuido entre zonas horarias sin perder contexto.
- **Heurísticas + prompt engineering para la transparencia:** obligar a citar la **[fuente]** en las afirmaciones factuales, advertir de posibles errores y ofrecer el botón **Regenerar** para dar control. Resultado: **35 % menos alucinaciones reportadas**.

### 11.6 Ley de Fitts adaptada a nuevas modalidades

**T = a + b · log₂(D/W + 1)**

T es el tiempo de movimiento, D la distancia al objetivo, W su ancho y *a* y *b* constantes empíricas. La fórmula sigue vigente; lo que cambia es **qué significan D y W** en cada modalidad:

| Modalidad | D (distancia efectiva) | W (ancho efectivo) |
|---|---|---|
| Táctil | Distancia en píxeles al objetivo | Tamaño físico del objetivo táctil |
| Swipe (gestos) | Amplitud del gesto | Tolerancia del área y la dirección del gesto |
| **Voz** | **Distancia semántica entre comandos** | **Claridad y distinción fonética del comando** |
| AR (ocular) | Amplitud de la sacada ocular | Ángulo visual del objetivo virtual |
| BCI (cerebral) | Separación entre patrones de señal | Claridad y estabilidad de la señal cerebral |

**Consecuencias de diseño:**
- En voz, dos comandos que suenan parecido equivalen a un W pequeño: más errores y más tiempo. Conviene elegir comandos fonéticamente distintos.
- **HMI vehicular:** lo que importa es la seguridad, la eficiencia y menos distracción. Se usan mapas de calor de atención simulados con IA, **agrandamiento contextual** de los botones según la velocidad (> 30 km/h; W máximo de 10 cm) y **disparo por voz** manos libres, para que la vista se aparte menos tiempo de la carretera.
  - Datos de la diapositiva 12: **D** es la distancia ojo-pantalla; **W** "se maximiza con 10 cm" (velocidad > 30 km/h).
  - Análisis predictivo con IA (*Attention Insight*): simula **1,000 mapas de calor en 30 s** y detecta violaciones y puntos críticos **antes de implementar**.
- **Caso AR:** el botón "Guardar ubicación" era demasiado pequeño en la visión periférica (se detectó con Reality Composer Pro y una simulación de *eye-tracking*). Aplicando Fitts se reemplazó el toque por un **comando de voz** ("Save this spot"), con un ángulo mínimo de 2° a 2 m. El tiempo **bajó 1.2 s** y la carga cognitiva pasó de alta a baja.

### 11.7 Riesgos, futuro y rol humano

- **Riesgos:**
  - **Auditoría obligatoria**, porque hay una falsa sensación de completitud.
  - **Dependencia excesiva**: anula el pensamiento crítico de los juniors.
  - **Completitud**: la IA ignora matices culturales.
  - **Sesgo en los datos de entrenamiento**: puede omitir a los usuarios marginados.
  - **Propiedad intelectual**: los fixes sugeridos pueden plagiar datos de entrenamiento.
  - **Auditar la diversidad de las personas sintéticas** es obligatorio.
- **Futuro:** heurísticas neuromórficas (estándares para BCI), generación masiva (1,000 variantes de UI en minutos), monitoreo continuo por agentes (24/7, métricas en tiempo real) y un **rol humano de supervisión ética y aprobación de los lanzamientos**.
- **Mensaje final, "de saber a curar":** la **IA** aporta velocidad, escala, análisis de datos masivos y detección rápida de patrones. El **humano** es el curador experto: profundidad, juicio ético, empatía, contexto profundo e innovación. "La mejor inspección combina la escala algorítmica y la sabiduría humana."

---

## 12. Evaluación automatizada de sitios web (Tarea Lec 14)

| Herramienta | Qué evalúa |
|---|---|
| **Lighthouse** (Chrome DevTools) | Performance, Accessibility, Best Practices (puntajes) |
| **WAVE** (WebAIM) | Contraste de color, etiquetas ARIA, errores de estructura |
| **Axe DevTools** | Escaneo completo de accesibilidad |
| **Cross-browser** | Diferencias de diseño o funcionamiento entre navegadores y móviles |

**Entregable:** 3 problemas críticos → cada uno relacionado con un **principio de UX** (por ejemplo, "violación del principio de visibilidad en el menú móvil") → una solución concreta (más contraste, texto más grande, imágenes optimizadas).

Conexión con la semana 13: lo automático detecta aproximadamente el 40 %, así que **no basta** sin validación experta (NVDA, teclado).

---

## 13. PC4: requerimientos comunes del proyecto (para conectar con la teoría)

Interfaces de voz, LLM con **capa de abstracción** para cambiar de proveedor, **PWA**, **personalización continua** (perfil persistente: preferencias, ritmo, errores, emociones), **multiusuario** (salas, colaboración) y **diseño emocional de Norman** (niveles **visceral, conductual y reflexivo**, con micro-interacciones, tono del asistente y retroalimentación afectiva). Se entrega con README, **diagrama C4**, guía de instalación, datos simulados y una licencia open source (MIT, Apache 2.0 o GPL-3.0).

Cómo se relaciona con la teoría:
- La capa de abstracción del LLM es la base de una arquitectura híbrida.
- La personalización continua es memoria persistente, que exige GDPR y Ley 29733.
- El tono del asistente es el principio de personalidad.

---

## 14. Conexiones entre semanas (útiles para preguntas de desarrollo)

| Idea | Dónde aparece |
|---|---|
| **Progressive disclosure** | Principio VUI (semanas 10 y 11), `main()` del Lab10, "revelación progresiva con IA" (Nielsen 2024, semana 13) y ley de Hick (L12) |
| **Ley de Fitts** | Modelos sin usuarios (L12); adaptada a voz, AR, BCI y vehículos (semana 13) |
| **Prevenir errores** | Principio 4 (semana 10), `validate_order_input` (Lab10), ítems 7–8 del PSSUQ (mensajes de error, recuperación), guardrails predictivos (Nielsen 2024) |
| **Riesgo como variable de decisión** | Confirmaciones (semana 10), Wharton (semana 11), router híbrido para lo crítico (semanas 10 y 11), severidad por riesgo de dominio (semana 13) |
| **Combinar lo automático con lo humano** | Arquitectura híbrida, Wharton 2 y 3, proceso híbrido de evaluación, accesibilidad axe + NVDA, "de saber a curar" |
| **Memoria y privacidad** | Memoria inmediata, de sesión y persistente; GDPR; Ley 29733; sqlite3 del Lab10; historial recortado (Lab12); MIT Living Labs (privacidad del "small data") |
| **Consentimiento** | Checklist ético de la VUI, la "D" ética de DECIDE, plantilla de consentimiento (semana 12), revelar que es una IA (semana 13) |
| **Métricas de tarea** | Testing conversacional (éxito, tiempo, turnos; semana 11) = efectividad y eficiencia del Lab13 |
| **Alucinaciones** | Limitación del LLM puro (semana 10), RAG para responder con hechos (semana 11), citar la [fuente] y "Regenerar" (−35 %, semana 13), "nunca inventar productos" (Lab10) |
| **Personalidad** | Principio 1, Big Five y guía de voz (semana 11), rasgos de 0 a 10 (Tarea 11), system prompt (labs) |

---

## 15. Trampas frecuentes

1. **Dos listas de seis principios** (sección 4). No las mezcles.
2. **DM y NLG se fusionan** con un LLM. El LLM puede reemplazar NLU, DM y NLG, pero separarlos da **más control y menor costo**.
3. El **wake word** se detecta **localmente**, por privacidad y consumo.
4. Los **700 ms** se cuentan **hasta el primer audio**, no hasta que termina la respuesta.
5. Una **confirmación implícita** sigue siendo una confirmación: se repite el dato sin preguntar.
6. La **progressive disclosure** no oculta funciones: hay que **permitir interrupciones y ofrecer una salida**.
7. **RAG no reentrena** el modelo.
8. En la tabla de métodos, la **consulta a expertos** no está en el entorno controlado y las **pruebas** solo están ahí.
9. **Confiabilidad** (¿se repite?) no es lo mismo que **validez** (¿mide lo que dice?). **Hawthorne** es un problema de **validez ecológica**.
10. En **ASQ y PSSUQ, más bajo es mejor**. El ASQ va después de **cada tarea** y el PSSUQ **al final**.
11. **axe-core detecta cerca del 40 %**, no todo.
12. En Fitts aplicado a la voz, **W no es un tamaño en píxeles**: es la distinción fonética del comando.

---

## 16. Autoevaluación (intenta responder antes de abrir)

<br>

<details>
<summary><b>1.</b> Nombra las 8 etapas del pipeline VUI moderno y la meta de latencia.</summary>

> Captura y preprocesamiento (AEC, VAD, ruido) → wake word → ASR → NLU → DM + agente LLM → NLG → TTS → reproducción + barge-in. Menos de 700 ms hasta el primer audio, gracias al streaming y la asincronía (productor-consumidor).

</details>

<br>

<details>
<summary><b>2.</b> ¿Qué hacen AEC y VAD?</summary>

> AEC cancela el eco, para que el micrófono no capte la voz del propio asistente. VAD detecta cuándo hay voz y cuándo silencio, para segmentar el audio.

</details>

<br>

<details>
<summary><b>3.</b> ¿Por qué no reemplazar todo el pipeline por un solo LLM?</summary>

> Porque los componentes separados dan más control y menor costo. Un LLM puro tiene costo alto a escala, latencia de 500 ms a 2 s, no es determinista y alucina. Por eso se usa una arquitectura híbrida: intents para lo transaccional y LLM para lo complejo.

</details>

<br>

<details>
<summary><b>4.</b> Diferencia entre intent y slot, con un ejemplo.</summary>

> El intent es qué quiere el usuario (OrderPizza). Los slots o entidades son los detalles (size: grande, topping: pepperoni).

</details>

<br>

<details>
<summary><b>5.</b> ¿Cuándo usar confirmación implícita y cuándo explícita?</summary>

> Implícita con bajo riesgo y alta confianza ("Ok, un helado de chocolate"). Explícita y repetida con alto riesgo o baja confianza ("¿Confirmas cancelar pedido #1234?").

</details>

<br>

<details>
<summary><b>6.</b> ¿Por qué en voz es mejor prevenir que corregir? Da tres estrategias.</summary>

> Porque la voz es secuencial: corregir cuesta turnos y genera frustración. Estrategias: defaults inteligentes (última dirección), validación en tiempo real (máximo 10 pizzas) y aclaración proactiva u opciones restringidas ("¿personal, mediana o familiar?").

</details>

<br>

<details>
<summary><b>7.</b> Tres tipos de memoria conversacional y su costo o riesgo.</summary>

> Inmediata (1 a 5 turnos), de sesión (toda la conversación) y persistente (entre sesiones). Más memoria significa más costo; la persistente exige GDPR (opción de borrar) y transparencia.

</details>

<br>

<details>
<summary><b>8.</b> ¿Qué tres tipos de contexto debe aprovechar una VUI?</summary>

> Físico (dónde está, qué hace), conversacional (de qué hablaba, si cambió el tema) y emocional (cómo está, si hay un problema que resolver).

</details>

<br>

<details>
<summary><b>9.</b> Las tres formas de "cooperar y responder".</summary>

> Si la pregunta es vaga, pedir detalles. Si la respuesta es no, sugerir una alternativa. Dar más de lo esperado, sin soltar toda la información.

</details>

<br>

<details>
<summary><b>10.</b> ¿Qué es el modelo OCEAN y para qué sirve en una VUI?</summary>

> Es el Big Five: apertura, escrupulosidad, extroversión, amabilidad y neuroticismo. Sirve para definir y documentar una personalidad coherente del asistente (guía de voz).

</details>

<br>

<details>
<summary><b>11.</b> Explica el pipeline RAG y dos beneficios.</summary>

> Indexación: fragmentar → embeddings → BD vectorial. Consulta: embeber la pregunta → recuperar los top-k → insertarlos en el prompt → el LLM genera → TTS. Beneficios: actualiza el conocimiento sin reentrenar, cita fuentes, reduce alucinaciones y responde consultas propias de la empresa.

</details>

<br>

<details>
<summary><b>12.</b> Un hospital quiere un asistente que responda "¿cuándo es mi última comida antes de la cirugía?". ¿Qué situación de Wharton aplica?</summary>

> Es el ejemplo de la Situación 4: solo humanos (enfermeras), y la IA revisa las transcripciones después para asegurar un asesoramiento coherente. Si fuera un call center con riesgo menor, podría ser la Situación 3 (la IA monitoriza y sugiere en tiempo real).

</details>

<br>

<details>
<summary><b>13.</b> Cuatro medidas para mitigar los riesgos de la voz como dato biométrico.</summary>

> Cifrar el audio en tránsito y en reposo, mostrar un indicador visual de grabación, permitir el opt-out del almacenamiento, anonimizar los logs, auditar el sesgo del ASR por género y acento, y cumplir GDPR/CCPA y la Ley 29733.

</details>

<br>

<details>
<summary><b>14.</b> Tres tipos de evaluación con una ventaja y una desventaja de cada uno.</summary>

> Controlada con usuarios: medición precisa, pero ambiente artificial. Natural con usuarios: uso real y validez ecológica, pero cara y difícil de conducir. Sin usuarios (expertos o modelos): barata, pero puede pasar por alto problemas impredecibles y aspectos sutiles.

</details>

<br>

<details>
<summary><b>15.</b> ¿Qué significa cada letra de DECIDE?</summary>

> Determinar los objetivos, Explorar las preguntas, Escoger (Choose) los métodos, Identificar los problemas prácticos, Decidir cómo tratar la ética, Evaluar, interpretar y presentar los datos.

</details>

<br>

<details>
<summary><b>16.</b> ¿Qué derechos tiene un participante en una evaluación?</summary>

> Conocer los objetivos, saber qué pasará con los resultados, la privacidad de su información, abandonar cuando quiera y ser tratado con amabilidad. Todo se formaliza con un consentimiento informado.

</details>

<br>

<details>
<summary><b>17.</b> Diferencia entre confiabilidad, validez y validez ecológica. ¿Qué es el efecto Hawthorne?</summary>

> Confiabilidad: el método da los mismos resultados en otra ocasión. Validez: mide lo que pretende medir. Validez ecológica: el entorno no distorsiona los resultados. Hawthorne: las personas cambian su conducta porque se saben observadas, lo que amenaza la validez ecológica.

</details>

<br>

<details>
<summary><b>18.</b> ¿En qué se diferencia un living lab de un laboratorio de usabilidad?</summary>

> El laboratorio de usabilidad es un ambiente controlado (experimentos, observación, entrevistas, cuestionarios). El living lab evalúa el uso cotidiano en un entorno de vida instrumentado (Aware Home, MIT Living Labs), algo que en un laboratorio sería muy difícil.

</details>

<br>

<details>
<summary><b>19.</b> Calcula el ASQ si un usuario responde 3, 2 y omite la tercera. ¿Es buena o mala satisfacción?</summary>

> (3+2)/2 = 2.5. En una escala de 1 a 7 donde más bajo es mejor, es una satisfacción buena.

</details>

<br>

<details>
<summary><b>20.</b> ¿Qué ítems forman cada subescala del PSSUQ v3 y cuáles son los valores de referencia?</summary>

> SYSUSE: 1–6 (2.80). INFOQUAL: 7–12 (3.02). INTERQUAL: 13–15 (2.49). General: 1–16 (2.82). El cuestionario PDF del curso pone INTERQUAL como 13–16: mencionar la diferencia.

</details>

<br>

<details>
<summary><b>21.</b> ¿Qué mide la efectividad y qué mide la eficiencia en el Lab13?</summary>

> Efectividad: la tasa de finalización (completadas / intentos) y el número de errores. Eficiencia: el tiempo en segundos para completar la tarea, por participante y promedio.

</details>

<br>

<details>
<summary><b>22.</b> Describe el proceso híbrido de evaluación IA + humano.</summary>

> Pre-filtrado con IA (UIGenie, ChatGPT-Vision) → revisión humana que descarta falsos positivos y aporta matices culturales y emocionales → recálculo de la severidad ponderado por impacto, frecuencia, riesgo de dominio y confianza del modelo.

</details>

<br>

<details>
<summary><b>23.</b> ¿Qué significan D y W de la ley de Fitts en una interfaz de voz? ¿Qué implica para el diseño?</summary>

> D es la distancia semántica entre comandos; W, la claridad y distinción fonética del comando. Implica usar comandos que no suenen parecido (W grande) para reducir errores y tiempo.

</details>

<br>

<details>
<summary><b>24.</b> ¿Por qué axe-core no basta para evaluar la accesibilidad?</summary>

> Porque detecta cerca del 40 % de los problemas, los comunes. Hace falta una validación experta con NVDA (orden de foco, control por voz, navegación por switch) para los elementos dinámicos, y asistencia con IA para el contenido (texto alternativo) y el cumplimiento de WCAG 2.2 y EAA.

</details>

<br>

<details>
<summary><b>25.</b> Nombra tres riesgos de evaluar la UX con IA.</summary>

> Una falsa sensación de completitud (por eso la auditoría es obligatoria), la dependencia excesiva que anula el pensamiento crítico de los juniors, la IA que ignora matices culturales, el sesgo de entrenamiento que omite a usuarios marginados y el riesgo de propiedad intelectual en los fixes sugeridos.

</details>

<br>

<details>
<summary><b>26.</b> ¿Qué tres preguntas de visibilidad hay que revisar en una interfaz con IA?</summary>

> ¿El usuario nota que puede actuar con la IA? (indicador de escritura, Regenerar). ¿Entiende las respuestas ambiguas? (citar la fuente, aclaraciones). ¿Reconoce el éxito parcial? (progreso, resultados parciales).

</details>

<br>

<details>
<summary><b>27.</b> En SmartPizza, ¿qué función implementa cada principio?</summary>

> Personalidad: SYSTEM_PROMPT. Progressive disclosure: bienvenida en main(). Confirmaciones: check_confirmation_needed(). Prevención: validate_order_input(). Memoria: get_llm_response() con 5 turnos y session state. Multimodalidad: render_multimodal_menu() con st.columns y st.metric.

</details>

<br>

<details>
<summary><b>28.</b> ¿Qué es el prompt chaining del Lab12 y para qué sirve?</summary>

> Es inyectar contexto adicional al system prompt en cada turno (saludar → pedir detalles → resolver o escalar). Mantiene un flujo estructurado y coherente sin depender solo del historial del modelo.

</details>

<br>

<details>
<summary><b>29.</b> ¿Qué métricas propone la semana 11 para el testing conversacional y cómo se clasifican los fallos?</summary>

> Tasa de éxito de la tarea, tiempo promedio, turnos por diálogo y satisfacción después de la llamada, más A/B de las frases de confirmación. Los fallos se clasifican en ASR, NLU o lógica, y se priorizan.

</details>

<br>

<details>
<summary><b>30.</b> Resultados del caso Pizza Express.</summary>

> La orden bajó de 4 min a 90 s, 95 % de comprensión, 78 % de éxito sin humano y 30 % de ahorro operativo. Arquitectura: Whisper → intent router → dialog manager, y lo abierto va a GPT-4 con RAG sobre el menú.

</details>

---

## 17. Cifras y nombres para memorizar

| Dato | Valor |
|---|---|
| Latencia objetivo de la VUI (hasta el primer audio) | **< 700 ms** |
| Latencia de un LLM puro | **500 ms – 2 s** |
| Generaciones de VUI | 2011–2019 / 2020–2023 / 2023–2026 |
| Opciones iniciales en progressive disclosure | **2 a 3** |
| Memoria inmediata | **1 a 5 turnos** |
| Límite de validación en el ejemplo de pizza | **máximo 10 pizzas** |
| Historial en Lab10 / Lab12 | últimos **5 turnos** / últimos **20 mensajes** |
| Groq, límite gratuito | **14,400 tokens/min** |
| gTTS | ~**100 requests/día** |
| ElevenLabs / WaveNet | clonación con **1 min** de audio, **29+** idiomas / **220+** voces, SSML |
| Evolución del TTS | concatenativo (2000s) → paramétrico (2010s) → neural (2015+) → clonación (2023+) |
| Pizza Express | 4 min → **90 s**, **95 %**, **78 %**, **30 %** |
| "Un buen system prompt reduce los errores de comprensión" | **40 %** (guía del Lab12) |
| axe-core | detecta **~40 %** de los problemas |
| Citar la fuente + Regenerar | **−35 %** de alucinaciones reportadas |
| Caso AR | **−1.2 s**, ángulo mínimo **2° a 2 m** |
| Vehículo | botón agrandado a **> 30 km/h**, W máximo **10 cm** |
| Fitts | **T = a + b · log₂(D/W + 1)** |
| ASQ | **3** ítems, escala de 7, más bajo es mejor, después de cada tarea (Lewis, 1995) |
| PSSUQ v3 | **16** ítems; SYSUSE 1–6 (**2.80**), INFOQUAL 7–12 (**3.02**), INTERQUAL 13–15 (**2.49**), General (**2.82**); Sauro y Lewis 2016, 21 estudios y 210 participantes |
| Juego inmersivo | escala de **5** puntos, **10** jugadores, medidas fisiológicas |
| Leyes | GDPR, CCPA, **Ley 29733** (Perú), WCAG 2.2, EAA |
| Herramientas de VUI | Voiceflow (Speak, Capture, If, API, AI), Botpress, Dialogflow CX, Amazon Lex V2 |
| Herramientas de evaluación con IA | UIGenie, ChatGPT-Vision, Clarity, Hotjar, Miro (NASA-TLX), Loom, Slack, axe-core, NVDA, Stark, BrowserStack, Notion AI, Airtable, Gamma, Jira, Maze, Otter.ai, Linear, Storybook, Chromatic, Zeroheight |
| Herramientas de la Tarea 14 | Lighthouse, WAVE, Axe DevTools |

---

## 18. Examen final del ciclo pasado (2026-1), resuelto

Fuente: `examen_final/CC451-EF-2026-1.pdf.md`. Es de otro ciclo y sirve para practicar. No hay clave oficial: las respuestas son de este repaso. Puntaje: preguntas 1 a 16, 0.5 cada una; 17 y 18, 2 puntos cada una; 19, 8 puntos.

<br>

<details>
<summary><b>1.</b> El diseño centrado en el usuario se fundamenta en tres principios. ¿Cuál opción los describe?<br>
&emsp;&emsp;a) Usabilidad, accesibilidad y estética visual<br>
&emsp;&emsp;b) Foco temprano en los usuarios y sus objetivos; medición empírica con criterios de usabilidad cuantificables; diseño iterativo<br>
&emsp;&emsp;c) Eficiencia, efectividad y satisfacción<br>
&emsp;&emsp;d) Recopilación de datos, análisis de requisitos y validación con clientes</summary>

> **b).** (c) son las dimensiones de la usabilidad, no los principios del diseño.

</details>

<br>

<details>
<summary><b>2.</b> ¿Qué es una Persona en diseño de interacción? Dos razones por las que no debe ser un usuario real ni uno idealizado.</summary>

> Un perfil **ficticio pero realista** de un usuario típico, construido con datos de usuarios reales: nombre, objetivos, habilidades, contexto y frustraciones. **[complemento]**
>
> - **No un usuario real:** representa a un grupo; una sola persona trae rasgos particulares que estrechan el diseño.
> - **No idealizado:** un usuario perfecto no tiene limitaciones ni se equivoca, y se terminaría diseñando para alguien que no existe.

</details>

<br>

<details>
<summary><b>3.</b> En el pipeline VUI con LLM, ¿qué pasos tradicionales puede consolidar un único modelo?<br>
&emsp;&emsp;A. ASR, TTS y Wake Word<br>
&emsp;&emsp;B. NLU, Diálogo/NLG y Gestión del Estado<br>
&emsp;&emsp;C. Solo TTS y ASR<br>
&emsp;&emsp;D. El micrófono y el altavoz</summary>

> **B.**

</details>

<br>

<details>
<summary><b>4.</b> Diferencia entre confirmación implícita y explícita, con un ejemplo de cuándo usar cada una. (La 12 es idéntica.)</summary>

> - **Implícita:** el sistema repite el dato dentro de su respuesta y sigue ("Ok, un helado de chocolate"). Para **bajo riesgo** y alta confianza.
> - **Explícita:** pregunta y espera un sí o un no ("¿Confirmas cancelar el pedido #1234?"). Para **alto riesgo** o baja confianza, como transferir dinero.

</details>

<br>

<details>
<summary><b>5.</b> Dos estrategias de <i>handoff</i> (cambio de canal) entre voz y visual.</summary>

> 1. **Voz → pantalla:** lo denso se manda a la app ("Listo. Te envié el recibo a tu app").
> 2. **App → voz:** *handoff* por dificultad, cuando el usuario se traba ("¿Necesitas ayuda? Puedes hablar con nuestro asistente").

</details>

<br>

<details>
<summary><b>6.</b> Los 3 pasos del pipeline RAG en un sistema con VUI, desde los documentos hasta la respuesta.</summary>

> 1. **Indexación:** documentos → fragmentos (*chunks*) → *embeddings* → base de datos vectorial.
> 2. **Recuperación:** el ASR transcribe la pregunta, se convierte en vector y se traen los fragmentos más parecidos.
> 3. **Generación:** los fragmentos se insertan en el prompt, el LLM responde con esos hechos y el TTS lo dice.

</details>

<br>

<details>
<summary><b>7.</b> Los tres tipos de contexto que una VUI debe aprovechar.</summary>

> - **Físico:** dónde está y qué hace.
> - **Conversacional:** de qué estaba hablando.
> - **Emocional:** cuál es su estado de ánimo.

</details>

<br>

<details>
<summary><b>8.</b> ¿Cuál NO es una estrategia de mitigación de riesgos éticos en VUI?<br>
&emsp;&emsp;a) Cifrar el audio en tránsito y en reposo<br>
&emsp;&emsp;b) Indicador visual con el micrófono activo<br>
&emsp;&emsp;c) Almacenar necesariamente los <i>voiceprints</i> para mejorar el servicio<br>
&emsp;&emsp;d) Anonimizar los <i>logs</i></summary>

> **c).**

</details>

<br>

<details>
<summary><b>9.</b> ¿Por qué se prioriza la prevención sobre la corrección de errores? Dos razones.</summary>

> 1. La voz es **secuencial**: corregir cuesta turnos completos y tiempo.
> 2. El usuario **no ve** lo que el sistema entendió ni puede editarlo, así que el error se nota tarde y genera frustración o abandono.

</details>

<br>

<details>
<summary><b>10.</b> Define triangulación en la evaluación biométrica y da un ejemplo que vaya más allá de la atención visual.</summary>

> **Triangulación:** combinar fuentes o métodos independientes para interpretar el mismo fenómeno y confirmar el hallazgo. **[complemento: el término no aparece en el material]**
>
> Ejemplo: el *eye tracking* muestra que alguien mira 4 s un botón, pero no si es interés o confusión. Se suma **GSR** (activación emocional) y lo que dice al **pensar en voz alta**: mirada larga + pico de GSR + "no sé qué hace esto" = confusión.

</details>

<br>

<details>
<summary><b>11.</b> Dos ventajas y dos limitaciones de los <i>synthetic users</i>.</summary>

> **Ventajas:** (1) rapidez y escala, a cualquier hora; (2) bajo costo y disponibles desde un prototipo temprano.
>
> **Limitaciones:** (1) no capturan matices culturales ni emocionales; (2) heredan sesgos del entrenamiento y pueden omitir a usuarios marginados. No reemplazan a usuarios reales y dan una falsa sensación de completitud.

</details>

<br>

<details>
<summary><b>12.</b> Confirmación implícita y explícita (repetida).</summary>

> Igual que la **4**.

</details>

<br>

<details>
<summary><b>13.</b> En una arquitectura híbrida, ¿qué consultas procesa primero el <i>Intent Router</i>?<br>
&emsp;&emsp;a) Complejas y abiertas<br>
&emsp;&emsp;b) Las que requieren RAG<br>
&emsp;&emsp;c) Simples y deterministas, como cancelar una orden o ver un envío<br>
&emsp;&emsp;d) Las que siempre van al LLM</summary>

> **c).**

</details>

<br>

<details>
<summary><b>14.</b> ¿Qué modelo de rasgos se conoce como Big 5 y qué siglas lo representan?</summary>

> **OCEAN:** *Openness* (apertura), *Conscientiousness* (escrupulosidad), *Extraversion* (extroversión), *Agreeableness* (amabilidad) y *Neuroticism* (neuroticismo).

</details>

<br>

<details>
<summary><b>15.</b> Sobre la memoria conversacional, ¿qué afirmación es correcta?<br>
&emsp;&emsp;A. La persistente no requiere consideraciones legales<br>
&emsp;&emsp;B. La inmediata abarca toda la sesión y la de sesión solo el último turno<br>
&emsp;&emsp;C. La persistente debe cumplir GDPR y ser transparente<br>
&emsp;&emsp;D. Más memoria, menos costo</summary>

> **C.**

</details>

<br>

<details>
<summary><b>16.</b> Dos limitaciones de los LLM puros que justifican una arquitectura híbrida.</summary>

> Dos cualesquiera: **costo** alto a escala, **latencia** de 500 ms a 2 s, respuestas **no deterministas** y **alucinaciones**.

</details>

<br>

<details>
<summary><b>17 y 18.</b> (2 pts cada una) Entrega del Laboratorio 12 y de la tarea de la lección 13.</summary>

> No son de conocimiento: el docente verifica que la tarea se haya entregado a tiempo y bien desarrollada.

</details>

<br>

<details>
<summary><b>19.</b> (8 pts) Proyecto del curso:<br>
&emsp;&emsp;a) objetivos logrados y pendientes<br>
&emsp;&emsp;b) aporte personal (enumerar)<br>
&emsp;&emsp;c) tecnologías y métodos</summary>

> **Borrador sacado del README (versión PC04) y de tu documento de aporte; revísalo antes de usarlo.**
>
> **a) CyberDojo:** entrenamiento contra phishing y vishing con ataques simulados por voz y chat.
> - Logrado: PWA en laptop y celular con uso sin conexión; llamadas, sensei y comandos por voz con alternativa en texto y botones; LLM con capa de abstracción; perfil persistente; salas y torneos en tiempo real; diseño emocional de Norman; 0 violaciones en axe; evaluación con usuarios (entregada en PC05).
> - Pendiente: persistencia en PostgreSQL (el plan gratuito de Render borra los datos al reiniciar).
>
> **b) Mi aporte:**
> 1. Servidor: API, JWT, salas y torneos por SSE, panel de administración.
> 2. Capa LLM con abstracción de proveedores.
> 3. Indicador del micrófono con cuatro estados.
> 4. Mensajes de error de voz que dicen qué hacer (7 casos).
> 5. Envío de la frase apenas termina de hablar.
> 6. Botón y ficha del usuario activo.
> 7. *Service worker* con red primero y página de diagnóstico del micrófono.
>
> **c)** Node.js, PWA, Web Speech API, JWT, SSE y LLM intercambiables (Anthropic, OpenAI, Gemini, Ollama). Métodos: análisis de *stakeholders*, PACT, requisitos e historias de usuario, matriz de trazabilidad, diagrama C4, pruebas automáticas, axe y pruebas con usuarios.

</details>

---

## 19. Preguntas similares para practicar

<br>

<details>
<summary><b>S1.</b> ¿Cuál NO es un principio del diseño centrado en el usuario?<br>
&emsp;&emsp;a) Foco temprano en usuarios y objetivos<br>
&emsp;&emsp;b) Medición empírica<br>
&emsp;&emsp;c) Diseño iterativo<br>
&emsp;&emsp;d) Priorizar la estética visual</summary>

> **d).**

</details>

<br>

<details>
<summary><b>S2.</b> Para la app de tu proyecto, ¿qué datos pondrías en una Persona y de dónde saldrían?</summary>

> Nombre, rol, objetivos, habilidades, contexto de uso y frustraciones; salen de entrevistas, observación y cuestionarios a usuarios reales. **[complemento]**

</details>

<br>

<details>
<summary><b>S3.</b> ¿Qué etapa del pipeline se ejecuta localmente por privacidad?<br>
&emsp;&emsp;a) ASR en la nube<br>
&emsp;&emsp;b) <i>Wake word</i><br>
&emsp;&emsp;c) NLG<br>
&emsp;&emsp;d) RAG</summary>

> **b).**

</details>

<br>

<details>
<summary><b>S4.</b> El usuario dice "transfiere 500 soles a Ana". ¿Qué confirmación usas y por qué?</summary>

> **Explícita**, porque el riesgo es alto: "¿Confirmas transferir 500 soles a Ana?". Se espera un sí claro antes de ejecutar.

</details>

<br>

<details>
<summary><b>S5.</b> "Te envié la ruta a tu celular" es un ejemplo de:<br>
&emsp;&emsp;a) <i>barge-in</i><br>
&emsp;&emsp;b) <i>handoff</i> de voz a pantalla<br>
&emsp;&emsp;c) divulgación progresiva<br>
&emsp;&emsp;d) <i>wake word</i></summary>

> **b).**

</details>

<br>

<details>
<summary><b>S6.</b> ¿En qué se diferencian RAG y <i>fine-tuning</i>, y por qué RAG conviene en una VUI empresarial?</summary>

> RAG no cambia los pesos del modelo: inyecta información en cada consulta. Permite actualizar el conocimiento sin reentrenar y citar fuentes.

</details>

<br>

<details>
<summary><b>S7.</b> Tras preguntar el clima en Arequipa, el usuario dice "¿y mañana?". ¿Qué contexto se usa?</summary>

> **Conversacional** (memoria inmediata).

</details>

<br>

<details>
<summary><b>S8.</b> ¿Cuál SÍ mitiga riesgos de privacidad?<br>
&emsp;&emsp;a) Guardar el audio indefinidamente<br>
&emsp;&emsp;b) <i>Opt-out</i> y <i>logs</i> anónimos<br>
&emsp;&emsp;c) Micrófono activo sin indicador<br>
&emsp;&emsp;d) <i>Voiceprint</i> sin consentimiento</summary>

> **b).**

</details>

<br>

<details>
<summary><b>S9.</b> El usuario debe dar su dirección por voz. ¿Cómo previenes errores?</summary>

> Restringir la entrada ("¿En qué distrito estás?"), ofrecer la última dirección por defecto y validar antes de confirmar.

</details>

<br>

<details>
<summary><b>S10.</b> ¿Cómo sabrías si alguien se frustra usando un asistente solo de voz (sin pantalla)?</summary>

> Triangulando: reintentos y errores en los *logs*, tono de voz o GSR, y entrevista posterior. **[complemento]**

</details>

<br>

<details>
<summary><b>S11.</b> ¿Cuándo no bastan los usuarios sintéticos y cómo los usarías bien?</summary>

> No bastan en accesibilidad, matices culturales o emocionales y decisiones de alto riesgo. Sirven para prefiltrar y luego se valida con usuarios reales.

</details>

<br>

<details>
<summary><b>S12.</b> En una arquitectura híbrida, "¿qué me recomiendas para una cena romántica?" va a:<br>
&emsp;&emsp;a) <i>Intent router</i><br>
&emsp;&emsp;b) LLM<br>
&emsp;&emsp;c) <i>Wake word</i><br>
&emsp;&emsp;d) ASR</summary>

> **b).**

</details>

<br>

<details>
<summary><b>S13.</b> Quieres un asistente cálido y paciente. ¿Qué rasgos OCEAN ajustas?</summary>

> Amabilidad (*Agreeableness*) alta y neuroticismo bajo. **[complemento]**

</details>

<br>

<details>
<summary><b>S14.</b> Clasifica la memoria: "los mismos de la vez anterior en esta llamada" y "Hola María, ¿lo de siempre?"</summary>

> La primera es **de sesión**; la segunda, **persistente**, y exige GDPR y transparencia.

</details>

<br>

<details>
<summary><b>S15.</b> Según Wharton, ¿qué situación aplica al seguimiento de pedidos y cuál a una revisión legal muy regulada?</summary>

> Pedidos: **1** (IA sola). Legal con regulación estricta: **4** (solo humanos; la IA revisa después).

</details>

<br>

<details>
<summary><b>S16.</b> Clasifica: prueba en laboratorio, estudio <i>in the wild</i> y evaluación heurística.</summary>

> Controlada con usuarios, natural con usuarios y sin usuarios, en ese orden.

</details>

<br>

<details>
<summary><b>S17.</b> Un usuario responde 2, 3 y 4 en el ASQ. Calcula el puntaje. ¿Más alto es mejor?</summary>

> (2+3+4)/3 = **3.0**. No: en el ASQ **más bajo es mejor**.

</details>

<br>

<details>
<summary><b>S18.</b> En una VUI, ¿qué hace que dos comandos sean propensos a error según Fitts adaptado?</summary>

> Que suenen parecido: equivale a un **W pequeño** (poca distinción fonética).

</details>

<br>

<details>
<summary><b>S19.</b> Nombra cuatro derechos del participante en una evaluación.</summary>

> Conocer los objetivos, saber qué se hará con los resultados, privacidad y abandonar cuando quiera.

</details>

<br>

<details>
<summary><b>S20.</b> En cinco líneas: un objetivo logrado y uno pendiente de tu proyecto, tu aporte y cómo lo evaluaste.</summary>

> Usa la respuesta 19 como base y agrega una cifra de tu evaluación con usuarios.

</details>
