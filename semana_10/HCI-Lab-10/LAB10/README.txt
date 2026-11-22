CC451 - Laboratorio VUI con Groq + Streamlit: SmartPizza VUI
Esau Flores Villar (20151445F)

EJECUCIÓN
  pip install -r requirements.txt
  # .streamlit/secrets.toml -> GROQ_API_KEY = "gsk_..."  (opcional: GROQ_MODEL = "...")
  streamlit run smartpizza.py
  python test_smartpizza.py      # prueba los flujos sin llamar al LLM

IDEA GENERAL
El estado del pedido (ítems, tamaños, total, dirección) lo lleva el código y el
LLM solo redacta lo que dice Pepper a partir de ese estado. Así Pepper no puede
inventar productos ni precios: el menú y el total le llegan como contexto y el
prompt le prohíbe recalcularlos.

PRINCIPIOS VUI IMPLEMENTADOS (los 6)
1. Personalidad (SYSTEM_PROMPT): Pepper es cordial, atento y eficiente, como el
   encargado de una pizzería que recuerda a sus clientes; habla en español
   neutro, sin jerga. Habla en máximo 3 frases porque la respuesta se "escucha".
2. Progressive Disclosure (render_welcome, main): al inicio solo hay 3 opciones
   (Hacer pedido, Ver promociones, Reordenar último). El menú de pizzas aparece
   recién cuando la conversación entra a la etapa "ordering".
3. Confirmaciones inteligentes (check_confirmation_needed, handle_input):
   agregar algo es de bajo riesgo y se confirma de forma implícita ("Listo, una
   Pepperoni Familiar..."). Cancelar, quitar o cambiar algo del pedido es de alto
   riesgo: no se ejecuta hasta que el usuario diga "confirmo", y cualquier otra
   respuesta deja el pedido intacto.
4. Prevención de errores (validate_order_input): los productos que no vendemos
   (sushi, hamburguesa...) se rechazan con una alternativa del menú; si se pide
   una pizza sin tamaño, se pregunta el tamaño y se recuerda la pizza para no
   pedirla otra vez. Al cerrar, la dirección por defecto es la última conocida.
5. Memoria conversacional (get_llm_response, extract_profile_info): se envían
   al LLM los últimos 5 mensajes más el perfil ("me llamo...", "vivo en...").
6. Multimodalidad (render_multimodal_menu y botones): lo que se compara (precios)
   va en pantalla con st.columns + st.metric y botones "Agregar"; la voz solo
   resume. Debajo del chat hay atajos: ver menú, reordenar y cerrar pedido.

EXTENSIÓN OBLIGATORIA (las 3 partes)
- Memoria persistente con sqlite3: smartpizza_vui.db guarda el perfil (tabla
  users) y el historial (tabla pedidos). Si en otra sesión el cliente dice
  "me llamo ...", se recuperan su dirección, su último pedido y cuántos pedidos
  lleva, y Pepper lo saluda como a un conocido. "Reordenar último" usa ese pedido.
- Recompensa: al cerrar el segundo pedido de la misma conversación aparece un
  st.toast con "¡Llevas 2 pedidos! Tienes 20% de descuento en bebidas" y desde
  ahí las bebidas se cobran con 20% menos (se ve en el menú y en el total).
- Estados de voz simulados: st.toast "🎙️ Escuchando..." al recibir el mensaje,
  st.spinner "⚙️ Procesando..." mientras se decide la respuesta y se llama al
  LLM, y "🔊 Pepper está hablando..." con la respuesta escrita palabra por
  palabra (st.write_stream), como si fuera el TTS.
