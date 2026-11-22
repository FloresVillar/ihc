**Stakeholders**

| Stakeholder | Tipo | Interés o necesidad principal | Funcionalidad que lo atiende |
|---|---|---|---|
| Turista visitante | Directo | Descubrir la historia de forma interactiva y personalizada | Ruta geolocalizada, perfil de intereses, diálogos con personajes mediante voz y texto |
| Estudiante escolar | Directo | Aprender contenidos curriculares de forma lúdica | Modo “educativo” con preguntas guiadas, nivel de profundidad ajustable, actividades de evaluación |
| Profesor/a acompañante | Directo | Supervisar y enriqu er la experiencia del grupo | Panel de control docente, generación de reportes de progreso, posibilidad de añadir notas |
| Adulto mayor | Directo | Navegar sin esfuerzo y con ritmo pausado | Opciones de ritmo lento, fuente grande, modo de alto contraste, asistencia por voz |
| Persona con discapacidad visual | Directo | Acceder a la información sin depender de la vista | Texto a voz (TTS), descripciones auditivas de mapa, navegación por comandos de voz, soporte de lectores de pantalla |
| Persona con discapacidad auditiva | Directo | Recibir la información sin depender del sonido | Subtítulos automáticos, transcripción en tiempo real, indicadores visuales de eventos sonoros |
| Persona con discapacidad motriz | Directo | Interactuar sin requerir precisión táctil | Navegación completa con teclado y comandos de voz, áreas táctiles ampliadas, soporte de dispositivos de asistencia |
| Persona neurodivergente (p. ej. autismo, TDAH) | Directo | Reducir sobrecarga sensorial y mantener foco | Modo “reducción de estímulos” (sin música de fondo), control de velocidad de narración, estructura predecible de la UI |
| Guía cultural local | Indirecto | Complementar su labor con datos actualizados | API de exportación de rutas, acceso a contenido curado, posibilidad de crear “puntos de parada” personalizados |
| Familiares de usuarios | Indirecto | Seguir la experiencia y garantizar seguridad | Compartir ubicación en tiempo real, notificaciones de final de recorrido, historial de interacciones |
| Municipalidad de Lima | Institucional | Promover el turismo cultural y preservar el patrimonio | Estadísticas de uso, integración con agenda de eventos municipales, cumplimiento de normativas de accesibilidad |
| Ministerio de Cultura del Perú | Institucional | Garantizar la veracidad y el respeto al patrimonio | Fuente de datos RAG aprobada, auditoría de contenido, control de versiones de narrativas |
| Organizaciones de patrimonio (e.g., UNESCO) | Institucional | Validar la calidad del contenido | Revisión automática de metadatos, certificación de cumplimiento WCAG 2.2 |
| Desarrolladores front‑end | Técnico | Implementar la UI y la lógica de interacción | Framework PWA, componentes accesibles, pruebas unitarias |
| Equipo de IA / LLM | Técnico | Generar respuestas coherentes y basadas en fuentes | Capa de abstracción de proveedores (Gemini, Groq, Ollama), RAG con fuentes curadas |
| Equipo de accesibilidad | Técnico | Verificar cumplimiento de WCAG 2.2 | Integración de pruebas automáticas (axe‑core, pa11y), checklist de ARIA |
| Proveedor de datos geoespaciales | Técnico | Suministrar coordenadas precisas de los puntos de interés | API de mapas offline, actualización periódica de POI |
| Proveedor de servicios de voz (STT/TTS) | Técnico | Convertir voz a texto y viceversa | Web Speech API, Whisper, motor TTS con voces locales |
| Proveedor de hosting / CDN | Técnico | Garantizar disponibilidad y rendimiento | Deploy en Vercel/Netlify, Service Workers para offline |
| Operadores de rutas cooperativas (familias, grupos escolares) | Indirecto | Coordinar recorridos grupales | Salas de WebSocket para sincronizar posición y diálogos, chat grupal |
| Investigadores académicos | Indirecto | Analizar patrones de aprendizaje y comportamiento | Exportación anonimizada de métricas, API de análisis de datos |

---

**Perfiles de usuarios con discapacidad**

| Perfil | Barrera en una visita cultural | Funcionalidad necesaria | Cómo se verifica automáticamente |
|---|---|---|---|
| Baja visión / ceguera | No puede ver el mapa ni leer texto | Lectura de pantalla completa, descripciones auditivas de cada punto, navegación por comandos de voz, contraste máximo y texto escalable | Pruebas con axe‑core (regla 1.4.3), detección de `aria-label` en todos los controles, pruebas unitarias que simulan `SpeechRecognition` y verifican respuestas de TTS, validación de `prefers‑contrast: high` |
| Sordera / hipoacusia | No percibe audio de personajes ni alertas sonoras | Subtítulos y transcripción en tiempo real, indicadores visuales (iconos, vibración) para eventos sonoros, opción de desactivar audio | Test automatizado con pa11y para `track` de subtítulos, verificación de `captions` en `<video>/<audio>`, simulación de eventos `onended` y comprobación de disparo de notificaciones visuales |
| Limitación motriz (uso de teclado, dispositivos de asistencia) | No puede tocar áreas pequeñas ni arrastrar el mapa | Navegación completa con teclado (tab order lógico), foco visible, áreas táctiles ampliadas, comandos de voz para mover el mapa y activar diálogos | Suite de pruebas Selenium/Playwright que recorre la UI con `Tab`, verifica `:focus-visible`, comprueba que todos los `button` tengan `role="button"` y `aria-keyshortcuts`, pruebas de reconocimiento de voz simuladas que disparan acciones |
| Neurodivergente (autismo, TDAH, dislexia) | Sobre‑estimulación sensorial y texto denso | Modo “reducción de estímulos” (sin música de fondo, animaciones opcionales), control de velocidad de narración, texto en fuentes legibles, estructura de página predecible | Tests de integración que activan `prefers-reduced-motion` y verifican ausencia de animaciones CSS, comprobación de `speechSynthesis.rate` ajustable, validación de fuentes con `font-family` en la lista de fuentes recomendadas, auditoría de longitud de párrafos (< 200 caracteres) mediante script |
| Adulto mayor (incluye pérdida auditiva y visión parcial) | Dificultad para leer texto pequeño y seguir ritmo rápido | Fuente grande, contraste alto, opción de pausa/reproducción fácil, velocidad de voz reducida, botones de ayuda visibles | Tests automáticos que aplican `font-size: 1.5rem` y verifican `@media (prefers-contrast: high)`, simulación de interacción con botón de pausa y comprobación de estado `aria-pressed`, validación de `speechSynthesis.rate` ≤ 0.9 cuando el usuario selecciona “ritmo lento” |

*Todas las verificaciones están diseñadas para ejecutarse en pipelines CI/CD mediante herramientas de testing accesible (axe‑core, pa11y, Selenium/Playwright) y scripts de unidad que inspeccionan la configuración de la API de voz y los atributos ARIA.*