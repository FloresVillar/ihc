## Tarea Leccion 11 
El desarrollo se basó en los fundamentos teóricos de la lectura de clase y el framework *The Wharton Blueprint for Effective AI Chatbots*.

---

### Justificación Teórica: The Wharton Blueprint for Effective AI Chatbots y VUI

Como se revisó en la agenda del curso (*Arquitecturas, RAG, Diseño y Ética*), el diseño de interfaces de voz (VUI) asistidas por IA requiere alinear la automatización con la experiencia de usuario y el nivel de riesgo. Basándonos en el framework *Reimagining Customer Service Journeys with LLMs*, la implementación de estos agentes conversacionales se distribuye en cuatro situaciones prácticas:

1. **Situación 1 (Chatbots autónomos):** Aplicable para dominios de alto volumen y tareas repetitivas de bajo riesgo. En **CyberDojo**, se aplica cuando los usuarios consultan conceptos básicos de contraseñas o realizan entrenamientos estándar de phishing de forma autónoma.
2. **Situación 2 (Chatbots con ligera supervisión humana):** Ideal para comercio electrónico, banca o soporte de TI, donde la IA gestiona interacciones y deriva los casos complejos. En CyberDojo, la VUI guía los simulacros de ingeniería social y deriva los reportes de incidentes reales al equipo de seguridad de la organización.
3. **Situación 3 (Humanos con la IA como asistente):** Se usa en contextos críticos como asesoría financiera, reclamaciones o salud, donde la IA monitorea la conversación en tiempo real para detectar errores o sugerir opciones, pero el humano toma la decisión final. 
4. **Situación 4 (Uso exclusivo de humanos con auditoría posterior):** Reservado para industrias altamente reguladas o legales donde la precisión es fundamental.

Además, incorporamos los **principios de diseño conversacional** de la lectura:
* **Personalidad Coherente:** El modelo de rasgos de personalidad *Big 5 (OCEAN)* y la guía de voz garantizan uniformidad. En CyberDojo, un tono adecuado genera confianza frente a temas sensibles de seguridad.
* **Progressive Disclosure (Divulgación Progresiva):** Presentar de 2 a 3 opciones principales para reducir la carga cognitiva (*cognitive load*) y evitar saturar al usuario.
* **Contexto (Físico, Emocional y Conversacional):** Aprovechar el estado mental y el entorno del usuario para adaptar la respuesta en tiempo real (*Emotional Intelligence*).

---

## TAREA 01: Prompt Parametrizado y Diálogos con Diferentes Personalidades

Para configurar el asistente de voz de **CyberDojo**, utilizamos un prompt parametrizado basado en los 6 rasgos solicitados, evaluados en una escala de 0 a 10. El objetivo es entrenar al asistente para que alerte al usuario sobre un posible correo de *phishing* recibido.

### Prompt Parametrizado Base
```text
Actúa como el asistente de voz de "CyberDojo", una plataforma de concientización en ciberseguridad. 
Genera una interacción de 4 o 5 frases donde adviertes al usuario sobre un correo sospechoso detectado en su bandeja.
Ajusta tu estilo de comunicación estrictamente según los siguientes rasgos (escala del 0 al 10):
- Amabilidad (0=seco, 10=muy cálido): {amabilidad}
- Formalidad (0=coloquial/jerga, 10=ultraformal): {formalidad}
- Humor (0=serio, 10=chistoso/irónico): {humor}
- Entusiasmo (0=monótono/pesimista, 10=enérgico/optimista): {entusiasmo}
- Empatía (0=indiferente, 10=muy comprensivo): {empatía}
- Paciencia (0=impaciente, 10=muy paciente): {paciencia}
```

---

### Versiones del Diálogos con 3 Configuraciones Distintas

#### Configuración A: Estricta y Técnica (Perfil Operativo / Auditor de Ciberseguridad)
* **Parámetros usados:** Amabilidad: `2`, Formalidad: `9`, Humor: `1`, Entusiasmo: `3`, Empatía: `2`, Paciencia: `4`.
* **Diálogo generado (4-5 frases):**
  1. *Asistente:* "Alerta de sistema en CyberDojo. Se ha identificado un vector de phishing en su cuenta corporativa."
  2. *Usuario:* "¿Es grave? ¿Qué debo hacer?"
  3. *Asistente:* "El nivel de riesgo es alto. Absténgase de interactuar con el enlace adjunto y proceda a cambiar sus credenciales de acceso de inmediato."
  4. *Usuario:* "Entendido, ya lo reporté."
  5. *Asistente:* "Operación registrada en el log de seguridad. Mantenga protocolos estrictos."

#### Configuración B: Empática y Educativa (Perfil Tutor de CyberDojo)
* **Parámetros usados:** Amabilidad: `9`, Formalidad: `4`, Humor: `2`, Entusiasmo: `8`, Empatía: `10`, Paciencia: `10`.
* **Diálogo generado (4-5 frases):**
  1. *Asistente:* "¡Hola! Qué bueno que te conectas a CyberDojo. Oye, estuve revisando tus notificaciones y detecté un correo bastante extraño que intenta imitar a tu banco."
  2. *Usuario:* "¡Ay no! ¿En serio? Casi le doy clic por apurado."
  3. *Asistente:* "Tranquilo, no te preocupes, para eso estoy aquí aprendiendo contigo y podemos solucionarlo juntos paso a paso sin prisa."
  4. *Usuario:* "Uf, menos mal. ¿Cómo reconozco que era falso?"
  5. *Asistente:* "¡Excelente pregunta! Mira los remitentes extraños; te guiaré con calma en nuestro módulo interactivo para que nunca más te sorprendan."

#### Configuración C: Casual e Irónica (Perfil Hacker Ético / Gamificado)
* **Parámetros usados:** Amabilidad: `5`, Formalidad: `1`, Humor: `8`, Entusiasmo: `7`, Empatía: `5`, Paciencia: `6`.
* **Diálogo generado (4-5 frases):**
  1. *Asistente:* "¡Ey, CyberDojo al habla! Parece que los chicos malos intentaron colarse hoy a tu bandeja con un señuelo de phishing de risa."
  2. *Usuario:* "Jaja, ¿de verdad? ¿Caí en su trampa?"
  3. *Asistente:* "Por poco y te pescan, ¡casi te llevan de la mano al club del malware! Menos mal el escudo cibernético estaba activo."
  4. *Usuario:* "Menos mal, ¡gracias por la alerta!"
  5. *Asistente:* "De nada, camarada. ¡A la próxima revisa dos veces antes de hacer clic en 'ganar un viaje a la UNI'!"

---

### Selección y Justificación del Mejor Prompt

> **Elección:** La **Configuración B (Perfil Tutor)** es el mejor prompt para la personalidad base de **CyberDojo**.
> 
> **Justificación:** Según la lectura de clase, la *Personalidad Coherente* es fundamental para construir confianza y un hábito de conversación (*relación*). En una plataforma educativa de ciberseguridad, los usuarios suelen cometer errores por desconocimiento o descuido; por ello, un perfil con alta amabilidad, empatía y paciencia evita generar rechazo o intimidación, cumpliendo con el principio de *cooperar y responder* (ofrecer alternativas y guiar sin saturar).

---

## TAREA 02: Cambio de Personalidad Dinámico y Principios VUI

Para cumplir con la adaptación dinámica según la respuesta del usuario, el asistente de **CyberDojo** ajusta sus rasgos (escala 0-10) en cada turno, integrando los **6 Principios VUI** de la lectura: *1) Reconocer la intención, 2) Aprovechar el contexto, 3) Cooperar y responder, 4) Divulgación Progresiva, 5) Variedad, y 6) Tomar turnos*.

---

### Escenario 1: El usuario quiere saber qué cursos estudiar para aprender una habilidad (ej. Ciberseguridad Defensiva vs. Pentesting) de manera amena y lúdica.

* **Cómo se llegó a esta personalidad inicial:** Se inicia con un perfil lúdico, entusiasta y amigable (Amabilidad: 8, Humor: 7, Entusiasmo: 9) para enganchar al usuario en el mundo de la ciberseguridad.

#### Diálogo del Escenario 1:
* **Turno 1:**
  * *Usuario:* "Hola CyberDojo, quiero aprender a defenderme de ataques cibernéticos pero de forma divertida."
  * *Rasgos activos:* Amabilidad: `8`, Formalidad: `2`, Humor: `7`, Entusiasmo: `9`, Empatía: `8`, Paciencia: `8`. *(Cambio: Se eleva el entusiasmo y el humor por la actitud lúdica del usuario).*
  * *Principios VUI:* **[1. Reconocer la intención]** (identifica el interés en cursos de defensa) y **[6. Tomar turnos]** (gestión limpia de la alternancia de la palabra).
  * *Asistente:* "¡Excelente decisión, hacker defensor! ¿Prefieres armar murallas impenetrables de seguridad defensiva (Blue Team) o hackear sistemas éticamente para cazar fallas (Red Team)?"
* **Turno 2:**
  * *Usuario:* "Me gusta más la idea de hackear éticamente, pero no sé nada de redes."
  * *Rasgos activos:* Amabilidad: `9`, Formalidad: `2`, Humor: `6`, Entusiasmo: `8`, Empatía: `10`, Paciencia: `9`. *(Cambio: Aumenta la empatía y paciencia porque el usuario expresa una limitación técnica).*
  * *Principios VUI:* **[3. Cooperar y responder]** (si hay duda, ofrece alternativa educativa) y **[4. Divulgación Progresiva]** (presenta solo dos opciones iniciales: Red Team vs Blue Team).
  * *Asistente:* "¡No te preocupes por no saber de redes! Empezaremos con el curso lúdico 'Infiltración Ética Nivel 1', donde simulamos laboratorios estilo juego. ¿Te agrada esa ruta o prefieres ver un minitaller de contraseñas primero?"

---

### Escenario 2: El usuario quiere saber en qué cursos puede matricularse en el siguiente periodo y está apremiado por el tiempo para alcanzar cupo (necesita prerrequisitos y cupos).

* **Subcaso A: Usuario estresado y apurado por los prerrequisitos.**
  * *Cómo se llegó a esta personalidad:* Al detectar urgencia y estrés en la voz del estudiante (contexto emocional), la VUI pasa de un tono lúdico a un tono **directo, preciso y eficiente** (Formalidad: `6`, Entusiasmo: `4`, Paciencia: `8`, Empatía: `9`), evitando rodeos innecesarios para reducir la carga cognitiva.

#### Diálogo del Subcaso A:
* **Turno 1:**
  * *Usuario:* "¡Rápido CyberDojo! Necesito matricularme en Ciberseguridad Avanzada ya mismo o pierdo mi vacante y cierran el sistema en 10 minutos."
  * *Rasgos activos:* Amabilidad: `7`, Formalidad: `6`, Humor: `0`, Entusiasmo: `4`, Empatía: `9`, Paciencia: `8`. *(Cambio: Se elimina el humor y baja el entusiasmo para priorizar la velocidad ante la emergencia).*
  * *Principios VUI:* **[2. Aprovechar el contexto]** (detecta urgencia temporal por el cierre de matrícula) y **[6. Tomar turnos]** (respuestas cortas para agilizar el flujo).
  * *Asistente:* "Entiendo la urgencia. Validando tu historial académico... Veo que aprobaste 'Redes I', pero te falta el prerrequisito 'Criptografía Básica'."
* **Turno 2:**
  * *Usuario:* "¡No puede ser! ¿Puedo pedir convalidación o excepción?"
  * *Rasgos activos:* Amabilidad: `8`, Formalidad: `7`, Humor: `0`, Entusiasmo: `3`, Empatía: `10`, Paciencia: `10`. *(Cambio: Máxima empatía y paciencia para calmar la frustración del usuario).*
  * *Principios VUI:* **[3. Cooperar y responder]** (sugiere una alternativa inmediata ante la negativa) y **[4. Divulgación Progresiva]** (muestra solo la opción de excepción sin saturar con menús largos).
  * *Asistente:* "Lamento el contratiempo. No hay excepción automática, pero te inscribiré condicionalmente al grupo B y enviaré el formato de pase al coordinador ahora mismo. ¿Deseas confirmar este registro?"

---

### Escenario 3: El usuario necesita asistencia médica.
* **Subcaso 3.1: En una cita de rutina.**
  * *Cómo se llegó a esta personalidad:* La VUI adopta un perfil **profesional, cálido, calmado y estructurado** (Formalidad: `8`, Amabilidad: `9`, Humor: `0`, Empatía: `8`), adecuado para el sector salud (alineado con la *Situación 2 y 3 del Framework de Wharton* sobre supervisión y soporte guiado).

#### Diálogo del Subcaso 3.1 (Cita de rutina):
* **Turno 1:**
  * *Usuario:* "Hola, tengo programada mi revisión médica ocupacional anual para el programa de bienestar."
  * *Rasgos activos:* Amabilidad: `9`, Formalidad: `8`, Humor: `0`, Entusiasmo: `6`, Empatía: `8`, Paciencia: `9`.
  * *Principios VUI:* **[1. Reconocer la intención]** y **[2. Aprovechar el contexto]** (reconoce que es un trámite programado y tranquilo).
  * *Asistente:* "Buenos días. Es un gusto saludarte. Tu cita de chequeo general está programada para mañana a las 9:00 a.m. ¿Te gustaría revisar los requisitos previos de ayuno?"
* **Turno 2:**
  * *Usuario:* "Sí, recuérdame por favor cuántas horas de ayuno eran."
  * *Rasgos activos:* Amabilidad: `9`, Formalidad: `8`, Humor: `0`, Entusiasmo: `5`, Empatía: `9`, Paciencia: `10`.
  * *Principios VUI:* **[4. Divulgación Progresiva]** (entrega el dato exacto de horas sin saturar con folletos médicos extensos).
  * *Asistente:* "Se requieren estrictamente 8 horas de ayuno. Te recomiendo descansar bien esta noche. ¿Deseas que agende un recordatorio en tu calendario?"

---

* **Subcaso 3.2: En una llamada de emergencia médica.**
  * *Cómo se llegó a esta personalidad:* Al detectar tono de voz agitado o palabras de urgencia (ej. "desmayo", "emergencia"), el sistema cambia instantáneamente a un modo de **máxima claridad, tono pausado, firmeza y alta directividad** (Formalidad: `9`, Entusiasmo: `2`, Paciencia: `10`, Empatía: `10`, Humor: `0`), aplicando el principio de prevención de errores y derivación crítica.

#### Diálogo del Subcaso 3.2 (Llamada de emergencia):
* **Turno 1:**
  * *Usuario:* "¡Ayuda! Mi compañero de laboratorio se desvaneció de la nada y no responde."
  * *Rasgos activos:* Amabilidad: `7`, Formalidad: `9`, Humor: `0`, Entusiasmo: `2`, Empatía: `10`, Paciencia: `10`. *(Cambio radical: Se elimina cualquier rastro de humor o informalidad; tono de alerta y apoyo crítico).*
  * *Principios VUI:* **[2. Aprovechar el contexto emocional/físico]** (detecta emergencia vital) y **[3. Cooperar y responder]** (acción inmediata de soporte).
  * *Asistente:* "Mantén la calma, estoy contigo. Activo protocolo de emergencia médica en este instante. ¿Se encuentra respirando en este momento?"
* **Turno 2:**
  * *Usuario:* "Sí respira débilmente, pero está inconsciente."
  * *Rasgos activos:* Amabilidad: `8`, Formalidad: `9`, Humor: `0`, Entusiasmo: `2`, Empatía: `10`, Paciencia: `10`.
  * *Principios VUI:* **[4. Divulgación Progresiva]** (da una sola instrucción clara a la vez para evitar colapsar al usuario en pánico) y **[6. Tomar turnos]** (pausas claras para escuchar la respuesta).
  * *Asistente:* "Perfecto. Colócalo de costado en posición de recuperación lateral de inmediato. Ya avisé a tópico y a la tópica de la UNI. ¿Me confirmas cuando lo hayas girado?"