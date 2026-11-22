# Diseño de VUI con IA_ Flujos, Herramientas.pdf

Diseño de VUI con IA:

## Flujos, Herramientas y

CC451 Interacción Humano Computadora

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-001-000.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-001-001.png>)

## AGENDA

01.

Arquitecturas y RAG

04.

02. Ética y futuro

Diseño y herramientas

03.

Casos y mejores

prácticas

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-002-002.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-002-003.png>)

01

Arquitecturas

y RAG

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-003-004.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-003-005.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-003-006.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-003-007.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-003-008.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-003-009.png>)

## Arquitecturas híbridas para

## VUI

### Combinación de Intents y LLMs

Las VUI modernas integran intents tradicionales con LLMs para balancear velocidad, costo y calidad. Consultas simples se manejan con un intent router rápido y económico, mientras que las complejas se procesan con LLMs, mejorando la experiencia del usuario sin sacrificar eficiencia.

### Ventajas de la Arquitectura Híbrida

Esta arquitectura híbrida permite respuestas deterministas para operaciones críticas y conversaciones naturales para consultas abiertas. Reduce costos y latencia, mientras mejora la experiencia del usuario, ofreciendo una solución versátil y eficiente.

### Ejemplo Práctico

Por ejemplo, en un sistema de pedido de pizza, consultas sencillas como 'cancelar orden' se procesan rápidamente con intents, mientras que consultas complejas como 'qué me recomiendas para una cena romántica' se manejan con LLMs para ofrecer respuestas personalizadas.

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-004-010.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-004-011.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-004-012.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-004-013.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-004-014.png>)

## Retrieval Augmented

## Generation

## Definición y Funcionamiento

RAG añade información externa al contexto del LLM en tiempo real. Convierte la pregunta en un vector, busca documentos relevantes en una base de datos vectorial, inserta fragmentos en el prompt y genera una respuesta basada en hechos, evitando alucinaciones y mejorando la precisión.

## Importancia en VUI

## Empresariales

Es esencial para VUI empresariales porque permite actualizar el conocimiento sin reentrenar el modelo, citar fuentes para aumentar la confianza y precisión, y manejar consultas específicas de la empresa de manera efectiva.

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-005-015.png>)

## Pipeline RAG paso a paso

## Fragmentación y Embebiendo

El flujo RAG comienza con documentos que se fragmentan en chunks, se embeben y se almacenan en una base de datos vectorial. Esto permite una búsqueda eficiente de información relevante en tiempo real.

### Consulta y Recuperación Generación de Respuesta Ejemplo Práctico

Cuando el usuario pregunta, el El LLM genera una respuesta Por ejemplo, si un usuario pregunta sistema embebe la consulta, fundamentada en la información sobre la política de devoluciones, el recupera los k fragmentos más recuperada, que luego se convierte sistema recupera fragmentos similares de la base de datos, los en voz mediante TTS, relevantes del manual de la empresa, ordena y añade al prompt junto con proporcionando una respuesta los añade al prompt y el LLM genera instrucciones claras para el LLM. natural y bien informada al usuario. una respuesta precisa y actualizada.

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-006-016.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-006-017.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-006-018.png>)

02

Diseño y

herramientas

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-007-019.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-007-020.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-007-021.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-007-022.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-007-023.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-007-024.png>)

## Principios de diseño

## conversacional

## Personalidad Coherente

Una VUI debe tener una personalidad coherente y apropiada al dominio. Por ejemplo, un banco usa un tono formal y vocabulario técnico, mientras que un servicio de delivery es casual y entusiasta. Esto mejora la confianza del usuario.

## Documentación de Guía de

## Voz

Definir y documentar una guía de voz garantiza uniformidad entre desarrolladores y actualizaciones futuras. Incluye nivel de humor, reacciones empáticas y estilo visual para mantener la consistencia en toda la experiencia del usuario.

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-008-025.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-008-026.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-008-027.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-008-028.png>)

## Progressive disclosure

## inteligente

## Evitar Saturación de Opciones

Evita saturar al usuario con demasiadas opciones. Presenta 2-3 elecciones principales y revela sub-menús según la respuesta del usuario. Esto reduce la carga cognitiva y mejora la experiencia.

### Permitir Interrupciones

Permite que el usuario interrumpa el flujo en cualquier momento y ofrece una opción de escape tipo '¿qué más puedo hacer?'. Esto mejora la flexibilidad y la satisfacción del usuario.

### Ejemplo Práctico

Por ejemplo, en lugar de listar diez categorías, pregunta '¿Quieres comida o bebida?' y luego profundiza. Esto acorta el diálogo y mejora la tasa de éxito.

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-009-029.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-009-030.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-009-031.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-009-032.png>)

## Divulgacion Progresiva

## Mantener el enfoque de

## atencion, reduciendo

## desorden, confusion y carga

## de trabajo cognitivo

Esta técnica mejora la usabilidad al presentar solo los datos mínimos requeridos para la tarea en cuestión

## Formas de responder

Yo: Max, ¿qué puedes hacer por mí? Max: Puedo programar alarmas para ti. También puedo establecer recordatorios. ¿Quieres escuchar algunas cosas más que puedo hacer?

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-010-033.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-010-034.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-010-035.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-010-036.png>)

Confirmaciones según

riesgo

Ajuste de Confirmación

Ajusta el nivel de confirmación a riesgo y confianza del sistema. Bajo riesgo + alta confianza: confirmación implícita. Alto riesgo + baja confianza: repetición explícita y verbal. Esto reduce fricción sin sacrificar seguridad.

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-011-037.png>)

## Prevención versus

## corrección

## Diseño para Prevenir Errores

Diseña para evitar errores antes que corregirlos. Usa defaults inteligentes, validación en tiempo real y clarificación proactiva. En voz, corregir es costoso;

## Ejemplo Práctico

prevenir ahorra turnos y frustración.

Por ejemplo, ante 'quiero 50 pizzas' advierte límite de 10 y ofrece asesor. En voz, la corrección es costosa; prevenir ahorra turnos y frustración.

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-012-038.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-012-039.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-012-040.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-012-041.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-012-042.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-012-043.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-012-044.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-012-045.png>)

## Aprovechar el contexto

## Tres formas de contexto

Contexto fisico: Donde esta? Que esta Haciendo?

## Contexto conversacional

Contexto Emocional: - Cual es su estado mental en el contexto - De que estaba hablando? fisico? -Seguimos hablando de lo mismo o la conversacion ya - Existe algun problema que el asistente cambio? pueda resolver en ese momento?

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-013-046.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-013-047.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-013-048.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-013-049.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-013-050.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-013-051.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-013-052.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-013-053.png>)

## Cooperar y responder

## Queremos saber mas sobre el

## individuo con el que

## conversamos

Desarrollar un sentido de la confianza para construir una “Relacion” o el habito de conversar.

## Formas de responder

1. Si la pregunta es vaga, solicite más detalles.

2. Si la respuesta es No, sugiera una alternativa o muestre una forma de satisfacer dicho propósito.

3. Dar más de lo esperado. Esto no quiere decir que el asistente suelta cada bit de información que tiene sobre el tema.

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-014-054.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-014-055.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-014-056.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-014-057.png>)

## Variedad

## Los humanos son quizás la

## única especie con el

concepto de aburrimiento.

Para cualquier expresión dada, por lo general, existen algunas alternativas conversacionales que se pueden utilizar.

Domingo 7AM Domingo 7AM Yo: ¿Cómo estás? Yo: ¿Cómo estás? Max : estoy bien Max: Estoy bien, tomando Lunes 22:00 el sol ahora mismo en mi Yo: ¿Cómo estás? espacio digital. Max : estoy bien . Jueves 7PM Yo: ¿Cómo estás? Lunes 22:00 Max : estoy bien Yo: ¿Cómo estás? Max: En este momento, estoy feliz porque disfrutaste tu viaje a Arequipa.

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-015-058.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-015-059.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-015-060.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-015-061.png>)

Personalidad Los humanos realmente queremos entender el mundo que nos rodea. Una forma de hacerlo es proyectar una

### personalidad al objeto con el que interactuamos y

## Una caracteristica que

tratar de entenderlo o ‘leerlo ’.

## valoramos

Los objetos con los que los humanos Esto también es aplicable a las voces incorpóreas: más interactuamos en nuestras vidas Supongamos que usted llama a un extraño por son otras personas. Por esta razón teléfono. ponemos más esfuerzo estudiando Inmediatamente, creará una persona para esa voz . sus rostros; tratando de entender Comenzará con el género, luego hará suposiciones cómo se sienten, sus pensamientos, sobre edad, altura, peso, etc. Lo mismo sucede etc. Esta es una característica del cuando interactuamos con la voz de un asistente. instinto de supervivencia.

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-016-062.png>)

Personalidad Los humanos realmente queremos entender el mundo que nos rodea. Una forma de hacerlo es proyectar una

### personalidad al objeto con el que interactuamos y

## Una caracteristica que

tratar de entenderlo o ‘leerlo ’.

## valoramos

Definir la personalidad: Se puede  utilizar El modelo Big 5 – de rasgos de personalidad - OCEAN mide aspectos como la apertura, la  escrupulosidad, la extroversión, la amabilidad y el neuroticismo.

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-017-063.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-017-064.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-017-065.png>)

Personalidad

Una caracteristica que valoramos

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-018-066.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-018-067.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-018-068.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-018-069.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-018-070.png>)

Reflejar la personalidad a lo largo de la

## Personalidad

conversación:

## Una caracteristica que valoramos

hay escenarios en los que La personalidad resalta con más fuerza. Por ejemplo, el saludo ( debe diseñarse cuidadosamente para mostrar los valores y razgos deseados.

Chatgpt -4o

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-019-071.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-019-072.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-019-073.png>)

Personalidad y el tono de voz

Una caracteristica que valoramos

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-020-074.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-020-075.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-020-076.png>)

## Voiceflow y plataformas

## 2025

## Alternativas en el Mercado

## Voiceflow: Diseño Visual

Alternativas: Botpress open-source, Voiceflow lidera el diseño visual con integración LLM: Dialogflow CX empresarial, Amazon Lex arrastrar bloques Speak, Capture, If, API y AI; V2 con Alexa. Eligen según control, conectar con GPT-4 o Claude sin código; subir presupuesto y canal de despliegue. documentos para RAG; probar flujos en canvas.

## Ejemplo Práctico

Por ejemplo, Voiceflow permite crear un flujo simple en vivo, integrar LLMs y probar interacciones en tiempo real, facilitando el desarrollo y la iteración rápida.

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-021-077.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-021-078.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-021-079.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-021-080.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-021-081.png>)

03

Casos y

mejores

prácticas

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-022-082.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-022-083.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-022-084.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-022-085.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-022-086.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-022-087.png>)

## Case study: Pizza Express

## Implementación Exitosa

→ → Ejemplo real: VUI reduce tiempo de orden de 4 minutos a 90 segundos. Arquitectura: Whisper Intent Router Dialog Manager para órdenes simples; consultas abiertas van a GPT-4 con RAG sobre menú.

## Resultados y Claves

Resultados: 95 % comprensión, 78 % tasa éxito sin intervención humana, ahorro 30 % costo operativo. Claves: entrenar RAG con FAQs reales, logs continuos para ajustar router, TTS con voz local para conexión cultural.

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-023-088.png>)

## Manejo de quejas con

## empatía

## Detección de Frustración Evitar Excusas Corporativas

Al detectar frustración, la VUI cambia Evita excusas corporativas genéricas; enfócate en la tono: habla más lento, usa palabras reparación. Añade cupón descuento y opción humana si empáticas y ofrece soluciones concretas. persisten insultos. Mide NPS* post-interacción para ajustar Ejemplo: 'Lamento que tu pizza haya respuestas. llegado fría. Te envío una nueva sin cargo o reembolso completo. Tu ticket * El NPS (Net Promoter Score) es una métrica que mide la lealtad y satisfacción del cliente es C789.' a través de una sola pregunta: "En una escala del 0 al 10, ¿qué tan probable es que recomiendes nuestro servicio/producto?".

## Ejemplo Práctico

Por ejemplo, si un usuario se queja de una pizza fría, la VUI responde con empatía, ofrece una solución inmediata y un cupón de descuento, mejorando la satisfacción del cliente.

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-024-089.png>)

## Testing conversacional real

## Evaluación con Usuarios

## Reales

Evalúa con usuarios reales en entorno ruidoso. Define métricas: tasa éxito tarea, tiempo promedio, turnos por diálogo, satisfacción post-llamada. Usa un test A/B para probar frases de confirmación. Recoge logs de fallos: categoriza por tipo (ASR, NLU, lógica) y prioriza.

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-025-090.png>)

Como usar AI, chatbots, y Famework de Wharton U . humanos en la practica? Antes de pensar en cómo optimizar tu chatbot de IA, ¿estás seguro de que deberías usar uno?

Paper: Reimagining Customer Service Journeys with LLMs: A Framework for Chatbot Design and Workflow Integration

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-026-091.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-026-092.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-026-093.png>)

## Como usar AI, chatbots, y

### Famework de Wharton U

.

## humanos en la practica?

## Situacion 1: - Usar Chat Bots

Cuándo usarla: En industrias de alto volumen, orientadas a tareas repetitivas y de bajo riesgo, como viajes, comercio minorista, logística y hostelería.

Ejemplos: La IA gestiona consultas de facturación, seguimiento de equipaje y actualizaciones de vuelos sin intervención humana.

La IA gestiona actualizaciones del estado de reembolsos y el seguimiento de pedidos para miles de clientes.

Cómo funciona: La IA opera de forma independiente, con auditorías humanas ocasionales para garantizar la precisión y el rendimiento.

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-027-094.png>)

## Como usar AI, chatbots, y

### Famework de Wharton U

.

## humanos en

### Situacion 2: - Usar Chat Bots de IA, con una

### ligera supervicion humana

## la practica?

Cuándo usarla: Procesamiento de historiales médicos, informes financieros, comercio electrónico, banca en línea, atención al cliente gubernamental o reducción de la carga de trabajo humana en tareas repetitivas manteniendo la calidad mediante la supervisión.

Ejemplos: La IA interpreta las imágenes y prepara los informes de diagnóstico iniciales. Los radiólogos los aprueban o modifican antes de finalizarlos. La IA gestiona el chat en vivo para el seguimiento de pedidos y consultas sobre productos. Los humanos intervienen en los casos complejos. La IA se encarga de las consultas y los problemas más comunes, derivando los problemas no resueltos al personal de TI.

Cómo funciona: La IA redacta respuestas o gestiona las interacciones. Los humanos revisan el contenido antes de enviarlo o supervisan las interacciones en tiempo real e intervienen cuando es necesario.

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-028-095.png>)

## Como usar AI, chatbots, y

### Famework de Wharton U

.

## humanos

## Situacion 3: - Usar Humanos, teniendo

## en la practica?

## la IA como asistente

Cuándo usarla: Consultas médicas, asesoría financiera, centros de atención telefónica complejos, reclamaciones de seguros, revisión de documentos legales y resolución de disputas con clientes.

Ejemplos: Durante las llamadas con los pacientes, si una enfermera proporciona información incorrecta sobre el copago u omite instrucciones postoperatorias cruciales, la IA lo detecta inmediatamente para su corrección. La IA supervisa a los asesores financieros para garantizar el cumplimiento de las políticas de inversión durante las llamadas con los clientes. La IA sugiere acuerdos de indemnización, pero los peritos toman la decisión final.

Cómo funciona: La IA monitoriza las conversaciones humanas en tiempo real para detectar errores y ofrece apoyo en la toma de decisiones sugiriendo opciones. Los humanos mantienen el control final sobre las decisiones y las respuestas.

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-029-096.png>)

## Como usar AI, chatbots, y

### Famework de Wharton U

.

## humanos en la practica?

Situacion 4: - Usar Humanos.

Cuándo usarla: Industria legal, industria con estrictas regulaciones y empresas donde la precisión es fundamental.

Ejemplos: Un centro de llamadas donde las enfermeras responden preguntas preoperatorias, como "¿Cuándo es mi última comida antes de la cirugía?". La IA puede revisar las transcripciones a posteriori para garantizar un asesoramiento médico coherente. Bufetes de abogados que gestionan las consultas de los clientes directamente con los abogados. La IA puede auditar las conversaciones para mejorar la calidad, pero no interfiere en tiempo real.

Cómo funciona: Las personas gestionan todas las interacciones. Aun así, conviene usar la IA para revisar las conversaciones posteriormente e identificar errores y tendencias..

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-030-097.png>)

04

Ética y futuro

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-031-098.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-031-099.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-031-100.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-031-101.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-031-102.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-031-103.png>)

## Ethical design checklist

### 1. Transparencia y

## Consentimiento

Verifica si: ¿usuario sabe que habla con IA? ¿Puede borrar grabaciones? ¿Hay un indicador visual cuando micrófono activo? ¿Se evita la recolección de datos sensibles sin consentimiento? Se Implementa el consentimiento granular y la data retention mínima.

### 2. Auditoría de Sesgos

Se Audita sesgo de ASR por género o acento?. Documenta en la política de privacidad de forma clara y accesible. El objetivo es permitir decisiones informadas y el control total del usuario sobre sus datos.

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-032-104.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-032-105.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-032-106.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-032-107.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-032-108.png>)

## Ética y privacidad en VUI

### 3. Riesgos de la Voz

## Biométrica

La voz es biométrica: puede identificar emociones, estado de salud, origen. Riesgos: voiceprint sin consentimiento, micrófonos siempre activos, filtración

### 4. Mitigación de Riesgos

conversaciones ambientales. Mitiga: cifrar audio en tránsito y reposo, indicador visual de grabación, permitir opt-out de almacenamiento, anonimizar logs, auditar sesgos ASR por género o acento, cumplir GDPR/CCPA,

y la Ley 29733: que exige la protección de datos personales en Perú

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-033-109.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-033-110.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-033-111.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-033-112.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-033-113.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-033-114.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-033-115.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-033-116.png>)

## Tendencias 2025-2027

## VUI Ambientales Proactivas Emotional Intelligence

VUI ambientales proactivas detectan contexto y ofrecen VUI con emotional intelligence detecta ayuda sin comando. Por ejemplo, detecta que te estás frustración, urgencia o satisfacción en el tono vistiendo y sugiere la temperatura afuera. de voz y adapta respuestas en tiempo real para mejorar la interacción.

## Continuous Conversations

No más 'wake words'. VUI entiende contexto de ambiente, sabe cuándo el usuario le habla vs. habla con otros, manteniendo conversaciones fluidas y naturales.

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-034-117.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-034-118.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-034-119.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-034-120.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-034-121.png>)

## Desafíos pendientes

## Problemas y desafios

Problema cocktail party: separar múltiples voces y ruido. Long-form understanding: recordar detalles tras 30 min. Cultural nuance: humor e ironía locales. Trust: verificar veracidad sin degradar UX. Regulation: leyes lentas vs. tecnología rápida.

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-035-122.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-035-123.png>)

Próximos pasos

Resumen

Resumen: evolución desde comandos a IA conversacional, fundamentos técnicos modernos, principios diseño empático, arquitecturas híbridas y RAG, consideraciones éticas y producción.

Recursos y Oportunidades

Recursos:

Effective AI Chatbots

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-036-124.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-036-125.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-036-126.png>)

![](<Diseño de VUI con IA_ Flujos, Herramientas_files/img-036-127.png>)
