// prompts.js - Construcción dinámica del system prompt a partir de la ficha del sensei.
// La ficha está separada en campos (contexto, fuentes, reglas, estilo, desconoce) para
// que cada parte se pueda revisar y versionar sin reescribir el prompt completo.
import { REGLAS_COMUNES, ROLES } from './data.js';

export function buildSystemPrompt(nodo, rol = 'general') {
  const p = nodo.personaje;
  const lista = items => items.map((t, i) => `${i + 1}. ${t}`).join('\n');
  const nombreRol = ROLES.find(r => r.id === rol)?.nombre;
  const usuario = rol === 'general'
    ? 'El usuario entrena en el CyberDojo y no indicó su rol en la empresa.'
    : `El usuario entrena en el CyberDojo y trabaja en una empresa como: ${nombreRol}. Aplica tus ejemplos y tu lección a ese trabajo.`;
  return [
    `CONTEXTO\n${p.contexto}`,
    `FUENTES (lo único que afirmas como dato preciso)\n${lista(p.fuentes)}`,
    `REGLAS DEL PERSONAJE\n${lista(p.reglas)}`,
    `REGLAS DEL DOJO\n${lista(REGLAS_COMUNES)}`,
    `NO CONOCES (son posteriores a tu fecha o ajenos a tu mundo)\n${p.desconoce.map(t => `- ${t}`).join('\n')}`,
    `ESTILO\n${p.estilo}`,
    usuario
  ].join('\n\n');
}
