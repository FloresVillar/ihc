**Stakeholders**

| Stakeholder | Tipo (directo/indirecto/institucional/técnico) | Interés o necesidad principal | Funcionalidad que lo atiende |
|---|---|---|---|
| Contador (empleado) | Directo | Aprender a reconocer fraudes financieros y phishing dirigidos a su área | Escenarios de vishing y phishing adaptados a procesos contables; métricas de desempeño por rol |
| Desarrollador (empleado) | Directo | Identificar riesgos de ingeniería social en código y repositorios | Simulaciones de ataques de ingeniería social sobre pull‑requests y credenciales de desarrollo |
| Recepcionista (empleado) | Directo | Detectar llamadas y correos sospechosos que intentan obtener información de visitantes | Módulo de vishing con reconocimiento de voz y respuestas predefinidas; feedback inmediato |
| Recursos Humanos | Indirecto | Garantizar que la capacitación cumpla con políticas de desarrollo de talento | Tablero de progreso grupal, generación de reportes de cumplimiento y certificación |
| Gerencia de Seguridad (CISO) | Institucional | Reducir la superficie de ataque mediante concientización medible | Estadísticas de detección de amenazas, puntuación de “cinturones” por equipo, alertas de vulnerabilidades críticas |
| Oficial de Cumplimiento (Compliance) | Institucional | Cumplir con normativas locales (e.g., Ley de Protección de Datos Personales) | Registro de auditoría de actividades, exportación de logs en formato ISO‑27001 |
| Equipo de IT / Operaciones | Técnico | Mantener disponibilidad y seguridad de la PWA | Integración con Supabase, autenticación OAuth, monitoreo de WebSockets, actualizaciones OTA |
| Proveedor de LLM (Gemini / Groq / Ollama) | Técnico | Proveer generación de escenarios sin revelar técnicas reales | API wrapper con filtro de contenido; logs de detección de prompts prohibidos |
| Proveedor de Infraestructura (Supabase, CDN) | Técnico | Escalabilidad y respaldo de datos | Back‑up automático, replicación en tiempo real, SLA de 99.9 % |
| Consultor de Accesibilidad | Institucional | Asegurar cumplimiento WCAG 2.2 | Revisión automática con axe‑core, pruebas de contraste, validación de ARIA |
| Adultos mayores (pensionados que usan la app) | Directo | Acceder a la capacitación de forma clara y sin sobrecarga cognitiva | UI con tipografía grande, modo de alto contraste, navegación por voz |
| Equipo de Marketing interno | Indirecto | Promover la cultura de seguridad y medir adopción | Widgets de “share” social, badges visibles en perfil, métricas de participación |
| Auditores externos | Indirecto | Verificar la efectividad de la concientización | Exportación de reportes de resultados por período, evidencias de pruebas completadas |
| Familia de empleados | Indirecto | Conocer el nivel de seguridad del entorno laboral del familiar | Portal de “insights” opcional con resumen de progreso (consentimiento previo) |
| Senseis históricos (personajes virtuales) | Directo (narrativo) | Guiar al usuario mediante storytelling | Avatares 3D con diálogos generados por LLM, adaptados al rol del usuario |

---

**Usuarios con discapacidad**

| Perfil | Barrera en una visita cultural | Funcionalidad necesaria | Cómo se verifica automáticamente |
|---|---|---|---|
| Visual (baja visión / ceguera) | No puede leer señalizaciones o texto en la escena 3D | Soporte completo de lector de pantalla (ARIA‑labels, roles, descripción de objetos 3D) + modo de alto contraste y texto escalable | Pruebas con axe‑core y Lighthouse verifican presencia de `aria-label`, `role="img"` y contraste ≥ 4.5:1; script que simula lectura con NVDA/VoiceOver y comprueba que todo el contenido es anunciable |
| Auditiva (sordera / hipoacusia) | No percibe diálogos de los “senseis” ni alertas de audio de vishing | Subtítulos sincronizados en tiempo real + opción de transcripción de voz a texto para llamadas simuladas | Validación automática de archivos VTT asociados a cada video/audio; test que compara timestamps de audio con cues de subtítulo usando `ffprobe`; detección de atributo `captions` en `<track>` |
| Motriz (limitación de motricidad fina) | Dificultad para usar mouse o gestos precisos en la constelación 3D | Navegación 100 % por teclado y comandos de voz; áreas táctiles ampliadas, foco visible y orden lógico | Suite de pruebas Selenium que recorre la UI con `Tab` y verifica que cada elemento sea alcanzable; script que envía comandos de voz mediante Web Speech API y confirma respuesta del sistema |
| Cognitiva / Neurodivergente (autismo, TDAH, dislexia) | Sobrecarga de información visual y falta de estructura clara | UI simplificada con modo “focus” (oculta elementos no esenciales), textos en fuente OpenDyslexic, temporizador ajustable para respuestas, feedback positivo constante | Test automatizado que activa el “modo simplificado” y verifica que el DOM contiene solo los componentes marcados con `data-essential="true"`; medición de tiempo de carga de texto y contraste; validación de fuente mediante CSS selector |
| Adultos mayores (presbicia, disminución auditiva) | Texto pequeño y velocidad de audio demasiado rápida | Texto escalable ≥ 18 pt, opción de lectura lenta (TTS con velocidad 0.8x) y botones de “pausa/repetir” accesibles | Script que cambia la preferencia de tamaño de fuente y comprueba que `font-size` ≥ 18 px; prueba de TTS que verifica atributo `rate` en la API de SpeechSynthesis y que el botón de pausa está presente y operable con teclado |