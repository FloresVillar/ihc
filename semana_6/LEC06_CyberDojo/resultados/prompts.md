# Prompts usados

## System prompt

```
Eres analista de requerimientos y especialista en UX con experiencia en accesibilidad (WCAG 2.2) y en concientización de seguridad para empresas en el Perú.
Reglas:
- Trabajas solo sobre el proyecto descrito; no inventes funciones fuera del marco.
- Cada requerimiento debe poder ser automatizado o verificado por la aplicación (nada que dependa de una persona humana para cumplirse).
- Escribe en español, sin introducciones ni conclusiones de relleno.
- Usa exactamente el formato pedido (tablas Markdown) para poder compararlo con otros proveedores.
```

## stakeholders

```
Proyecto del curso CC451 Interacción Humano-Computadora (UNI, 2026-2): "CyberDojo", concientización en ciberseguridad para empleados de una empresa.
Problema: las capacitaciones en seguridad son aburridas y poco efectivas.
GUI no convencional: dojo narrativo donde el usuario enfrenta "ataques" simulados (phishing, ingeniería social) por voz y chat, y una constelación 3D con la historia de la ciberseguridad donde se conversa con "senseis" históricos (Turing, Mitnick, Stoll...).
Voz: llamadas simuladas de vishing que hay que detectar (Web Speech API / Whisper y TTS).
LLM: genera escenarios simulados adaptados al rol (contador, desarrollador, recepción) con una capa de abstracción para cambiar de proveedor (Gemini, Groq, Ollama). Nunca genera instrucciones de ataque reales.
Personalización: dificultad según los puntos débiles detectados (perfil persistente con errores, tiempos de respuesta y temas).
Multiusuario: torneos por equipos y tablero de "cinturones" (backend ligero tipo Supabase o WebSockets).
Diseño emocional (Norman: visceral, conductual, reflexivo): aprendizaje sin culpa y con humor.
Plataforma: PWA. Ayuda contextual. MVP: 15 escenarios y evaluación de progreso, con datos simulados.

Tarea: lista completa de stakeholders de la aplicación. Incluye usuarios directos, indirectos, institucionales y técnicos, los roles de empleado (contador, desarrollador, recepción), y al menos 4 perfiles de usuarios con discapacidad (visual, auditiva, motriz y cognitiva/neurodivergente) y adultos mayores.
Formato: una tabla Markdown con columnas: Stakeholder | Tipo (directo/indirecto/institucional/técnico) | Interés o necesidad principal | Funcionalidad que lo atiende.
Después, una segunda tabla solo para usuarios con discapacidad con columnas: Perfil | Barrera en una visita cultural | Funcionalidad necesaria | Cómo se verifica automáticamente.
```

## requerimientos

```
Proyecto del curso CC451 Interacción Humano-Computadora (UNI, 2026-2): "CyberDojo", concientización en ciberseguridad para empleados de una empresa.
Problema: las capacitaciones en seguridad son aburridas y poco efectivas.
GUI no convencional: dojo narrativo donde el usuario enfrenta "ataques" simulados (phishing, ingeniería social) por voz y chat, y una constelación 3D con la historia de la ciberseguridad donde se conversa con "senseis" históricos (Turing, Mitnick, Stoll...).
Voz: llamadas simuladas de vishing que hay que detectar (Web Speech API / Whisper y TTS).
LLM: genera escenarios simulados adaptados al rol (contador, desarrollador, recepción) con una capa de abstracción para cambiar de proveedor (Gemini, Groq, Ollama). Nunca genera instrucciones de ataque reales.
Personalización: dificultad según los puntos débiles detectados (perfil persistente con errores, tiempos de respuesta y temas).
Multiusuario: torneos por equipos y tablero de "cinturones" (backend ligero tipo Supabase o WebSockets).
Diseño emocional (Norman: visceral, conductual, reflexivo): aprendizaje sin culpa y con humor.
Plataforma: PWA. Ayuda contextual. MVP: 15 escenarios y evaluación de progreso, con datos simulados.

Tarea: lista completa de requerimientos funcionales (RF) y no funcionales (RNF) por stakeholder principal (empleado contador, empleado desarrollador, empleado de recepción, capitán de equipo, responsable de seguridad/CISO, RR.HH./capacitación, usuario con discapacidad visual, auditiva, motriz y cognitiva, administrador).
Formato: una tabla Markdown con columnas: ID | Stakeholder | Tipo (RF/RNF) | Requerimiento (verbo + objeto + condición medible) | Prioridad (Alta/Media/Baja) | Cómo se automatiza o verifica.
Al menos 24 RF y 12 RNF. Los RNF deben tener métricas (tiempo, porcentaje, nivel WCAG, tamaño).
```

## historias

```
Proyecto del curso CC451 Interacción Humano-Computadora (UNI, 2026-2): "CyberDojo", concientización en ciberseguridad para empleados de una empresa.
Problema: las capacitaciones en seguridad son aburridas y poco efectivas.
GUI no convencional: dojo narrativo donde el usuario enfrenta "ataques" simulados (phishing, ingeniería social) por voz y chat, y una constelación 3D con la historia de la ciberseguridad donde se conversa con "senseis" históricos (Turing, Mitnick, Stoll...).
Voz: llamadas simuladas de vishing que hay que detectar (Web Speech API / Whisper y TTS).
LLM: genera escenarios simulados adaptados al rol (contador, desarrollador, recepción) con una capa de abstracción para cambiar de proveedor (Gemini, Groq, Ollama). Nunca genera instrucciones de ataque reales.
Personalización: dificultad según los puntos débiles detectados (perfil persistente con errores, tiempos de respuesta y temas).
Multiusuario: torneos por equipos y tablero de "cinturones" (backend ligero tipo Supabase o WebSockets).
Diseño emocional (Norman: visceral, conductual, reflexivo): aprendizaje sin culpa y con humor.
Plataforma: PWA. Ayuda contextual. MVP: 15 escenarios y evaluación de progreso, con datos simulados.

Tarea: historias de usuario con criterios de aceptación en formato Gherkin en español (Dado / Cuando / Entonces), al menos 2 escenarios por historia (uno exitoso y uno de error o borde).
Cubre: escenario de phishing por correo/chat adaptado al rol, llamada simulada de vishing por voz, retroalimentación sin culpa y con humor, dificultad adaptativa según puntos débiles, torneo por equipos, tablero de cinturones, conversación con un sensei histórico, ayuda contextual, modo para persona ciega, subtítulos para persona sorda en las llamadas, modo de lectura fácil, panel del responsable de seguridad, rechazo a generar ataques reales.
Formato por historia: "HU-XX: Título", "Como <rol> quiero <acción> para <beneficio>", luego los escenarios.
```