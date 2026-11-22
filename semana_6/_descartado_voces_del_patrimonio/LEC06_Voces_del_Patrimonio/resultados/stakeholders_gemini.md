### Tabla de Stakeholders

| Stakeholder | Tipo | Interés o necesidad principal | Funcionalidad que lo atiende |
| :--- | :--- | :--- | :--- |
| **Turista Individual** | Directo | Experiencia inmersiva y personalizada de la historia de Lima. | Perfil persistente (intereses/ritmo) y Mapa-narrativa. |
| **Grupos Escolares / Familias** | Directo | Actividades educativas colaborativas y control de grupo. | Rutas cooperativas (Multiusuario/WebSockets). |
| **Guías de Turismo / Museos** | Indirecto | Herramienta complementaria para enriquecer sus recorridos. | Capa de abstracción de LLM con fuentes curadas (RAG). |
| **Ministerio de Cultura / Municipalidad** | Institucional | Preservación y difusión del patrimonio cultural de Lima. | RAG basado en fuentes históricas oficiales y curadas. |
| **Desarrollador / DevOps** | Técnico | Escalabilidad de modelos de lenguaje y bajo consumo de recursos. | Capa de abstracción de LLM (Gemini, Groq, Ollama). |
| **Especialista en Accesibilidad** | Técnico | Cumplimiento de estándares de inclusión y usabilidad. | Implementación de Web Speech API y estándares WCAG 2.2. |
| **Proveedores de Cloud/Backend** | Técnico | Estabilidad de la conexión en tiempo real y persistencia de datos. | Integración con Supabase / WebSockets. |
| **Curadores de Contenido Histórico** | Indirecto | Garantizar que los personajes no alucinen datos históricos. | Sistema RAG (Retrieval-Augmented Generation). |

<br>

### Tabla de Usuarios con Discapacidad y Adultos Mayores

| Perfil | Barrera en una visita cultural | Funcionalidad necesaria | Cómo se verifica automáticamente |
| :--- | :--- | :--- | :--- |
| **Discapacidad Visual** | Imposibilidad de navegar mapas visuales o leer texto en pantalla. | Interfaz de voz completa (STT/TTS) y descripción de elementos mediante ARIA Live Regions. | Test de auditoría automática de etiquetas ARIA y contraste de elementos de navegación por voz. |
| **Discapacidad Auditiva** | Incapacidad de percibir la narrativa sonora o diálogos de personajes. | Subtitulado en tiempo real de la voz del personaje y alertas visuales de eventos sonoros. | Verificación de presencia de nodos de texto vinculados a los eventos de la Web Speech API. |
| **Discapacidad Motriz** | Dificultad para manipular interfaces táctiles precisas o caminar rutas largas. | Interfaz de control por voz y ajuste de ritmo de ruta basado en el perfil de usuario. | Validación de comandos de voz para navegación y monitoreo de velocidad de desplazamiento en el perfil. |
| **Discapacidad Cognitiva / Neurodivergente** | Sobrecarga sensorial por la ambientación sonora o complejidad del lenguaje. | Modo de "Baja Estimulación" (reducción de efectos sonoros) y lenguaje simplificado. | Switch de configuración en el perfil que activa/desactiva capas de audio y parámetros de temperatura del LLM. |
| **Adulto Mayor** | Dificultad con interfaces complejas, letra pequeña o tecnología rápida. | Interfaz de alta legibilidad, comandos de voz simplificados y ritmo de navegación lento. | Verificación de escala de fuentes (rem/em) y tiempo de respuesta de la interfaz según el perfil de edad. |