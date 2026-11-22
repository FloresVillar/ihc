# CC451 - Laboratorio VUI con Groq + Streamlit: SmartPizza VUI

Esau Flores Villar (20151445F)

## Contenido

```text
CC451_LabVUI_FloresEsau/
├── smartpizza.py          # solución
├── test_smartpizza.py     # prueba de los flujos sin llamar al LLM
├── requirements.txt
├── README.txt / README.md
├── .streamlit/config.toml # tema oscuro y address = "0.0.0.0" (WSL)
└── screenshots/           # capturas del flujo conversacional
```

La API key no se incluye. Para ejecutar hay que crear `.streamlit/secrets.toml` con `GROQ_API_KEY = "gsk_..."`.

## Ejecución

Todo se corre desde esta carpeta, porque Streamlit lee `.streamlit/` relativo a la carpeta actual:

```bash
pip install -r requirements.txt
streamlit run smartpizza.py      # http://localhost:8501
python test_smartpizza.py        # prueba sin LLM
```

Opcionales en `secrets.toml`: `GROQ_MODEL` (por defecto `openai/gpt-oss-120b`, porque `llama-3.3-70b-versatile` ya no está disponible en Groq) y `GROQ_WHISPER_MODEL` (por defecto `whisper-large-v3-turbo`). El cliente de Groq usa los certificados del sistema: con antivirus que inspeccionan HTTPS (Avast, en mi caso) el bundle propio de `httpx` no trae su certificado raíz y la conexión fallaba con `APIConnectionError`.

## Idea general

El estado del pedido (ítems, tamaños, total, dirección) lo lleva el código y el LLM solo redacta lo que dice Pepper a partir de ese estado. Así Pepper no puede inventar productos ni precios: el menú, la comanda y el total le llegan como contexto, y el prompt le prohíbe recalcularlos o decir que agregó algo que el sistema no agregó.

La interfaz tiene tres zonas: a la izquierda la comanda (un ticket con cliente, dirección, ítems y total, siempre actualizado), al centro la conversación con el micrófono y la caja de texto, y a la derecha una pila con las tres opciones principales, fuera del chat para no mezclarlas con los mensajes. Arriba, un banner muestra el estado de voz.

## Principios VUI implementados (los 6)

1. **Personalidad** (`SYSTEM_PROMPT`): Pepper es cordial, atento y eficiente, como el encargado de una pizzería que recuerda a sus clientes; habla en español neutro, sin jerga, en máximo 3 frases porque la respuesta se "escucha".
2. **Progressive Disclosure** (`render_welcome`, `render_opciones`, `main`): al inicio solo hay 3 opciones (Hacer pedido, Promociones, Lo de siempre). El menú de pizzas en tarjetas aparece recién cuando la conversación entra a la etapa de pedido, y la carta completa solo si se activa "Ver carta completa".
3. **Confirmaciones inteligentes** (`check_confirmation_needed`, `handle_input`): agregar algo es de bajo riesgo y se confirma de forma implícita ("Listo, una Pepperoni Familiar..."). Cancelar, quitar o cambiar algo del pedido es de alto riesgo: no se ejecuta hasta que el usuario diga "confirmo", y cualquier otra respuesta deja el pedido intacto.
4. **Prevención de errores** (`validate_order_input`, `find_items`): los productos que no vendemos (sushi, hamburguesa...) se rechazan con una alternativa del menú. Si se pide una pizza sin tamaño, se pregunta el tamaño con botones (Personal, Mediana, Familiar) y se recuerda la pizza; si se dice el tamaño antes que el sabor, se recuerda el tamaño. Los nombres mal escritos o mal transcritos ("perone", "vejetariana") se reconocen por similitud. Al cerrar, la dirección por defecto es la última conocida.
5. **Memoria conversacional** (`get_llm_response`, `extract_profile_info`): se envían al LLM los últimos 5 mensajes más el perfil ("me llamo...", "vivo en...") y la comanda actual.
6. **Multimodalidad** (`render_multimodal_menu`, `render_ticket`, botones): lo que se compara o hay que recordar (precios, ítems, total) va en pantalla, en tarjetas y en la comanda; la voz solo resume. Se puede responder hablando, escribiendo o tocando botones.

## Extensión obligatoria (las 3 partes)

- **Memoria persistente con sqlite3**: `smartpizza_vui.db` (se crea al ejecutar) guarda el perfil (tabla `users`) y el historial (tabla `pedidos`). Si en otra sesión el cliente dice "me llamo ...", se recuperan su dirección, su último pedido y cuántos pedidos lleva, y Pepper lo saluda como a un conocido. "Lo de siempre" repite ese pedido.
- **Recompensa**: al cerrar el segundo pedido de la misma conversación aparece un `st.toast` con "¡Llevas 2 pedidos! Tienes 20% de descuento en bebidas" y desde ahí las bebidas se cobran con 20% menos (se ve en el menú y en la comanda).
- **Estados de voz**: el banner pasa por "🎙️ Escuchando...", "⚙️ Procesando..." y "🔊 Hablando..." en cada turno (además de `st.toast` y `st.spinner`), y la respuesta aparece palabra por palabra con `st.write_stream`, como si fuera el TTS.
- **Micrófono real (extra)**: `st.audio_input` graba la voz y `transcribe()` la pasa a texto con Whisper en Groq. El texto transcrito sigue el mismo camino que lo escrito.

## Capturas

- `01_bienvenida.png`: bienvenida con las 3 opciones a la derecha.
- `02_error_sushi.png`: pedido fuera del menú corregido con una alternativa.
- `03_clarificacion_tamano.png`: pizza sin tamaño y botones para elegirlo.
- `04_cierre_pedido.png`: pedido cerrado con la dirección y la comanda actualizada.
