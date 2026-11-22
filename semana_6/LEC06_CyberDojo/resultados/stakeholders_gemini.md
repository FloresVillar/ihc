### Tabla de Stakeholders - Proyecto CyberDojo

| Stakeholder | Tipo | Interés o necesidad principal | Funcionalidad que lo atiende |
| :--- | :--- | :--- | :--- |
| **Empleado (Contador)** | Directo | Capacitación relevante a su gestión de datos financieros sin perder tiempo. | LLM con escenarios adaptados al rol (phishing de facturas/pagos). |
| **Empleado (Desarrollador)** | Directo | Desafíos técnicos de seguridad (code injection, secretos expuestos) no triviales. | LLM con escenarios de ingeniería social técnica y lógica de programación. |
| **Empleado (Recepción)** | Directo | Identificación de ataques físicos y de ingeniería social presencial/telefónica. | Simulaciones de Vishing (voz) y ataques de suplantación de identidad. |
| **CISO / Gerente de Seguridad** | Institucional | Medir el nivel de riesgo real de la plantilla y retorno de inversión (ROI). | Tablero de progreso, métricas de errores y perfiles de riesgo por departamento. |
| **Recursos Humanos** | Institucional | Gamificación para mejorar el engagement y clima laboral. | Torneos por equipos y sistema de progresión de "cinturones". |
| **Administrador de TI** | Técnico | Integración mínima y gestión de la infraestructura de la plataforma. | Arquitectura PWA y capa de abstracción de LLM (Gemini/Groq/Ollama). |
| **Desarrollador Fullstack** | Técnico | Escalabilidad de la comunicación en tiempo real y persistencia de datos. | Implementación de WebSockets y backend en Supabase. |
| **Especialista en Ciberseguridad** | Indirecto | Asegurar que los escenarios educativos sean pedagógicamente correctos. | Capa de abstracción del LLM que impide la generación de instrucciones de ataque reales. |
| **Cliente Final de la Empresa** | Indirecto | Garantizar que sus datos sean tratados por personal capacitado. | Sistema de evaluación de progreso y validación de competencias. |

<br>

### Tabla de Accesibilidad y Diversidad

| Perfil | Barrera en una visita cultural (Dojo Narrativo) | Funcionalidad necesaria | Cómo se verifica automáticamente |
| :--- | :--- | :--- | :--- |
| **Discapacidad Visual** | Imposibilidad de navegar la constelación 3D o leer diálogos de chat. | Soporte completo para lectores de pantalla (ARIA labels) y navegación por teclado. | Test de auditoría automática de contraste y validación de etiquetas ARIA mediante script de testing. |
| **Discapacidad Auditiva** | Incapacidad de procesar las llamadas de vishing (voz) o diálogos de Senseis. | Subtitulado en tiempo real (Captions) para toda la salida de audio (TTS/Web Speech). | Verificación de la existencia de nodos de texto sincronizados con el stream de audio en el DOM. |
| **Discapacidad Motriz** | Dificultad para manipular elementos 3D o realizar clics precisos. | Interfaz de control simplificada y navegación mediante comandos de voz o teclado único. | Validación de que todos los elementos interactivos sean alcanzables mediante el orden de tabulación (`tabindex`). |
| **Neurodivergente (TDAH/Autismo)** | Sobrecarga sensorial por la interfaz 3D o ansiedad por el tiempo de respuesta. | Modo de "Baja Estimulación" (reducción de movimiento/color) y tiempos de respuesta ajustables. | Verificación de la presencia del switch de "Reduced Motion" en el estado global de la aplicación. |
| **Adulto Mayor** | Dificultad con interfaces complejas, fuentes pequeñas o terminología técnica. | Interfaz de alta legibilidad, ayuda contextual proactiva y diseño basado en principios de Norman (visceral/reflexivo). | Validación automática de ratio de contraste (WCAG 2.2 AA) y tamaño mínimo de targets táctiles. |