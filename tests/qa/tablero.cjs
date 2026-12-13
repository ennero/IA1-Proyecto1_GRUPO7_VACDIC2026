/* Flujo de escritura. Usar solo con la base local de pruebas. */
const assert = require("node:assert/strict");
const fs = require("node:fs/promises");
const { chromium } = require("playwright");

const casos = {
  caso_fiebre: "influenza",
  caso_respiratorio: "rinitis_alergica",
  caso_digestivo: "amebiasis",
};
const baseURL = "http://127.0.0.1:" + Number(process.env.PUERTO_QA || 5097);
const carpeta = process.env.EVIDENCIA || "data/qa";

async function comprobarAncho(pagina, ancho) {
  await pagina.setViewportSize({width: ancho, height: 1000});
  await pagina.evaluate(() => document.fonts.ready);
  assert.ok(await pagina.evaluate(() => document.documentElement.scrollWidth <= innerWidth), "Desborde a " + ancho);
}

async function recorrido(pagina, caso, diagnostico) {
  await pagina.goto("/");
  await comprobarAncho(pagina, 1440);
  await pagina.locator('button[data-caso="' + caso + '"]').click();
  await pagina.waitForURL("**/consulta/*");
  const url = pagina.url();
  const ventana = pagina.locator("#modal-resultado");
  const cartas = pagina.locator(".carta");
  const orden = () => cartas.evaluateAll(lista => lista.map(c => c.id));

  for (const etapa of ["investigar", "analizar", "concluir"]) {
    if (etapa === "analizar") await comprobarAncho(pagina, 390);
    await pagina.locator('[data-etapa="' + etapa + '"]').click();
    for (const boton of await pagina.locator("#etapa-" + etapa + " button").all()) {
      const accion = await boton.getAttribute("data-accion");
      await boton.click();
      await ventana.waitFor().catch(() => { throw Error(caso + " no abrió " + accion); });
      assert.equal(await ventana.locator(".error").count(), 0, accion);
      if (accion === "pruebas") {
        const solicitar = ventana.locator(".solicitar").first();
        if (await solicitar.isEnabled()) await solicitar.click();
        await ventana.locator(".texto-resultado").first().waitFor();
      }
      if (accion === "diagnostico") {
        const respuesta = pagina.waitForResponse(r => r.url().endsWith("/diagnostico") && r.request().method() === "POST");
        await ventana.locator('[data-enf="' + diagnostico + '"]').click();
        const resultado = await respuesta;
        assert.ok(resultado.ok());
        assert.equal((await resultado.json()).data.acierto, true);
        await ventana.locator(".acierto").waitFor();
      }
      if (caso === "caso_fiebre" && ["pruebas", "examen", "probabilidades", "diagnostico"].includes(accion)) {
        await comprobarAncho(pagina, 1440);
        await pagina.screenshot({path: carpeta + "/" + accion + ".png"});
        if (etapa !== "investigar") await comprobarAncho(pagina, 390);
      }
      await pagina.keyboard.press("Escape");
      await ventana.waitFor({state: "hidden"});
      assert.ok(await boton.evaluate(b => document.activeElement === b), "Foco en " + accion);
      assert.equal(await pagina.locator("#hallazgo-" + accion).getAttribute("data-fase"), etapa);
    }
  }
  const antes = await orden();
  assert.equal(antes.length, 17);
  await pagina.reload();
  await cartas.first().waitFor();
  assert.deepEqual(await orden(), antes);
  await pagina.locator("#hallazgo-pruebas").click();
  await ventana.locator(".texto-resultado").first().waitFor();
  await pagina.keyboard.press("Escape");
  await ventana.waitFor({state: "hidden"});
  assert.deepEqual(await orden(), antes);
  for (const ancho of [320, 390, 768, 1024, 1366, 1440, 1920]) {
    await comprobarAncho(pagina, ancho);
    const medidas = await cartas.evaluateAll(lista => lista.map(c =>
      [c.offsetLeft, c.offsetHeight, c.scrollHeight - c.clientHeight]));
    assert.equal(new Set(medidas.map(m => m[0])).size, ancho < 768 ? 1 : ancho < 1366 ? 2 : 3);
    assert.equal(new Set(medidas.map(m => m[1])).size, 1, "Altura a " + ancho);
    assert.ok(medidas.every(m => m[2] <= 1), "Contenido recortado a " + ancho);
    if (caso === "caso_fiebre" && [390, 1440, 1920].includes(ancho)) {
      await pagina.evaluate(() => { document.activeElement.blur(); window.scrollTo(0, 0); });
      if (ancho === 390) await pagina.locator(".tablero").evaluate(b => b.scrollIntoView());
      await pagina.screenshot({path: carpeta + "/tablero-" + ancho + ".png"});
    }
  }
  await pagina.locator('[data-etapa="concluir"]').click();
  await pagina.locator("#enlace-informe").click();
  await pagina.locator("#informe-final").waitFor();
  const pdf = await pagina.pdf({format: "A4", path: carpeta + "/" + caso + ".pdf"});
  assert.ok(pdf.length > 1000);
  await pagina.goto("/mis-consultas");
  await pagina.locator('.postal.resuelta[href="' + new URL(url).pathname + '"]').click();
  await pagina.waitForURL(url);
  await cartas.first().waitFor();
  assert.deepEqual(await orden(), antes);
  await pagina.locator("#hallazgo-bitacora").click();
  await ventana.locator(".bitacora li").first().waitFor();
  assert.match(await ventana.innerText(), /informe/i);
  await pagina.keyboard.press("Escape");
  console.log(caso, diagnostico, "· 17 pistas, 7 anchos, informe, PDF y bitácora correctos");
}

async function main() {
  await fs.mkdir(carpeta, {recursive: true});
  const browser = await chromium.launch();
  try {
    const pagina = await browser.newPage({baseURL, reducedMotion: "reduce"});
    const errores = [];
    pagina.setDefaultTimeout(10000);
    pagina.on("pageerror", error => errores.push(error.message));
    pagina.on("response", r => { if (r.status() >= 400) errores.push([r.status(), r.url()]); });
    await pagina.goto("/");
    await pagina.locator("#caso-aleatorio").click();
    await pagina.waitForURL("**/consulta/*");
    for (const [caso, diagnostico] of Object.entries(casos)) await recorrido(pagina, caso, diagnostico);
    await pagina.goto("/mis-consultas");
    assert.equal(await pagina.locator(".postal.resuelta").count(), 3);
    await pagina.goto("/admin");
    await pagina.waitForURL("**/admin/login**");
    await pagina.fill("#usuario", process.env.ADMIN_USER || "admin");
    await pagina.fill("#clave", process.env.ADMIN_PASSWORD || "admin-local");
    await pagina.click('button[type="submit"]');
    await pagina.waitForSelector(".admin-pestanas");
    const enlaces = await pagina.locator(".admin-pestanas a").evaluateAll(links => links.map(a => a.href));
    assert.equal(enlaces.length, 9);
    for (const enlace of enlaces) {
      console.log("Validando", new URL(enlace).pathname);
      await pagina.goto(enlace);
      await pagina.waitForLoadState("networkidle");
      for (const ancho of [320, 390, 1024, 1440]) await comprobarAncho(pagina, ancho);
      if (await pagina.locator("[data-alta]").count()) {
        await pagina.click("[data-alta]");
        await pagina.waitForSelector(".ficha-dialogo[open]");
        await comprobarAncho(pagina, 320);
        assert.ok(await pagina.locator(".ficha-dialogo[open]").evaluate(d => d.scrollWidth <= d.clientWidth));
        await pagina.keyboard.press("Escape");
      }
    }
    assert.deepEqual(errores, []);
    console.log("Selección aleatoria y nueve vistas de administración correctas");
  } finally {
    await browser.close();
  }
}

main().catch(error => { console.error(error); process.exitCode = 1; });
