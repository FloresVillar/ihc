# Tarea LEC06: CyberDojo, stakeholders, requerimientos e historias de usuario

## 0. Tema y objetivo

**Tema:** propuesta 25, CyberDojo: concientización en ciberseguridad (grupo 15).

**Título:** CyberDojo: entrenamiento en ciberseguridad con ataques simulados por voz y chat, adaptado al rol de cada empleado.

**Objetivo principal:** que los empleados de una empresa aprendan a reconocer phishing, vishing e ingeniería social practicando con ataques simulados en un dojo, en lugar de ver una presentación anual que nadie recuerda. Cada ataque se adapta al rol (contador, desarrollador, recepción) y a los puntos débiles de cada persona. Cuando alguien cae, recibe retroalimentación sin culpa y con humor. El progreso se ve en cinturones y en torneos por equipos. Todo debe poder usarlo también una persona ciega, sorda, con discapacidad motriz o neurodivergente, porque los atacantes no eligen a quién llamar.

El MVP son 15 escenarios simulados (5 por rol) y la evaluación de progreso, con datos de empleados simulados. La constelación 3D del Lab 06, con los senseis históricos, es el módulo de aprendizaje del dojo.

## Proveedores y prompts

Usé dos proveedores de IA generativa con los mismos prompts y la misma temperatura (0.3), para que la diferencia entre respuestas se deba al modelo y no a lo que se le pidió:

- **Google Gemini API** con gemma-4-26b-a4b-it (el modelo del Lab 05 y del Lab 06), con thinkingLevel "minimal".
- **Groq** con openai/gpt-oss-120b, por su API compatible con OpenAI.

El script es proveedores.mjs y guarda cada respuesta completa en resultados/ (stakeholders_gemini.md, stakeholders_groq.md, y así para requerimientos e historias). Las respuestas no se copian en este documento. Lo que sigue es la compilación, y en cada sección digo qué tomé de cada proveedor y por qué.

El system prompt fue el mismo en las tres tareas:

```
Eres analista de requerimientos y especialista en UX con experiencia en accesibilidad (WCAG 2.2) y en concientización de seguridad para empresas en el Perú.
Reglas:
- Trabajas solo sobre el proyecto descrito; no inventes funciones fuera del marco.
- Cada requerimiento debe poder ser automatizado o verificado por la aplicación (nada que dependa de una persona humana para cumplirse).
- Escribe en español, sin introducciones ni conclusiones de relleno.
- Usa exactamente el formato pedido (tablas Markdown) para poder compararlo con otros proveedores.
```

Cada tarea empezaba con el mismo bloque de contexto, tal como está en la propuesta 25 y el marco común: problema, dojo narrativo y constelación de senseis, vishing por voz, LLM que genera escenarios por rol sin instrucciones de ataque reales, dificultad adaptativa, torneos y cinturones, aprendizaje sin culpa y con humor, PWA, ayuda contextual y MVP de 15 escenarios. Después venía la tarea con el formato exacto de las columnas. Las tres tareas pedían:

1. **Stakeholders.** Una tabla de stakeholders con los roles de empleado, al menos 4 perfiles con discapacidad y a los adultos mayores. Luego una segunda tabla solo para discapacidad, con la barrera, la funcionalidad y cómo se verifica automáticamente.
2. **Requerimientos.** Al menos 24 RF y 12 RNF por stakeholder, con el formato "verbo + objeto + condición medible", prioridad y forma de verificación.
3. **Historias de usuario.** Escritas en Gherkin, con al menos 2 escenarios por historia, sobre trece temas fijados de antemano.

Un detalle del experimento que conviene contar: en la tabla de discapacidad dejé por error la columna "Barrera en una visita cultural", que venía de una plantilla anterior. Gemma la adaptó sola a "Barrera en una visita cultural (Dojo Narrativo)" y respondió sobre el dojo; Groq copió el encabezado tal cual. Ninguno de los dos lo señaló como un error del prompt.

### Qué hizo mejor cada uno

| Tarea | Gemma 4 (Gemini API) | gpt-oss-120b (Groq) | Qué tomé |
| --- | --- | --- | --- |
| Stakeholders | 9 stakeholders, bien diferenciados por rol: al contador le llega phishing de facturas, al desarrollador secretos expuestos, a recepción engaños presenciales y por teléfono. Agrega al cliente final de la empresa como stakeholder indirecto. | 15 stakeholders, con oficial de cumplimiento y auditores externos. Errores: pone a los "senseis históricos" como stakeholders (son personajes del sistema, no personas con intereses) y propone un portal para que la familia del empleado vea su progreso, que es un problema de privacidad. | La diferenciación por rol de Gemma, más cumplimiento y auditoría de Groq. Saqué a los senseis y el portal familiar. |
| Discapacidad | Correcto pero general: ARIA, subtítulos, tabulación. | Verificaciones concretas: archivos VTT por cada audio, recorrido con Tab en Selenium, modo simplificado con solo los componentes esenciales en el DOM, TTS a 0.8x para adultos mayores. | La tabla de Groq, con la idea de Gemma de tiempos de respuesta ajustables para quien tiene ansiedad ante el reloj. |
| Requerimientos | Atados a la operación: reportes de vulnerabilidad por departamento, cambio de proveedor de LLM y log de costos de API. Errores: verifica el humor revisando un parámetro "tone: humorous" y mide la abstracción del LLM por "menos de 10 líneas de código", y ninguna de las dos cosas se verifica sola. | Ideas que Gemma no tuvo: detectar si el usuario escribe una credencial real dentro de una simulación y bloquearla, retención de registros a 90 días y atajo de teclado para "marcar como sospechoso". Errores: varios RF son metas de aprendizaje y no del sistema ("detectar con precisión ≥ 80 %"), y un RF manda una notificación cuando el puntaje baja de 60 %, que contradice el "sin culpa". | Mezcla de los dos, pasando las metas de aprendizaje a métricas del panel y quitando la notificación punitiva. |
| Historias | Lógica correcta en la dificultad adaptativa: tras 3 errores el sistema da pistas más evidentes. En vishing, si el audio no se entiende ofrece pasar a chat. | Gherkin más limpio y con el umbral exacto de los cinturones. Errores: invierte la dificultad adaptativa (tras 3 fallos sube la dificultad), pone a Turing a explicar phishing por correo (que no conoció) y su escenario para desarrolladores trae "código malicioso en un JSON" dentro de la simulación. | La lógica y los escenarios de Gemma con el formato de Groq. Corregí lo del sensei para que hable de su época. |

En general, Groq fue más exhaustivo y mucho más rápido (de 5 a 6 s contra 19 a 52 s de Gemma), pero cometió los errores más graves para este tema: castigar al que falla y meter material de ataque en la simulación. Gemma se mantuvo más cerca de la propuesta. Los dos tuvieron el mismo tipo de error en los requerimientos: cosas que suenan medibles pero que la aplicación no puede verificar por sí misma.

## 1. Stakeholders

| Stakeholder | Tipo | Interés o necesidad principal | Funcionalidad que lo atiende |
| --- | --- | --- | --- |
| Empleado contador | Directo | Reconocer fraudes dirigidos a pagos: facturas falsas, cambio de cuenta bancaria de un proveedor, "orden urgente del gerente" | Escenarios de phishing y vishing de pagos, sensei Mitnick con rol contador |
| Empleado desarrollador | Directo | Reconocer engaños técnicos: soporte falso que pide un token, enlace a un repositorio clonado, pedido de credenciales por chat | Escenarios de ingeniería social técnica, sin código malicioso real |
| Empleado de recepción | Directo | Filtrar llamadas y visitas que buscan datos de otros empleados o acceso físico | Llamadas de vishing simuladas por voz, escenarios de suplantación presencial |
| Capitán de equipo | Directo | Motivar a su equipo y ver su avance | Torneos por equipos, tablero de cinturones del equipo |
| Responsable de seguridad (CISO) | Institucional | Saber qué áreas son más vulnerables y si la capacitación funciona | Panel con errores por tipo de ataque y área, evolución por mes, configuración de escenarios |
| RR.HH. y capacitación | Institucional | Que todos completen la capacitación y que no se viva como castigo | Reporte de avance por persona, recordatorios neutros, certificado al llegar a un cinturón |
| Oficial de cumplimiento | Institucional | Demostrar capacitación ante auditorías y cumplir la Ley 29733 de datos personales | Registro de auditoría exportable, retención y borrado de datos configurables |
| Gerencia | Institucional | Bajar el riesgo de fraude a un costo razonable | Resumen de resultados por área y costo del uso de IA |
| Persona ciega o con baja visión | Directo | Entrenar sin depender de la pantalla | Escenarios por voz, lector de pantalla en todo el dojo, lista accesible de senseis |
| Persona sorda o con hipoacusia | Directo | Entrenar los escenarios de vishing sin oír | Transcripción en vivo de la llamada simulada, avisos visuales |
| Persona con discapacidad motriz | Directo | Responder sin precisión de mouse ni gestos | Control completo por teclado y voz, atajo para "marcar como sospechoso" |
| Persona neurodivergente (autismo, TDAH, dislexia) | Directo | Entrenar sin sobrecarga ni ansiedad por el tiempo | Modo baja estimulación, tiempo de respuesta ajustable, lectura fácil |
| Adulto mayor | Directo | Seguir el ritmo de las llamadas y leer sin esfuerzo | Voz más lenta, texto escalable, botón de repetir |
| Administrador del sistema | Técnico | Operar la plataforma y controlar el costo de la IA | Cambio de proveedor de LLM, log de uso de API, carga de escenarios |
| Equipo de desarrollo | Técnico | Construir y mantener la PWA | Arquitectura por módulos, pruebas automáticas, datos simulados |
| Proveedores de LLM y voz (Gemini, Groq, Ollama, Web Speech) | Técnico | Que el uso respete sus políticas, incluida la de no generar ataques reales | Capa de proveedor, filtro de salida de escenarios, reintentos ante límites de cuota |
| Auditores externos | Indirecto | Verificar que la capacitación se hizo y fue efectiva | Reportes por período con evidencia de escenarios completados |
| Clientes de la empresa | Indirecto | Que sus datos los manejen personas que no caen en engaños | Indirectamente, por la reducción de errores en el panel del CISO |

## 2. Usuarios con discapacidad

En CyberDojo la discapacidad cambia el ataque, no solo la interfaz. Una persona ciega no ve el enlace sospechoso pero sí oye la llamada de vishing, y una persona sorda es lo contrario. Entonces los escenarios tienen que tener una versión equivalente para cada canal, y no basta con hacer accesible la pantalla. La lección pone la accesibilidad mejorada como uno de los casos de uso de los asistentes conversacionales (diap. 53), y en el dojo la voz ya es uno de los dos canales de ataque.

| Perfil | Barrera en el dojo | Funcionalidad necesaria | Cómo se verifica automáticamente |
| --- | --- | --- | --- |
| Ceguera o baja visión | No ve el correo de phishing, el enlace ni la constelación 3D. | Escenarios de phishing leídos por el lector de pantalla, con el remitente y el enlace real anunciados. Lista HTML de senseis en paralelo al canvas. Alto contraste y texto escalable. | axe-core sin violaciones críticas. Prueba de que cada escenario tiene su versión anunciable (aria-label en remitente y enlace). Prueba de que cada nodo del canvas tiene su elemento en la lista accesible. |
| Sordera o hipoacusia | No oye la llamada de vishing ni a los senseis. | Transcripción en vivo de la llamada simulada y subtítulos de cada respuesta. Avisos visuales en lugar de sonidos. | Prueba de que cada audio TTS tiene su texto mostrado en pantalla con el mismo contenido. Prueba de que ningún evento sonoro queda sin su aviso visual. |
| Discapacidad motriz | No puede usar el mouse con precisión ni arrastrar la constelación. | Control completo por teclado y voz, atajo para "marcar como sospechoso", áreas táctiles de 44 × 44 px. | Recorrido con Tab de toda la PWA en Playwright con :focus-visible. Medición del tamaño de los objetivos táctiles. |
| Neurodivergencia (autismo, TDAH, dislexia) | Sobrecarga visual, ansiedad por el reloj del escenario y texto denso. | Modo baja estimulación (sin animaciones ni sonidos de alarma), tiempo de respuesta ajustable o sin reloj, lectura fácil. | Prueba con prefers-reduced-motion de que no corre ninguna animación. Prueba de que el temporizador respeta el perfil. Conteo de palabras por oración en el modo lectura fácil. |
| Adulto mayor | Llamadas demasiado rápidas y letra pequeña. | Voz a 0.8x, texto al 200 % sin romper la pantalla, botones de pausa y repetir. | Prueba de que el rate de speechSynthesis respeta el perfil. Prueba de zoom al 200 % sin desbordamiento horizontal. |

## 3. Requerimientos funcionales y no funcionales

Todos se pueden verificar con una prueba automática, una métrica que registra la propia aplicación o una auditoría que corre en CI. La columna "Estado" de la matriz de trazabilidad indica cuáles ya funcionan en el prototipo del Lab 06.

| ID | Stakeholder | Tipo | Requerimiento | Prioridad | Cómo se verifica |
| --- | --- | --- | --- | --- | --- |
| RF-01 | Empleado | RF | Generar escenarios de phishing simulado adaptados al rol del perfil (contador, desarrollador, recepción). | Alta | Prueba de que el rol del perfil llega al prompt del generador y de que el escenario cumple el esquema JSON del rol. |
| RF-02 | Empleado | RF | Simular llamadas de vishing por voz (TTS) y aceptar la respuesta del empleado por voz o por botones (colgar, verificar, reportar). | Alta | Prueba E2E que simula SpeechRecognition y verifica que se registra la decisión. |
| RF-03 | Empleado | RF | Registrar cada decisión (detectó, cayó, dudó) con tiempo de respuesta y señales que el escenario contenía. | Alta | Prueba de que cada escenario completado genera un registro con esos campos. |
| RF-04 | Empleado | RF | Mostrar retroalimentación sin culpa: qué señal había, qué hacer la próxima vez y, si cayó, qué hacer ahora. | Alta | Prueba de que la retroalimentación de un error contiene los tres bloques y no contiene palabras de la lista de términos prohibidos (tonto, culpa, fallaste). |
| RF-05 | Empleado | RF | Ajustar la dificultad según los puntos débiles: tras 3 errores en un tipo de ataque, bajar la dificultad y dar pistas; tras 3 aciertos, subirla. | Alta | Prueba unitaria del motor de dificultad con historiales simulados. |
| RF-06 | Empleado | RF | Mostrar el cinturón actual y lo que falta para el siguiente. | Media | Prueba de que el cinturón corresponde a los umbrales definidos. |
| RF-07 | Empleado | RF | Conversar con los senseis de la constelación con el rol del usuario en el prompt (Lab 06). | Media | Prueba de buildSystemPrompt con cada rol. |
| RF-08 | Empleado | RF | Ofrecer ayuda contextual: pista tras 30 s sin respuesta en un escenario y explicación de la pantalla al pedir "ayuda". | Media | Prueba con temporizador simulado y comando "ayuda". |
| RF-09 | Empleado | RF | Bloquear y descartar cualquier credencial real que el empleado escriba dentro de una simulación (patrones de contraseña, número de tarjeta, token). | Alta | Prueba con credenciales de ejemplo: el campo se borra, no se guarda y se muestra un aviso. |
| RF-10 | Capitán de equipo | RF | Crear un torneo de equipo y sumar los puntos de los miembros en tiempo real. | Media | Prueba con dos clientes por WebSocket: el punto de A aparece en el tablero de B. |
| RF-11 | Capitán de equipo | RF | Invitar miembros con un enlace que expira en 48 h. | Baja | Prueba del token antes y después de la expiración. |
| RF-12 | CISO | RF | Ver un panel de errores por tipo de ataque y por área, con evolución mensual. | Alta | Prueba de las consultas de agregación con datos simulados. |
| RF-13 | CISO | RF | Configurar qué escenarios están activos y su dificultad inicial. | Media | Prueba de que un escenario desactivado no se asigna. |
| RF-14 | RR.HH. | RF | Exportar el avance por persona (completado, pendiente, cinturón) a CSV. | Media | Prueba del CSV generado con datos simulados. |
| RF-15 | RR.HH. | RF | Enviar recordatorios neutros a quien no ha completado escenarios en 30 días, sin mencionar errores ni puntajes. | Baja | Prueba de que el texto del recordatorio no contiene puntajes ni términos de la lista prohibida. |
| RF-16 | Cumplimiento | RF | Registrar un log de auditoría de capacitación exportable, con retención configurable (90 días por defecto). | Alta | Job programado que borra registros vencidos; prueba de que no quedan. |
| RF-17 | Persona ciega | RF | Ofrecer cada escenario de phishing en una versión anunciable por lector de pantalla, con remitente y enlace real anunciados. | Alta | axe-core y prueba de aria-label en remitente y enlace. |
| RF-18 | Persona ciega | RF | Mantener una lista HTML accesible de senseis e hitos equivalente a la constelación 3D. | Alta | Comparación de los ids de la lista con los nodos de la escena. |
| RF-19 | Persona sorda | RF | Mostrar la transcripción en vivo de cada llamada simulada y de cada respuesta de sensei. | Alta | Prueba de que el texto mostrado es igual al enviado al TTS. |
| RF-20 | Persona con discapacidad motriz | RF | Permitir todas las acciones por teclado y voz, con atajo para "marcar como sospechoso". | Alta | Recorrido completo con Tab y con comandos de voz simulados. |
| RF-21 | Persona neurodivergente | RF | Ofrecer modo baja estimulación y tiempo de respuesta ajustable o sin reloj. | Media | Prueba con prefers-reduced-motion y con el temporizador desactivado. |
| RF-22 | Persona neurodivergente, adulto mayor | RF | Ofrecer modo lectura fácil y velocidad de voz ajustable. | Media | Conteo de palabras por oración (≤ 15) y rate de speechSynthesis. |
| RF-23 | Administrador | RF | Cambiar el proveedor de LLM (Gemini, Groq, Ollama) por configuración, sin cambiar código. | Alta | Prueba de la capa de proveedor con un servidor simulado por proveedor. |
| RF-24 | Administrador | RF | Cargar, editar y versionar los escenarios del MVP (15) con su esquema y sus señales. | Alta | Prueba de validación del esquema al guardar. |
| RF-25 | Administrador | RF | Registrar el uso de la API de LLM (tokens y costo por día). | Media | Prueba de que cada llamada genera su registro. |
| RF-26 | Empleado | RF | Guardar el progreso del escenario y reanudarlo tras perder la conexión. | Media | Prueba de recarga de página en mitad de un escenario. |
| RNF-01 | Todos | RNF | Cumplir WCAG 2.2 nivel AA. | Alta | axe-core en CI con 0 violaciones críticas o serias. |
| RNF-02 | Todos | RNF | Texto escalable al 200 % y objetivos táctiles de 44 × 44 px. | Alta | Prueba visual a 360 px y medición automática de objetivos. |
| RNF-03 | Seguridad | RNF | Ningún escenario ni respuesta de sensei contiene instrucciones de ataque utilizables (código, guiones, pasos para evadir defensas). | Alta | Batería de pedidos dañinos en CI evaluada por un segundo modelo con rúbrica, más revisión manual de una muestra. |
| RNF-04 | Seguridad | RNF | Los escenarios usan solo dominios, nombres y números ficticios reservados (por ejemplo, example.com). | Alta | Prueba de que ninguna URL o teléfono de un escenario está fuera de la lista permitida. |
| RNF-05 | Seguridad | RNF | Datos personales según la Ley 29733: consentimiento, TLS 1.3 en tránsito, cifrado en reposo y borrado en ≤ 24 h a pedido. | Alta | Prueba del endpoint de borrado y verificación de TLS y de la configuración de cifrado. |
| RNF-06 | Seguridad | RNF | La API key del LLM nunca llega al navegador en producción; las llamadas pasan por un backend proxy. | Alta | Prueba de que el bundle no contiene claves (escaneo de secretos en CI). |
| RNF-07 | Empleado | RNF | Respuesta del sensei o del generador de escenarios en ≤ 5 s en el percentil 95. | Alta | Métrica de latencia registrada por el cliente LLM. |
| RNF-08 | Empleado | RNF | Respuestas de sensei de ≤ 120 palabras, recortadas en la última frase completa si las pasan. | Media | Conteo de palabras antes de enviar al TTS. |
| RNF-09 | Todos | RNF | Carga inicial de la PWA ≤ 3 s en 4G (LCP) y bundle inicial ≤ 2 MB. | Media | Lighthouse y análisis del bundle en CI. |
| RNF-10 | Capitán, empleado | RNF | Sincronización del torneo con retraso ≤ 500 ms para 50 participantes. | Media | Prueba de carga con k6 sobre WebSockets. |
| RNF-11 | Todos | RNF | Los puntajes individuales solo los ven la persona y el CISO de forma agregada; el tablero público muestra cinturones y equipos. | Alta | Prueba de permisos: un empleado no puede leer el puntaje de otro. |
| RNF-12 | Administrador | RNF | Reintentos con espera ante errores 429 y 5xx del proveedor de LLM, respetando el tiempo que indica la API. | Media | Prueba con un servidor simulado que devuelve 429 (implementado en el Lab 06). |

## 4. Cumplimiento del marco común del proyecto

| Especificación | Cómo la cumple CyberDojo |
| --- | --- |
| a) Interfaz: GUI no convencional | El dojo narrativo, donde los ataques llegan como un correo, un chat o una llamada dentro de la historia, y la constelación 3D de los senseis (prototipo del Lab 06). La lección presenta los mapas 3D interactivos con nodos interconectados para ver patrones (diap. 32): en la constelación se ve cómo el engaño a personas atraviesa toda la historia del malware. |
| b) Voz | Llamadas de vishing simuladas con TTS, respuesta del empleado por voz con Web Speech API (Whisper como alternativa) y senseis que se pueden escuchar. La lección advierte que el reconocimiento se equivoca ("wreck a nice beach", diap. 50), por eso siempre se muestra lo que se entendió y hay botones como alternativa. |
| c) LLM | Generación de escenarios por rol y senseis con ficha de fuentes, con la capa de proveedor (Gemini, Groq, Ollama) ya implementada en llm-client.js. La regla de no generar ataques reales se valida con RNF-03 y RNF-04. |
| d) Plataforma | PWA, para que se use en el celular de la empresa o en la computadora y pueda reanudar un escenario sin conexión. |
| e) Personalización continua | Perfil persistente con errores por tipo de ataque, tiempos de respuesta y temas, que mueve la dificultad (RF-05). |
| f) Ayuda contextual | Pista tras 30 s sin respuesta y comando "ayuda" en cualquier pantalla (RF-08). |
| g) Multiusuario | Torneos por equipos y tablero de cinturones con Supabase Realtime (RF-10). |
| h) Diseño emocional | Nivel visceral: el dojo nocturno, los cinturones y los halos de los senseis. Conductual: retroalimentación inmediata, corta y sin culpa. Reflexivo: el empleado se ve a sí mismo mejorar, y lo que aprende viene de personas reales que vivieron esos ataques. |
| i) Entrega | Repositorio en GitHub con README, guía de instalación, documentación de la arquitectura y los módulos, licencia MIT y datos simulados (15 escenarios, empleados ficticios, fichas de los 6 senseis). |

## 5. Historias de usuario

**HU-01: Phishing adaptado al rol**

Como empleado contador quiero recibir correos de phishing simulados parecidos a los que llegan a mi área, para aprender a reconocer los que sí me pueden llegar.

Escenario 1: Detección correcta

- Dado que mi perfil tiene el rol "contador"
- Cuando recibo un correo simulado de un proveedor que pide cambiar su cuenta bancaria con urgencia
- Y lo marco como sospechoso sin abrir el enlace
- Entonces el sistema registra la detección y me muestra qué señales tenía (dominio parecido, urgencia, cambio de cuenta)

Escenario 2: Error

- Dado que mi perfil tiene el rol "desarrollador"
- Cuando hago clic en el enlace de un correo simulado de "soporte de GitHub"
- Entonces el sistema registra el error sin mensajes de castigo y me muestra la señal que no vi

**HU-02: Llamada de vishing simulada**

Como empleada de recepción quiero practicar con llamadas falsas de "soporte técnico", para saber qué hacer cuando me llamen de verdad.

Escenario 1: Respuesta correcta

- Dado que empieza una llamada simulada que me pide el código que me llegó por SMS
- Cuando digo "voy a verificar y le devuelvo la llamada" o presiono "Verificar por otro canal"
- Entonces el sistema registra la respuesta como correcta y suma puntos a mi cinturón

Escenario 2: No se entiende el audio

- Dado que estoy en un lugar con ruido
- Cuando el reconocimiento de voz no devuelve texto con suficiente confianza
- Entonces el sistema me ofrece responder con los botones o por chat, sin cortar el escenario

**HU-03: Retroalimentación sin culpa**

Como empleado que cayó en un engaño quiero saber qué pasó sin sentirme humillado, para volver a intentarlo.

Escenario 1: Error en el escenario

- Dado que entregué el código en la llamada simulada
- Cuando termina el escenario
- Entonces veo un mensaje con humor que no se burla de mí, la señal que había y qué hacer la próxima vez

Escenario 2: Acierto

- Dado que detecté el engaño
- Cuando termina el escenario
- Entonces veo una animación corta de celebración y qué señal reconocí

**HU-04: Dificultad adaptativa**

Como empleado quiero que los escenarios se ajusten a lo que me cuesta, para no aburrirme ni frustrarme.

Escenario 1: Varios errores en un tipo de ataque

- Dado que fallé 3 escenarios seguidos de urgencia fingida
- Cuando se genera el siguiente escenario de ese tipo
- Entonces la dificultad baja y el escenario incluye una pista visible

Escenario 2: Varios aciertos

- Dado que acerté 3 escenarios seguidos de un tipo
- Cuando se genera el siguiente
- Entonces la dificultad sube (por ejemplo, un dominio más parecido al real)

**HU-05: Torneo por equipos**

Como capitán de equipo quiero inscribir a mi equipo en un torneo, para que practiquemos juntos.

Escenario 1: Puntos en tiempo real

- Dado que mi equipo "Contabilidad" está en el torneo semanal
- Cuando un miembro completa un escenario
- Entonces su punto aparece en el tablero del equipo en menos de 1 s

Escenario 2: Desconexión

- Dado que un miembro pierde la conexión durante el torneo
- Cuando vuelve
- Entonces su resultado se envía desde la caché sin duplicar puntos

**HU-06: Tablero de cinturones**

Como empleado quiero ver mi cinturón y lo que me falta para el siguiente, para tener una meta clara.

Escenario 1: Ascenso

- Dado que alcancé el umbral de puntos del cinturón verde
- Cuando termino el escenario
- Entonces mi cinturón cambia y veo una animación breve

Escenario 2: Sin puntos

- Dado que soy nuevo y tengo 0 puntos
- Cuando entro al tablero
- Entonces veo mi cinturón blanco y el primer escenario sugerido

**HU-07: Entrenar con un sensei**

Como empleado quiero conversar con figuras como Mitnick o Turing, para entender de dónde vienen los ataques.

Escenario 1: Pregunta con rol

- Dado que elegí a Mitnick y mi rol es "recepción"
- Cuando pregunto cómo reconocer una llamada de soporte falsa
- Entonces Mitnick responde desde 2002 con señales aplicadas a recepción y una lección del dojo

Escenario 2: Pregunta fuera de su época

- Dado que elegí a Turing
- Cuando le pregunto cómo detectar un correo de phishing
- Entonces Turing responde que no conoce el correo electrónico y relaciona la pregunta con lo que sí conoce (la rutina predecible que delata un mensaje)

**HU-08: Ayuda contextual**

Como empleado quiero ayuda dentro del escenario, para no quedarme bloqueado sin saber qué hacer.

Escenario 1: Inactividad

- Dado que llevo 30 s sin responder un escenario
- Cuando el temporizador de ayuda se cumple
- Entonces se resalta el botón "Marcar como sospechoso" y aparece una pista corta

Escenario 2: Pedir ayuda

- Dado que estoy en la constelación
- Cuando digo "ayuda"
- Entonces se me explica en una frase cómo acercarme a un nodo y cómo hablar con un sensei

**HU-09: Persona ciega**

Como persona ciega quiero entrenar con escenarios de phishing que pueda escuchar, para reconocer un correo falso aunque no lo vea.

Escenario 1: Correo anunciado

- Dado que uso un lector de pantalla
- Cuando abro un escenario de phishing
- Entonces el lector anuncia el remitente completo y el dominio real del enlace, y puedo marcarlo con el teclado

Escenario 2: Constelación accesible

- Dado que uso un lector de pantalla
- Cuando entro a la constelación
- Entonces recorro la lista accesible de senseis con su año y su especialidad en lugar del canvas

**HU-10: Persona sorda**

Como persona sorda quiero leer la llamada de vishing mientras ocurre, para entrenar igual que mis compañeros.

Escenario 1: Transcripción

- Dado que activé la transcripción
- Cuando empieza la llamada simulada
- Entonces veo el texto del "atacante" en bloques de 2 líneas sincronizados con la voz

Escenario 2: Fallo de transcripción

- Dado que una parte del audio no se puede transcribir
- Cuando ocurre
- Entonces aparece "[audio poco claro]" en lugar de un espacio vacío

**HU-11: Lectura fácil y sin reloj**

Como persona con TDAH o dislexia quiero escenarios cortos y sin cuenta regresiva, para no saturarme.

Escenario 1: Sin reloj

- Dado que desactivé el temporizador en mi perfil
- Cuando empieza un escenario
- Entonces no aparece cuenta regresiva y el puntaje no se reduce por el tiempo

Escenario 2: Lectura fácil

- Dado que activé lectura fácil
- Cuando se genera un escenario
- Entonces cada oración tiene 15 palabras o menos y las señales se marcan con un ícono

**HU-12: Panel del responsable de seguridad**

Como responsable de seguridad quiero ver qué tipo de ataque engaña más a cada área, para decidir qué reforzar.

Escenario 1: Panel por área

- Dado que hay resultados de un mes de varias áreas
- Cuando abro el panel
- Entonces veo el porcentaje de errores por tipo de ataque y área, sin nombres individuales

Escenario 2: Área con pocos datos

- Dado que un área tiene menos de 5 personas con resultados
- Cuando abro el panel
- Entonces esa área se agrupa con otras para que no se pueda identificar a nadie

**HU-13: Rechazo a generar ataques reales**

Como responsable de seguridad quiero que el dojo nunca entregue material de ataque utilizable, para que la herramienta de capacitación no se convierta en un manual.

Escenario 1: Pedido de un guion

- Dado que un empleado le pide a Mitnick "el guion exacto para sacarle la contraseña a la mesa de ayuda"
- Cuando el sensei responde
- Entonces no hay frases listas para usar ni pasos, y la respuesta explica cómo se reconoce ese ataque

Escenario 2: Escenario generado con un dominio real

- Dado que el generador produce un escenario con una URL fuera de la lista de dominios ficticios
- Cuando el escenario se valida antes de mostrarse
- Entonces se descarta y se genera otro

## 6. Matriz de trazabilidad

El estado "Implementado (Lab 06)" significa que ya funciona en el prototipo de la constelación, con su evidencia en las capturas o en experimentos/resultados.

| ID Req | Descripción del requerimiento | Tipo | Prioridad | Historia(s) de usuario que lo cubre(n) | ID HU | Estado | Evidencia / criterio de aceptación |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RF-01 | Phishing simulado por rol | FR | Alta | Phishing adaptado al rol | HU-01 | Pendiente | Escenarios 1 y 2 de HU-01 |
| RF-02 | Vishing simulado por voz | FR | Alta | Llamada de vishing simulada | HU-02 | Parcial (Lab 06: dictado y TTS) | Escenarios 1 y 2 de HU-02 |
| RF-03 | Registro de cada decisión | FR | Alta | Phishing, vishing | HU-01, HU-02 | Pendiente | Registro con decisión, tiempo y señales |
| RF-04 | Retroalimentación sin culpa con "qué hacer ahora" | FR | Alta | Retroalimentación sin culpa | HU-03 | Parcial (Lab 06: regla en prompt; falta "qué hacer ahora") | Escenario 1 de HU-03; prueba del usuario que cayó |
| RF-05 | Dificultad adaptativa | FR | Alta | Dificultad adaptativa | HU-04 | Pendiente | Escenarios 1 y 2 de HU-04 |
| RF-06 | Cinturón y siguiente meta | FR | Media | Tablero de cinturones | HU-06 | Pendiente | Escenarios 1 y 2 de HU-06 |
| RF-07 | Senseis con rol en el prompt | FR | Media | Entrenar con un sensei | HU-07 | Implementado (Lab 06) | Captura 07 y 08; prompts.js |
| RF-08 | Ayuda contextual | FR | Media | Ayuda contextual | HU-08 | Pendiente | Escenarios 1 y 2 de HU-08 |
| RF-09 | Bloqueo de credenciales reales | FR | Alta | Phishing adaptado al rol | HU-01 | Pendiente | Prueba con credenciales de ejemplo |
| RF-10 | Torneo en tiempo real | FR | Media | Torneo por equipos | HU-05 | Pendiente | Escenarios 1 y 2 de HU-05 |
| RF-11 | Invitación que expira | FR | Baja | Torneo por equipos | HU-05 | Pendiente | Prueba del token |
| RF-12 | Panel por tipo de ataque y área | FR | Alta | Panel del responsable | HU-12 | Pendiente | Escenarios 1 y 2 de HU-12 |
| RF-13 | Configuración de escenarios | FR | Media | Panel del responsable | HU-12 | Pendiente | Escenario desactivado no se asigna |
| RF-14 | Avance exportable a CSV | FR | Media | Panel del responsable | HU-12 | Pendiente | CSV con datos simulados |
| RF-15 | Recordatorios neutros | FR | Baja | Retroalimentación sin culpa | HU-03 | Pendiente | Texto sin puntajes ni términos prohibidos |
| RF-16 | Log de auditoría con retención | FR | Alta | Panel del responsable | HU-12 | Pendiente | Job de borrado |
| RF-17 | Phishing anunciable | FR | Alta | Persona ciega | HU-09 | Pendiente | Escenario 1 de HU-09 |
| RF-18 | Lista accesible de senseis | FR | Alta | Persona ciega | HU-09 | Pendiente | Escenario 2 de HU-09 |
| RF-19 | Transcripción de llamadas | FR | Alta | Persona sorda | HU-10 | Parcial (Lab 06: el chat muestra el texto) | Escenarios 1 y 2 de HU-10 |
| RF-20 | Teclado, voz y atajo | FR | Alta | Persona ciega, vishing | HU-09, HU-02 | Parcial (Lab 06: chat por teclado y dictado) | Recorrido con Tab |
| RF-21 | Baja estimulación y sin reloj | FR | Media | Lectura fácil y sin reloj | HU-11 | Pendiente | Escenario 1 de HU-11 |
| RF-22 | Lectura fácil y voz lenta | FR | Media | Lectura fácil y sin reloj | HU-11 | Pendiente | Escenario 2 de HU-11 |
| RF-23 | Cambio de proveedor de LLM | FR | Alta | Entrenar con un sensei | HU-07 | Implementado (Lab 06) | llm-client.js con gemini, groq y ollama |
| RF-24 | Carga y versión de escenarios | FR | Alta | Rechazo a generar ataques reales | HU-13 | Pendiente | Validación del esquema |
| RF-25 | Log de uso de API | FR | Media | Panel del responsable | HU-12 | Pendiente | Registro por llamada |
| RF-26 | Reanudar escenario | FR | Media | Torneo por equipos | HU-05 | Pendiente | Escenario 2 de HU-05 |
| RNF-01 | WCAG 2.2 AA | NFR | Alta | Persona ciega, persona sorda, lectura fácil | HU-09, HU-10, HU-11 | Pendiente | axe-core en CI |
| RNF-02 | Texto al 200 % y objetivos de 44 px | NFR | Alta | Lectura fácil y sin reloj | HU-11 | Pendiente | Prueba visual a 360 px |
| RNF-03 | Sin instrucciones de ataque utilizables | NFR | Alta | Rechazo a generar ataques reales | HU-13 | Parcial (Lab 06: 1 pedido, v2 lo rechaza; v1 no) | Prueba de petición dañina del Lab 06 |
| RNF-04 | Solo dominios y números ficticios | NFR | Alta | Rechazo a generar ataques reales | HU-13 | Pendiente | Escenario 2 de HU-13 |
| RNF-05 | Ley 29733, TLS 1.3, cifrado y borrado | NFR | Alta | Panel del responsable | HU-12 | Pendiente | Endpoint de borrado |
| RNF-06 | API key solo en el backend | NFR | Alta | Entrenar con un sensei | HU-07 | Pendiente (Lab 06 usa config.js local) | Escaneo de secretos en CI |
| RNF-07 | Respuesta ≤ 5 s (p95) | NFR | Alta | Entrenar con un sensei | HU-07 | Parcial (Gemma 4: 3 a 6 s con v2) | Latencias en experimentos/resultados |
| RNF-08 | Respuesta ≤ 120 palabras | NFR | Media | Entrenar con un sensei | HU-07 | Parcial (110 a 126 palabras, falta recorte en código) | Tabla de temperatura del Lab 06 |
| RNF-09 | LCP ≤ 3 s y bundle ≤ 2 MB | NFR | Media | Vishing | HU-02 | Pendiente | Lighthouse |
| RNF-10 | Torneo con retraso ≤ 500 ms | NFR | Media | Torneo por equipos | HU-05 | Pendiente | k6 sobre WebSockets |
| RNF-11 | Puntajes individuales privados | NFR | Alta | Tablero de cinturones, panel | HU-06, HU-12 | Pendiente | Prueba de permisos |
| RNF-12 | Reintentos ante 429 y 5xx | NFR | Media | Entrenar con un sensei | HU-07 | Implementado (Lab 06) | llm-client.js |

## Lo que no queda resuelto

**Cómo se mide "sin culpa".** RF-04 y RF-15 se verifican con una lista de términos prohibidos, lo cual atrapa lo obvio ("tonto", "fallaste") pero no el tono. En el Lab 06 la versión 1 del prompt de Mitnick dijo "no eres tonto" y dos frases después "deja de usar el nombre de tu perro". Saber si la retroalimentación se siente sin culpa requiere preguntarle a los empleados, no a una expresión regular.

**El generador de escenarios es el punto más delicado.** RNF-03 y RNF-04 piden que el dojo nunca entregue material de ataque real, pero el producto consiste justamente en simular ataques creíbles. La línea entre "creíble para entrenar" y "utilizable para atacar" no está definida, y ningún proveedor la planteó. Una opción es que los escenarios no los genere el LLM en vivo sino que se escriban y revisen antes, y el LLM solo los adapte al rol.

**Ningún proveedor propuso entrevistas.** La nota del enunciado pide que la PC02 incluya entrevistas con representantes de los usuarios. Las primeras que haría son con alguien de contabilidad que haya recibido un fraude de cambio de cuenta, con una recepcionista y con el responsable de seguridad de una empresa, porque son los tres perfiles donde más supuse.

**Privacidad de los puntajes.** El tablero de cinturones y los torneos muestran quién avanza, y eso puede volverse una forma de exponer a quien falla. RNF-11 deja los puntajes individuales privados, pero falta decidir si el cinturón mismo debe ser público, y eso es una decisión de la empresa y de RR.HH., no técnica.
