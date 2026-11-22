// Vigilante de Teams (HCI - 2026-2): baja los PDF nuevos de Classwork a semana_N/
// y los convierte con limpieza_datos/scripts/pdf_to_md.py. Sin Claude, cero tokens.
// Uso: node teams_vigilante.mjs [--seed]   (--seed marca todo lo actual como visto)
import { chromium } from 'playwright';
import fs from 'node:fs';
import { execFileSync } from 'node:child_process';

const REPO = '/home/esau/ihc';
const STATE = `${REPO}/vigilante/vistos.json`;
const LOG = `${REPO}/vigilante/novedades.log`;
const seed = process.argv.includes('--seed');
const vistos = new Set(fs.existsSync(STATE) ? JSON.parse(fs.readFileSync(STATE)) : []);
const log = m => fs.appendFileSync(LOG, `${new Date().toISOString()} ${m}\n`);

const ctx = await chromium.launchPersistentContext('/home/esau/.playwright-teams', { headless: true });
try {
  const page = ctx.pages()[0] || await ctx.newPage();
  await page.goto('https://teams.microsoft.com/v2/', { timeout: 90000 });
  const tab = page.getByRole('tab', { name: 'Classwork' });
  try { await tab.waitFor({ timeout: 90000 }); } catch { log('ERROR: sesión de Teams expirada o canal no cargó'); process.exit(1); }
  await tab.click();
  const f = page.locator('iframe[name="embedded-page-container"]').contentFrame();
  const modulos = f.getByRole('button', { name: /Semana \d+ module card/ });
  await modulos.first().waitFor({ timeout: 60000 });

  for (let i = 0; i < await modulos.count(); i++) {
    const m = modulos.nth(i);
    const n = parseInt((await m.getAttribute('aria-label')).match(/Semana (\d+)/)[1], 10);
    if ((await m.getAttribute('aria-expanded')) !== 'true') await m.click();
    await page.waitForTimeout(1500);
    const cards = m.locator('xpath=ancestor::*[.//*[contains(@aria-label,"resource card.")]][1]')
      .locator('[aria-label$="resource card."]');
    for (let j = 0; j < await cards.count(); j++) {
      const nombre = (await cards.nth(j).innerText()).split('\n')[0].trim();
      const clave = `S${n}|${nombre}`;
      if (vistos.has(clave)) continue;
      vistos.add(clave);
      if (seed) continue;
      // Abre el recurso y captura la URL de descarga que pide el visor
      const req = page.waitForRequest(r => r.url().includes('/_layouts/15/download.aspx'), { timeout: 20000 }).catch(() => null);
      await cards.nth(j).click();
      const r = await req;
      const cerrar = f.getByRole('button', { name: 'close viewer' });
      if (await cerrar.count()) await cerrar.click();
      if (!r) { log(`NUEVO (sin PDF): Semana ${n} - ${nombre}`); continue; }
      const resp = await ctx.request.get(r.url());
      const dir = `${REPO}/semana_${n}`;
      fs.mkdirSync(dir, { recursive: true });
      const cd = resp.headers()['content-disposition'] || '';
      const archivo = decodeURIComponent((cd.match(/filename\*?=(?:UTF-8'')?"?([^";]+)/i) || [])[1] || `${nombre}.pdf`);
      const ruta = `${dir}/${archivo}`;
      fs.writeFileSync(ruta, await resp.body());
      if (ruta.toLowerCase().endsWith('.pdf'))
        execFileSync('python3', [`${REPO}/limpieza_datos/scripts/pdf_to_md.py`, ruta], { stdio: 'ignore' });
      log(`NUEVO: Semana ${n} - ${ruta}`);
    }
  }
  fs.writeFileSync(STATE, JSON.stringify([...vistos], null, 1));
  if (seed) log(`SEED: ${vistos.size} recursos marcados como vistos`);
} finally {
  await ctx.close();
}
