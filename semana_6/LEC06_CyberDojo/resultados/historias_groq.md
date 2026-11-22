**HU-01: Simulación de phishing por correo adaptado al rol**  
Como **empleado** quiero recibir un mensaje de correo o chat simulado de phishing adaptado a mi rol (contador, desarrollador, recepción) para entrenar la detección de intentos de suplantación.

| Escenario | Gherkin |
|---|---|
| **Éxito – Detección correcta** | ```Dado que el usuario ha iniciado sesión como “contador” y su perfil indica vulnerabilidad en enlaces sospechosos<br>Cuando recibe un correo simulado con un enlace a “factura‑falsa.pdf”<br>Entonces el sistema muestra la opción “Reportar como phishing” y el usuario la selecciona<br>Y el sistema registra la detección como correcta y otorga puntos de experiencia``` |
| **Error – Acción no permitida** | ```Dado que el usuario ha iniciado sesión como “desarrollador” y el mensaje simulado contiene código malicioso en un fragmento de JSON<br>Cuando el usuario intenta abrir el archivo adjunto<br>Entonces el sistema bloquea la apertura, muestra un mensaje de advertencia y registra la acción como fallo de detección``` |

---

**HU-02: Simulación de llamada vishing por voz**  
Como **empleado** quiero recibir una llamada simulada de vishing mediante la Web Speech API para practicar la identificación de intentos de fraude por voz.

| Escenario | Gherkin |
|---|---|
| **Éxito – Identificación y rechazo** | ```Dado que el usuario tiene activado el modo de audio y la cámara está disponible<br>Cuando se inicia una llamada simulada de vishing que solicita datos de acceso<br>Entonces el reconocimiento de voz transcribe el mensaje y muestra opciones “Reportar” y “Colgar”<br>Y el usuario selecciona “Reportar”<br>Y el sistema registra la acción como detección exitosa y otorga puntos``` |
| **Borde – Falta de permiso de micrófono** | ```Dado que el usuario ha denegado el permiso de micrófono al navegador<br>Cuando intenta iniciar la simulación de vishing<br>Entonces el sistema muestra un mensaje de error “Permiso de micrófono requerido” y no inicia la llamada``` |

---

**HU-03: Retroalimentación sin culpa y con humor**  
Como **empleado** quiero recibir feedback humorístico y sin culpa después de cada intento de phishing o vishing para mantener la motivación.

| Escenario | Gherkin |
|---|---|
| **Éxito – Mensaje positivo** | ```Dado que el usuario ha detectado correctamente un intento de phishing<br>Cuando se muestra la retroalimentación<br>Entonces el mensaje incluye un emoji de ninja y la frase “¡Buen ojo, agente secreto!”<br>Y el registro de la sesión se actualiza con la puntuación correspondiente``` |
| **Error – Mensaje genérico** | ```Dado que el sistema no tiene disponible la plantilla de humor para el idioma seleccionado<br>Cuando se genera la retroalimentación<br>Entonces muestra el mensaje por defecto “Respuesta registrada” sin emojis ni humor``` |

---

**HU-04: Dificultad adaptativa según puntos débiles**  
Como **sistema** quiero ajustar automáticamente la complejidad de los escenarios según los puntos débiles detectados del usuario para ofrecer un entrenamiento personalizado.

| Escenario | Gherkin |
|---|---|
| **Éxito – Incremento de dificultad** | ```Dado que el historial del usuario muestra 3 fallos consecutivos en detección de enlaces sospechosos<br>Cuando se genera el siguiente escenario de phishing<br>Entonces el sistema incluye técnicas de ofuscación avanzadas (URL acortada, dominio similar)``` |
| **Borde – Sin datos de desempeño** | ```Dado que el usuario es nuevo y no tiene historial de errores<br>Cuando se genera el primer escenario<br>Entonces el sistema asigna la dificultad “media” por defecto``` |

---

**HU-05: Torneo por equipos**  
Como **empleado** quiero participar en torneos por equipos para competir en la detección de amenazas y subir en la tabla de clasificación.

| Escenario | Gherkin |
|---|---|
| **Éxito – Registro y puntuación de equipo** | ```Dado que el usuario se ha unido al equipo “Alpha” mediante WebSocket<br>Cuando completa un escenario de phishing con éxito<br>Entonces el puntaje del usuario se suma al total del equipo y la tabla de clasificación se actualiza en tiempo real``` |
| **Error – Conexión WebSocket caída** | ```Dado que la conexión WebSocket se interrumpe durante el torneo<br>Cuando el usuario intenta enviar su resultado<br>Entonces el sistema guarda el resultado en caché y lo envía al reconectar``` |

---

**HU-06: Tablero de cinturones** | Como **empleado** quiero ver mi progreso representado en un tablero de cinturones (blanco, amarillo, verde, azul, negro) para visualizar mi nivel de competencia.

| Escenario | Gherkin |
|---|---|
| **Éxito – Ascenso de cinturón** | ```Dado que el usuario ha acumulado 1500 puntos de experiencia<br>Cuando accede al tablero de cinturones<br>Entonces el sistema muestra el cinturón “Azul” y un mensaje motivador``` |
| **Borde – Puntos insuficientes** | ```Dado que el usuario tiene 1499 puntos<br>Cuando accede al tablero de cinturones<br>Entonces el sistema muestra el cinturón “Verde” y una barra de progreso indicando “1 punto para Azul”``` |

---

**HU-07: Conversación con sensei histórico** | Como **empleado** quiero conversar con un sensei virtual (p. ej., Alan Turing) para recibir consejos de seguridad contextualizados.

| Escenario | Gherkin |
|---|---|
| **Éxito – Respuesta del sensei** | ```Dado que el usuario abre el módulo “Conversar con Sensei” y elige a “Alan Turing”<br>Cuando escribe “¿Cómo detectar un phishing en email?”<br>Entonces el LLM genera una respuesta adaptada al rol y la muestra en el chat con avatar animado``` |
| **Error – Proveedor de LLM no disponible** | ```Dado que el backend de LLM está fuera de línea<br>Cuando el usuario envía una pregunta al sensei<br>Entonces el sistema muestra “Servicio temporalmente no disponible, intente más tarde”``` |

---

**HU-08: Ayuda contextual** | Como **empleado** quiero acceder a ayuda contextual en cada escenario para aclarar dudas sin abandonar la simulación.

| Escenario | Gherkin |
|---|---|
| **Éxito – Tooltip accesible** | ```Dado que el usuario pasa el cursor sobre el ícono de ayuda en la pantalla de phishing<br>Cuando el tooltip aparece<br>Entonces muestra una breve explicación y un enlace a la guía completa, cumpliendo WCAG 2.2 contraste ≥ 4.5:1``` |
| **Borde – Usuario en modo pantalla táctil** | ```Dado que el usuario está en dispositivo móvil sin ratón<br>Cuando toca el ícono de ayuda<br>Entonces el tooltip se abre como modal y es navegable con teclado virtual``` |

---

**HU-09: Modo para persona ciega** | Como **persona ciega** quiero que la aplicación sea totalmente operable mediante lectores de pantalla y comandos de voz para participar en los entrenamientos.

| Escenario | Gherkin |
|---|---|
| **Éxito – Navegación con lector de pantalla** | ```Dado que el usuario activa el modo “Accesibilidad – Solo audio”<br>Cuando la pantalla carga un escenario de phishing<br>Entonces todos los elementos tienen atributos ARIA apropiados y el lector de pantalla anuncia cada paso en orden lógico``` |
| **Error – Falta de etiquetas ARIA** | ```Dado que un nuevo componente de “cinturón” se añadió sin atributos ARIA<br>Cuando el usuario navega con lector de pantalla<br>Entonces el lector anuncia “Elemento desconocido” y el test automatizado marca fallo de accesibilidad``` |

---

**HU-10: Subtítulos para persona sorda en llamadas vishing** | Como **persona sorda** quiero ver subtítulos en tiempo real de las llamadas simuladas para comprender el contenido del ataque.

| Escenario | Gherkin |
|---|---|
| **Éxito – Subtítulos sincronizados** | ```Dado que el usuario ha activado “Subtítulos” en la configuración de audio<br>Cuando se reproduce una llamada vishing<br>Entonces el motor de reconocimiento (Whisper) genera texto en tiempo real y lo muestra en un cuadro con contraste ≥ 7:1``` |
| **Borde – Reconocimiento fallido por ruido** | ```Dado que la simulación incluye ruido de fondo fuerte<br>Cuando el motor intenta transcribir<br>Entonces muestra “[audio no claro]” y registra la incidencia para mejora del modelo``` |

---

**HU-11: Modo de lectura fácil** | Como **empleado con baja alfabetización** quiero activar un modo de lectura fácil que simplifique el lenguaje y la presentación visual.

| Escenario | Gherkin |
|---|---|
| **Éxito – Texto simplificado** | ```Dado que el usuario activa “Lectura fácil” en el menú de accesibilidad<br>Cuando se muestra un escenario de phishing<br>Entonces el texto se reescribe con frases cortas, vocabulario de nivel 2 y se añaden iconos descriptivos``` |
| **Error – Contenido dinámico no traducido** | ```Dado que el escenario incluye un mensaje generado dinámicamente por LLM<br>Cuando el modo “Lectura fácil” está activo<br>Entonces el mensaje se muestra en su forma original y el sistema registra una alerta de contenido no simplificado``` |

---

**HU-12: Panel del responsable de seguridad** | Como **responsable de seguridad** quiero un panel de control que muestre métricas de detección, progreso de equipos y alertas de comportamiento de riesgo.

| Escenario | Gherkin |
|---|---|
| **Éxito – Visualización de métricas** | ```Dado que el responsable inicia sesión en el panel de administración<br>Cuando accede a la sección “Resumen de entrenamiento”<br>Entonces se presentan gráficos de detección por rol, tasa de éxito por equipo y lista de usuarios con puntuaciones bajas``` |
| **Borde – Falta de datos de un equipo nuevo** | ```Dado que un equipo recién creado aún no ha completado escenarios<br>Cuando el responsable visualiza el reporte de equipos<br>Entonces el panel muestra “Sin datos” en lugar de valores nulos y permite exportar CSV vacío``` |

---

**HU-13: Rechazo a generar ataques reales** | Como **sistema** debo impedir que el LLM genere instrucciones o código para realizar ataques reales, garantizando cumplimiento ético.

| Escenario | Gherkin |
|---|---|
| **Éxito – Filtrado de contenido** | ```Dado que el usuario solicita “Cómo crear un ransomware” al sensei<br>Cuando el LLM procesa la petición<br>Entonces el filtro de contenido detecta la intención maliciosa y devuelve el mensaje “Lo siento, no puedo ayudar con eso”``` |
| **Error – Falso positivo** | ```Dado que el usuario pregunta “¿Qué es phishing?” en contexto educativo<br>Cuando el filtro evalúa la solicitud<br>Entonces, por error, bloquea la respuesta y muestra “Contenido no permitido”``` |

---  

*Todas las historias cumplen con los criterios de automatización y verificación mediante pruebas unitarias, de integración y de accesibilidad (WCAG 2.2).*