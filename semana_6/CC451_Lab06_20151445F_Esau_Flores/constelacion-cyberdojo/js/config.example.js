// Copia este archivo como config.js y completa tu clave. config.js está en .gitignore.
// provider: 'gemini' | 'groq' | 'ollama'. Para un modelo local usa 'ollama' y ajusta host y model.
export const CONFIG = {
  provider: 'gemini',
  apiKey: '',                 // https://aistudio.google.com/apikey
  model: 'gemini-3.5-flash',
  host: 'http://localhost:11434',   // solo para ollama
  temperature: 0.7,
  maxTokens: 512,
  // gemini-3.5-flash: { thinkingBudget: 0 } · gemma-4: { thinkingLevel: 'minimal' }
  thinkingConfig: { thinkingBudget: 0 }
};
