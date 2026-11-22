# Historial 2026-10-14: CyberDojo después de la PC02

## Teams (HCI - 2026-2)

- Entregadas: PC02 (14/10 a las 2:30 PM, marcada "Turned in late") y Tarea LEC 07 (13/10 a las 4:44 PM, a tiempo). En total hay 12 entregadas.
- No hay tareas próximas. La única vencida es la Prueba de Entrada (31/08).
- Si Playwright dice "Browser is already in use": revisar si hay un `claude` suspendido (estado `T`) que retiene `~/.playwright-teams`, matar su Chromium y borrar `SingletonLock`, `SingletonSocket` y `SingletonCookie` del perfil. El 14/10 quedó suspendido el proceso 102811.

## Inconsistencias del repo cc451-IHC-grupo15-cyberdojo (sin corregir)

- **Gantt (`docs/diagramas/gantt.py`):**
  - Usa los responsables "Int. 2/3/4", pero el equipo es de 3 (Esau, Junior y Elmer) y "Int. 4" no existe.
  - Esau no aparece en ninguna tarea, aunque el README le atribuye stakeholders, RF, HU, matriz, Gantt y C4.
  - Desarrollo aparece al 0%, pero el prototipo ya cubre parte de los sprints: voz en P08, adaptación, offline, cinturones y los 15 escenarios. La matriz marca 23 de 36 requerimientos como "Prototipo".
- **C4 y PACT §3.4:** dicen React + Vite, Express, PostgreSQL y Socket.IO, que es la arquitectura objetivo. Lo real es HTML/JS sin framework y sin backend. `src/llm/` y `src/voice/` existen, pero `app/` no los usa.
- La rama `docs/ejecutar-proyecto` tiene 7 commits (`instalacion.md`) que no están en `dev`. Falta el PR.

## Pendiente: SVG del prototipo para Figma

- El usuario pidió **solo P01 y P02** y él los pasa a Figma. No se creó ningún archivo.
- Plan: SVG de 390×844 con los estilos de `app/index.html` (paper `#f4efe4`, card `#fffdf8`, accent `#b53a22`, line `#d9d1c2`), reutilizando `senseiSVG()` y agrupando por capas con id. Destino propuesto: `docs/figma/`, a confirmar con el usuario.
- **No empezar sin un "hazlo" explícito.**
