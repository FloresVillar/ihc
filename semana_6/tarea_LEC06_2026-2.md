# CC451 - Interacción Humano Computadora

## Tarea LEC06

**Pre requisito: Tener definido el tema de su proyecto.**

En los siguientes puntos: Usar por lo menos, 2 proveedores de IA Generativa.

Indique los proveedores y los prompts optimizados que ha utilizado. No debe copiar las respuestas de IA, sino compilar los mejores resultados para su proyecto indicando por qué son los mejores.

0. Indique el tema - título de su proyecto y el objetivo principal.

1. Prepare una lista completa de los stakeholders de la aplicación de su proyecto.

2. Incluya en la lista de Stakeholders usuarios con discapacidad. Incluya la funcionalidad necesaria para atender las necesidades de estos usuarios.

3. Haga una lista completa de Requerimientos funcionales y no funcionales que corresponden a cada uno los principales stakeholders, incluyendo usuarios con necesidades especiales por discapacidad. Estos requerimientos deben poder ser automatizados por la aplicación.

4. Asegúrese que la aplicación cumple con las especificaciones establecidas en los requerimientos del proyecto y su tema escogido. El Objetivo será proporcionar la mejor UX / UI para sus usuarios.

   a) **Interfaz:** GUI no convencional.
   b) **Voz:** por ejemplo con: Web Speech API, Whisper (local o API) y TTS (Piper, Web Speech o ElevenLabs).
   c) **LLM:** puede ser con API remota (Claude u otros) o local (Ollama con Llama/Qwen/Gemma/Mistral). Se recomienda una capa de abstracción para cambiar de proveedor.
   d) **Plataforma:** PWA. Por ejemplo con: (React/Svelte/Vue), Flutter, React Native o Electron.
   e) **Personalización continua:** perfil de usuario persistente que se actualiza con el uso (preferencias, ritmo, errores, emociones declaradas o inferidas).
   f) **Ayuda contextual.**
   g) **Multiusuario:** backend ligero p. ej.: (Supabase, Firebase o WebSockets) con salas, compartición o colaboración.
   h) **Diseño emocional:** niveles visceral, conductual y reflexivo de Norman, con microinteracciones, tono del asistente y retroalimentación afectiva.
   i) **Entrega:** repositorio GitHub con README, documentos entregables por cada etapa, documentación técnica completa de la arquitectura y módulos, guía de instalación, licencia MIT/Apache/GPL y datos simulados incluidos.

5. Diseñe una **lista completa** de historias de usuarios con criterios de aceptación detallados: p. ej.

   **HU-01: Registro de usuario**

   Como visitante quiero registrarme con email para acceder a contenido premium.

   Criterios de aceptación:

   **Escenario 1: Registro exitoso**

   - Dado que estoy en la página de registro
   - Cuando ingreso email válido y contraseña segura
   - Entonces se crea mi cuenta y recibo email de confirmación

   **Escenario 2: Email duplicado**

   - Dado que ya existe una cuenta con ese email
   - Cuando intento registrarme
   - Entonces veo el mensaje "Email ya registrado"

6. Presente la matriz de trazabilidad completa con este formato sugerido.

| ID Req | Descripción del Requerimiento | Tipo (FR/NFR) | Prioridad | Historia(s) de Usuario que lo cubre(n) | ID HU | Estado | Evidencia/Criterio de Aceptación |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

**NOTA:** Se espera que en la definición formal de su proyecto (en la PC02) se tomen en cuenta estos y otros resultados, **incluyendo resultado de entrevistas con representantes de sus usuarios finales**.

Presente el tema escogido y un documento compartido con sus resultados en el Journal de Clase.
