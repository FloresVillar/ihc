# Guía del moderador: prueba de usabilidad de CyberDojo

Guía para moderar pruebas de usabilidad con usuarios reales del prototipo PWA de CyberDojo (`app/index.html`, 15 pantallas), ya sea presencial o conectándonos por videoconferencia. Las notas para el moderador van en cursiva; lo que se le dice al participante va entre comillas.

*Participantes objetivo: 5 a 8 personas que se parezcan a nuestros perfiles (contador/a, desarrollador/a, recepción, TI), incluyendo al menos una con alguna limitación visual, auditiva, motriz o del habla. Medimos lo definido en `docs/07-criterios-usabilidad.md`: primer combate en menos de 5 min, SUS ≥ 75, 0 ayudas en la segunda sesión.*

## Descripción general de la sesión (2 minutos)

*Salude al participante cuando se conecte. Revise el formulario de consentimiento (03) y pídale que complete el cuestionario demográfico (02). Envíelo por la videoconferencia o por correo. Verifique que la cámara y el micrófono estén encendidos, y que el participante comparta pantalla. Pregunte si usará laptop o celular; Milagros (recepción) usa más el celular y el prototipo es mobile-first.*

*Si hay observadores, preséntelos. El tomador de notas usa la guía 04.*

"Gracias por aceptar participar. Hoy nos gustaría conocer su opinión sobre CyberDojo, una aplicación para practicar cómo reconocer correos, llamadas y mensajes engañosos en el trabajo. Estamos tratando de entender qué tan bien funciona para personas como usted.

Durante los próximos minutos le pediré que use la aplicación como si fuera a entrenar por primera vez en su empresa. Lo observaré mientras lo hace. Mi compañero/a tomará notas y escucharemos con atención. Cuando termine, le haré algunas preguntas sobre cómo le pareció y cómo fue la experiencia. La sesión completa durará unos 20 minutos.

Recuerde que no se le está evaluando de ninguna manera: si algo le confunde, la falla es de la aplicación, no suya. Todas las empresas, personas y enlaces de la aplicación son ficticios y nada de lo que haga se enviará a nadie. Puede pedir una pausa o detenerse cuando quiera. ¿Tiene alguna pregunta hasta este momento?"

## Tareas (hasta 10 minutos)

*Entregue el enlace del prototipo por el chat de la videoconferencia. Haga los ajustes necesarios para personas con discapacidad (lector de pantalla, subtítulos, respuesta escrita en lugar de hablada, letra grande).*

"Aunque la situación se parece a usar la aplicación de verdad, esto es una prueba: nos ayuda a aprender dónde personas como usted podrían tener dudas o problemas. Nada de lo que responda se guardará fuera de esta sesión.

Bien, empecemos. Por favor comparta su pantalla. Intente hacer lo que haría normalmente, no lo que cree que yo quiero que haga. Si no tiene claro qué hacer, haga lo que haría en una situación real.

A partir de este momento trátame como a un compañero de oficina. Si tiene preguntas o problemas, pregúnteme. Anotaré su pregunta y, si es apropiado, le ayudaré."

*Entregue las tareas una por una, sin mostrar el camino. No le enseñe cómo usar la aplicación hasta el final de la sesión.*

| # | Tarea (lo que se le dice) | Pantallas | Escenario | Criterio asociado |
| :-- | :-- | :-- | :-- | :-- |
| T1 | "Entre a la aplicación, elija su rol y deje listo su perfil." | P01 a P04 | calibración | Facilidad de aprendizaje |
| T2 | "Empiece un combate desde el inicio." | P05, P06 | sugerido | Eficiencia (≤ 2 toques) |
| T3 | "Llegó un mensaje en su bandeja. Decida qué hacer con él." | P07 | E01 *El gerente tiene apuro* (contador) o E05 *La librería casi igual* (desarrollador) | Eficacia, prevención de errores |
| T4 | "Está sonando el teléfono. Contéstelo como lo haría en su trabajo." | P08 | E03 *Banco Andino al teléfono* (contador), E07 (desarrollador) o E10 (recepción) | Visibilidad del estado, accesibilidad |
| T5 | "Revise cómo le fue y vea su progreso." | P09, P10 | todos | Utilidad, satisfacción |
| T6 | "Entre a una sala con el código **DOJO-15** y mire el tablero." *(opcional, si hay tiempo)* | P11 a P13 | torneo | Multiusuario |

*En T4 ofrezca ambas vías: voz y respuesta escrita o por botones. Una persona que no puede hablar o no quiere hacerlo en voz alta no debe ser penalizada.*

**Qué observar mientras el participante trabaja:**

- ¿Con qué facilidad encontró el mensaje o el botón que debía usar? (inspeccionar remitente o enlace, reportar, pista)
- ¿Con qué facilidad llegó a un combate desde el Dojo? ¿Cuántos toques usó?
- ¿Qué problemas tuvo? (tocó "responder" o "abrir adjunto" por accidente, no encontró "reportar")
- ¿Usó la confirmación y el deshacer de 5 s? ¿Los entendió?
- ¿Notó el indicador de micrófono? ¿Supo si la aplicación lo estaba escuchando?
- ¿Leyó los subtítulos de la llamada? ¿Cambió a respuesta escrita?
- ¿Qué preguntas hizo mientras usaba la aplicación y después?
- ¿Se sintió juzgado/a al fallar? ¿Qué dijo del tono del sensei?
- ¿Abandonó o inició otro combate después de fallar? (recuperación emocional)

Más adelante:

"¿Había hecho alguna capacitación de seguridad antes? ¿En qué se parece o se diferencia de esta?"

"¿Qué haría si se equivoca, por ejemplo, si presiona 'responder' sin querer?"

## Cierre y puesta en común (5 a 15 minutos)

"Por favor, explíqueme paso a paso lo que hizo con la aplicación. Repasémoslo desde donde empezó y cuénteme sobre cualquier pregunta, duda o confusión que recuerde haber tenido en el camino."

*Haga preguntas de seguimiento abiertas. Si el participante se saltó una pista, no inspeccionó el remitente o no usó la barra de acciones, vaya a ese punto y diga: "Cuénteme más sobre lo que hizo aquí y por qué". O: "Usted dijo antes que no se sentía seguro/a con la llamada. Cuénteme sobre eso".*

Cuando haya terminado y si hay tiempo, haga estas preguntas:

- "Dígame dos cosas que le gustaron de CyberDojo."
- "¿Puede darme dos cosas que mejoraría?"
- "¿Qué le parece el tamaño de la letra?"
- "¿Los ataques se parecen a los que le podrían llegar en su trabajo? Califique de 1 a 5." *(criterio de utilidad, ≥ 4/5 por rol)*
- "¿Le gustaría seguir usándola? Califique de 1 a 5." *(satisfacción)*
- "¿Cómo se compara con la última capacitación de seguridad que hizo?"
- "¿Qué ayuda cree que otras personas necesitarían para usarla?"

*Pida que responda el cuestionario SUS (10 afirmaciones) y que no comente sus respuestas con los demás.*

Luego cierre la sesión agradeciendo al participante. Entréguele la hoja "Acerca de este estudio" (05). *Si el participante acepta, agende la segunda sesión a los 7 días para medir memorabilidad: debe completar un combate sin pedir ayuda.*
