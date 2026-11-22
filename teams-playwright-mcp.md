# Acceso a Teams (UNI) desde Claude Code con Playwright MCP

## Por qué Playwright y no un MCP de Teams

En el tenant de la UNI entro a Teams como **invitado** (`efloresv@uni.pe`, que para Microsoft es una cuenta personal/MSA, porque el correo uni.pe vive en Google). La API de Microsoft Graph rechaza ese tipo de cuenta:

- `GET /education/me/assignments` → `400 This API is not supported for MSA accounts`
- `GET /me/joinedTeams` → `400 Bad Request`

Todos los servidores MCP de Teams (y el conector Microsoft 365 de claude.ai) usan Graph, así que ninguno sirve con esta cuenta. La alternativa es que Claude maneje Teams web en un navegador con el MCP oficial de Playwright, usando mi sesión guardada.

## Instalación (una sola vez, ya hecha)

Requisitos verificados: Node 22, WSLg (`DISPLAY=:0`) y Chromium de Playwright en `~/.cache/ms-playwright`.

```bash
claude mcp add playwright -s user -- npx -y @playwright/mcp@latest --browser chromium --user-data-dir /home/esau/.playwright-teams
claude mcp get playwright   # debe mostrar: Status ✔ Connected
```

- `-s user`: disponible en todos los proyectos.
- `--browser chromium`: usa el Chromium de Playwright (sin esto busca Google Chrome en `/opt/google/chrome`, que no está instalado).
- `--user-data-dir`: perfil fijo del navegador, para que la sesión de Teams persista entre usos.

## Primer uso

1. Reiniciar Claude Code (`/exit` y luego `claude`) para que cargue las herramientas del navegador.
2. Pedirle a Claude: *"abre Teams"*. Se abre una ventana de Chromium.
3. Iniciar sesión a mano con `efloresv@uni.pe` (una sola vez). La sesión queda guardada en `~/.playwright-teams`.

## Uso diario

Basta con pedirlo en lenguaje natural, por ejemplo:

- *"¿Qué tareas tengo pendientes en HCI-2026-2?"*
- *"Baja el material de la Semana 06 a `semana_6/`"*
- *"Entrega `lab06.zip` en LAB 06"*

Si la sesión expira, Claude abrirá la pantalla de login y habrá que volver a ingresar en la ventana de Chromium.

## Dónde está el curso en Teams

El curso que interesa es **HCI - 2026-2** (los otros equipos, `CC3S2-2025-2` y `HCI-2026-1`, son de ciclos anteriores). Teams se abre en `https://teams.microsoft.com/v2/`, que redirige a `teams.cloud.microsoft`. La interfaz está en inglés.

1. En el panel izquierdo, bajo **Teams and channels**, entrar a **HCI - 2026-2 › General**.
2. La pestaña **Posts** muestra los avisos del canal; cada tarea nueva aparece como una tarjeta de *Assignments* con su fecha de vencimiento y el botón **View assignment**.
3. Las pestañas del canal son: Posts, Shared, Home page, Class Notebook, **Classwork**, **Assignments**, **Grades**, Reflect e Insights.
4. **Classwork** agrupa el material por módulos (*Semana 01* … *Semana 06*). Cada módulo indica cuántas tareas, archivos y enlaces tiene; al desplegarlo se ven los archivos para descargar.
5. **Assignments** lista las tareas con su estado (pendiente / entregada) y es desde donde se entrega.

Classwork y Assignments cargan dentro de un iframe, así que en el snapshot de Playwright sus elementos tienen referencias propias (`f13e…`), distintas a las del resto de Teams.

## Problemas conocidos

- **`Browser "chrome-for-testing" is not installed`**: `@playwright/mcp@latest` se actualiza solo y cada versión nueva pide su propio Chromium (p. ej. `chromium-1247` cuando el instalado era `chromium-1228`). Se arregla con:

  ```bash
  npx -y @playwright/mcp@latest install-browser chrome-for-testing
  ```

- **Capturas de pantalla**: el MCP solo puede guardar archivos dentro de `/home/esau/ihc` (por ejemplo en `.playwright-mcp/`), no en `/tmp`.

## Desinstalar

```bash
claude mcp remove playwright -s user
rm -rf ~/.playwright-teams   # borra la sesión guardada
```
