# vui_sesion01-v2.pdf

Interfaces de

Voz y IA

Diseño Moderno de VUI en la Era de la IA

Generativa

CC451 - Interacción Humano Computadora Sesión 1: Fundamentos y Tecnología

![](vui_sesion01-v2_files/img-001-000.png)

![](vui_sesion01-v2_files/img-001-001.png)

Agenda de la Clase

01 05 Evolución de las VUI Principios de Diseño De comandos a conversaciones naturales Más allá de los comandos

02 06 Fundamentos Técnicos Herramientas 2024-2025

ASR, NLU y síntesis de voz Voiceflow y alternativas 03 07 IA Generativa y LLMs Casos de Estudio Proyecto práctico ChatGPT, Claude, Gemini 04 Arquitectura Moderna Sistemas híbridos y pipelines

Duración: 2 sesiones de 90 minutos • Enfoque práctico para ingenieros

Sesión 1 Fundamentos y

Tecnología

Evolución técnica desde comandos simples hasta conversaciones inteligentes impulsadas por IA

Evolución de las VUI: Tres Generaciones

Primera Generación Segunda Generación Tercera Generación

2011-2019 2020-2023 2023-2026

Basadas en Intents y Slots (Entities) con NLU Avanzado con BERT y Transformers. LLMs e IA Generativas para comandos estructurados. Siri inicial, Mejor comprensión contextual y conversaciones verdaderamente Alexa Skills básicas. Limitaciones en personalización limitada. Alexa Skill naturales. Comprensión profunda del flexibilidad y manejo de variaciones Flows, Google Assistant Continued contexto y capacidad de razonamiento. lingüísticas. Conversation. ChatGPT Voice, Claude, Gemini Live.

No estamos reemplazando VUI tradicionales, sino expandiendo capacidades. Los sistemas modernos combinan ambos enfoques.

### MODERN VOICE AI · PIPELINE

## Pipeline de un VUI Moderno

⚡

### OBJETIVO: <700 ms

Pipeline Completo de VUI Moderno De la voz del usuario a la respuesta natural en 8 etapas

### 1 2 3 4

### ETAPA 01 · ENTRADA ETAPA 02 ETAPA 03 ETAPA 04

🎤 👂 📝 🧠

### Captura de Audio Wake Word ASR — Voz a Texto NLU — Comprensión

AEC · VAD · Reducción de ruido Detección local de activación Reconocimiento en streaming Extracción de Intención + Slots → señal limpia y segmentada → bajo consumo · privacidad → transcripción parcial en vivo → ¿qué quiere y con qué detalles?

CONTINÚA EL FLUJO

### NÚCLEO

### 5 6 7 8

### ETAPA 05 ETAPA 06 ETAPA 07 ETAPA 08 · SALIDA

🤖 ✍️ 🔊 🎧

### DM + Agente LLM NLG — Respuesta TTS — Síntesis de Voz Reproducción + Barge-in

Contexto · Razonamiento · Tools Texto final coherente Texto → Voz en streaming Salida de audio al usuario → decide acción y genera respuesta → fusionado con el LLM → audio antes de terminar el texto → interrupción natural permitida

⚡ El secreto del diseño moderno: Streaming + Asincronía 1. ASR 2. NLU 3. DIÁLOGO 4. NLG 5. TTS 🔹 ASR en streaming 🔹 TTS en streaming 🔹 Pipeline productor-consumidor texto parcial mientras habla audio parcial mientras genera etapas asíncronas sin bloqueo Voz a texto Comprensión Lógica Generación Síntesis 🔹 🔹 🔹

### Objetivo: <700 ms Barge-in natural Wake Word local

al primer audio percibido interrumpe al asistente hablando privacidad y bajo consumo

Los LLMs modernos pueden reemplazar pasos 2-4 en un solo modelo, pero mantener componentes separados proporciona más

### PIPELINE VUI MODERNO · ASR · NLU · DM/LLM · NLG · TTS · BARGE-IN

control y menor costo. Arquitectura asíncrona en tiempo real para interacción natural

![](vui_sesion01-v2_files/img-005-002.png)

![](vui_sesion01-v2_files/img-005-003.png)

![](vui_sesion01-v2_files/img-005-004.png)

![](vui_sesion01-v2_files/img-005-005.png)

![](vui_sesion01-v2_files/img-005-006.png)

![](vui_sesion01-v2_files/img-005-007.png)

![](vui_sesion01-v2_files/img-005-008.png)

![](vui_sesion01-v2_files/img-005-009.png)

![](vui_sesion01-v2_files/img-005-010.png)

![](vui_sesion01-v2_files/img-005-011.png)

![](vui_sesion01-v2_files/img-005-012.png)

![](vui_sesion01-v2_files/img-005-013.png)

![](vui_sesion01-v2_files/img-005-014.png)

![](vui_sesion01-v2_files/img-005-015.png)

![](vui_sesion01-v2_files/img-005-016.png)

![](vui_sesion01-v2_files/img-005-017.png)

![](vui_sesion01-v2_files/img-005-018.png)

![](vui_sesion01-v2_files/img-005-019.png)

![](vui_sesion01-v2_files/img-005-020.png)

![](vui_sesion01-v2_files/img-005-021.png)

Pipeline Completo de VUI Moderno

### MODERN VOICE AI · PIPELINE

### Pipeline de un VUI Moderno

⚡ OBJETIVO: <700 ms

### 1. Captura y Preprocesamiento de

De la voz del usuario a la respuesta natural en 8 etapas

### Audio

### 1 2 3 4

### ETAPA 01 · ENTRADA ETAPA 02 ETAPA 03 ETAPA 04

Es la puerta de entrada. El dispositivo captura la 🎤 Captura de Audio 👂 Wake Word 📝 ASR — Voz a Texto 🧠 NLU — Comprensión voz del usuario y aplica técnicas para mejorar la AEC · VAD · Reducción de ruido Detección local de activación Reconocimiento en streaming Extracción de Intención + Slots → señal limpia y segmentada → bajo consumo · privacidad → transcripción parcial en vivo → ¿qué quiere y con qué detalles? calidad de la señal antes de procesarla. Esto incluye: CONTINÚA EL FLUJO

### NÚCLEO

Cancelación de Eco Acustico (AEC): Para que el

### 5 6 7 8

### ETAPA 05 ETAPA 06 ETAPA 07 ETAPA 08 · SALIDA

micrófono no se sature con la propia voz del 🤖 ✍️ 🔊 🎧

### DM + Agente LLM NLG — Respuesta TTS — Síntesis de Voz Reproducción + Barge-in

Contexto · Razonamiento · Tools Texto final coherente Texto → Voz en streaming Salida de audio al usuario asistente. → → → → decide acción y genera respuesta fusionado con el LLM audio antes de terminar el texto interrupción natural permitida

Detección de Actividad de Voz (VAD): Identifica ⚡ El secreto del diseño moderno: Streaming + Asincronía cuándo el usuario está hablando y cuándo hay 🔹 ASR en streaming 🔹 TTS en streaming 🔹 Pipeline productor-consumidor silencio para segmentar el audio correctamente. texto parcial mientras habla audio parcial mientras genera etapas asíncronas sin bloqueo 🔹 Objetivo: <700 ms 🔹 Barge-in natural 🔹 Wake Word local al primer audio percibido interrumpe al asistente hablando privacidad y bajo consumo Reducción de Ruido: Filtra sonidos de fondo

### PIPELINE VUI MODERNO · ASR · NLU · DM/LLM · NLG · TTS · BARGE-IN

para aislar la voz humana Arquitectura asíncrona en tiempo real para interacción natural

![](vui_sesion01-v2_files/page-006.png)

Pipeline Completo de VUI Moderno

### MODERN VOICE AI · PIPELINE

### Pipeline de un VUI Moderno

⚡ OBJETIVO: <700 ms

### 2. Detección de Palabra de Activación

De la voz del usuario a la respuesta natural en 8 etapas

### (Wake Word)

### 1 2 3 4

### ETAPA 01 · ENTRADA ETAPA 02 ETAPA 03 ETAPA 04

🎤 Captura de Audio 👂 Wake Word 📝 ASR — Voz a Texto 🧠 NLU — Comprensión Para evitar que el sistema esté siempre AEC · VAD · Reducción de ruido Detección local de activación Reconocimiento en streaming Extracción de Intención + Slots → señal limpia y segmentada → bajo consumo · privacidad → transcripción parcial en vivo → ¿qué quiere y con qué detalles? escuchando, se utiliza un detector de CONTINÚA EL FLUJO palabra de activación. El dispositivo

### NÚCLEO

### 5 6 7 8

### ETAPA 05 ETAPA 06 ETAPA 07 ETAPA 08 · SALIDA

permanece en un estado de bajo 🤖 ✍️ 🔊 🎧

### DM + Agente LLM NLG — Respuesta TTS — Síntesis de Voz Reproducción + Barge-in

Contexto · Razonamiento · Tools Texto final coherente Texto → Voz en streaming Salida de audio al usuario consumo hasta que "oye" una frase → → → → decide acción y genera respuesta fusionado con el LLM audio antes de terminar el texto interrupción natural permitida específica (ej. "Oye, asistente", "Okay ⚡ El secreto del diseño moderno: Streaming + Asincronía Nabu"). En muchos dispositivos 🔹 ASR en streaming 🔹 TTS en streaming 🔹 Pipeline productor-consumidor texto parcial mientras habla audio parcial mientras genera etapas asíncronas sin bloqueo modernos, esta detección se realiza 🔹 Objetivo: <700 ms 🔹 Barge-in natural 🔹 Wake Word local al primer audio percibido interrumpe al asistente hablando privacidad y bajo consumo localmente (en el propio hardware) para

### PIPELINE VUI MODERNO · ASR · NLU · DM/LLM · NLG · TTS · BARGE-IN

Arquitectura asíncrona en tiempo real para interacción natural mayor privacidad y velocidad.

![](vui_sesion01-v2_files/page-007.png)

Pipeline Completo de VUI Moderno

### MODERN VOICE AI · PIPELINE

### Pipeline de un VUI Moderno

⚡ OBJETIVO: <700 ms

### 3. Reconocimiento Automático del

De la voz del usuario a la respuesta natural en 8 etapas

### Habla (ASR)

### 1 2 3 4

### ETAPA 01 · ENTRADA ETAPA 02 ETAPA 03 ETAPA 04

🎤 Captura de Audio 👂 Wake Word 📝 ASR — Voz a Texto 🧠 NLU — Comprensión Una vez activado, el audio se convierte en AEC · VAD · Reducción de ruido Detección local de activación Reconocimiento en streaming Extracción de Intención + Slots → señal limpia y segmentada → bajo consumo · privacidad → transcripción parcial en vivo → ¿qué quiere y con qué detalles? texto. Los sistemas modernos utilizan CONTINÚA EL FLUJO ASR en streaming, que genera

### NÚCLEO

### 5 6 7 8

### ETAPA 05 ETAPA 06 ETAPA 07 ETAPA 08 · SALIDA

transcripciones parciales mientras el 🤖 ✍️ 🔊 🎧

### DM + Agente LLM NLG — Respuesta TTS — Síntesis de Voz Reproducción + Barge-in

Contexto · Razonamiento · Tools Texto final coherente Texto → Voz en streaming Salida de audio al usuario usuario aún está hablando, en lugar de → → → → decide acción y genera respuesta fusionado con el LLM audio antes de terminar el texto interrupción natural permitida esperar a que termine la frase por ⚡ El secreto del diseño moderno: Streaming + Asincronía completo. Esto es crucial para reducir la 🔹 ASR en streaming 🔹 TTS en streaming 🔹 Pipeline productor-consumidor texto parcial mientras habla audio parcial mientras genera etapas asíncronas sin bloqueo latencia percibida. 🔹 Objetivo: <700 ms 🔹 Barge-in natural 🔹 Wake Word local al primer audio percibido interrumpe al asistente hablando privacidad y bajo consumo

### PIPELINE VUI MODERNO · ASR · NLU · DM/LLM · NLG · TTS · BARGE-IN

Arquitectura asíncrona en tiempo real para interacción natural

![](vui_sesion01-v2_files/page-008.png)

Pipeline Completo de VUI Moderno

### MODERN VOICE AI · PIPELINE

### Pipeline de un VUI Moderno

⚡ OBJETIVO: <700 ms

### 4. Comprensión del Lenguaje Natural

De la voz del usuario a la respuesta natural en 8 etapas

### (NLU)

### 1 2 3 4

### ETAPA 01 · ENTRADA ETAPA 02 ETAPA 03 ETAPA 04

El texto transcrito pasa a la etapa de NLU, 🎤 Captura de Audio 👂 Wake Word 📝 ASR — Voz a Texto 🧠 NLU — Comprensión AEC · VAD · Reducción de ruido Detección local de activación Reconocimiento en streaming Extracción de Intención + Slots cuyo objetivo es extraer el significado de → señal limpia y segmentada → bajo consumo · privacidad → transcripción parcial en vivo → ¿qué quiere y con qué detalles? la utterance. Aquí se identifican dos CONTINÚA EL FLUJO elementos clave:

### NÚCLEO

### 5 6 7 8

### ETAPA 05 ETAPA 06 ETAPA 07 ETAPA 08 · SALIDA

Intención (Intent): ¿Qué quiere hacer el 🤖 ✍️ 🔊 🎧

### DM + Agente LLM NLG — Respuesta TTS — Síntesis de Voz Reproducción + Barge-in

usuario? (ej. reproducir_musica, Contexto · Razonamiento · Tools Texto final coherente Texto → Voz en streaming Salida de audio al usuario → → → → decide acción y genera respuesta fusionado con el LLM audio antes de terminar el texto interrupción natural permitida consultar_clima).

⚡ El secreto del diseño moderno: Streaming + Asincronía Entidades (Slots): Los detalles específicos 🔹 ASR en streaming 🔹 TTS en streaming 🔹 Pipeline productor-consumidor texto parcial mientras habla audio parcial mientras genera etapas asíncronas sin bloqueo de la petición (ej. el nombre de la canción, 🔹 Objetivo: <700 ms 🔹 Barge-in natural 🔹 Wake Word local al primer audio percibido interrumpe al asistente hablando privacidad y bajo consumo la ciudad).

### PIPELINE VUI MODERNO · ASR · NLU · DM/LLM · NLG · TTS · BARGE-IN

Arquitectura asíncrona en tiempo real para interacción natural

![](vui_sesion01-v2_files/page-009.png)

Pipeline Completo de VUI Moderno

### MODERN VOICE AI · PIPELINE

### Pipeline de un VUI Moderno

⚡ OBJETIVO: <700 ms

### 5. Gestión del Diálogo (DM) y Agente

De la voz del usuario a la respuesta natural en 8 etapas

### LLM

### 1 2 3 4

### ETAPA 01 · ENTRADA ETAPA 02 ETAPA 03 ETAPA 04

Esta es la "capa de pensamiento". El 🎤 Captura de Audio 👂 Wake Word 📝 ASR — Voz a Texto 🧠 NLU — Comprensión AEC · VAD · Reducción de ruido Detección local de activación Reconocimiento en streaming Extracción de Intención + Slots Gestor de Diálogo (DM) mantiene el → señal limpia y segmentada → bajo consumo · privacidad → transcripción parcial en vivo → ¿qué quiere y con qué detalles? contexto de la conversación (los turnos CONTINÚA EL FLUJO anteriores) y decide cuál es el siguiente paso. En los VUI modernos, esta capa a

### NÚCLEO

### 5 6 7 8

### ETAPA 05 ETAPA 06 ETAPA 07 ETAPA 08 · SALIDA

menudo se implementa con un Agente 🤖 ✍️ 🔊 🎧

### DM + Agente LLM NLG — Respuesta TTS — Síntesis de Voz Reproducción + Barge-in

basado en un Modelo de Lenguaje Contexto · Razonamiento · Tools Texto final coherente Texto → Voz en streaming Salida de audio al usuario → → → → decide acción y genera respuesta fusionado con el LLM audio antes de terminar el texto interrupción natural permitida Grande (LLM). El LLM no solo entiende la intención, sino que también puede: ⚡ El secreto del diseño moderno: Streaming + Asincronía 🔹 ASR en streaming 🔹 TTS en streaming 🔹 Pipeline productor-consumidor Razonar sobre la petición. texto parcial mientras habla audio parcial mientras genera etapas asíncronas sin bloqueo 🔹 Objetivo: <700 ms 🔹 Barge-in natural 🔹 Wake Word local al primer audio percibido interrumpe al asistente hablando privacidad y bajo consumo Decidir si necesita invocar una

### PIPELINE VUI MODERNO · ASR · NLU · DM/LLM · NLG · TTS · BARGE-IN

herramienta externa (API del clima, Arquitectura asíncrona en tiempo real para interacción natural reproductor de música, etc.).

Generar la respuesta en lenguaje natural.

![](vui_sesion01-v2_files/page-010.png)

Pipeline Completo de VUI Moderno

### MODERN VOICE AI · PIPELINE

### Pipeline de un VUI Moderno

⚡ OBJETIVO: <700 ms

### 6. Generación de Lenguaje Natural

De la voz del usuario a la respuesta natural en 8 etapas

### (NLG) / Formulación de la Respuesta

### 1 2 3 4

### ETAPA 01 · ENTRADA ETAPA 02 ETAPA 03 ETAPA 04

El resultado del paso anterior (una acción 🎤 Captura de Audio 👂 Wake Word 📝 ASR — Voz a Texto 🧠 NLU — Comprensión AEC · VAD · Reducción de ruido Detección local de activación Reconocimiento en streaming Extracción de Intención + Slots o un texto generado por el LLM) se → señal limpia y segmentada → bajo consumo · privacidad → transcripción parcial en vivo → ¿qué quiere y con qué detalles? convierte en una respuesta textual final. CONTINÚA EL FLUJO En arquitecturas modernas con LLM, la NLG y la DM están fusionadas, ya que el

### NÚCLEO

### 5 6 7 8

### ETAPA 05 ETAPA 06 ETAPA 07 ETAPA 08 · SALIDA

propio modelo genera directamente el 🤖 ✍️ 🔊 🎧

### DM + Agente LLM NLG — Respuesta TTS — Síntesis de Voz Reproducción + Barge-in

texto de respuesta de forma coherente y Contexto · Razonamiento · Tools Texto final coherente Texto → Voz en streaming Salida de audio al usuario → → → → decide acción y genera respuesta fusionado con el LLM audio antes de terminar el texto interrupción natural permitida contextual.

⚡ El secreto del diseño moderno: Streaming + Asincronía

### 7. Síntesis de Voz (TTS)

🔹 ASR en streaming 🔹 TTS en streaming 🔹 Pipeline productor-consumidor texto parcial mientras habla audio parcial mientras genera etapas asíncronas sin bloqueo 🔹 Objetivo: <700 ms 🔹 Barge-in natural 🔹 Wake Word local al primer audio percibido interrumpe al asistente hablando privacidad y bajo consumo El texto de respuesta se convierte de nuevo en audio. Al igual que el ASR, el

### PIPELINE VUI MODERNO · ASR · NLU · DM/LLM · NLG · TTS · BARGE-IN

TTS (Text-to-Speech) moderno es en Arquitectura asíncrona en tiempo real para interacción natural streaming. Comienza a generar el audio antes de que el LLM haya terminado de escribir toda la respuesta, lo que permite que el usuario empiece a escuchar la contestación casi al instante.

![](vui_sesion01-v2_files/page-011.png)

Pipeline Completo de VUI Moderno

### MODERN VOICE AI · PIPELINE

### Pipeline de un VUI Moderno

⚡ OBJETIVO: <700 ms

### 8. Reproducción y "Barge-in"

De la voz del usuario a la respuesta natural en 8 etapas

Finalmente, el dispositivo reproduce el

### 1 2 3 4

### ETAPA 01 · ENTRADA ETAPA 02 ETAPA 03 ETAPA 04

audio. Un VUI de calidad debe permitir el 🎤 Captura de Audio 👂 Wake Word 📝 ASR — Voz a Texto 🧠 NLU — Comprensión AEC · VAD · Reducción de ruido Detección local de activación Reconocimiento en streaming Extracción de Intención + Slots "barge-in" (interrupción): si el usuario → señal limpia y segmentada → bajo consumo · privacidad → transcripción parcial en vivo → ¿qué quiere y con qué detalles? empieza a hablar mientras el asistente CONTINÚA EL FLUJO responde, el sistema debe ser capaz de detener la reproducción de TTS

### NÚCLEO

### 5 6 7 8

### ETAPA 05 ETAPA 06 ETAPA 07 ETAPA 08 · SALIDA

inmediatamente y volver a activar el ASR 🤖 ✍️ 🔊 🎧

### DM + Agente LLM NLG — Respuesta TTS — Síntesis de Voz Reproducción + Barge-in

para escuchar la nueva petición. Contexto · Razonamiento · Tools Texto final coherente Texto → Voz en streaming Salida de audio al usuario → → → → decide acción y genera respuesta fusionado con el LLM audio antes de terminar el texto interrupción natural permitida

### El Secreto de un VUI "Humano": la

⚡ El secreto del diseño moderno: Streaming + Asincronía

### Latencia y el Streaming

🔹 ASR en streaming 🔹 TTS en streaming 🔹 Pipeline productor-consumidor texto parcial mientras habla audio parcial mientras genera etapas asíncronas sin bloqueo 🔹 Objetivo: <700 ms 🔹 Barge-in natural 🔹 Wake Word local al primer audio percibido interrumpe al asistente hablando privacidad y bajo consumo La diferencia entre una experiencia frustrante y una conversación natural es el

### PIPELINE VUI MODERNO · ASR · NLU · DM/LLM · NLG · TTS · BARGE-IN

tiempo hasta el primer audio. Los Arquitectura asíncrona en tiempo real para interacción natural pipelines modernos se diseñan como flujos asíncronos (productor-consumidor) para que ninguna etapa bloquee a la siguiente. El objetivo es que el tiempo desde que el usuario termina de hablar hasta que escucha la primera palabra de la respuesta sea inferior a 700 ms.

![](vui_sesion01-v2_files/page-012.png)

ASR Moderno: Datasets

![](vui_sesion01-v2_files/img-013-12328.png)

![](vui_sesion01-v2_files/img-013-12329.png)

NLU: De Intents a Comprensión Profunda

Enfoque Tradicional Enfoque Moderno con LLMs

Requiere definir intents por adelantado, mantenimiento Function calling automático, maneja variaciones naturales sin re- costoso, poca flexibilidad con variaciones lingüísticas. entrenamiento, comprensión de contexto complejo.

Ejemplo: 'Quiero una pizza grande de pepperoni' Ejemplo: 'Dos pizzas familiares, una con todo excepto anchoas'

→ → Intent: OrderPizza LLM procesa automáticamente múltiples parámetros y → Entities:

{size: 'grande', topping: 'pepperoni'}

exclusiones y detecta informacion faltante

Limitaciones: Ventajas:

→ Maneja Lenguaje natural sin restriccoiones → Requiere definir intents por adelantado → Entiende contexto de multiples turnos → Dificultad para manejar consultas complejas → Puede razonar sobre informacion ambigua → Poca flexibilidad → Se adapta sin reentrenamiento → Mantenimiento costoso (Añadir nuevos Intents)

IA Generativa: Modelos Principales 2026

GPT-Live Gemini Audio Assembly AI Claude Opus 4.7 Qwen 3.6 Max-Preview Acepta dictado por voz como Ofrece modelos de voz en tiempo Nativamente multimodal, soporta Especializado en interacciones de voz. entrada, sin cap. de voz de salida Soporta TTS - STT Streaming de voz en tiempo real real (Realtime 2.0 API) y traducción entrada y salida de audio nativas.

Capacidades Clave Ventajas para VUI

Comprensión contextual profunda Adaptación de tono y personalidad

Conversaciones multi-turn naturales Memoria conversacional persistente

Manejo inteligente de ambigüedad Function calling para acciones

Razonamiento y sugerencias contextuales Recovery inteligente de errores

Arquitectura Híbrida

Problema: Limitaciones de LLMs puros

Costo elevado a escala Latencia 500ms-2s

No determinístico Alucinaciones

Solución: Sistema Híbrido

Tradicional: Flujos transaccionales simples, respuestas exactas T

LLM: Consultas complejas, manejo de quejas, personalización L

![](vui_sesion01-v2_files/img-016-12330.png)

TTS de Nueva Generación

Evolución Características Clave

Concatenativo (2000s) Prosodia Natural Entonación contextual, pausas naturales, énfasis apropiado Paramétrico (2010s)

Neural (2015+) → Clonación (2023+) Expresividad Emociones variables, estilos (noticiero, asistente), intensidad Tecnologías Actuales Multilingüismo ElevenLabs: Clonación con 1 min de audio, 29+ idiomas Mismo voice ID en múltiples idiomas, code-switching

Google WaveNet: 220+ voces, control SSML Personalización VALL-E: Voces custom para marca, ajuste de velocidad y tono, Zero-shot voice cloning

Conocimiento del contexto

incorporación del contexto para crear interacciones significativas.

Principio #1: Diseño de

Personalidad

La VUI debe tener una personalidad consistente y apropiada al contexto, definida por tono, vocabulario, humor y nivel de empatía.

Banco (Formal) Pizza (Casual)

Saludo: Buenos días, banca digital. Saludo: ¡Hola! ¿Listo para algo delicioso?

Confirmación: Confirmo transferencia Confirmación: ¡Genial! Tu pizza está en de 500 soles. camino. Error: No puedo procesar esa Error: ¡Ups! No entendí, ¿me repites? transacción.

![](vui_sesion01-v2_files/img-018-12331.png)

Principio #2: Progressive Disclosure

❌ ✓ MAL: ABRUMAR CON OPCIONES BIEN: REVELAR GRADUALMENTE

'Bienvenido. Puedes ordenar pizza, pasta, ensaladas, '¡Hola! ¿Quieres ordenar algo o prefieres ver las promociones?' bebidas, postres, ver tu historial, modificar tu información, → → [Usuario responde] Continúa basado en la elección hablar con soporte, ver promociones, o consultar alérgenos. ¿Qué deseas hacer?'

Estrategia de Implementación

1 2 3 4

Comenzar con 2-3 opciones Revelar sub-opciones Permitir interrupciones Ofrecer escape

Principio #3: Confirmaciones Inteligentes

Bajo Riesgo Alto Riesgo

U: 'Un helado de chocolate' U: 'Cancela mi pedido' VUI: 'Ok, un helado de chocolate' VUI: '¿Confirmas cancelar pedido #1234?'

Alta Confianza Baja Confianza

Confirmación implícita para acciones de bajo riesgo. Confirmación explícita y repetición para acciones de alto riesgo.

Principio #4: Error Prevention > Error Handling

❌ MAL: INPUT ABIERTO Estrategias de Prevención

1. Defaults Inteligentes '¿Cuál es tu dirección?' 'Enviando a Jr. Las Flores 123 [tu última dirección]' → Respuestas variables, difícil validación 2. Validación en Tiempo Real 'Máximo 10 pizzas por pedido online' ✓ BIEN: CONSTRAINT EL INPUT 3. Clarificación Proactiva '¿Tamaño personal, mediana o familiar?' '¿En qué distrito te encuentras?' → Lista limitada de opciones válidas

En voz, corregir es más costoso que en GUI porque es secuencial. Los LLMs ayudan con clarificaciones naturales.

Principio #5: Memoria Conversacional

Memoria Inmediata Memoria de Sesión Memoria Persistente Entre sesiones (cumple co - GDPR - Reglamento Contexto de la sesión actual (1-5 turnos) Toda la conversación actual General de Protección de Datos) U: 'Los mismos de la anterior' U: 'Cancela eso' VUI: '¡Hola María! ¿Lo de siempre?' VUI: Entiende el contexto inmediato VUI: '¿Cancelo tu pizza mediana de pepperoni?' U: 'Hoy quiero probar algo diferente'

Más memoria = más costo GDPR: opción de borrar Transparencia requerida

Principio #6: Multimodalidad Inteligente

→ → Voz + Pantalla Voz Mobile App Voz

Alexa Show, Google Hub Manos libres en auto Handoff por dificultad

VUI: 'Estas son las 3 pizzas más U: 'Ordena mi pizza favorita' App: '¿Necesitas ayuda? Puedes populares' hablar con nuestro asistente'

### VUI: 'Listo. Te envié el recibo a tu app'

### [Muestra fotos en pantalla]

### [Switch a voz para resolver]

### [Tracking en app]

U: 'La del medio'

Usa voz para input rápido y manos libres. Usa visual para info densa y selección múltiple. GPT-4o y Gemini son nativamente multimodales.

Resumen: Principios de VUI Modernas

Personalidad Consistente Progressive Disclosure Confirmaciones Inteligentes 1 2 3 Tono y vocabulario apropiado No abrumar con opciones Basadas en riesgo y confianza

Error Prevention Memoria Conversacional Multimodalidad 4 5 6 Prevenir antes que corregir Contexto persistente con LLMs Voz + visual integradas

La IA generativa no reemplaza el diseño conversacional, sino que lo potencia con capacidades avanzadas de comprensión y generación .
