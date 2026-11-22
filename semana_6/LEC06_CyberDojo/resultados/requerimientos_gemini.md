| ID | Stakeholder | Tipo | Requerimiento | Prioridad | Cómo se automatiza o verifica |
|:---|:---|:---|:---|:---|:---|
| RF-01 | Empleado (Contador/Dev/Rec) | RF | Recibir escenario de simulación generado por LLM basado en el rol asignado en el perfil. | Alta | Comparación de la etiqueta `role` del usuario vs el prompt enviado al LLM. |
| RF-02 | Empleado (Contador/Dev/Rec) | RF | Detectar ataques de vishing mediante la interacción con la Web Speech API. | Alta | Registro de la respuesta del usuario (texto/audio) vs la intención del ataque simulado. |
| RF-03 | Empleado (Contador/Dev/Rec) | RF | Interactuar con la constelación 3D mediante navegación por chat con Senseis históricos. | Media | Verificación de la activación de la función de chat al hacer clic/selección en un nodo 3D. |
| RF-04 | Empleado (Contador/Dev/Rec) | RF | Responder a ataques de phishing por chat simulado en tiempo real. | Alta | Análisis de la respuesta del usuario mediante el LLM para determinar si fue exitosa o fallida. |
| RF-05 | Empleado (Contador/Dev/Rec) | RF | Visualizar el progreso de aprendizaje mediante el sistema de "cinturones" (niveles). | Media | Consulta de la tabla `user_rank` en la base de datos (Supabase). |
| RF-06 | Empleado (Contador/Dev/Rec) | RF | Recibir ayuda contextual inmediata mediante un botón de asistencia dentro de la interfaz. | Media | Verificación de la aparición de la capa de ayuda al activar el trigger de asistencia. |
| RF-07 | Capitán de Equipo | RF | Visualizar el ranking de desempeño de los miembros de su equipo en el tablero de torneos. | Media | Consulta de la tabla `team_scores` filtrada por `team_id`. |
| RF-08 | Capitán de Equipo | RF | Iniciar un torneo de equipo con miembros registrados en su grupo. | Baja | Verificación de la creación de una instancia de torneo en el backend. |
| RF-09 | CISO / Resp. Seguridad | RF | Generar reportes de vulnerabilidades por departamento basados en errores recurrentes. | Alta | Ejecución de query SQL que agrupe `error_type` por `department_id`. |
| RF-10 | CISO / Resp. Seguridad | RF | Ajustar la dificultad de los escenarios mediante la modificación de parámetros del perfil persistente. | Alta | Verificación de cambio en el parámetro `difficulty_level` en la base de datos. |
| RF-11 | CISO / Resp. Seguridad | RF | Monitorear el tiempo promedio de respuesta ante ataques simulados por grupo de usuarios. | Media | Cálculo de la media aritmética de `response_time` en el log de eventos. |
| RF-12 | RR.HH. / Capacitación | RF | Consultar el cumplimiento de la capacitación por empleado (completado/pendiente). | Alta | Verificación del estado `is_completed` en el registro del usuario. |
| RF-13 | RR.HH. / Capacitación | RF | Exportar la lista de empleados que han alcanzado el nivel de "Cinturón Negro". | Baja | Función de descarga de CSV basada en el filtro de nivel de usuario. |
| RF-14 | Usuario Discapacidad Visual | RF | Acceder a la totalidad de la narrativa mediante lectura de texto a voz (TTS). | Alta | Verificación de la presencia de atributos `aria-label` y `role` en todos los elementos interactivos. |
| RF-15 | Usuario Discapacidad Visual | RF | Navegar por la constelación 3D mediante comandos de voz o teclado. | Alta | Prueba de navegación mediante la tecla `Tab` y comandos de voz registrados. |
| RF-16 | Usuario Discapacidad Auditiva | RF | Visualizar transcripciones en tiempo real de todas las llamadas de vishing (TTS a texto). | Alta | Verificación de la presencia de un elemento de texto que se actualiza con el stream de audio. |
| RF-17 | Usuario Discapacidad Auditiva | RF | Recibir alertas visuales de eventos sonoros importantes en la interfaz. | Media | Verificación de cambios de color o iconos de alerta ante eventos de audio. |
| RF-18 | Usuario Discapacidad Motriz | RF | Operar todas las funciones de la PWA sin necesidad de uso de mouse (solo teclado). | Alta | Test de navegación secuencial mediante `Tab` y `Enter` sin uso de periféricos apuntadores. |
| RF-19 | Usuario Discapacidad Cognitiva | RF | Recibir retroalimentación de errores con lenguaje humorístico y no punitivo. | Media | Verificación de que el string de error del LLM contenga el parámetro `tone: humorous`. |
| RF-20 | Usuario Discapacidad Cognitiva | RF | Acceder a una interfaz simplificada con menos elementos distractores si se activa el modo. | Baja | Verificación de la carga de un CSS específico (`mode-simplified`) al activar el switch. |
| RF-21 | Administrador | RF | Cambiar el proveedor de LLM (Gemini/Groq/Ollama) mediante un selector de configuración. | Alta | Verificación de que el cambio de `provider_id` actualice la URL del endpoint en las peticiones. |
| RF-22 | Administrador | RF | Cargar nuevos escenarios de entrenamiento (mínimo 15 para MVP) al sistema. | Alta | Verificación de la inserción de nuevos registros en la tabla `scenarios`. |
| RF-23 | Administrador | RF | Resetear los perfiles de progreso de un usuario específico. | Media | Ejecución de comando `DELETE` o `UPDATE` sobre el campo `progress_data` del usuario. |
| RF-24 | Administrador | RF | Auditar los logs de uso de la API de LLM para control de costos. | Media | Consulta de la tabla `api_usage_logs` con conteo de tokens. |
| RNF-01 | General | RNF | La aplicación debe cumplir con el nivel WCAG 2.2 AA de accesibilidad. | Alta | Escaneo automático con herramientas como Axe DevTools o Lighthouse. |
| RNF-02 | General | RNF | El tiempo de respuesta de la interfaz (latencia de UI) debe ser < 200ms. | Alta | Medición de `First Input Delay (FID)` en herramientas de performance. |
| RNF-03 | General | RNF | La carga inicial de la PWA debe ser < 3 segundos en redes 4G. | Media | Medición de `Largest Contentful Paint (LCP)` en Chrome DevTools. |
| RNF-04 | General | RNF | El sistema debe soportar hasta 50 usuarios concurrentes sin degradación de servicio. | Media | Prueba de carga mediante herramientas como JMeter o K6. |
| RNF-05 | General | RNF | El tamaño del bundle inicial de la PWA debe ser < 2MB. | Media | Verificación del tamaño del archivo `.js` principal en la pestaña Network. |
| RNF-06 | General | RNF | La disponibilidad del servicio (uptime) debe ser del 99.5%. | Media | Monitoreo mediante servicios de uptime (ej. UptimeRobot). |
| RNF-07 | Seguridad | RNF | El LLM no debe generar ni mostrar código de ataque real (regex de filtrado). | Alta | Test de inyección de prompts con palabras clave prohibidas y verificación de bloqueo. |
| RNF-08 | Seguridad | RNF | Los datos de usuario deben estar cifrados en reposo mediante AES-256. | Alta | Verificación de la configuración de cifrado en la base de datos (Supabase/PostgreSQL). |
| RNF-09 | UX/Diseño | RNF | El contraste de color de los textos debe ser de al menos 4.5:1. | Alta | Verificación mediante el inspector de contraste de WCAG. |
| RNF-10 | UX/Diseño | RNF | La navegación entre escenarios no debe requerir más de 3 clics. | Media | Auditoría de flujo de usuario (User Flow mapping). |
| RNF-11 | Técnico | RNF | La arquitectura debe permitir el cambio de proveedor de LLM en < 10 líneas de código. | Media | Revisión de código (Code Review) para verificar el patrón de diseño *Strategy*. |
| RNF-12 | Técnico | RNF | La sincronización de datos entre usuarios (torneos) debe tener una latencia < 500ms. | Media | Medición de la latencia de los mensajes vía WebSockets. |