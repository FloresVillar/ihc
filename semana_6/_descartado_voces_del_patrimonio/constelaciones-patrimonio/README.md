# Voces del Patrimonio: constelación del centro histórico de Lima

Laboratorio 06 de CC451 (Interacción Humano-Computadora). Es una espiral temporal 3D (D3.js + Three.js) con 16 hechos del centro histórico de Lima entre 1535 y 1991, unidos por 14 conexiones causales. Siete de esos nodos son personajes con los que se conversa mediante un LLM (Gemini API, Groq u Ollama), y cada uno responde solo con las fuentes de su ficha.

## Ejecutar

1. Copia `js/config.example.js` como `js/config.js` y pon tu API key de Gemini (https://aistudio.google.com/apikey).
   - Con `gemini-3.5-flash` usa `thinkingConfig: { thinkingBudget: 0 }`.
   - Con `gemma-4-26b-a4b-it` usa `thinkingConfig: { thinkingLevel: 'minimal' }` y `maxTokens: 1024`.
2. Sirve la carpeta con un servidor estático (los módulos ES no funcionan con `file://`):

   ```bash
   python3 -m http.server 8000
   ```

3. Abre http://localhost:8000 en Chrome, Edge o Firefox, que deben tener WebGL. El dictado por voz solo funciona en Chrome y Edge.

No hace falta instalar nada: Three.js 0.160 y D3 7.9 se cargan por importmap desde jsDelivr.

## Uso

- **Navegar:** arrastra para rotar, usa la rueda para el zoom y el clic derecho para desplazar.
- **Ver un nodo:** al pasar el mouse aparece un tooltip. Un clic en un evento fija el tooltip con sus conexiones causales.
- **Conversar:** un clic en un nodo con anillo blanco abre el chat con el personaje. Desde el chat:
  - el micrófono dicta la pregunta,
  - la casilla activa la lectura en voz alta,
  - el deslizador cambia la temperatura.
- **Panel izquierdo:**
  - búsqueda por nombre, año, lugar o palabra,
  - filtro por categoría,
  - botón para mostrar todas las conexiones o revelarlas por zoom,
  - botón para volver a la vista general.

## Estructura

```
index.html
css/styles.css
js/
  data.js            nodos, conexiones causales y fichas de personaje
  prompts.js         buildSystemPrompt: arma el system prompt desde la ficha
  llm-client.js      LLMClient con proveedores gemini, groq y ollama; memoria por personaje; reintentos
  constellation.js   espiral (escalas D3), nodos con shader, halos, conexiones Bézier animadas, zoom reveal
  main.js            interacción, tooltips, búsqueda, filtros, chat y voz
  config.example.js  plantilla de configuración (config.js va en .gitignore)
experimentos/
  experimentos.mjs   Tarea 4: temperatura (0, 0.5, 1, 1.5) y prompt v1 contra v2
  resultados/        respuestas completas en JSON y Markdown
```

## Experimentos

```bash
node experimentos/experimentos.mjs temperatura
node experimentos/experimentos.mjs prompts
```

Los experimentos usan `js/config.js`. Si no existe, toman la key de la variable `GEMINI_API_KEY`. Entre llamadas hay una pausa de 4 s, que se cambia con `PAUSA_MS`, por el límite de solicitudes por minuto del plan gratuito.

## Licencia

MIT.
