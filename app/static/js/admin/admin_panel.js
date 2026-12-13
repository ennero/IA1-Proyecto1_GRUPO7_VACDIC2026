/* Panel de control del módulo administrativo. Todo el texto dinámico se inserta
   con textContent (el helper el() de admin.js), nunca como HTML. */

const NOMBRES_ACCION = {
  abrir_diagnostico: "Abrir diagnóstico", bitacora: "Ver bitácora",
  paciente: "Ver paciente", candidatas: "Ver candidatas", interrogar: "Interrogar",
  antecedentes: "Ver antecedentes", examen: "Examinar", pruebas: "Ver pruebas",
  solicitar_prueba: "Solicitar prueba", linea_temporal: "Línea temporal",
  criterios: "Criterios", exclusiones: "Exclusiones", contradicciones: "Contradicciones",
  probabilidades: "Probabilidades", pista: "Pedir pista", tratamiento: "Tratamiento",
  explicacion: "Explicación", diagnostico: "Diagnóstico final", informe: "Informe",
};
const ETIQUETA_MINIMO = {
  candidatas: "Candidatas", evidencias: "Evidencias",
  antecedentes: "Antecedentes", declaraciones: "Declaraciones del paciente",
};
const ESTADO_CONSULTA = {
  completada: ["Completadas", "var(--facil)"],
  iniciadas: ["Iniciadas", "#b66a2c"],
  sin_iniciar: ["Sin iniciar", "#ada58f"],
};

const FORMATO_FECHA = { dateStyle: "short", timeStyle: "short" };
const nombreAccion = (a) => NOMBRES_ACCION[a] || a;
const numero = (n) => new Intl.NumberFormat("es").format(n);

function colorPorcentaje(p) {
  return p >= 100 ? "var(--facil)" : p >= 60 ? "var(--medio)" : "var(--dificil)";
}

/* Barra horizontal fina con el valor al final (el valor siempre está en texto). */
function fila(etiqueta, valor, maximo, opciones = {}) {
  const ancho = maximo > 0 ? Math.max(valor > 0 ? 2 : 0, (valor / maximo) * 100) : 0;
  return el("div", { clase: "fila-barra" + (opciones.apagada ? " apagada" : "") },
    el("span", { clase: "fila-etiqueta", title: etiqueta }, etiqueta),
    el("span", { clase: "fila-pista", role: "presentation" },
      el("span", { clase: "fila-relleno", style: `width:${ancho}%;` + (opciones.color ? `background:${opciones.color};` : "") })),
    el("span", { clase: "fila-valor" }, opciones.texto ?? numero(valor)));
}

function barras(contenedor, items, vacio) {
  const maximo = Math.max(0, ...items.map((i) => i.valor));
  contenedor.replaceChildren(...(items.length
    ? items.map((i) => fila(i.etiqueta, i.valor, maximo, i))
    : [el("p", { clase: "cuerpo-vacio" }, vacio)]));
}

function kpi(valor, etiqueta, detalle, color) {
  return el("div", { clase: "kpi" },
    el("span", { clase: "kpi-valor", style: color ? `color:${color}` : null }, valor),
    el("span", { clase: "kpi-etiqueta" }, etiqueta),
    detalle && el("span", { clase: "kpi-detalle" }, detalle));
}

function dona(partes, total, centro) {
  const radio = 52, circunferencia = 2 * Math.PI * radio;
  const NS = "http://www.w3.org/2000/svg";
  const svg = document.createElementNS(NS, "svg");
  svg.setAttribute("viewBox", "0 0 140 140");
  svg.setAttribute("role", "img");
  svg.setAttribute("aria-label", partes.map((p) => `${p.etiqueta}: ${p.valor}`).join(", "));
  svg.setAttribute("class", "dona");
  const pista = document.createElementNS(NS, "circle");
  for (const [k, v] of Object.entries({ cx: 70, cy: 70, r: radio, fill: "none", stroke: "#e4ddce", "stroke-width": 16 })) pista.setAttribute(k, v);
  svg.append(pista);
  let acumulado = 0;
  for (const parte of partes) {
    if (!parte.valor || !total) continue;
    const largo = (parte.valor / total) * circunferencia;
    const arco = document.createElementNS(NS, "circle");
    const huecoSuperficie = partes.filter((p) => p.valor).length > 1 ? 2 : 0;  // separación de 2 px entre segmentos
    for (const [k, v] of Object.entries({
      cx: 70, cy: 70, r: radio, fill: "none", stroke: parte.color, "stroke-width": 16,
      "stroke-dasharray": `${Math.max(0, largo - huecoSuperficie)} ${circunferencia}`,
      "stroke-dashoffset": -acumulado, transform: "rotate(-90 70 70)",
    })) arco.setAttribute(k, v);
    svg.append(arco);
    acumulado += largo;
  }
  const texto = document.createElementNS(NS, "text");
  for (const [k, v] of Object.entries({ x: 70, y: 76, "text-anchor": "middle", class: "dona-centro" })) texto.setAttribute(k, v);
  texto.textContent = centro;
  svg.append(texto);
  return svg;
}

function dibujarAlertas(alertas) {
  const caja = document.getElementById("alertas");
  const ROTULO = { critico: "Crítico", aviso: "Aviso", info: "Info" };
  caja.hidden = alertas.length === 0;
  caja.replaceChildren(...alertas.map((a) =>
    el("div", { clase: `alerta alerta-${a.nivel}`, role: a.nivel === "critico" ? "alert" : null },
      el("strong", {}, ROTULO[a.nivel] || a.nivel), " ", a.texto,
      a.enlace && el("a", { href: a.enlace }, " Revisar →"))));
}

function dibujarKpis(d) {
  const t = d.totales;
  const cumplimiento = d.cumplimiento_global;
  document.getElementById("kpis").replaceChildren(
    kpi(numero(t.casos), "Casos clínicos", `${t.evidencias} evidencias en total`),
    kpi(numero(t.medicamentos), "Medicamentos", `${d.familias.length} familias`),
    kpi(numero(t.enfermedades), "Enfermedades", `${t.alarmas} síntomas de alarma`),
    kpi(numero(t.reglas), "Reglas", "Motor en Prolog"),
    kpi(numero(t.consultas), "Consultas", `${d.consultas.completadas} completadas`),
    kpi(numero(t.acciones), "Acciones", "En la bitácora"),
    kpi(`${cumplimiento} %`, "Cumplimiento", "Media por caso", colorPorcentaje(cumplimiento)));
}

function dibujarCasos(casos) {
  const caja = document.getElementById("casos");
  caja.replaceChildren(...casos.map((c) =>
    el("article", { clase: "caso-resumen" },
      el("header", {},
        el("a", { href: "/admin/casos", clase: "caso-titulo" }, c.titulo),
        el("span", { clase: "etiqueta-estado " + (c.faltantes.length ? "iniciada" : "completada") },
          c.faltantes.length ? "Incompleto" : "Completo"),
        el("span", { clase: "caso-pct", style: `color:${colorPorcentaje(c.cumplimiento)}` }, `${c.cumplimiento} %`)),
      el("div", { clase: "caso-minimos" },
        Object.keys(ETIQUETA_MINIMO).map((k) => {
          const tengo = c.conteos[k], minimo = c.minimos[k];
          return fila(ETIQUETA_MINIMO[k], Math.min(tengo, minimo), minimo, {
            texto: `${tengo}/${minimo}`, color: tengo >= minimo ? "var(--facil)" : "var(--medio)",
          });
        }),
        fila("Paciente", c.paciente ? 1 : 0, 1, {
          texto: c.paciente ? "Registrado" : "Falta", color: c.paciente ? "var(--facil)" : "var(--dificil)",
        })))));
  if (!casos.length) caja.replaceChildren(el("p", { clase: "cuerpo-vacio" }, "No hay casos cargados."));
}

function dibujarConsultas(c, totalCasos) {
  const partes = [
    { etiqueta: ESTADO_CONSULTA.completada[0], valor: c.completadas, color: ESTADO_CONSULTA.completada[1] },
    { etiqueta: ESTADO_CONSULTA.iniciadas[0], valor: c.iniciadas, color: ESTADO_CONSULTA.iniciadas[1] },
    { etiqueta: ESTADO_CONSULTA.sin_iniciar[0], valor: c.sin_iniciar, color: ESTADO_CONSULTA.sin_iniciar[1] },
  ];
  const total = partes.reduce((s, p) => s + p.valor, 0);
  document.getElementById("consultas").replaceChildren(
    el("div", { clase: "dona-bloque" },
      dona(partes, total, `${c.completadas}/${totalCasos}`),
      el("ul", { clase: "leyenda" }, partes.map((p) =>
        el("li", {}, el("span", { clase: "muestra", style: `background:${p.color}` }),
          el("span", {}, p.etiqueta), el("strong", {}, numero(p.valor)))))));
}

function dibujarActividad(lista) {
  const ol = document.getElementById("actividad");
  ol.replaceChildren(...(lista.length ? lista.map((a) => {
    const fecha = a.fecha_hora ? new Date(a.fecha_hora) : null;
    return el("li", {},
      el("span", { clase: "act-accion" }, nombreAccion(a.accion)),
      el("span", { clase: "act-caso" }, a.caso, a.detalle ? ` · ${a.detalle}` : ""),
      el("time", { datetime: a.fecha_hora || null },
        fecha && !isNaN(fecha) ? fecha.toLocaleString("es", FORMATO_FECHA) : ""));
  }) : [el("li", { clase: "cuerpo-vacio" }, "Todavía no hay actividad en las consultas.")]));
}

function dibujarSistema(s) {
  const ultima = s.ultima_edicion ? new Date(s.ultima_edicion).toLocaleString("es", FORMATO_FECHA) : "Sin ediciones guardadas";
  const estado = (ok, si, no) => el("span", { clase: ok ? "estado-ok" : "estado-error" }, ok ? `● ${si}` : `● ${no}`);
  document.getElementById("sistema").replaceChildren(
    el("div", {}, el("dt", {}, "Motor Prolog"), el("dd", {}, estado(s.prolog, "Operativo", "No disponible"))),
    el("div", {}, el("dt", {}, "Persistencia"), el("dd", {}, s.persistencia)),
    el("div", {}, el("dt", {}, "Última edición guardada"), el("dd", {}, ultima)));
}

async function cargarPanel() {
  const d = await api("/api/admin/resumen");
  dibujarAlertas(d.alertas);
  dibujarKpis(d);
  dibujarCasos(d.casos);
  dibujarConsultas(d.consultas, d.totales.casos);
  barras(document.getElementById("familias"),
    d.familias.slice(0, 10).map((f) => ({ etiqueta: f.familia.replace(/_/g, " "), valor: f.cantidad })),
    "El catálogo está vacío.");
  barras(document.getElementById("cobertura"),
    d.enfermedades.map((e) => ({
      etiqueta: e.nombre, valor: e.medicamentos,
      color: e.medicamentos === 0 ? "var(--dificil)" : null, apagada: e.medicamentos === 0,
    })), "No hay enfermedades cargadas.");
  barras(document.getElementById("acciones"),
    d.acciones.map((a) => ({ etiqueta: nombreAccion(a.accion), valor: a.cantidad })),
    "Todavía no hay acciones registradas.");
  dibujarActividad(d.actividad);
  dibujarSistema(d.sistema);
  document.getElementById("actualizado").textContent =
    "Actualizado " + new Date().toLocaleTimeString("es", { hour: "2-digit", minute: "2-digit", second: "2-digit" });
}

document.getElementById("refrescar").addEventListener("click", () => intentar(cargarPanel));
intentar(cargarPanel);
setInterval(() => { if (!document.hidden) intentar(cargarPanel); }, 30000);
