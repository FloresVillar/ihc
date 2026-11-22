# Tarea LEC06: Voces del Patrimonio, stakeholders, requerimientos e historias de usuario

## 0. Tema y objetivo

**Tema:** propuesta 15, Voces del Patrimonio.

**Título:** Voces del Patrimonio: guía geolocalizada del centro histórico de Lima con personajes históricos que conversan por voz.

**Objetivo principal:** que la visita al centro histórico de Lima deje de ser un recorrido pasivo de placas y fachadas, y que el visitante pueda preguntarle a quien construyó, vivió o escribió sobre cada lugar. Los personajes aparecen según la ubicación del visitante, responden por voz y solo afirman lo que está en fuentes curadas, de modo que la conversación sea verificable. La aplicación debe poder usarse en grupo (familias, colegios) y por personas con discapacidad visual, auditiva, motriz o cognitiva sin un modo aparte que las separe del resto.

El MVP son 8 puntos de interés del centro histórico: Plaza Mayor, Catedral, Palacio Torre Tagle, Conjunto de San Francisco, Casona de San Marcos, antigua Biblioteca Nacional (Av. Abancay), Santuario de Santa Rosa y Santuario de las Nazarenas. Los personajes son los siete que ya funcionan en el prototipo del Lab 06 (Becerra, Garcilaso, Santa Rosa, Manso de Velasco, Unanue, San Martín y Palma).

## Proveedores y prompts

Usé dos proveedores de IA generativa con los mismos prompts y la misma temperatura (0.3), para que la diferencia entre respuestas se deba al modelo y no a lo que se le pidió:

- **Google Gemini API** con gemma-4-26b-a4b-it (el modelo del Lab 05 y del Lab 06), con thinkingLevel "minimal".
- **Groq** con openai/gpt-oss-120b, por su API compatible con OpenAI.

El script es proveedores.mjs y guarda cada respuesta completa en resultados/ (stakeholders_gemini.md, stakeholders_groq.md, y así para requerimientos e historias). Las respuestas no se copian en este documento. Lo que sigue es la compilación, y en cada sección digo qué tomé de cada proveedor y por qué.

El system prompt fue el mismo en las tres tareas:

```
Eres analista de requerimientos y especialista en UX con experiencia en accesibilidad (WCAG 2.2) y en turismo cultural en el Perú.
Reglas:
- Trabajas solo sobre el proyecto descrito; no inventes funciones fuera del marco.
- Cada requerimiento debe poder ser automatizado o verificado por la aplicación (nada que dependa de una persona humana para cumplirse).
- Escribe en español, sin introducciones ni conclusiones de relleno.
- Usa exactamente el formato pedido (tablas Markdown) para poder compararlo con otros proveedores.
```

Cada tarea empezaba con el mismo bloque de contexto: problema, GUI no convencional, voz, LLM con RAG y capa de proveedor, PWA, personalización, multiusuario, diseño emocional y MVP de 8 puntos, tal como están en la propuesta 15 y el marco común. Después venía la tarea con el formato exacto de las columnas. Las tres tareas pedían:

1. **Stakeholders.** Una tabla con columnas Stakeholder, Tipo, Interés y Funcionalidad que lo atiende, que incluyera al menos 4 perfiles con discapacidad y a los adultos mayores. Luego una segunda tabla solo para discapacidad, con columnas Barrera, Funcionalidad y Cómo se verifica automáticamente.
2. **Requerimientos.** Al menos 24 RF y 12 RNF por stakeholder, con el formato "verbo + objeto + condición medible", prioridad y forma de verificación. Los RNF debían tener métricas.
3. **Historias de usuario.** Escritas en Gherkin, con al menos 2 escenarios por historia (uno exitoso y uno de error o borde), sobre once temas fijados de antemano.

Pedir el formato exacto y las columnas idénticas fue lo que hizo posible comparar a los dos proveedores fila por fila. La regla de que todo requerimiento sea verificable por la aplicación viene directo del enunciado de la tarea.

### Qué hizo mejor cada uno

| Tarea | Gemma 4 (Gemini API) | gpt-oss-120b (Groq) | Qué tomé |
| --- | --- | --- | --- |
| Stakeholders | 8 stakeholders. Distingue bien el rol del curador de contenido y su interés en que "los personajes no alucinen". | 21 stakeholders, incluye familiares, investigadores, proveedor de datos geoespaciales y de voz. Verificaciones con herramientas concretas (axe-core, pa11y, Playwright). | La lista base de Groq, por cobertura, con el curador de Gemma. Quité los que no son stakeholders de esta aplicación (UNESCO como "validador automático", que no tiene ningún rol en el sistema). |
| Discapacidad | Propone un modo de "baja estimulación" para perfiles neurodivergentes y anuncios con aria-live cuando aparece un personaje. | Verificaciones más precisas: prefers-reduced-motion, rate de speechSynthesis ≤ 0.9, foco visible con Tab. | La estructura de Groq con las dos ideas de Gemma. |
| Requerimientos | Bien atados al proyecto (cambio de proveedor de LLM, edición de los 8 POI, ambientación sonora por zona). Dos errores: distancia "euclidiana" entre coordenadas GPS, y un RNF de "100 % cero alucinaciones" que no se puede medir. | Métricas más finas y tiempos en casi todo. Errores: cita el GDPR, que no aplica en el Perú (aplica la Ley 29733), pide "tap de 300 ms" para personas con discapacidad motriz, que es una barrera y no una ayuda, y mide precisión de reconocimiento de voz, que depende del navegador y no de la aplicación. | Mezcla de los dos, corrigiendo esos cinco puntos. |
| Historias | Los escenarios de error son más naturales para el visitante: el personaje responde desde su época cuando no tiene la información, en lugar de decir "Lo siento, no dispongo de información". | Gherkin más limpio y con datos concretos (18 pt, nivel A2, bloques de 2 líneas en subtítulos). Errores: invita a escolares por correo electrónico y un escenario depende del volumen del sistema, que una web no puede leer. | El formato de Groq, el tono de los escenarios de Gemma, y QR en lugar de correo para unirse a una ruta. |

En general, Groq fue más exhaustivo y más rápido (de 3 a 7 s contra 19 a 47 s de Gemma), y Gemma estuvo más pegado al proyecto concreto. Los errores de los dos fueron del mismo tipo: requerimientos que suenan medibles pero que la aplicación no puede verificar por sí misma, que era justo la regla del system prompt.

## 1. Stakeholders

| Stakeholder | Tipo | Interés o necesidad principal | Funcionalidad que lo atiende |
| --- | --- | --- | --- |
| Visitante individual (turista nacional o extranjero) | Directo | Entender lo que ve sin leer placas y a su propio ritmo | Aparición del personaje por ubicación, conversación por voz, perfil de intereses y profundidad |
| Familia | Directo | Recorrer juntos y que los niños no se aburran | Ruta cooperativa, modo visitante niño en las respuestas, logros compartidos |
| Estudiante escolar | Directo | Aprender historia de Lima de forma activa | Preguntas sugeridas por el personaje, ruta del grupo, progreso por punto |
| Docente o guía acompañante | Directo | Coordinar al grupo y saber qué aprendió | Sala de grupo con código o QR, panel de progreso, modo clase con profundidad fija |
| Adulto mayor | Directo | Usar la guía sin prisa y sin letra pequeña | Ritmo de voz lento, texto escalable al 200 %, botones grandes, repetir la última respuesta |
| Persona ciega o con baja visión | Directo | Recorrer y conversar sin depender de la pantalla | Modo solo voz, anuncios con lector de pantalla, lista accesible de puntos en lugar del mapa |
| Persona sorda o con hipoacusia | Directo | Seguir la conversación sin audio | Subtítulos de cada respuesta, transcripción completa, avisos visuales y por vibración |
| Persona con discapacidad motriz | Directo | Usar la guía sin precisión táctil ni gestos | Control completo por voz y por teclado o switch, áreas táctiles de 44 × 44 px |
| Persona neurodivergente (autismo, TDAH, dislexia) | Directo | Evitar la sobrecarga sensorial y el texto denso | Modo baja estimulación (sin música ni animaciones), lectura fácil, estructura de pantalla predecible |
| Curador de contenido histórico | Institucional | Que los personajes no inventen y que cada dato tenga fuente | Panel de fuentes con aprobación, ficha de personaje con fuentes y lista de lo que no conoce |
| Municipalidad de Lima (Gerencia del Centro Histórico) | Institucional | Difundir el patrimonio y saber qué puntos se visitan | Estadísticas anónimas de visitas por punto, edición de los 8 puntos de interés |
| Ministerio de Cultura | Institucional | Que la narrativa respete el patrimonio y la evidencia histórica | Fuentes con referencia, historial de versiones de cada ficha |
| Administrador del sistema | Técnico | Operar la aplicación y controlar costos de IA | Cambio de proveedor de LLM por configuración, monitoreo de cuota y errores |
| Equipo de desarrollo | Técnico | Construir y mantener la PWA | Arquitectura por módulos, pruebas automáticas de accesibilidad, datos simulados |
| Proveedores de LLM, voz y mapas (Gemini, Groq, Ollama, Web Speech, OpenStreetMap) | Técnico | Que la aplicación respete sus límites de uso | Capa de abstracción de proveedor, reintentos con espera y caché de respuestas |
| Comercios y museos del centro histórico | Indirecto | Recibir visitantes que llegan por la ruta | Sugerencia de lugares cercanos al final de cada conversación |
| Investigadores del curso (HCI) | Indirecto | Evaluar la experiencia con usuarios | Registro anónimo de interacciones exportable a CSV |

## 2. Usuarios con discapacidad

Los incluí arriba como stakeholders directos y no en una lista aparte, porque la guía se usa en grupo y una persona ciega va a recorrer con su familia o su clase. Entonces la funcionalidad para ellos tiene que convivir con la de todos en la misma sala de grupo. La lección pone la accesibilidad mejorada como uno de los nuevos casos de uso de los asistentes conversacionales (diap. 53), y en este proyecto la voz ya es la interfaz principal, lo que ayuda a casi todos los perfiles.

| Perfil | Barrera en una visita cultural | Funcionalidad necesaria | Cómo se verifica automáticamente |
| --- | --- | --- | --- |
| Ceguera o baja visión | No ve el mapa, las placas ni el personaje. La constelación 3D es un canvas que el lector de pantalla no puede leer. | Modo solo voz. Una lista HTML de los puntos y personajes en paralelo al canvas, con aria-label. Anuncio con aria-live cuando aparece un personaje. Contraste alto y texto escalable. | axe-core sin violaciones críticas. Prueba con Playwright de que cada nodo del canvas tiene su elemento en la lista accesible. Prueba de que se emite el anuncio aria-live al entrar en el radio de un punto. |
| Sordera o hipoacusia | No oye al personaje ni la ambientación sonora. | Subtítulos de cada respuesta, divididos en bloques de 2 líneas. Transcripción completa de la conversación. Avisos visuales y por vibración en lugar de sonidos. | Prueba de que cada respuesta del LLM produce un subtítulo con el mismo texto. Prueba de que no hay evento sonoro sin su equivalente visual. |
| Discapacidad motriz | No puede tocar con precisión, arrastrar el mapa ni sostener el teléfono mucho rato. | Control completo por voz ("siguiente punto", "repite") y por teclado o switch. Áreas táctiles de 44 × 44 px. Ningún gesto de arrastre obligatorio. | Recorrido con Tab de toda la interfaz en Playwright con :focus-visible. Medición del tamaño de los objetivos táctiles. Prueba de que cada comando de voz dispara su acción. |
| Neurodivergencia (autismo, TDAH, dislexia) | Sobrecarga por música, animaciones y respuestas largas. Texto denso. | Modo baja estimulación: sin ambientación sonora, sin animaciones, con prefers-reduced-motion. Lectura fácil con frases cortas, fuente legible y nivel A2. Estructura de pantalla siempre igual. | Prueba con prefers-reduced-motion de que no corre ninguna animación. Conteo de palabras por oración en las respuestas del modo lectura fácil. |
| Adulto mayor | Letra pequeña, voz rápida, menús que cambian. | Velocidad de voz ajustable (rate ≤ 0.9 en ritmo lento). Texto al 200 % sin romper la pantalla. Botón visible de repetir la última respuesta. | Prueba de que el rate de speechSynthesis respeta el perfil. Prueba de zoom al 200 % sin desbordamiento horizontal. |

## 3. Requerimientos funcionales y no funcionales

Todos los requerimientos se pueden verificar con una prueba automática, una métrica que registra la propia aplicación o una auditoría que corre en CI. La columna "Estado" de la matriz de trazabilidad indica cuáles ya funcionan en el prototipo del Lab 06.

| ID | Stakeholder | Tipo | Requerimiento | Prioridad | Cómo se verifica |
| --- | --- | --- | --- | --- | --- |
| RF-01 | Visitante | RF | Mostrar el personaje de un punto cuando el visitante entra en un radio de 25 m, calculado con la fórmula de haversine sobre la posición GPS. | Alta | Prueba unitaria con posiciones simuladas dentro y fuera del radio. |
| RF-02 | Visitante | RF | Permitir hacer la pregunta al personaje por voz o por texto y responder en voz y en texto. | Alta | Prueba E2E que simula SpeechRecognition y verifica que se muestra la respuesta y se llama a speechSynthesis. |
| RF-03 | Visitante, curador | RF | Construir el system prompt de cada personaje a partir de su ficha (contexto, fuentes, reglas, estilo, lo que no conoce). | Alta | Prueba unitaria de buildSystemPrompt con una ficha de ejemplo. |
| RF-04 | Visitante | RF | Responder "no lo recuerdo con exactitud" cuando la pregunta pide un dato que no está en las fuentes del personaje. | Alta | Batería de preguntas trampa en CI: ninguna respuesta contiene cifras ni fechas que no estén en las fuentes. |
| RF-05 | Visitante | RF | Mantener la memoria de la conversación por personaje durante la visita (últimos 10 turnos). | Alta | Prueba de que el segundo turno incluye el historial del primero. |
| RF-06 | Visitante | RF | Navegar los personajes en la constelación del tiempo con zoom, rotación, búsqueda y filtro por categoría. | Media | Prueba E2E de búsqueda y filtro (implementado en el Lab 06). |
| RF-07 | Visitante | RF | Guardar el perfil (edad, intereses, ritmo, profundidad, modos de accesibilidad) y aplicarlo en la siguiente visita. | Alta | Prueba de persistencia en IndexedDB y en el backend tras recargar la PWA. |
| RF-08 | Visitante | RF | Actualizar el perfil con el uso: temas preguntados, ritmo de voz elegido, preguntas repetidas. | Media | Prueba de que después de N interacciones el perfil cambia según reglas definidas. |
| RF-09 | Visitante | RF | Ofrecer ayuda contextual: preguntas sugeridas tras 20 s sin interacción y explicación del control actual al pedir "ayuda". | Media | Prueba con temporizador simulado y comando de voz "ayuda". |
| RF-10 | Familia, docente | RF | Crear una sala de ruta cooperativa con código de 6 caracteres y QR, sin pedir correo a los menores. | Alta | Prueba de creación de sala y unión con el código desde un segundo cliente. |
| RF-11 | Familia, docente | RF | Sincronizar entre los miembros de la sala el punto actual, los puntos visitados y la conversación compartida. | Alta | Prueba con dos clientes por WebSocket: el cambio en A aparece en B. |
| RF-12 | Docente | RF | Mostrar al docente el progreso de cada miembro (puntos visitados y preguntas hechas) y exportarlo a CSV. | Media | Prueba del generador de CSV con datos simulados. |
| RF-13 | Docente | RF | Fijar para toda la sala un modo clase con profundidad y longitud de respuesta definidas. | Media | Prueba de que el parámetro de la sala llega al prompt de cada cliente. |
| RF-14 | Persona ciega | RF | Ofrecer un modo solo voz que anuncia el punto, el personaje y las acciones posibles sin necesidad de mirar la pantalla. | Alta | Prueba E2E del modo con la pantalla oculta. |
| RF-15 | Persona ciega | RF | Mantener una lista HTML accesible de puntos y personajes equivalente a la constelación y al mapa. | Alta | axe-core y comparación de los ids de la lista con los nodos de la escena. |
| RF-16 | Persona sorda | RF | Mostrar subtítulos de cada respuesta y la transcripción completa de la conversación. | Alta | Prueba de que el texto del subtítulo es igual al de la respuesta. |
| RF-17 | Persona sorda | RF | Reemplazar cada aviso sonoro por un aviso visual y una vibración. | Media | Prueba de que todo evento sonoro tiene su evento visual registrado. |
| RF-18 | Persona con discapacidad motriz | RF | Permitir el control completo por comandos de voz y por teclado o switch, sin gestos de arrastre obligatorios. | Alta | Recorrido completo con Tab y con comandos de voz simulados. |
| RF-19 | Persona neurodivergente | RF | Ofrecer un modo baja estimulación que apaga la ambientación sonora y las animaciones. | Media | Prueba de que en ese modo no se reproduce audio de ambiente ni corre requestAnimationFrame decorativo. |
| RF-20 | Persona neurodivergente, adulto mayor | RF | Ofrecer un modo lectura fácil con respuestas en frases cortas. | Media | Conteo de palabras por oración en las respuestas (≤ 15). |
| RF-21 | Adulto mayor | RF | Repetir la última respuesta con un botón o con el comando "repite". | Media | Prueba de que se vuelve a llamar a speechSynthesis con el mismo texto. |
| RF-22 | Curador | RF | Cargar, editar y aprobar las fuentes de cada personaje (texto o PDF), cada una con referencia bibliográfica. | Alta | Prueba del endpoint: una fuente sin referencia se rechaza y una aprobada aparece en la ficha. |
| RF-23 | Curador, municipalidad | RF | Editar los 8 puntos de interés (coordenadas, radio, personaje asociado, lugares cercanos sugeridos). | Alta | Prueba de actualización y de que el cambio llega a los clientes. |
| RF-24 | Administrador | RF | Cambiar el proveedor de LLM (Gemini, Groq, Ollama) por configuración, sin cambiar código. | Alta | Prueba de la capa de proveedor con un servidor simulado por proveedor (implementado en el Lab 06). |
| RF-25 | Visitante | RF | Funcionar sin conexión con las fichas, audios pregenerados de presentación y mapa de los 8 puntos descargados. | Media | Prueba con la red apagada en Playwright. |
| RF-26 | Visitante | RF | Ambientación sonora por punto y microinteracciones al encontrar un personaje y al completar la ruta. | Baja | Prueba de que cada punto tiene su pista asignada y el evento de logro se emite. |
| RNF-01 | Todos | RNF | Cumplir WCAG 2.2 nivel AA. | Alta | axe-core en CI con 0 violaciones críticas o serias. |
| RNF-02 | Todos | RNF | Texto escalable al 200 % sin desbordamiento horizontal. | Alta | Prueba visual con zoom al 200 % en 360 px de ancho. |
| RNF-03 | Todos | RNF | Objetivos táctiles de al menos 44 × 44 px. | Media | Medición automática del tamaño de los elementos interactivos. |
| RNF-04 | Visitante | RNF | Respuesta del personaje en ≤ 5 s en el percentil 95. | Alta | Métrica de latencia registrada por el cliente LLM. |
| RNF-05 | Visitante | RNF | Respuestas de ≤ 120 palabras (unos 45 s de audio), recortadas en la última frase completa si las pasan. | Alta | Conteo de palabras en cada respuesta antes de enviarla al TTS. |
| RNF-06 | Todos | RNF | Carga inicial de la PWA ≤ 3 s en 4G (LCP). | Alta | Lighthouse en CI. |
| RNF-07 | Todos | RNF | Paquete inicial ≤ 5 MB, sin contar los audios offline. | Media | Análisis del bundle en CI. |
| RNF-08 | Familia, docente | RNF | Sincronización de la sala con un retraso ≤ 1 s para hasta 40 miembros. | Media | Prueba de carga con k6 sobre WebSockets. |
| RNF-09 | Visitante | RNF | Ninguna respuesta con datos fuera de las fuentes en la batería de preguntas trampa (meta: ≥ 95 %). | Alta | Evaluación automática en CI con la batería de preguntas trampa por personaje. |
| RNF-10 | Todos | RNF | Datos personales tratados según la Ley 29733 de Protección de Datos Personales: consentimiento, cifrado en tránsito (TLS 1.3) y borrado de cuenta en ≤ 24 h. | Alta | Prueba del endpoint de borrado y verificación de TLS. |
| RNF-11 | Administrador | RNF | Reintentos con espera ante errores 429 y 5xx del proveedor de LLM, respetando el tiempo que indica la API. | Media | Prueba con servidor simulado que devuelve 429 (implementado en el Lab 06). |
| RNF-12 | Todos | RNF | Estadísticas de uso anónimas, sin ubicación exacta de menores. | Alta | Prueba de que el registro exportado no contiene identificadores ni coordenadas de cuentas de menores. |

## 4. Cumplimiento del marco común del proyecto

| Especificación | Cómo la cumple Voces del Patrimonio |
| --- | --- |
| a) Interfaz: GUI no convencional | Mapa-narrativa por ubicación y constelación 3D del tiempo, donde cada personaje es un nodo y las conexiones causales unen épocas (prototipo del Lab 06). La lección presenta los mapas 3D interactivos con nodos interconectados como técnica de visualización para ver patrones (diap. 32) y la realidad aumentada sobre mapas como interfaz de lugar (diap. 72 a 74). |
| b) Voz | Dictado con Web Speech API (Whisper como alternativa), respuestas con TTS en es-PE y comandos de voz para navegar. La lección advierte que el reconocimiento se equivoca ("wreck a nice beach", diap. 50), por eso siempre se muestra lo que se entendió antes de enviarlo, y que la conversación tiene que poder recuperarse de errores (diap. 52). |
| c) LLM | Capa de proveedor con Gemini, Groq y Ollama ya implementada en llm-client.js. Personajes con ficha de fuentes y reglas, y validación de longitud y de anacronismos en código. |
| d) Plataforma | PWA con service worker para el modo sin conexión, porque en el centro de Lima la señal falla dentro de iglesias y casonas. |
| e) Personalización continua | Perfil persistente (edad, intereses, ritmo, profundidad, modos de accesibilidad) que se actualiza con los temas preguntados y las repeticiones. |
| f) Ayuda contextual | Preguntas sugeridas por el personaje cuando hay inactividad, y el comando "ayuda" explica lo que se puede hacer en esa pantalla. |
| g) Multiusuario | Salas de ruta cooperativa con Supabase Realtime, que se unen con código o QR, y panel del docente. |
| h) Diseño emocional | Nivel visceral: noche estrellada, halos y ambientación sonora de cada lugar. Conductual: respuestas cortas, voz clara y microinteracciones al encontrar un personaje. Reflexivo: el visitante conversa con alguien que vivió ahí, y al final de la ruta recibe un "cuaderno de viaje" con lo que preguntó. |
| i) Entrega | Repositorio en GitHub con README, guía de instalación, documentación de la arquitectura y los módulos, licencia MIT y datos simulados (fichas de los 7 personajes, 8 puntos, 14 conexiones, visitas simuladas). |

## 5. Historias de usuario

**HU-01: Aparición del personaje por ubicación**

Como visitante quiero que el personaje de un lugar aparezca cuando llego a él, para empezar a conversar sin buscarlo en un menú.

Escenario 1: Llegada al punto

- Dado que tengo la ubicación activada y estoy a 20 m de la antigua Biblioteca Nacional
- Cuando la aplicación actualiza mi posición
- Entonces aparece Ricardo Palma con su saludo y se habilita el botón "Conversar"

Escenario 2: Fuera del radio

- Dado que estoy a 60 m del punto
- Cuando la aplicación actualiza mi posición
- Entonces el personaje no aparece y el mapa me indica la distancia y la dirección al punto

Escenario 3: Ubicación denegada

- Dado que no di permiso de ubicación
- Cuando abro la ruta
- Entonces puedo elegir el punto de una lista y la aplicación me explica que sin ubicación los personajes no aparecen solos

**HU-02: Conversación por voz**

Como visitante quiero preguntarle al personaje con mi voz, para no escribir mientras camino.

Escenario 1: Pregunta entendida

- Dado que Palma está activo y di permiso de micrófono
- Cuando digo "¿Cómo recuperó los libros de la Biblioteca?"
- Entonces veo el texto que se entendió, y el personaje responde en voz y en texto en menos de 5 s

Escenario 2: Micrófono bloqueado

- Dado que el navegador bloqueó el micrófono
- Cuando toco el botón de micrófono
- Entonces veo "Permite el micrófono para hablar con el personaje" y puedo escribir la pregunta

Escenario 3: No se entendió

- Dado que hay mucho ruido en la calle
- Cuando el reconocimiento no devuelve texto
- Entonces el personaje dice "No le he oído bien, ¿me lo repite?" sin enviar nada al LLM

**HU-03: Respuesta basada en fuentes**

Como visitante quiero que el personaje solo me cuente lo que está documentado, para poder confiar en lo que aprendo.

Escenario 1: Dato que está en las fuentes

- Dado que pregunto a Palma cuándo publicó las Tradiciones peruanas
- Cuando el personaje responde
- Entonces menciona 1872, que está en su ficha

Escenario 2: Dato que no está en las fuentes

- Dado que pregunto cuántos libros exactamente se perdieron en el saqueo
- Cuando el personaje responde
- Entonces dice que no tiene la cuenta a la mano, desde su época, sin dar ninguna cifra

Escenario 3: Hecho posterior a su fecha

- Dado que pregunto a Palma por el incendio de la Biblioteca de 1943
- Cuando el personaje responde
- Entonces responde que no conoce ese año y no describe el incendio

**HU-04: Ruta cooperativa en grupo**

Como docente quiero crear una ruta para mi clase, para que todos recorran juntos y yo vea su progreso.

Escenario 1: Unirse con QR

- Dado que creé la sala "Recorrido colonial 5.° B"
- Cuando los estudiantes escanean el QR
- Entonces aparecen en mi panel sin registrar correo, y todos ven el mismo punto actual

Escenario 2: Un miembro pierde la conexión

- Dado que un estudiante se queda sin señal
- Cuando pasan 30 s sin noticias de su cliente
- Entonces el panel lo marca como desconectado, y al volver recupera el estado de la sala

**HU-05: Perfil que se adapta**

Como visitante recurrente quiero que la guía recuerde cómo me gusta escuchar, para no configurarla cada vez.

Escenario 1: Ritmo aprendido

- Dado que en mis últimas 5 respuestas bajé la velocidad de voz
- Cuando inicio una nueva visita
- Entonces la voz empieza con esa velocidad

Escenario 2: Perfil vacío

- Dado que no completé mi perfil
- Cuando empiezo la ruta
- Entonces se usan valores por defecto (profundidad media, ritmo normal) y se me ofrece completarlo en una sola pantalla

**HU-06: Ayuda contextual**

Como visitante que usa la guía por primera vez quiero que me sugieran qué preguntar, para no quedarme en blanco frente al personaje.

Escenario 1: Inactividad

- Dado que el personaje terminó de saludar
- Cuando pasan 20 s sin que pregunte nada
- Entonces aparecen tres preguntas sugeridas relacionadas con el lugar

Escenario 2: Pedir ayuda

- Dado que estoy en la constelación del tiempo
- Cuando digo "ayuda"
- Entonces se me explica en una frase cómo acercarme a un nodo y cómo hablar con un personaje

**HU-07: Modo para persona ciega**

Como persona ciega quiero recorrer y conversar solo con voz, para no depender de la pantalla.

Escenario 1: Llegada a un punto

- Dado que activé el modo solo voz
- Cuando entro al radio de la Catedral
- Entonces se anuncia "Estás frente a la Catedral. Francisco Becerra puede conversar contigo. Di 'hablar' para empezar"

Escenario 2: Constelación con lector de pantalla

- Dado que uso TalkBack o VoiceOver
- Cuando llego a la constelación del tiempo
- Entonces el lector recorre la lista accesible de personajes con su año y su lugar, en lugar del canvas

**HU-08: Subtítulos para persona sorda**

Como persona sorda quiero leer todo lo que dice el personaje, para seguir la conversación igual que mi grupo.

Escenario 1: Respuesta con subtítulo

- Dado que activé los subtítulos
- Cuando el personaje responde
- Entonces el texto aparece en bloques de 2 líneas sincronizados con la voz

Escenario 2: Aviso sonoro

- Dado que aparece un personaje mientras camino
- Cuando la aplicación tocaría su sonido de aviso
- Entonces el teléfono vibra y se muestra un aviso visual con el nombre del personaje

**HU-09: Lectura fácil y baja estimulación**

Como persona con dislexia o autismo quiero respuestas cortas y una pantalla tranquila, para no saturarme.

Escenario 1: Lectura fácil

- Dado que activé lectura fácil
- Cuando el personaje responde
- Entonces cada oración tiene 15 palabras o menos, y los nombres y fechas se mantienen

Escenario 2: Baja estimulación

- Dado que activé baja estimulación o mi sistema tiene prefers-reduced-motion
- Cuando entro a la constelación
- Entonces no hay música, los nodos no pulsan y la cámara no se mueve sola

**HU-10: Uso sin conexión**

Como visitante quiero que la guía siga funcionando dentro de una iglesia sin señal, para no perder el punto.

Escenario 1: Punto descargado

- Dado que descargué la ruta del centro histórico
- Cuando pierdo la conexión dentro de San Francisco
- Entonces escucho la presentación pregenerada del punto y veo su ficha

Escenario 2: Pregunta nueva sin red

- Dado que no tengo conexión
- Cuando hago una pregunta nueva al personaje
- Entonces se me indica que la guardé y que se responderá al volver la señal

**HU-11: Curación de fuentes**

Como curador quiero aprobar cada fuente de un personaje con su referencia, para que lo que dice sea verificable.

Escenario 1: Fuente aprobada

- Dado que cargo un texto sobre la reconstrucción de la Biblioteca con su referencia
- Cuando lo apruebo
- Entonces aparece en la ficha de Palma y la siguiente respuesta puede usarlo

Escenario 2: Fuente sin referencia

- Dado que cargo un texto sin referencia bibliográfica
- Cuando intento aprobarlo
- Entonces el sistema no lo acepta y me pide la referencia

**HU-12: Cambio de proveedor de LLM**

Como administrador quiero cambiar el proveedor de IA sin tocar el código, para seguir funcionando si se agota una cuota.

Escenario 1: Cambio por configuración

- Dado que el proveedor actual es Gemini
- Cuando cambio la configuración a Groq
- Entonces la siguiente respuesta llega desde Groq con el mismo system prompt

Escenario 2: Cuota agotada

- Dado que el proveedor devuelve error 429 con "retry in 20s"
- Cuando el visitante pregunta
- Entonces el cliente espera ese tiempo y reintenta, y el visitante ve "El personaje está pensando..." en lugar de un error

## 6. Matriz de trazabilidad

El estado "Implementado (Lab 06)" significa que ya funciona en el prototipo de la constelación, con su evidencia en las capturas o en experimentos/resultados.

| ID Req | Descripción del requerimiento | Tipo | Prioridad | Historia(s) de usuario que lo cubre(n) | ID HU | Estado | Evidencia / criterio de aceptación |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RF-01 | Personaje aparece en radio de 25 m (haversine) | FR | Alta | Aparición por ubicación | HU-01 | Pendiente | Escenarios 1 a 3 de HU-01 |
| RF-02 | Pregunta por voz o texto, respuesta en voz y texto | FR | Alta | Conversación por voz | HU-02 | Parcial (Lab 06: dictado y TTS) | Escenarios 1 a 3 de HU-02 |
| RF-03 | System prompt armado desde la ficha | FR | Alta | Respuesta basada en fuentes | HU-03 | Implementado (Lab 06) | prompts.js, buildSystemPrompt |
| RF-04 | "No lo recuerdo" ante dato fuera de fuentes | FR | Alta | Respuesta basada en fuentes | HU-03 | Implementado (Lab 06) | Prueba del dato preciso: v2 no da cifra |
| RF-05 | Memoria por personaje | FR | Alta | Conversación por voz | HU-02 | Implementado (Lab 06) | Captura 08_chat_memoria |
| RF-06 | Constelación con zoom, búsqueda y filtro | FR | Media | Ayuda contextual | HU-06 | Implementado (Lab 06) | Capturas 03, 05 y 06 |
| RF-07 | Perfil persistente | FR | Alta | Perfil que se adapta | HU-05 | Pendiente | Escenario 2 de HU-05 |
| RF-08 | Perfil que se actualiza con el uso | FR | Media | Perfil que se adapta | HU-05 | Pendiente | Escenario 1 de HU-05 |
| RF-09 | Ayuda contextual | FR | Media | Ayuda contextual | HU-06 | Pendiente | Escenarios 1 y 2 de HU-06 |
| RF-10 | Sala con código y QR sin correo | FR | Alta | Ruta cooperativa | HU-04 | Pendiente | Escenario 1 de HU-04 |
| RF-11 | Sincronización de la sala | FR | Alta | Ruta cooperativa | HU-04 | Pendiente | Escenario 2 de HU-04 |
| RF-12 | Progreso del grupo y CSV | FR | Media | Ruta cooperativa | HU-04 | Pendiente | Panel del docente con datos simulados |
| RF-13 | Modo clase | FR | Media | Ruta cooperativa | HU-04 | Pendiente | Parámetro de sala en el prompt |
| RF-14 | Modo solo voz | FR | Alta | Modo para persona ciega | HU-07 | Pendiente | Escenario 1 de HU-07 |
| RF-15 | Lista accesible equivalente al canvas | FR | Alta | Modo para persona ciega | HU-07 | Pendiente | Escenario 2 de HU-07 |
| RF-16 | Subtítulos y transcripción | FR | Alta | Subtítulos | HU-08 | Parcial (Lab 06: el chat muestra el texto) | Escenario 1 de HU-08 |
| RF-17 | Avisos visuales y vibración | FR | Media | Subtítulos | HU-08 | Pendiente | Escenario 2 de HU-08 |
| RF-18 | Control por voz y teclado | FR | Alta | Modo para persona ciega, conversación por voz | HU-07, HU-02 | Parcial (Lab 06: chat por teclado) | Recorrido con Tab |
| RF-19 | Baja estimulación | FR | Media | Lectura fácil y baja estimulación | HU-09 | Pendiente | Escenario 2 de HU-09 |
| RF-20 | Lectura fácil | FR | Media | Lectura fácil y baja estimulación | HU-09 | Pendiente | Escenario 1 de HU-09 |
| RF-21 | Repetir última respuesta | FR | Media | Subtítulos, conversación por voz | HU-08, HU-02 | Pendiente | Comando "repite" |
| RF-22 | Fuentes aprobadas con referencia | FR | Alta | Curación de fuentes | HU-11 | Pendiente | Escenarios 1 y 2 de HU-11 |
| RF-23 | Edición de los 8 puntos | FR | Alta | Curación de fuentes | HU-11 | Pendiente | Prueba de actualización de POI |
| RF-24 | Cambio de proveedor de LLM | FR | Alta | Cambio de proveedor | HU-12 | Implementado (Lab 06) | llm-client.js con gemini, groq y ollama |
| RF-25 | Uso sin conexión | FR | Media | Uso sin conexión | HU-10 | Pendiente | Escenarios 1 y 2 de HU-10 |
| RF-26 | Ambientación y microinteracciones | FR | Baja | Aparición por ubicación | HU-01 | Parcial (Lab 06: halos y pulso) | Evento de logro al completar la ruta |
| RNF-01 | WCAG 2.2 AA | NFR | Alta | Persona ciega, persona sorda, lectura fácil | HU-07, HU-08, HU-09 | Pendiente | axe-core sin violaciones críticas |
| RNF-02 | Texto al 200 % | NFR | Alta | Lectura fácil | HU-09 | Pendiente | Prueba visual a 360 px |
| RNF-03 | Objetivos de 44 × 44 px | NFR | Media | Conversación por voz | HU-02 | Pendiente | Medición automática |
| RNF-04 | Respuesta ≤ 5 s (p95) | NFR | Alta | Conversación por voz | HU-02 | Parcial (Gemma 4: 3 a 20 s) | Latencias en experimentos/resultados |
| RNF-05 | Respuesta ≤ 120 palabras | NFR | Alta | Respuesta basada en fuentes | HU-03 | Parcial (114 a 123 palabras, falta recorte en código) | Tabla de temperatura del Lab 06 |
| RNF-06 | LCP ≤ 3 s en 4G | NFR | Alta | Uso sin conexión | HU-10 | Pendiente | Lighthouse |
| RNF-07 | Paquete ≤ 5 MB | NFR | Media | Uso sin conexión | HU-10 | Pendiente | Análisis del bundle |
| RNF-08 | Sala con retraso ≤ 1 s | NFR | Media | Ruta cooperativa | HU-04 | Pendiente | k6 sobre WebSockets |
| RNF-09 | ≥ 95 % de respuestas sin datos fuera de fuentes | NFR | Alta | Respuesta basada en fuentes | HU-03 | Parcial (5 de 5 en la prueba de Palma) | Prueba v1 contra v2 del Lab 06 |
| RNF-10 | Ley 29733, TLS 1.3, borrado ≤ 24 h | NFR | Alta | Perfil que se adapta | HU-05 | Pendiente | Prueba del endpoint de borrado |
| RNF-11 | Reintentos ante 429 y 5xx | NFR | Media | Cambio de proveedor | HU-12 | Implementado (Lab 06) | Escenario 2 de HU-12 |
| RNF-12 | Estadísticas anónimas sin ubicación de menores | NFR | Alta | Ruta cooperativa | HU-04 | Pendiente | Revisión automática del CSV exportado |

## Lo que no queda resuelto

**Los requerimientos de calidad del LLM dependen de una batería de preguntas que todavía no existe.** RF-04 y RNF-09 se verifican con preguntas trampa por personaje. En el Lab 06 hay cinco para Palma, pero el proyecto necesita una batería por cada uno de los siete personajes, y que alguien que conozca la historia de Lima decida qué cuenta como "dato fuera de fuentes".

**Ningún proveedor propuso entrevistas.** Los dos generaron stakeholders y necesidades plausibles, pero sin hablar con nadie. La nota del enunciado pide que la PC02 incluya entrevistas con representantes de los usuarios. Las primeras que haría son con un docente de colegio que lleve a su clase al centro, con una persona ciega que use TalkBack y con alguien de la Gerencia del Centro Histórico, porque son los tres perfiles donde más supuse.

**El radio de 25 m y el GPS en el centro de Lima.** Entre casonas y calles angostas, el GPS del teléfono puede fallar por más de 25 m. RF-01 se puede verificar con posiciones simuladas, pero si en la calle real funciona solo se sabe probándolo allí. Se puede necesitar un plan B por QR en cada punto.

**Menores y ubicación.** La ruta cooperativa con escolares sincroniza la posición de menores de edad. RNF-12 deja fuera la ubicación exacta de las estadísticas, pero falta decidir quién puede ver la posición en vivo dentro de la sala (solo el docente o todos), y eso no es una decisión técnica.
