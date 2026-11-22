# Prompts usados

## System prompt

```
Eres analista de requerimientos y especialista en UX con experiencia en accesibilidad (WCAG 2.2) y en turismo cultural en el Perú.
Reglas:
- Trabajas solo sobre el proyecto descrito; no inventes funciones fuera del marco.
- Cada requerimiento debe poder ser automatizado o verificado por la aplicación (nada que dependa de una persona humana para cumplirse).
- Escribe en español, sin introducciones ni conclusiones de relleno.
- Usa exactamente el formato pedido (tablas Markdown) para poder compararlo con otros proveedores.
```

## stakeholders

```
Proyecto del curso CC451 Interacción Humano-Computadora (UNI, 2026-2): "Voces del Patrimonio", guía geolocalizada con personajes históricos para el centro histórico de Lima.
Problema: las visitas culturales son pasivas.
GUI no convencional: mapa-narrativa (y una constelación 3D del tiempo) donde personajes virtuales aparecen según la ubicación.
Voz: conversación con el personaje ("pregúntale al arquitecto"), con Web Speech API / Whisper y TTS.
LLM: encarna personajes con base en fuentes curadas (RAG) para evitar invenciones; capa de abstracción para cambiar de proveedor (Gemini, Groq, Ollama).
Plataforma: PWA. Personalización continua: perfil persistente (edad, intereses, ritmo, profundidad). Ayuda contextual.
Multiusuario: rutas cooperativas para familias o grupos escolares (backend ligero tipo Supabase o WebSockets).
Diseño emocional (Norman: visceral, conductual, reflexivo): storytelling y ambientación sonora.
MVP: un sitio real con 8 puntos de interés (centro histórico de Lima). Datos simulados.

Tarea: lista completa de stakeholders de la aplicación. Incluye usuarios directos, indirectos, institucionales y técnicos, y al menos 4 perfiles de usuarios con discapacidad (visual, auditiva, motriz y cognitiva/neurodivergente) y adultos mayores.
Formato: una tabla Markdown con columnas: Stakeholder | Tipo (directo/indirecto/institucional/técnico) | Interés o necesidad principal | Funcionalidad que lo atiende.
Después, una segunda tabla solo para usuarios con discapacidad con columnas: Perfil | Barrera en una visita cultural | Funcionalidad necesaria | Cómo se verifica automáticamente.
```

## requerimientos

```
Proyecto del curso CC451 Interacción Humano-Computadora (UNI, 2026-2): "Voces del Patrimonio", guía geolocalizada con personajes históricos para el centro histórico de Lima.
Problema: las visitas culturales son pasivas.
GUI no convencional: mapa-narrativa (y una constelación 3D del tiempo) donde personajes virtuales aparecen según la ubicación.
Voz: conversación con el personaje ("pregúntale al arquitecto"), con Web Speech API / Whisper y TTS.
LLM: encarna personajes con base en fuentes curadas (RAG) para evitar invenciones; capa de abstracción para cambiar de proveedor (Gemini, Groq, Ollama).
Plataforma: PWA. Personalización continua: perfil persistente (edad, intereses, ritmo, profundidad). Ayuda contextual.
Multiusuario: rutas cooperativas para familias o grupos escolares (backend ligero tipo Supabase o WebSockets).
Diseño emocional (Norman: visceral, conductual, reflexivo): storytelling y ambientación sonora.
MVP: un sitio real con 8 puntos de interés (centro histórico de Lima). Datos simulados.

Tarea: lista completa de requerimientos funcionales (RF) y no funcionales (RNF) por stakeholder principal (visitante individual, familia/grupo escolar, docente/guía, usuario con discapacidad visual, auditiva, motriz y cognitiva, curador de contenido/municipalidad, administrador).
Formato: una tabla Markdown con columnas: ID | Stakeholder | Tipo (RF/RNF) | Requerimiento (verbo + objeto + condición medible) | Prioridad (Alta/Media/Baja) | Cómo se automatiza o verifica.
Al menos 24 RF y 12 RNF. Los RNF deben tener métricas (tiempo, porcentaje, nivel WCAG, tamaño).
```

## historias

```
Proyecto del curso CC451 Interacción Humano-Computadora (UNI, 2026-2): "Voces del Patrimonio", guía geolocalizada con personajes históricos para el centro histórico de Lima.
Problema: las visitas culturales son pasivas.
GUI no convencional: mapa-narrativa (y una constelación 3D del tiempo) donde personajes virtuales aparecen según la ubicación.
Voz: conversación con el personaje ("pregúntale al arquitecto"), con Web Speech API / Whisper y TTS.
LLM: encarna personajes con base en fuentes curadas (RAG) para evitar invenciones; capa de abstracción para cambiar de proveedor (Gemini, Groq, Ollama).
Plataforma: PWA. Personalización continua: perfil persistente (edad, intereses, ritmo, profundidad). Ayuda contextual.
Multiusuario: rutas cooperativas para familias o grupos escolares (backend ligero tipo Supabase o WebSockets).
Diseño emocional (Norman: visceral, conductual, reflexivo): storytelling y ambientación sonora.
MVP: un sitio real con 8 puntos de interés (centro histórico de Lima). Datos simulados.

Tarea: historias de usuario con criterios de aceptación en formato Gherkin en español (Dado / Cuando / Entonces), al menos 2 escenarios por historia (uno exitoso y uno de error o borde).
Cubre: aparición del personaje por geolocalización, conversación por voz, respuesta basada en fuentes y negativa a inventar, ruta cooperativa en grupo, perfil que se adapta, ayuda contextual, modo para persona ciega, subtítulos para persona sorda, modo de lectura fácil, funcionamiento sin conexión, curación de fuentes por el administrador.
Formato por historia: "HU-XX: Título", "Como <rol> quiero <acción> para <beneficio>", luego los escenarios.
```