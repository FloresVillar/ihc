# Lección 6 — Interfaces

**Curso:** Interacción Humano Computadora
**Docente:** Ciro Núñez Iturri
**Universidad Nacional de Ingeniería — Facultad de Ciencias** — "Ciencia y Tecnología al Servicio del País"

---

### Diap. 1 — Portada

Universidad Nacional de Ingeniería — "Ciencia y Tecnología al Servicio del País".

*(Imagen: escudo de la UNI.)*

---

### Diap. 2 — Facultad de Ciencias

- **Curso:** Interacción Humano Computadora
- **Docente:** Ciro Núñez Iturri

*(Rótulo "22-I" en la esquina superior.)*

---

### Diap. 3 — Lección 6: Interfaces

*(Imagen: portadas de los libros "Interaction Design: beyond human-computer interaction" y "Designing Interactive Systems".)*

---

### Diap. 4 — Resumen

- Tipos de Interfases
  - Resaltar los principales problemas de diseño y tareas de investigación para cada una de los diferentes tipos de interfaces.
- Considerar cuál es la mejor interfase para una aplicación.

---

### Diap. 5 — 1. Basados en Línea de Comandos

- Comandos como abreviaturas (p. ej., `ls` en Linux o `dir` en Windows) ingresados en la pantalla a la que responde el sistema (p. ej. para listar los archivos actuales).
- Algunos comandos están asignados por hardware al teclado, otros se pueden asignar a las teclas.
- Eficiente, preciso y rápido.
- Gran sobrecarga para aprender un conjunto de comandos.

*(Imagen: terminal con salida de instalación de paquetes de Android SDK.)*

---

### Diap. 6 — Temas de Investigación y Desarrollo

- La forma, los tipos de nombres y la estructura son preguntas clave de investigación.
- La consistencia es el principio de diseño más importante.
  - p. ej. use siempre la primera letra de comando.
- Las interfaces de tipo comando son populares para programar en lenguajes de script para web.

*(Imagen: Vim configurado como IDE.)* Fuente: https://blog.jez.io/vim-as-an-ide/

---

### Diap. 7 — 2. WIMP y GUI

- Xerox Star, la primera interfase WIMP → el origen de las interfases gráficas de usuario (GUI).
- **Windows** – Ventanas
  - se puede desplazar, estirar, superponer, abrir, cerrar y mover por la pantalla con el mouse.
- **Iconos**
  - Las aplicaciones, los objetos, comandos y herramientas representadas se pueden abrir cuando se hace clic en los iconos.
- **Menus**
  - ofreciendo listas de opciones que se pueden desplazar y seleccionar.
- **Pointing device** – Disp. Apuntador (Mouse)
  - un mouse que controla el cursor como punto de entrada a las ventanas, menús e íconos en la pantalla.

*(Imagen: estación de trabajo Xerox Star.)*

---

### Diap. 8 — Interfases Gráficas del Usuario - GUIs

- Los mismos bloques de construcción básicos que los WIMP pero más variados
  - Color, 3D, Sonido, Animación.
  - Muchos tipos de menús, iconos, ventanas.
- Nuevos elementos gráficos, p. ej.
  - toolbars, docks, rollovers.
- El desafío ahora es diseñar GUI que se adapten mejor a las interfaces de tabletas, teléfonos inteligentes y relojes inteligentes.

*(Imagen: pantallas de un reloj inteligente y un smartwatch en la muñeca.)*

---

### Diap. 9 — Ventanas

- Las ventanas se inventaron para superar las limitaciones físicas de una pantalla de computadora
  - permitir que se vea más información y que se realicen tareas.
- Las barras de desplazamiento dentro de las ventanas también permiten ver más información.
- Múltiples ventanas pueden hacer que sea difícil encontrar la deseada.
- Enumerar, iconizar, encoger son técnicas que ayudan.

*(Imagen: escritorio de Windows 11 con widgets superpuestos.)*

---

### Diap. 10 — Temas de Investigación y desarrollo

- Gestión de las ventanas
  - permite a los usuarios moverse con fluidez entre diferentes ventanas (y monitores).
- Cómo cambiar la atención entre ventanas sin distraerse.
- Deben utilizarse los principios de diseño de espaciado, agrupación y simplicidad.

*(Imagen: capturas de "Simple System Monitor" para Android.)* Rótulos: "Simple System Monitor — Para Android"; "Gestores de ventanas para Linux".

---

### Diap. 11 — Menus

- Existen varios interfases de tipo menú:
  - Menús planos, desplegables, emergentes, contextuales y expandibles, por ejemplo, desplazamiento y cascada.
- Menús planos
  - buenos para mostrar una pequeña cantidad de opciones al mismo tiempo y donde el tamaño de la pantalla es pequeño.
  - Pero se tiene que anidar listas de opciones cuando son muchas, lo que requiere varios pasos y pantallas para llegar a la lista con la opción deseada.
  - moverse a través de pantallas anteriores puede ser tedioso.

---

### Diap. 12 — Menus Expandibles

- Permite que se muestren más opciones en una sola pantalla de lo que es posible con solo un menú plano.
- Navegación más flexible, permitiendo que la selección de opciones se realice en la misma ventana.
- Los más populares son los de cascada
  - menús primarios, secundarios e incluso terciarios.
  - la desventaja es que requieren un control preciso del mouse.
  - puede resultar en sobrepasar o seleccionar opciones incorrectas.
- Menús Expandibles en 2D

---

### Diap. 13 — Menú en cascada

*(Imagen: "Figure 6.7 A cascading menu" — menú en cascada de un gestor de archivos con submenús anidados.)*

---

### Diap. 14 — Menus Expandibles 2D

*(Imagen: mega-menú desplegable de la tienda John Lewis.)* Fuente: https://www.johnlewis.com

---

### Diap. 15 — Menús contextuales

- Proporcionan acceso a comandos de uso frecuente que tienen sentido en el contexto de una tarea actual.
- Aparece cuando el usuario presiona la tecla Control mientras hace clic en un elemento de la interfaz
  - por ejemplo, hacer clic en una foto en un sitio web y mantener presionada la tecla Control da como resultado las opciones 'abrir en una nueva ventana', 'guardarla' o 'copiarla'.
- Ayuda a superar algunos de los problemas de navegación asociados con los menús en cascada.

*(Imagen: menú contextual en una aplicación web "My Tasks App".)* Rótulo: "Context Menu – en JS - Ejemplo".

---

### Diap. 16 — Menús contextuales

*(Imagen: demo de menú contextual con clic derecho y submenús.)* Rótulo: "Skinnable Right-click Context Menu In JavaScript – context-js".

---

### Diap. 17 — Menús: Temas de Investigación y Desarrollo

- ¿Cuáles son los mejores nombres/etiquetas/frases para usar?
- La ubicación en la lista es crítica
  - Salir y guardar necesitan estar lejos el uno del otro.
- Elección del menú a utilizar está determinado por aplicación y tipo de sistema
  - los menús planos son mejores para mostrar una pequeña cantidad de opciones a la vez.
  - los menús desplegables son buenos para mostrar una gran cantidad de opciones.

*(Imagen: "Menú Desplegable Responsive" con subelementos.)* Rótulo: "Ejemplo Falcon Masters".

---

### Diap. 18 — Diseño de Iconos

- Se supone que los iconos son más fáciles de aprender y recordar que los comandos.
- Puede diseñarse para ser compacto y posicionarse de forma variable en una pantalla.
- Ahora son omnipresentes en todas las interfaces
  - p. ej. para representar objetos de escritorio, herramientas (p. ej., pinceles), aplicaciones (p. ej., navegador web) y operaciones (p. ej., cortar, pegar, seguir, aceptar, cambiar).

*(Imagen: cuadrícula de iconos de línea a color.)* Rótulo: "Diseño de Iconos".

---

### Diap. 19 — Formas de Iconos

- El mapeo entre la representación y el referente subyacente puede ser:
  - similar (por ejemplo, una imagen de un file para representar el objeto archivo).
  - análogo (por ejemplo, una imagen de un par de tijeras para representar 'cortar').
  - arbitrario (por ejemplo, el uso de una X para representar 'eliminar').
- Los íconos más efectivos son los similares.
- Muchas operaciones son acciones por lo que es más difícil representarlas.
  - usar una combinación de objetos y símbolos que capturan la parte más destacada de una acción.

---

### Diap. 20 — Iconos 2D Simples y Planos

*(Imagen: "Figure 7.10 20 icons designed for (a) a smartphone and (b) a smartwatch" — iconos de apps de iPhone y del centro de control de Apple Watch. Fuente: (a) Helen Sharp (b) https://support.apple.com/en-us/HT205550.)*

---

### Diap. 21 — Consejos para el buen diseño de un conjunto de iconos

1. **Conservar un solo estilo.** Esto es más que simplemente mantener todos los íconos con un peso, color o estética específicos; también se debe tener en cuenta dónde se usarán los íconos y cómo las personas los encontrarán. Los íconos diseñados para la interfaz de una aplicación serán diferentes de los íconos diseñados para un póster grande.
2. **Adhiérase a un tema específico.** Lo principal que notará cuando eche un vistazo al conjunto de iconos es un tema específico y cohesivo. Los conjuntos de íconos generalmente se ajustan a un tema asignado, ya sea para una aplicación de música o un sitio web bancario. Mezclar íconos de más de un tema puede crear confusión.

*(Imagen: conjunto de iconos de línea de temática médica.)* Fuente: https://www.shutterstock.com/blog/tips-designing-consistent-icon-set

---

### Diap. 22 — Consejos para el buen diseño de un conjunto de iconos

3. **Aproveche las cuadrículas.** Las cuadrículas actúan como un límite dentro del cual existe un ícono: alientan a diseñar dentro de un espacio limitado. Los diseñadores que confían en las cuadrículas a menudo adoptan un estilo de diseño específico y conservan la misma dimensión en todo el conjunto de iconos.
4. **Use la misma paleta de colores en todo.** Mantener una paleta de colores uniforme en todo el conjunto ayuda a mantener la coherencia. Al elegir sus paletas de colores, asegúrese de que coincidan con los temas de sus conjuntos de iconos.

*(Imágenes: iconos dibujados sobre cuadrícula y un conjunto de iconos con paleta uniforme.)* Fuente: https://www.shutterstock.com/blog/tips-designing-consistent-icon-set

---

### Diap. 23 — Consejos para el buen diseño de un conjunto de iconos

5. **Mantenga el mismo peso y dimensión.** Además de mantener la misma paleta de colores en su conjunto de iconos, también es importante utilizar un peso y una dimensión visuales uniformes en todo momento.
6. **Establecer pautas estrictas para los íconos.** Estas pueden ser tan simples como incorporar rectángulos redondeados en cada diseño, o más complejas, como usar un contorno de cuatro píxeles en cada ícono, un límite de cuadrícula de 15 píxeles, etc.
7. **Garantice la claridad en todos los tamaños.**

*(Imagen: conjunto de iconos financieros con peso y dimensión uniformes.)* Fuente: https://www.shutterstock.com/blog/tips-designing-consistent-icon-set

---

### Diap. 24 — Temas de investigación y desarrollo

- Ahora hay una gran cantidad de recursos, por lo que no tiene que dibujar o inventar nuevos íconos desde cero.
  - guías de estilo, creadores de iconos, bibliotecas: https://thenounproject.com/ · https://fontawesome.com/
- Se pueden usar etiquetas de texto junto con los íconos para ayudar a identificar conjuntos pequeños de íconos.

---

### Diap. 25 — 3. Multimedia

- Combina diferentes medios dentro de una sola interfaz con varias formas de interactividad
  - gráficos, texto, video, sonido y animaciones.
- Los usuarios hacen clic en los enlaces de una imagen o texto para:
  - Ir a otra parte del programa.
  - Reproducir una animación o un videoclip.
  - Volver a donde estaba o ir a otro sitio.

*(Imagen: app móvil de WolframAlpha mostrando una derivada con gráficas.)* Fuente: https://KidsDiscover.com/apps/

---

### Diap. 26 — Multimedia - Pros y cons

- Facilita el acceso rápido a múltiples representaciones de información.
- Puede proporcionar mejores formas de presentar la información que cualquier medio por sí solo.
- Puede permitir un aprendizaje más fácil, una mejor comprensión, más compromiso y proporciona una experiencia placentera.
- Puede alentar a los usuarios a explorar diferentes partes de un juego o historia.
- Reproducir videoclips y animaciones, mientras se visualiza el texto o los diagramas que lo acompañan.

---

### Diap. 27 — Temas de Investigación y desarrollo

- Cómo diseñar multimedia para ayudar a los usuarios a explorar, realizar un seguimiento e integrar las múltiples representaciones
  - proporcionar actividades interactivas y prácticas, así como simulaciones que el usuario debe completar para resolver una tarea.
  - Usar enlaces dinámicos donde la información representada en una ventana cambia explícitamente en relación con lo que sucede en otra (Scaife y Rogers, 1996).
- Varias pautas que recomiendan cómo combinar múltiples medios para diferentes tipos de tareas.

Enlace: "Directrices para diseño Multimedia en la Web - Nielsen".

---

### Diap. 28 — 4. Realidad Virtual

- Simulaciones gráficas generadas por computadora que proporcionan:
  - "la ilusión de participación en un ambiente artificial más que la observación externa de tal ambiente" (Gigante, 1993).
- Proporcionan nuevos tipos de experiencia, lo que permite a los usuarios interactuar con objetos y navegar en el espacio 3D.
- Crear experiencias de usuario altamente atractivas.

Enlace: "Second Life teaching tools".

---

### Diap. 29 — VR - Pros y cons

- Pueden tener un mayor nivel de fidelidad con los objetos que representan en comparación con los multimedia.
- Induce una sensación de presencia en la que alguien está totalmente absorto en la experiencia.
  - "un estado de conciencia, la sensación (psicológica) de estar en el entorno virtual" (Slater y Wilbur, 1999).
- Proporciona diferentes puntos de vista: 1ra y 3ra persona.
- Las pantallas montadas en la cabeza son incómodas de usar y pueden causar mareos y desorientación.

*(Imagen: visor de VR con controles de mano.)*

---

### Diap. 30 — VR - SDKs

*(Imagen: página "Create immersive VR experiences" de Google Cardboard, con una persona usando el visor de cartón.)* Fuente: https://developers.google.com/cardboard

---

### Diap. 31 — Temas de Investigación y desarrollo

- Cómo diseñar VR seguras y realistas para facilitar el entrenamiento
  - P. ej. simuladores de vuelo.
  - ayudar a las personas a superar fobias (por ejemplo, a las arañas, hablar en público).
- Problemas de diseño
  - cuál es la mejor manera de navegar a través de ellos (por ejemplo, en primera o tercera persona).
  - cómo controlar las interacciones y los movimientos (por ejemplo, el uso de movimientos de la cabeza y el cuerpo).
  - cómo interactuar mejor con la información (p. ej., uso de teclados, señalar, botones de joystick).
  - El nivel de realismo al que aspirar para generar una sensación de presencia.

Fuente: https://www.oculus.com/rift-s/

---

### Diap. 32 — 5. Visualización de información y Dashboards

- Gráficos interactivos generados por computadora de datos complejos.
- Amplificar la cognición humana, lo que permite a los usuarios ver patrones, tendencias y anomalías en la visualización (Card et al., 1999).
- El objetivo es mejorar el descubrimiento, la toma de decisiones y la explicación de los fenómenos.
- Las técnicas incluyen:
  - Mapas interactivos en 3D que se pueden acercar y alejar y que presentan datos a través de redes, árboles, grupos, diagramas de dispersión y nodos interconectados.

---

### Diap. 33 — Dashboards

- Muestran capturas de pantalla de datos actualizados durante períodos de tiempo determinados y se pueden interpretar de un vistazo.
- Por lo general, no son interactivos: muestran una parte de los datos que representan el estado actual de un sistema o proceso.
- Surge la necesidad de proporcionar información digerible y legible para los usuarios
  - Diseñe la configuración espacial para que sea intuitiva de leer aun cuando se mire por primera vez.
  - también debe dirigir la atención de un usuario a anomalías o desviaciones inesperadas.

---

### Diap. 34 — ¿Qué tablero es el mejor?

*(Imagen: "Figure 6.18 Screenshots from two dashboards: (a) British Airways frequent flier club that shows how much a member has flown since joining them, and (b) London City that provides various information feeds. Which is the easier to read and most informative?" — se muestra el panel (a): 236,634 millas voladas, 3 semanas en el aire, 28 ciudades, 12 países, 99.1% "to the moon".)*

---

### Diap. 35 — ¿Qué tablero es el mejor?

*(Imagen: misma Figure 6.18, panel (b): dashboard "London" con múltiples feeds de datos — clima, transporte, calidad del aire, mercados.)* Fuente: https://www.unfpa.org/es/data/world-population-dashboard

---

### Diap. 36 — Temas de diseño y desarrollo

- Decidir qué usar: animación y/o interactividad.
- Qué forma de codificación utilizar, p. ej. etiquetas de color o de texto.
- Decidir usar un formato de representación 2D o 3D.
- ¿Qué formas de navegación, p. ej. zoom o panorámica?
- Qué tipo y cuánta información adicional proporcionar, p. ej. rollovers o tablas de texto.
- Qué metáfora de navegación usar.

---

### Diap. 37 — 6. Web

- Los primeros sitios web se basaban en gran medida en texto y proporcionaban hipervínculos.
- La preocupación era cómo estructurar mejor la información para permitir a los usuarios navegar y acceder a ella de manera fácil y rápida.
- Hoy en día, más énfasis en hacer que las páginas sean distintivas, llamativas y agradables.
- ¿Necesita pensar en cómo diseñar información para multiplataformas: teclado o táctil?
  - ej. Teléfonos inteligentes, tablets, PCs.

---

### Diap. 38 — p5.js

*(Imagen: página de inicio de p5.js en español — "¡Hola! p5.js es una biblioteca de JavaScript para la programación creativa…".)* Enlaces: https://p5js.org · https://p5js.org/es/examples/

---

### Diap. 39 — ¿Usable frente a lo atractivo?

- ¿Diseño regular o con múltiples agregados?
- La facilidad de encontrar algo versus la experiencia estética y agradable.
- Los usuarios leen la web como una:
  - "Una valla publicitaria que pasa a 60 millas por hora" (Krug, 2000).
- Necesita determinar cómo diseñar una página web para captar y mantener los "globos oculares".

---

### Diap. 40 — Anuncios en tu cara

- La publicidad web suele ser intrusiva y omnipresente.
- Intermitente, agresivo, persistente, molesto.
- A menudo es necesario "actuar" para deshacerse de ella.
- ¿Cuál es la alternativa?

---

### Diap. 41 — Temas de Investigación y desarrollo

- Necesidad de considerar la mejor manera de diseñar, presentar y estructurar la información y el comportamiento del sistema.
- Pero también el contenido y la navegación son centrales.
- Principios de diseño de Veen (2001):
  1. ¿Dónde estoy?
  2. ¿A dónde puedo ir?
  3. ¿Qué hay aquí?

*(Imagen: página de inicio de adidas.pe — "Run for the oceans".)* Fuente: https://www.adidas.pe/

---

### Diap. 42 — Temas de desarrollo e investigación

- Necesidad de diseñar como interfaces transitorias con interacciones cortas.
- Interfaces simples.
- Considere un compromiso entre el uso de controles de software y hardware
  - p. ej. botones o teclas, diales o desplazamiento.

*(Imagen: smartwatch con esfera de colores y corona lateral.)*

---

### Diap. 43 — 8. Móviles

- Dispositivos de mano destinados a ser utilizados en movimiento.
- Se han generalizado y se utilizan cada vez más en todos los aspectos de la vida cotidiana y laboral.
- Las aplicaciones que se ejecutan en dispositivos móviles se han expandido mucho.
  - utilizado en restaurantes para tomar pedidos.
  - alquiler de automóviles para comprobar las devoluciones de los automóviles.
  - en supermercados para control de stock.
  - en las calles para juegos multiusuario.
  - en la educación para apoyar el aprendizaje a lo largo de toda la vida.

---

### Diap. 44 — QR codes and cell phones

*(Imagen: "Figure 6.21 QR code appearing on a magazine page" — un celular escaneando un código QR impreso en una revista.)*

---

### Diap. 45 — Retos de los Móviles

- Pantallas más pequeñas, número reducido de teclas físicas y número restringido de controles.
- Diseños físicos innovadores que incluyen:
  - ruedas giratorias, diales basculantes, 'biceles' arriba/abajo en la parte frontal de los teléfonos, teclados direccionales de 2 y 4 vías, teclas programables, botones serigrafiados.
- La usabilidad y la preferencia varían.
- Depende de la destreza y el compromiso del usuario.
- Los teléfonos inteligentes superan las limitaciones físicas móviles mediante el uso de pantallas multitáctiles.

---

### Diap. 46 — Temas de Investigación y Desarrollo

- Las interfaces móviles pueden ser complicadas y engorrosas de usar para aquellos con poca destreza manual o dedos "gordos".
- La preocupación clave es el área de la pantalla afectada
  - área en la pantalla del teléfono que el usuario toca para hacer que suceda algo, como una tecla, un icono, un botón o una aplicación.
  - el espacio debe ser lo suficientemente grande para que los dedos gordos presionen con precisión.
  - si es demasiado pequeño, el usuario puede presionar accidentalmente la tecla equivocada.

---

### Diap. 47 — Mobile App UX Principles

*(Imagen: portada del documento de Google "Mobile App UX Principles — Improving user experience and optimizing conversion", con ilustración de una mano tocando un smartphone.)*

---

### Diap. 48 — 8 reglas de diseño móvil

*(Imagen: mockup de app móvil "Mileage Tracker / Monthly Reports" con el número 234.)* Fuente: https://uxdesign.cc/8-rules-of-mobile-design-1b8d9936c241

---

### Diap. 49 — 9. Speech

- Cuando una persona habla con un sistema que tiene una aplicación de lenguaje hablado, p. ej. calendario, planificador de viajes.
- Se utiliza principalmente para consultar información muy específica, p. ej. horarios de vuelo, o para realizar una transacción, p. ej. comprar un boleto.
- También utilizado por personas con discapacidad
  - p. ej. procesadores de texto de reconocimiento de voz, escáneres de páginas, lectores web, sistemas de control del hogar.

---

### Diap. 50 — ¿Las interfaces de voz llegan a la mayoría de edad?

*(Imagen: caricatura de una persona que dice "Recognize speech" y la computadora entiende "Wreck a nice beach??!".)*

---

### Diap. 51 — 9. Speech: Interfases conversacionales

- ChatGPT, Claude, Gemini como nuevos paradigmas de interfaz
  - Prompting como nueva forma de interacción.
  - Multimodalidad: texto, imagen, voz en una sola interfaz.
- Interfaces Generativas
  - Text-to-image (DALL-E, Midjourney, Stable Diffusion).
  - Text-to-video (Sora, Runway).
- Diseño asistido por IA.
- Recursos:
  - https://www.nngroup.com/articles/ai-paradigm/
  - https://pair.withgoogle.com/ (People + AI Research de Google)
  - https://www.microsoft.com/en-us/research/theme/human-ai-interaction/

*(Imagen: ilustración de una persona ante formas geométricas generativas.)*

---

### Diap. 52 — Temas de Investigación y desarrollo

- Cómo diseñar sistemas que puedan mantener la conversación encaminada
  - permitirles recuperarse fácilmente de los errores.
  - guiar a quienes son vagos o ambiguos en sus solicitudes de información o servicios.
- Tipo de actor de voz (por ejemplo, masculino, femenino, neutral o dialectal)
  - ¿La gente prefiere escuchar y es más paciente con una voz femenina o masculina, o con un acento determinado?

---

### Diap. 53 — Temas de Investigación y desarrollo

**Asistentes de IA Conversacional**

- Conversaciones contextuales y memoria.
- Procesamiento de Lenguaje Natural Avanzado.
- Comprensión de contexto e intención.
- Respuestas con latencia ultra-baja (<300 ms).
- Interrupciones naturales y turnos de conversación.

**Nuevos Casos de Uso**

- Asistentes médicos con IA.
- Educación personalizada por voz.
- Accesibilidad mejorada para personas con discapacidades.

**Recursos:**

- https://openai.com/index/gpt-4o-system-card/ (GPT-4o voice capabilities) (Áreas de Evaluación de riesgos)
- https://designlab.com/blog/voice-user-interface-design-best-practices
- https://voicebot.ai/ (Noticias y tendencias en interfaces de voz)

---

### Diap. 54 — 10. Lápices digitales

- Permiten que las personas escriban, dibujen, seleccionen y muevan objetos en una interfaz usando lápices ópticos.
- Aprovechar las habilidades de dibujo bien perfeccionadas desarrolladas desde la infancia.
- Bolígrafos digitales, p. ej. Anoto, usa una combinación de bolígrafo de tinta ordinaria con cámara digital que registra digitalmente todo lo escrito con el bolígrafo en papel especial.

*(Imagen: libretas con trazos de bolígrafo digital.)* Fuente: https://www.anoto.com/solutions/livescribe/

---

### Diap. 55 — Pros and cons

- Permite a los usuarios anotar rápida y fácilmente documentos existentes.
- Puede ser difícil ver las opciones en la pantalla porque la mano del usuario puede tapar parte de ella al escribir.
- Puede tener retraso y sentirse torpe.

---

### Diap. 56 — 11. Táctiles

- Las pantallas táctiles, como los quioscos de acceso directo, detectan la presencia y la ubicación del toque de una persona en la pantalla.
- Multi-touch admite una variedad de acciones más dinámicas con la punta de los dedos, p. ej. deslizar, mover, pellizcar, empujar y tocar.
- Ahora se usa para muchos tipos de pantallas, como teléfonos inteligentes, iPod, tabletas y tableros de mesa.

---

### Diap. 57 — Temas de Investigación y desarrollo

- Estilos de interacción más fluidos y directos que involucran gestos a mano alzada y con bolígrafo.
- Las principales preocupaciones de diseño incluyen si el tamaño, la orientación y la forma de las pantallas táctiles afectan la colaboración.
- Mucho más rápido para desplazarse a través de ruedas, carruseles y barras de imágenes en miniatura o listas de opciones con solo deslizar el dedo.
- Más engorroso, propenso a errores y más lento de escribir usando un teclado virtual en una pantalla táctil que usando un teclado físico.

---

### Diap. 58 — Temas de Investigación y desarrollo

- ¿El mover los dedos, deslizar y tocar una pantalla resulta en nuevas formas de consumir, leer, crear y buscar contenido digital?

*(Imagen: "Figure 6.23 The Swype interface developed for mobile touch displays" — teclado Swype con el trazo de la palabra "Technology".)*

---

### Diap. 59 — 12. Gestos en el Aire

- Utiliza técnicas de reconocimiento de cámara, sensores y software de visión artificial.
- Puede reconocer los gestos del cuerpo, del brazo y la mano de las personas en una habitación.
- Los sistemas incluyen cámaras.
- Los movimientos físicos se mapean a una variedad de movimientos de juego, como balanceo, tirar los bolos, dar golpes y puñetazos.
- Los jugadores son representados en la pantalla como avatares que realizan las mismas acciones.

---

### Diap. 60 — Gestos en el quirófano

- Un sistema touchless que reconoce gestos.
- Los cirujanos pueden interactuar y manipular imágenes de resonancia magnética o tomografía computarizada
  - p. ej. gestos con dos manos para hacer zoom y paneo.

*(Imagen: "Figure 6.25 Touchless gesturing in the operating theater" — cirujano manipulando imágenes con gestos. Fuente: Courtesy of Kenton O'Hara, Microsoft.)*

---

### Diap. 61 — Temas de Investigación y desarrollo

- ¿Cómo reconoce y delinea la computadora los gestos del usuario?
  - Agitar la mano.
- ¿Sujetar un dispositivo de control se siente más intuitivo que los gestos sin controlador?
  - Para jugar, hacer ejercicio, bailar.

---

### Diap. 62 — 13. Haptic

- Feedback táctil
  - aplicando vibraciones y fuerzas al cuerpo de una persona, usando actuadores que están incrustados en su ropa o en un dispositivo que lleva, como p. ej. un teléfono inteligente.
- Puede enriquecer la experiencia del usuario o ayudarle a corregir un error.
- También se puede utilizar para simular el sentido del tacto entre personas remotas que quieren comunicarse.

---

### Diap. 63 — Retroalimentación vibrotáctil en tiempo real

- Proporciona empujoncitos cuando se está tocando incorrectamente.
- Utiliza captura de movimiento.
- Los empujoncitos son vibraciones en brazos y manos.

*(Imagen: violinista con un traje de sensores y actuadores vibrotáctiles.)*

---

### Diap. 64 — Temas de Investigación y desarrollo

- Dónde colocar mejor los actuadores en el cuerpo.
  Ya sea para usar un toque o una secuencia de 'toques'.
- Cuándo zumbar y qué tan intenso.
- ¿Cómo lo siente el usuario en diferentes contextos?
- ¿Qué tipo de nuevas aplicaciones para teléfonos inteligentes/relojes inteligentes pueden usar vibrotáctil de forma creativa?
  - p. ej. golpecitos lentos para hacer sentir como que cae el agua para indicar que está a punto de llover y golpecitos fuertes para indicar que se avecina una tormenta eléctrica.

---

### Diap. 65 — 14. Multi-modal

- Diseñado para proporcionar experiencias de usuario enriquecidas y complejas
  - multiplicar cómo se experimenta y detecta la información usando diferentes modalidades, es decir, tacto, vista, sonido, habla.
  - apoyar medios más flexibles, eficientes y expresivos de interacción humano-computadora.
  - El más común es el habla y la visión.

---

### Diap. 66 — Temas de Investigación y desarrollo

- Necesidad de reconocer y analizar el habla, los gestos y la mirada.
- Lo que se gana al combinar diferentes entradas y salidas.
- ¿Hablar y gesticular, como hacen los humanos con otros humanos, es una forma natural de interactuar con una computadora?

---

### Diap. 67 — 16. Tangible

- Tipo de interacción basada en sensores, donde los objetos físicos, por ejemplo, ladrillos, se combinan con representaciones digitales.
- Cuando una persona manipula los objetos físicos, provoca un efecto digital, p. ej. una animación.
- Los efectos digitales pueden tener lugar en varios medios y lugares o pueden estar incrustados en el objeto físico.

---

### Diap. 68 — Ejemplos

- **Chromarium cubes** (https://www.youtube.com/watch?v=sn-JDnl4cwE)
  - cuando se da la vuelta, las animaciones digitales de color se mezclan en una pared adyacente.
  - facilita la creatividad y la exploración colaborativa.
- **Tangible Cube Interfaces** (https://www.youtube.com/watch?v=t0iVuNygqQw)
- **Urp**
  - modelos físicos de edificios movidos sobre una mesa.
  - se usa en combinación con tokens para viento y sombras → sombras digitales que los rodean para cambiar con el tiempo.

---

### Diap. 69 — Beneficios

- Puede sostenerse con ambas manos y combinarse y manipularse de maneras que no son posibles con otras interfaces
  - permite que más de una persona explore la interfaz juntas.
  - los objetos se pueden colocar uno encima del otro, uno al lado del otro y uno dentro del otro.
  - fomenta diferentes formas de representar y explorar un espacio problemático.
  - las personas son capaces de ver y comprender las situaciones de manera diferente.
  - puede conducir a una mayor comprensión, aprendizaje y resolución de problemas que con otros tipos de interfaces.
  - puede facilitar la creatividad y la reflexión.

---

### Diap. 70 — Temas de Investigación y desarrollo

- El tipo de acoplamiento a utilizar entre la acción física y el efecto digital.
  - Si se trata de apoyar el aprendizaje, entonces es fundamental establecer un mapeo explícito entre acción y efecto.
  - Si es para entretenimiento, entonces puede ser mejor diseñarlo para que sea más implícito e inesperado.

*(Imagen: "Fig. 1. The human operator remotely teleoperates MOCA by moving his/her body, thanks to the visual feedback shown on the screen and provided by the camera mounted on the robot." — operador con sensores sEMG controlando un brazo robótico Franka Emika Panda con mano PISA/IIT SoftHand.)* Rótulo: "Interface para control a distancia".

---

### Diap. 71 — Temas de Investigación y desarrollo

¿Qué tipo de artefacto físico usar?

- Los ladrillos, cubos y otros conjuntos de componentes se utilizan con mayor frecuencia debido a su flexibilidad y simplicidad.
- También se pueden usar pegatinas y fichas de cartón para colocar material sobre una superficie.

*(Imagen: la misma figura de teleoperación del robot MOCA de la diap. 70.)* Rótulo: "Interface para control a distancia".

---

### Diap. 72 — 17. Realidad Aumentada y mixta

- Realidad aumentada: las representaciones virtuales se superponen a dispositivos y objetos físicos.
- Realidad mixta: las vistas del mundo real se combinan con vistas de un entorno virtual.
- Muchas aplicaciones que incluyen medicina, juegos, vuelo y exploración diaria.

---

### Diap. 73 — Ejemplos

- En medicina
  - objetos virtuales, p. ej. las radiografías y las exploraciones se superponen en una parte del cuerpo del paciente.
  - ayudar al médico a comprender lo que se está examinando u operando.
- En el control del tráfico aéreo
  - información dinámica sobre aeronaves superpuesta en una pantalla de video que muestra los aviones reales, etc. aterrizando, despegando y rodando.
  - Ayuda a identificar aviones difíciles de distinguir.

---

### Diap. 74 — An augmented map

*(Imagen: "Figure 6.30 An augmented map showing the flooded areas at high water level overlaid on the paper map. The handheld device is used to interact with entities referenced on the map." Source: Reproduced with permission.)*

---

### Diap. 75 — Top Gear James May in AR

- Appears as a 3D character to act as personal tour guide at Science Museum.

*(Imagen: "Figure 6.31 James May appearing in 3D Augmented Reality" — tablet mostrando a James May en miniatura. Source: http://www.wired.com/2012/04/top-gear-host-narrates-museum-exhibits-as-augmented-reality-avatar/, Roberto Baldwin/Wired/©Conde Nast.)*

---

### Diap. 76 — Temas de Investigación y desarrollo

- ¿Qué tipo de aumento digital?
  - ¿Cuándo y dónde en el entorno físico?
  - Necesita destacarse pero no distraerse de la tarea en curso.
  - Necesita poder alinearse con objetos del mundo real.
- ¿Qué tipo de dispositivo usar?
  - ¿Smartphone, head up display u otro?

**Recursos:**

- https://developer.apple.com/visionos/ (Vision Pro development)
- https://www.meta.com/quest/quest-3/ (Meta Quest 3)
- https://immersive-web.github.io/webxr/ (WebXR standards)

---

### Diap. 77 — 18. Wearables

- Los primeros avances fueron cámaras montadas en la cabeza y en las gafas que permitían al usuario registrar lo que veía y acceder a información digital.
- Desde entonces, se han utilizado joyas, gorras, telas elegantes, gafas, zapatos y chaquetas.
  - Proporcionan al usuario un medio para interactuar con información digital mientras está en movimiento.
- Las aplicaciones incluyen diarios automáticos, guías turísticas, indicadores de bicicletas y ropa de moda.

*(Imágenes: smartwatch, visor de VR y gafas inteligentes.)*

---

### Diap. 78 — Temas de Investigación y desarrollo

- Comfort
- Higiene
- Facilidad de uso
- Usabilidad

---

### Diap. 79 — 19. Interfases Cerebro - computadora

- Las interfaces cerebro-computadora (BCI) proporcionan una vía de comunicación entre las ondas cerebrales de una persona y un dispositivo externo, como un cursor en una pantalla.
- La persona está entrenada para concentrarse en la tarea, p. ej. moviendo el cursor.
- Los BCI funcionan mediante la detección de cambios en el funcionamiento neuronal en el cerebro.
- Aplicaciones de BCI:
  - Juegos.
  - Permitir que las personas que están paralizadas controlen robots.

---

### Diap. 80 — Brainball game

*(Imagen: "Figure 6.35 The Brainball game using a brain-computer interface" — dos personas con bandas en la cabeza sentadas a una mesa. Source: "Brainball" from The Interactive Institute. Reproduced with permission.)*

---

### Diap. 81 — Neuralink

*(Imágenes: persona con cuadriplejía controlando una computadora con el pensamiento — "We are currently focused on giving people with quadriplegia the ability to control their computers and mobile devices with their thoughts" — y el implante "Implant" de Neuralink.)* Fuente: https://neuralink.com/

---

### Diap. 82 — 19. Interfases Cerebro - computadora

Aplicaciones para parálisis y Esclerosis Lateral Amiotrófica.

**BCIs No Invasivos Modernos**

- Emotiv, Muse, NextMind
- Gaming mental
- Meditación y biofeedback

**Desafíos Éticos**

- Privacidad mental
- Consentimiento neurológico
- Equidad de acceso

**Recursos:**

- https://neuralink.com/blog/
- Interfaces BCI
- https://www.nature.com/articles/s41586-021-03506-2 (Research sobre BCIs)
- https://www.frontiersin.org/journals/human-neuroscience

*(Imagen: banda EEG de consumo y app móvil de meditación/biofeedback.)*

---

### Diap. 83 — ¿Qué clase de interfase?

- ¿Es la multimedia mejor que las interfaces tangibles para el aprendizaje?
- ¿Es el habla tan eficaz como una interfaz basada en comandos?
- ¿Es una interfaz multimodal más efectiva que una interfaz monomodal?
- ¿Serán mejores las interfaces portátiles que las interfaces móviles para ayudar a las personas a encontrar información en ciudades extranjeras?
- ¿Son los entornos virtuales la interfaz definitiva para jugar?
- ¿Las interfaces compartibles serán mejores para admitir la comunicación y la colaboración en comparación con el uso de PC de escritorio en red?

---

### Diap. 84 — ¿Qué clase de interfase?

- Dependerá de la tarea, los usuarios, el contexto, el costo, la estabilidad, etc.
- Las plataformas móviles toman el relevo de las PC.
- Las interfaces de voz también se utilizan mucho más para una variedad de servicios comerciales.
- Las interfaces de electrodomésticos y vehículos son cada vez más importantes.
- Interfaces compartibles y tangibles que ingresan a nuestros hogares, escuelas, lugares públicos y lugares de trabajo.
