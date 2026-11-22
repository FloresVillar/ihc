# Propuestas de proyecto semestral

**CC451 - Interacción Humano-Computadora (HCI)**

---

## Marco común (aplica a TODOS los proyectos)

- **Interfaz:** GUI no convencional
- **Voz:** por ejemplo con: Web Speech API, Whisper (local o API) y TTS (Piper, Web Speech o ElevenLabs).
- **LLM:** puede ser con API remota (Claude u otros) o local (Ollama con Llama/Qwen/Gemma/Mistral). Se recomienda una capa de abstracción para cambiar de proveedor.
- **Plataforma:** PWA. Por ejemplo con: (React/Svelte/Vue), Flutter, React Native o Electron.
- **Personalización continua:** perfil de usuario persistente que se actualiza con el uso (preferencias, ritmo, errores, emociones declaradas o inferidas).
- **Ayuda contextual**
- **Multiusuario:** backend ligero p.ej: (Supabase, Firebase o WebSockets) con salas, compartición o colaboración.
- **Diseño emocional:** niveles visceral, conductual y reflexivo de Norman, con microinteracciones, tono del asistente y retroalimentación afectiva.
- **Entrega:** repositorio github con README, Documentos entregables, documentación técnica completa de la arquitectura y módulos, guía de instalación, licencia MIT/Apache/GPL y datos simulados incluidos.

---

## A. Herramientas para HCI y Ciencias de la Computación

### 1. CodeConstellation: navegación de código como cielo estelar

- **Problema:** orientarse en repositorios grandes es lento y abrumador.
- **GUI no convencional:** el repo se representa como constelaciones (módulos = estrellas, dependencias = líneas, bugs = supernovas) con zoom semántico.
- **Voz:** "Llévame a donde se valida el token".
- **LLM:** Sumariza módulos y responde preguntas sobre la arquitectura.
- **Personalización:** el mapa prioriza las zonas que el usuario visita más.
- **Multiusuario:** vuelo compartido por el código, con cursores y anotaciones de equipo.
- **Emocional:** ambiente nocturno, sonidos suaves y logros de "exploración".
- **MVP:** analiza repos públicos de GitHub con tree-sitter + D3/Three.js.

### 2. RubberDuck Voice: depuración hablada

- **Problema:** la depuración en solitario es frustrante, y los programadores con lesiones (RSI) tienen barreras de acceso.
- **GUI no convencional:** un "pato" animado que reacciona al tono del usuario; el código se muestra como flujo de ejecución visual.
- **Voz:** conversación continua mientras se explica el bug.
- **LLM:** hace preguntas socráticas en lugar de dar la solución.
- **Personalización:** ajusta el nivel de pista según la historia de errores.
- **Multiusuario:** el pato puede "pasarse" a un compañero humano con el contexto resumido.
- **Emocional:** detecta frustración (pausas, tono) y cambia el estilo.
- **MVP:** extensión web o de VS Code con casos de bugs simulados.

### 3. UsabiLab AI: evaluación de usabilidad asistida

- **Problema:** las pruebas de usabilidad son costosas y lentas.
- **GUI no convencional:** superposición de mapas de calor sobre la interfaz evaluada, con "línea de tiempo emocional" de la sesión.
- **Voz:** el participante hace think-aloud; el sistema transcribe y etiqueta los problemas.
- **LLM:** evalúa con heurísticas de Nielsen, clasifica hallazgos y redacta el informe.
- **Personalización:** aprende el formato de informe preferido por cada investigador.
- **Multiusuario:** panel de observadores en tiempo real con anotaciones.
- **Emocional:** visualización empática del recorrido del usuario.
- **MVP:** mirada estimada con WebGazer.js (webcam) y sesiones simuladas.

### 4. RetroScape: retrospectivas ágiles emocionales

- **Problema:** las retrospectivas son monótonas y poco honestas.
- **GUI no convencional:** cada miembro coloca su estado en un paisaje (tormenta, valle, cima) en lugar de tarjetas.
- **Voz:** dictado anónimo de comentarios.
- **LLM:** agrupa temas, detecta patrones entre sprints y propone acciones.
- **Personalización:** adapta dinámicas según la madurez del equipo.
- **Multiusuario:** sala en tiempo real con votación.
- **Emocional:** el paisaje colectivo evoluciona sprint a sprint.
- **MVP:** WebSockets con datos de equipos simulados.

### 5. SonicOps: sonificación de incidentes DevOps

- **Problema:** la fatiga de alertas y la saturación visual del monitoreo.
- **GUI no convencional:** paisaje sonoro espacial (audio 3D) donde cada servicio tiene un timbre; el estado se oye, no solo se ve.
- **Voz:** "¿Qué está fallando en pagos?".
- **LLM:** correlaciona logs y sintetiza la causa probable oralmente.
- **Personalización:** umbrales y paleta sonora según el oído del ingeniero.
- **Multiusuario:** guardia compartida con traspaso de contexto por voz.
- **Emocional:** el sonido baja de intensidad cuando hay calma, para reducir estrés.
- **MVP:** generador de logs simulados + Web Audio API.

### 6. AlgoCity: algoritmos como ciudad navegable

- **Problema:** los estudiantes no "ven" lo que ocurre en un algoritmo.
- **GUI no convencional:** grafos, árboles y ordenamientos se convierten en una ciudad o red de metro por la que se camina.
- **Voz:** "Muéstrame qué pasa si inserto 15".
- **LLM:** narra la ejecución paso a paso y genera variantes del ejercicio.
- **Personalización:** ajusta la complejidad según errores previos.
- **Multiusuario:** modo duelo o cooperativo entre estudiantes.
- **Emocional:** celebraciones y progresión de "urbanista".
- **MVP:** 6 algoritmos clásicos implementados.

### 7. Sketch2Diagram: del boceto al diagrama

- **Problema:** el modelado UML/arquitectura interrumpe el flujo creativo.
- **GUI no convencional:** pizarra a mano alzada (lápiz o dedo) que se convierte en diagramas formales.
- **Voz:** "Conecta estos dos con una relación de composición".
- **LLM multimodal:** interpreta el trazo y genera PlantUML/Mermaid.
- **Personalización:** aprende la notación y el estilo del usuario.
- **Multiusuario:** pizarra colaborativa con historial de versiones.
- **Emocional:** el trazo se "limpia" con animaciones que dan sensación de magia.
- **MVP:** tldraw/canvas + LLM con visión sobre bocetos de prueba.

### 8. GenUI Studio: interfaces que se generan solas

- **Problema:** las UIs estáticas no se adaptan a la tarea ni al usuario.
- **GUI no convencional:** la app compone su propia interfaz en tiempo real a partir de un catálogo de componentes.
- **Voz:** "Necesito comparar tres préstamos".
- **LLM:** produce un esquema JSON de UI validado que un renderizador interpreta.
- **Personalización:** la interfaz evoluciona con el historial de uso.
- **Multiusuario:** cada usuario ve una variante, con "galería" de interfaces compartibles.
- **Emocional:** transiciones fluidas y tono ajustado al contexto.
- **MVP:** catálogo de 15 componentes y 5 escenarios.

---

## B. Salud y bienestar

### 9. TriageVoz Rural: pre-triaje en telemedicina

- **Problema:** postas médicas rurales con pocos especialistas.
- **GUI no convencional:** silueta corporal táctil donde se señala el dolor, con animaciones anatómicas.
- **Voz:** entrevista clínica guiada en español (con opción a quechua simulada).
- **LLM:** estructura los síntomas, sugiere nivel de urgencia y redacta una nota para el médico. Muestra siempre un aviso de que no sustituye el diagnóstico.
- **Personalización:** ajusta el vocabulario y el nivel lector del paciente.
- **Multiusuario:** el médico remoto ve el resumen y responde en la misma interfaz.
- **Emocional:** tono calmado para reducir la ansiedad.
- **MVP:** casos clínicos ficticios.

### 10. Compañero Senior: acompañante para adultos mayores

- **Problema:** soledad y dificultad con la tecnología.
- **GUI no convencional:** una sola pantalla con un "jardín" cuyo estado refleja su día; interacción por grandes gestos y voz.
- **Voz:** diario hablado, recordatorios de medicación, conversación.
- **LLM:** conversación empática y resúmenes para familiares.
- **Personalización:** tamaño, ritmo de habla y temas favoritos.
- **Multiusuario:** los familiares envían mensajes que aparecen como "flores".
- **Emocional:** núcleo del proyecto (calidez, nostalgia, fotos).
- **MVP:** perfiles simulados y test de usabilidad con adultos mayores.

### 11. Clima Interior: diario emocional generativo

- **Problema:** dificultad para identificar y nombrar las emociones.
- **GUI no convencional:** paisaje meteorológico generativo que refleja el estado emocional del día.
- **Voz:** check-in hablado de 1 minuto.
- **LLM:** reflexión guiada no clínica y detección de patrones; incluye derivación a recursos profesionales si detecta señales de riesgo.
- **Personalización:** el paisaje y el lenguaje evolucionan con el usuario.
- **Multiusuario:** "clima compartido" opcional y anónimo entre amigos.
- **Emocional:** estética relajante y rituales de cierre.
- **MVP:** datos simulados de 30 días.

### 12. NeuroAdapt Browser: lectura accesible para dislexia y TDAH

- **Problema:** la web es hostil para muchos perfiles cognitivos.
- **GUI no convencional:** extensión que reescribe y reorganiza páginas (foco por tramos, resumen visual, tipografía adaptada).
- **Voz:** lectura en voz alta con resaltado y control por comandos.
- **LLM:** simplifica el texto sin perder sentido y genera mapas conceptuales.
- **Personalización:** núcleo del proyecto, con aprendizaje de preferencias por retroalimentación.
- **Multiusuario:** perfiles de ajustes compartibles por comunidad.
- **Emocional:** refuerzo positivo sin infantilizar.
- **MVP:** extensión para Chrome/Firefox y 10 sitios de prueba.

---

## C. Educación y cultura

### 13. Sócrates Bot: tutor de programación con mascota evolutiva

- **Problema:** los estudiantes novatos abandonan por frustración.
- **GUI no convencional:** una criatura que crece según el dominio de conceptos; la ruta se ve como un árbol de habilidades.
- **Voz:** el estudiante explica su razonamiento hablando.
- **LLM:** guía socrática y generación de ejercicios a medida.
- **Personalización:** modelo de conocimiento por estudiante.
- **Multiusuario:** tablas de logros, tutoría entre pares y criaturas que "se visitan".
- **Emocional:** vínculo afectivo con la mascota.
- **MVP:** 20 ejercicios de Python.

### 14. CircuitLens: laboratorio de electrónica móvil

- **Problema:** hay poco acceso a instructores y a equipamiento.
- **GUI no convencional:** la cámara del celular reconoce el protoboard y superpone guías.
- **Voz:** "¿Por qué no enciende el LED?".
- **LLM multimodal:** diagnostica a partir de la foto y de la descripción hablada.
- **Personalización:** adapta explicaciones al nivel del estudiante.
- **Multiusuario:** un instructor remoto puede anotar sobre la imagen en vivo.
- **Emocional:** celebra cada circuito logrado.
- **MVP:** 5 circuitos básicos con fotos de referencia.

### 15. Voces del Patrimonio: guía geolocalizada con personajes históricos

- **Problema:** las visitas culturales son pasivas.
- **GUI no convencional:** mapa-narrativa donde personajes virtuales aparecen según la ubicación.
- **Voz:** conversación con el personaje ("pregúntale al arquitecto").
- **LLM:** encarna personajes con base en fuentes curadas (RAG) para evitar invenciones.
- **Personalización:** ajusta profundidad y tono según edad e intereses.
- **Multiusuario:** rutas cooperativas para familias o grupos escolares.
- **Emocional:** storytelling y ambientación sonora.
- **MVP:** un sitio real o ficticio con 8 puntos de interés.

### 16. Jardín de Ideas: gestión del conocimiento orgánica

- **Problema:** las notas dispersas nunca se conectan.
- **GUI no convencional:** ideas como plantas que crecen, florecen y se polinizan entre sí (grafo orgánico).
- **Voz:** captura rápida de ideas en cualquier momento.
- **LLM:** vincula notas, sugiere conexiones y resume temas.
- **Personalización:** el jardín refleja hábitos y temas recurrentes.
- **Multiusuario:** jardines vecinos con intercambio de "semillas".
- **Emocional:** ritmo de cuidado sin presión ni culpa.
- **MVP:** importa notas en Markdown.

---

## D. Sectores productivos y sociales

### 17. AgroVoz: asistente para pequeños agricultores

- **Problema:** baja alfabetización digital y conectividad limitada.
- **GUI no convencional:** la parcela se representa como un lienzo visual con íconos grandes; se navega por gestos y voz.
- **Voz:** reportes y consultas en español, con soporte simulado de quechua.
- **LLM multimodal:** identifica plagas a partir de fotos y recomienda acciones con RAG de manuales agrícolas.
- **Personalización:** cultivos, clima local y nivel de experiencia.
- **Multiusuario:** red de vecinos que comparten alertas de plagas.
- **Emocional:** lenguaje cercano y respetuoso, con iconografía local.
- **MVP:** modo offline-first (PWA) con imágenes de prueba.

### 18. SafeMine Hands-Free: reporte de riesgos en minería o construcción

- **Problema:** los operarios no pueden usar pantallas con guantes y cascos.
- **GUI no convencional:** semáforo gigante de alto contraste, pensado para pantalla de bolsillo, con uso casi exclusivo de voz.
- **Voz:** "Reporto derrame de aceite en zona 3".
- **LLM:** estructura el reporte, clasifica la severidad y sugiere protocolos.
- **Personalización:** vocabulario técnico del área y turno.
- **Multiusuario:** el supervisor recibe alertas y confirma acciones.
- **Emocional:** refuerzo de cultura de seguridad, con reconocimiento positivo.
- **MVP:** reportes simulados y dashboard.

### 19. Ciudad Escucha: reclamos ciudadanos colaborativos

- **Problema:** los canales de quejas municipales son opacos.
- **GUI no convencional:** mapa vivo con "burbujas" de problemas cuyo tamaño crece según el apoyo ciudadano.
- **Voz:** denuncia hablada con foto.
- **LLM:** categoriza, elimina duplicados, redacta el reclamo formal y resume tendencias.
- **Personalización:** zonas y temas de interés del vecino.
- **Multiusuario:** apoyo, comentarios y seguimiento comunitario.
- **Emocional:** muestra el progreso de los casos resueltos, para reforzar la sensación de impacto.
- **MVP:** datos abiertos simulados de un distrito.

### 20. LexGuía: orientación legal ciudadana

- **Problema:** los trámites y derechos básicos son incomprensibles.
- **GUI no convencional:** el trámite se presenta como una ruta con línea de tiempo; el usuario avanza por etapas.
- **Voz:** cuenta su caso en lenguaje cotidiano.
- **LLM:** traduce el lenguaje jurídico y arma listas de documentos con RAG de normas seleccionadas. Incluye aviso de que no es asesoría legal.
- **Personalización:** nivel lector y situación personal.
- **Multiusuario:** comunidad de experiencias anónimas.
- **Emocional:** reduce la intimidación con tono sereno.
- **MVP:** 3 trámites (por ejemplo, reclamo de consumo, constitución de empresa, denuncia).

### 21. Alcancía Viva: educación financiera personal

- **Problema:** la gestión de gastos es abstracta y aburrida.
- **GUI no convencional:** un ecosistema (árbol, pez, huerto) que prospera o se marchita según los hábitos.
- **Voz:** "Gasté 25 soles en taxi".
- **LLM:** categoriza gastos, detecta patrones y asesora sin juzgar.
- **Personalización:** metas y estilo de comunicación.
- **Multiusuario:** metas compartidas (pareja, familia, grupo).
- **Emocional:** celebra hitos y evita la culpa.
- **MVP:** transacciones simuladas.

---

## E. Interacción natural, arte y colaboración

### 22. Chef en el Aire: cocina manos libres

- **Problema:** manos sucias, pantalla inaccesible.
- **GUI no convencional:** control por gestos en el aire (MediaPipe) y superposición grande de pasos con temporizadores.
- **Voz:** "Siguiente paso", "sustituye la leche".
- **LLM:** adapta recetas a alergias, despensa y nivel de habilidad.
- **Personalización:** gustos y restricciones aprendidos.
- **Multiusuario:** cocina conjunta a distancia con sincronización de pasos.
- **Emocional:** ambientación y celebración del plato terminado.
- **MVP:** 10 recetas y gestos básicos.

### 23. Dúo Sonoro: co-creación musical

- **Problema:** crear música requiere conocimientos técnicos.
- **GUI no convencional:** se "dibuja" y se gesticula el sonido en un lienzo de partículas.
- **Voz:** tararear una melodía o pedir "más melancólico".
- **LLM:** traduce descripciones en parámetros musicales (Tone.js) y sugiere arreglos.
- **Personalización:** aprende el estilo del usuario.
- **Multiusuario:** jam sessions en tiempo real.
- **Emocional:** mapea emoción a color y timbre.
- **MVP:** 4 instrumentos sintéticos.

### 24. Órbita: reuniones equilibradas

- **Problema:** los participantes dominantes silencian a los demás.
- **GUI no convencional:** cada persona es un planeta cuya órbita refleja su participación.
- **Voz:** transcripción y diarización en vivo.
- **LLM:** resume decisiones, detecta temas sin cerrar e invita a hablar a quien no ha intervenido.
- **Personalización:** umbrales y estilo de moderación por equipo.
- **Multiusuario:** núcleo del proyecto (videollamada o presencial con laptop).
- **Emocional:** retroalimentación suave, sin señalar ni avergonzar.
- **MVP:** grabaciones simuladas de reuniones.

### 25. CyberDojo: concientización en ciberseguridad

- **Problema:** las capacitaciones en seguridad son aburridas y poco efectivas.
- **GUI no convencional:** dojo narrativo donde el usuario enfrenta "ataques" (phishing, ingeniería social) por voz y chat.
- **Voz:** llamadas simuladas de vishing que hay que detectar.
- **LLM:** genera escenarios adaptados al rol (contador, desarrollador, recepción).
- **Personalización:** dificultad según los puntos débiles detectados.
- **Multiusuario:** torneos por equipos y tablero de "cinturones".
- **Emocional:** aprendizaje sin culpa y con humor.
- **MVP:** 15 escenarios y evaluación de progreso.
