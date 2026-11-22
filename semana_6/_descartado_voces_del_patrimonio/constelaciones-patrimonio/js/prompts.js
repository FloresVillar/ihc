// prompts.js - Construcción dinámica del system prompt a partir de la ficha del personaje.
// La ficha está separada en campos (contexto, fuentes, reglas, estilo, desconoce) para
// que cada parte se pueda revisar y versionar sin reescribir el prompt completo.
import { REGLAS_COMUNES } from './data.js';

export function buildSystemPrompt(nodo) {
  const p = nodo.personaje;
  const lista = items => items.map((t, i) => `${i + 1}. ${t}`).join('\n');
  return [
    `CONTEXTO\n${p.contexto}`,
    `FUENTES (lo único que afirmas como dato preciso)\n${lista(p.fuentes)}`,
    `REGLAS DEL PERSONAJE\n${lista(p.reglas)}`,
    `REGLAS DE LA VISITA\n${lista(REGLAS_COMUNES)}`,
    `NO CONOCES (son posteriores a tu fecha o ajenos a tu mundo)\n${p.desconoce.map(t => `- ${t}`).join('\n')}`,
    `ESTILO\n${p.estilo}`,
    `El visitante está en el centro histórico de Lima frente a: ${nodo.lugar}.`
  ].join('\n\n');
}
