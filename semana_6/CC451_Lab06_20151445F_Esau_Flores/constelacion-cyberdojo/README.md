# CyberDojo: constelación de la ciberseguridad

Laboratorio 06 de CC451 (Interacción Humano-Computadora), grupo 15, proyecto CyberDojo. Es una espiral temporal 3D (D3.js + Three.js) con 16 hitos de la historia de la ciberseguridad entre 1939 y 2019, unidos por 13 conexiones causales. Seis de esos nodos son senseis (Rejewski, Turing, Diffie, Cohen, Stoll y Mitnick) con los que se entrena conversando mediante un LLM (Gemini API, Groq u Ollama). Cada sensei responde solo con las fuentes de su ficha, adapta su lección al rol del usuario (contador, desarrollador, recepción) y no da instrucciones de ataque.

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
- **Entrenar:** un clic en un nodo con anillo blanco abre el chat con el sensei. Desde el chat:
  - el selector elige tu rol,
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
  data.js            hitos, conexiones causales, roles y fichas de los senseis
  prompts.js         buildSystemPrompt: arma el system prompt desde la ficha y el rol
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
