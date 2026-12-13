const consultaId = document.querySelector(".investigacion").dataset.consulta;
const base = "/api/consultas/" + consultaId;
const hallazgos = document.getElementById("hallazgos");
const estadoConsulta = document.getElementById("estado-consulta");

// Ventana (modal) donde se despliega el resultado al pulsar una acción.
const modalMarco = document.getElementById("modal-resultado");
const modalCuerpo = document.getElementById("modal-cuerpo");


// Color de acento de la ventana según el área del botón pulsado.
const COLORES_AREA = {
  "grupo-investigar": "#14544d",
  "grupo-analizar": "#90401c",
  "grupo-concluir": "#7a302b",
};
function colorDeAccion(accion) {
  const btn = document.querySelector('.acciones button[data-accion="' + accion + '"]');
  const grupo = btn && btn.closest(".grupo");
  if (grupo) {
    for (const clase in COLORES_AREA) {
      if (grupo.classList.contains(clase)) return COLORES_AREA[clase];
    }
  }
  return "#135751";
}
document.getElementById("modal-cerrar").addEventListener("click", () => modalMarco.close());
const etapas = document.querySelectorAll("[data-etapa]");
etapas.forEach(boton => boton.addEventListener("click", () => {
  etapas.forEach(etapa => {
    const seleccionada = etapa === boton;
    etapa.setAttribute("aria-pressed", seleccionada);
    document.getElementById(etapa.getAttribute("aria-controls")).hidden = !seleccionada;
  });
}));

const SEXO = { f: "Femenino", m: "Masculino" };
const EMBARAZO = { si: "Sí", no: "No", no_aplica: "No aplica" };
const ESTADO = { presente: "Presente", ausente: "Ausente" };
const VALOR = { si: "Sí", no: "No" };
const NIVEL = { alta: "Alta", media: "Media", baja: "Baja", descartada: "Descartada" };
const MOTIVO = {
  alergia: "Alergia", contraindicacion: "Contraindicación",
  edad: "Edad", embarazo: "Embarazo", interaccion: "Interacción"
};
const TIPO_ANT = {
  exposicion: "Exposición", viaje: "Viaje", alimento: "Alimento",
  contacto: "Contacto", cronico: "Crónico", otro: "Otro",
  medicamento: "Medicamento", habito: "Hábito"
};
const ACCIONES = {
  abrir_diagnostico: "Abrió la selección de diagnóstico",
  bitacora: "Consultó la bitácora",
  paciente: "Revisó los datos del paciente",
  candidatas: "Revisó las enfermedades candidatas",
  interrogar: "Interrogó",
  antecedentes: "Revisó los antecedentes",
  examen: "Examinó síntomas y signos",
  pruebas: "Consultó las pruebas disponibles",
  solicitar_prueba: "Solicitó una prueba",
  linea_temporal: "Revisó la línea temporal",
  criterios: "Revisó los criterios mínimos",
  exclusiones: "Revisó las exclusiones",
  contradicciones: "Revisó las contradicciones",
  probabilidades: "Revisó las probabilidades",
  pista: "Pidió una pista",
  tratamiento: "Revisó el tratamiento",
  explicacion: "Revisó la explicación lógica",
  diagnostico: "Emitió el diagnóstico",
  informe: "Abrió el informe final"
};
const TITULOS = {
  "paciente": "Datos del paciente",
  "candidatas": "Enfermedades candidatas",
  "interrogar-paciente": "Interrogatorio al paciente",
  "interrogar-familiar": "Interrogatorio a un familiar",
  "antecedentes": "Antecedentes y factores de riesgo",
  "examen": "Examen: síntomas y signos",
  "pruebas": "Pruebas disponibles",
  "linea-temporal": "Línea temporal",
  "probabilidades": "Probabilidad de cada diagnóstico",
  "criterios": "Criterios mínimos de diagnóstico",
  "exclusiones": "Diagnósticos descartados",
  "contradicciones": "Contradicciones detectadas",
  "pista": "Pista del sistema",
  "tratamiento": "Tratamiento recomendado",
  "explicacion": "Explicación lógica",
  "diagnostico": "Emitir diagnóstico",
  "bitacora": "Bitácora de la consulta"
};

function esc(s) {
  return String(s).replace(/[&<>"']/g, c =>
    ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}

async function pedir(url, opciones) {
  const resp = await fetch(url, opciones);
  return resp.json();
}

function postJson(cuerpo) {
  return {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(cuerpo)
  };
}

const inicial = JSON.parse(document.getElementById("tablero-inicial").textContent);
let pruebasDisponibles = [];
const resultados = new Map(Object.entries(inicial.resultados || {}));
let veredicto = inicial.veredicto;

function resumen(accion, datos) {
  switch (accion) {
    case "paciente": {
      const p = datos.paciente;
      if (!p) return "Sin datos del paciente";
      return [p.nombre, p.edad + " años", p.peso_kg + " kg", SEXO[p.sexo],
        datos.dias_evolucion != null && datos.dias_evolucion + " días de evolución",
        datos.alergias.length && "Alergias · " + datos.alergias.join(", ")].filter(Boolean).join(" · ");
    }
    case "pruebas":
      return [resultados.size + " de " + datos.length + " solicitadas",
        ...datos.filter(p => resultados.has(p.id)).map(p => p.texto)].join(" · ");
    case "diagnostico":
      return veredicto ? "Tu elección · " + veredicto.diagnostico_usuario.texto +
        (veredicto.diagnostico_sistema == null ? " · Sin diagnóstico concluyente" :
          veredicto.acierto ? " · Coincide con el sistema" : " · Difiere del sistema") : "Pendiente de elección";
    case "pista": return datos.pista || "Sin pistas disponibles";
    case "tratamiento":
      return datos.requiere_referencia ? "Se requiere referencia médica" :
        datos.recomendados.map(m => m.nombre).join(" · ") || "Sin medicamentos recomendados";
    case "bitacora": return "Acciones registradas · " + (datos.total ?? datos.length);
    case "contradicciones":
      return datos.length ? datos.length + " detectadas · " + datos[0].a + " ↔ " + datos[0].b : "Sin contradicciones";
    case "exclusiones": return datos.map(x => x.enfermedad + " por " + x.evidencia).join(" · ") || "Sin descartes";
    case "criterios": {
      const cumplen = datos.filter(c => c.cumple);
      return ["Cumplen " + cumplen.length + " de " + datos.length, ...cumplen.map(c => c.texto)].join(" · ");
    }
    case "linea-temporal": return datos.map(t => "Día " + (t.dia ?? "?") + " · " + t.texto).join(" / ") || "Sin registros";
    case "probabilidades": return datos.map(p => p.texto + " (" + p.puntaje + ")").join(" · ");
    case "examen": return datos.filter(e => e.estado === "presente").map(e => e.texto).join(" · ") || "Sin hallazgos presentes";
    default: return datos.map(x => x.texto || x.conclusion).join(" · ") || "Sin registros";
  }
}

// El botón nunca sale del tablero. Solo su resumen se actualiza al consultar detalles.
function colocar(accion, datos, nueva = false) {
  const origen = document.querySelector('.acciones [data-accion="' + accion + '"]');
  if (!origen) return;
  let carta = document.getElementById("hallazgo-" + accion);
  if (!carta) {
    hallazgos.querySelector(".pista-inicial")?.remove();
    carta = document.createElement("button");
    carta.type = "button";
    carta.className = nueva ? "carta nueva" : "carta";
    carta.id = "hallazgo-" + accion;
    const etapa = origen.closest(".grupo").id.replace("etapa-", "");
    carta.dataset.fase = etapa;
    carta.setAttribute("aria-description", document.querySelector('[data-etapa="' + etapa + '"]').textContent);
    carta.setAttribute("aria-haspopup", "dialog");
    carta.innerHTML = '<span class="folio">Pista ' + String(hallazgos.childElementCount + 1).padStart(2, "0") +
      '</span><strong></strong><span class="extracto"></span><span class="leer">Ver detalle →</span>';
    carta.prepend(origen.querySelector("svg").cloneNode(true));
    carta.querySelector("strong").textContent = TITULOS[accion];
    carta.addEventListener("click", () => consultar(accion));
    hallazgos.append(carta);
    origen.classList.add("vista");
    origen.setAttribute("aria-description", "En el tablero");
    document.getElementById("total-cartas").textContent = hallazgos.childElementCount;
  }
  carta.querySelector(".extracto").textContent = resumen(accion, datos);
}

function pintar(accion, cuerpoHtml) {
  modalCuerpo.innerHTML = "<article class='hallazgo'><h3 id='titulo-resultado'>" +
    esc(TITULOS[accion]) + "</h3>" + cuerpoHtml + "</article>";
  modalMarco.style.setProperty("--marco-acento", colorDeAccion(accion));
  modalCuerpo.scrollTop = 0;
  modalMarco.showModal();
}

function mostrarVeredicto() {
  const destino = document.getElementById("veredicto");
  if (!destino || !veredicto) return;
  destino.innerHTML = renderVeredicto(veredicto);
  const enlace = document.getElementById("enlace-informe");
  enlace.hidden = false;
  const abrir = enlace.cloneNode(true);
  abrir.removeAttribute("id");
  destino.append(abrir);
  return abrir;
}

function presentar(accion, datos) {
  const tipo = accion.startsWith("interrogar-") ? "declaraciones" : accion;
  pintar(accion, render[tipo](datos));
  if (accion === "diagnostico") mostrarVeredicto();
  if (accion === "pruebas") {
    pruebasDisponibles = datos;
    for (const boton of modalCuerpo.querySelectorAll(".solicitar")) {
      const id = boton.dataset.prueba;
      if (resultados.has(id)) {
        boton.disabled = true;
        document.getElementById("res-" + id).innerHTML = "<p class='texto-resultado'>" + esc(resultados.get(id)) + "</p>";
      }
    }
  }
  colocar(accion, datos, true);
}
function lista(items, pinta) {
  if (!items.length) return "<p class='vacio'>Sin información para mostrar.</p>";
  return "<ul class='lista-hallazgo'>" + items.map(pinta).join("") + "</ul>";
}

function badge(clase, texto) {
  return "<span class='badge " + clase + "'>" + esc(texto) + "</span>";
}

function nombres(arr) {
  return arr.map(x => esc(x.texto)).join(", ");
}

const render = {
  "paciente": d => {
    const p = d.paciente;
    if (!p) return "<p class='vacio'>Sin datos del paciente.</p>";
    const fila = (t, v) => "<div><dt>" + esc(t) + "</dt><dd>" + v + "</dd></div>";
    let h = "<dl class='datos-paciente'>";
    h += fila("Nombre", esc(p.nombre));
    h += fila("Edad", p.edad + " años");
    h += fila("Peso", p.peso_kg + " kg");
    h += fila("Sexo", esc(SEXO[p.sexo] || p.sexo));
    h += fila("Embarazo", esc(EMBARAZO[p.embarazo] || p.embarazo));
    if (d.dias_evolucion != null) h += fila("Evolución", d.dias_evolucion + " días");
    h += "</dl>";
    const extra = (titulo, arr) => arr.length
      ? "<p class='sub'>" + titulo + ": " + arr.map(esc).join(", ") + "</p>" : "";
    h += extra("Alergias", d.alergias);
    h += extra("Enfermedades crónicas", d.enfermedades_cronicas);
    h += extra("Tratamiento actual", d.tratamiento_actual);
    return h;
  },
  "candidatas": d => lista(d, c => "<li>" + esc(c.texto) + "</li>"),
  "declaraciones": d => lista(d, x =>
    "<li class='fila-dato'><span>" + esc(x.texto) + "</span>" + badge("v-" + x.valor, VALOR[x.valor] || x.valor) + "</li>"),
  "antecedentes": d => lista(d, a =>
    "<li class='fila-dato'><span>" + esc(a.texto) + "</span><span class='tipo tipo-" + esc(a.tipo) + "'>" +
    esc(TIPO_ANT[a.tipo] || a.tipo) + "</span></li>"),
  "examen": d => lista(d, e =>
    "<li class='fila-dato'><span>" + esc(e.texto) + "</span>" + badge("e-" + e.estado, ESTADO[e.estado] || e.estado) + "</li>"),
  "pruebas": d => d.length
    ? "<ul class='lista-hallazgo'>" + d.map(p =>
        "<li><span>" + esc(p.texto) + "</span>" +
        "<button type='button' class='solicitar' data-prueba='" + esc(p.id) + "'>Solicitar</button>" +
        "<div class='resultado' id='res-" + esc(p.id) + "'></div></li>").join("") + "</ul>"
    : "<p class='vacio'>No hay pruebas disponibles.</p>",
  "linea-temporal": d => lista(d, t =>
    "<li class='fila-dia'><span class='dia'>Día " + (t.dia ?? "?") + "</span><span>" + esc(t.texto) + "</span></li>"),

  "probabilidades": d => lista(d, p =>
    "<li class='prob n-" + esc(p.nivel) + (p.es_mas_probable ? " top" : "") + "'>" +
    "<span class='prob-nombre'>" + esc(p.texto) +
    (p.es_mas_probable ? " <span class='estrella' title='Diagnóstico más probable'>★</span>" : "") + "</span>" +
    "<span class='prob-barra'><span style='width:" + Number(p.puntaje) + "%'></span></span>" +
    badge("nivel n-" + esc(p.nivel), NIVEL[p.nivel] || p.nivel) +
    "<span class='prob-puntaje'>" + esc(p.puntaje) + "</span></li>"),

  "criterios": d => lista(d, c =>
    "<li class='criterio'>" +
    "<span class='criterio-nombre'>" + esc(c.texto) + " " +
    badge(c.cumple ? "cumple" : "no-cumple", c.cumple ? "Cumple" : "No cumple") + "</span>" +
    (c.minimo != null ? "<span class='sub'>Mínimo: " + esc(c.minimo) +
      " de " + c.requeridas.length + " evidencias requeridas</span>" : "") +
    (c.requeridas.length ? "<span class='sub'>Requeridas: " + nombres(c.requeridas) + "</span>" : "") +
    (c.evidencias.length ? "<span class='sub'>Presentes en el caso: " + nombres(c.evidencias) + "</span>" : "") +
    "</li>"),

  "exclusiones": d => lista(d, x =>
    "<li><strong>" + esc(x.enfermedad) + "</strong> descartada por " +
    badge("exclusion", esc(x.evidencia)) + "</li>"),

  "contradicciones": d => lista(d, x =>
    "<li>" + badge("tipo-" + x.tipo, x.tipo === "declaraciones" ? "Declaraciones" : "Evidencia") +
    " <strong>" + esc(x.a) + "</strong> ↔ <strong>" + esc(x.b) + "</strong></li>"),

  "pista": d => d.pista
    ? "<p class='texto-pista'>" + esc(d.pista) + "</p>"
    : "<p class='vacio'>No hay pistas disponibles.</p>",

  "tratamiento": d => {
    let h = "";
    if (d.requiere_referencia) {
      h += "<p class='alerta-referir'>⚠ Este caso requiere referir a un médico.";
      if (d.senales_alarma.length) h += " Señales de alarma: " + nombres(d.senales_alarma) + ".";
      h += "</p>";
    }
    h += "<h4>Medicamentos seguros</h4>";
    h += d.recomendados.length
      ? "<ul class='lista-hallazgo'>" + d.recomendados.map(m =>
          "<li><strong>" + esc(m.nombre) + "</strong>" +
          (m.dosis ? "<span class='sub'>" + esc(m.dosis) + "</span>" : "") + "</li>").join("") + "</ul>"
      : "<p class='vacio'>Sin tratamiento farmacológico recomendado.</p>";
    if (d.descartados.length) {
      h += "<h4>Medicamentos descartados</h4>";
      h += "<ul class='lista-hallazgo'>" + d.descartados.map(x =>
        "<li><strong>" + esc(x.medicamento.nombre) + "</strong> " +
        badge("motivo", MOTIVO[x.motivo] || x.motivo) +
        (x.detalle ? " <span class='sub'>(" + esc(x.detalle) + ")</span>" : "") +
        (x.alternativa ? "<span class='sub'>Alternativa: " + esc(x.alternativa.nombre) + "</span>" : "") +
        "</li>").join("") + "</ul>";
    }
    return h;
  },

  "explicacion": d => lista(d, e =>
    "<li class='explica'><strong>" + esc(e.conclusion) + "</strong>" +
    "<ul class='reglas'>" + e.reglas.map(r =>
      "<li><span class='regla-id'>" + esc(r.id) + "</span> " + esc(r.texto) + "</li>").join("") +
    "</ul></li>"),

  "diagnostico": d => {
    if (!d.length) return "<p class='vacio'>No hay enfermedades candidatas para diagnosticar.</p>";
    return "<p class='sub'>Elige tu diagnóstico final. Se comparará con el del sistema.</p>" +
      "<ul class='lista-hallazgo'>" + d.map(c =>
        "<li><span>" + esc(c.texto) + "</span>" +
        "<button type='button' class='elegir' data-enf='" + esc(c.id) + "'>Elegir</button></li>"
      ).join("") + "</ul><div id='veredicto'></div>";
  },

  "bitacora": d => d.length
    ? "<ul class='lista-hallazgo bitacora'>" + d.map(e => {
        const etiqueta = ACCIONES[e.accion] || e.accion;
        const detalle = e.detalle ? " <span class='bita-detalle'>" + esc(e.detalle) + "</span>" : "";
        let hora = e.fecha_hora;
        try { hora = new Date(e.fecha_hora).toLocaleString(); } catch (x) {}
        return "<li><span class='bita-hora'>" + esc(hora) + "</span>" +
          "<span class='bita-accion'>" + esc(etiqueta) + detalle + "</span></li>";
      }).join("") + "</ul>"
    : "<p class='vacio'>Aún no hay acciones registradas en esta consulta.</p>"
};

function renderVeredicto(v) {
  const sis = v.diagnostico_sistema ? esc(v.diagnostico_sistema.texto) : "sin determinar";
  const clase = !v.diagnostico_sistema ? "" : v.acierto ? "acierto" : "difiere";
  const titulo = !v.diagnostico_sistema ? "Sin diagnóstico concluyente" :
    v.acierto ? "✓ Tu diagnóstico coincide con el del sistema" : "✕ Tu diagnóstico difiere del sistema";
  return "<div class='veredicto " + clase + "'><p class='veredicto-titulo'>" + titulo + "</p>" +
    "<p>Tu diagnóstico: <strong>" + esc(v.diagnostico_usuario.texto) + "</strong></p>" +
    "<p>Diagnóstico del sistema: <strong>" + sis + "</strong></p>" +
    renderComplicaciones(v) + "</div>";
}

function renderComplicaciones(v) {
  if (!v.complicaciones || !v.complicaciones.length) return "";
  return "<p>Posibles complicaciones de " + esc(v.diagnostico_sistema.texto) + ": <strong>" +
    v.complicaciones.map(c => esc(c.texto)).join(", ") + "</strong></p>";
}

function fallo(accion, json) {
  pintar(accion, "<p class='error'>" + esc(json.error || "Error") + "</p>");
}

const rutas = {
  diagnostico: "/cartas/diagnostico", bitacora: "/cartas/bitacora",
  "paciente": "", "candidatas": "/candidatas", "antecedentes": "/antecedentes",
  "examen": "/examen", "pruebas": "/pruebas", "linea-temporal": "/linea-temporal",
  "probabilidades": "/probabilidades", "criterios": "/criterios",
  "exclusiones": "/exclusiones", "contradicciones": "/contradicciones",
  "pista": "/pista", "tratamiento": "/tratamiento", "explicacion": "/explicacion"
};

modalMarco.addEventListener("close", () => modalCuerpo.replaceChildren());

const estadoAccion = document.getElementById("estado-accion");
let cargandoAccion = false;
let guardandoDiagnostico = false;

async function consultar(accion) {
  if (cargandoAccion || guardandoDiagnostico || modalMarco.open) return;
  cargandoAccion = true;
  const espera = setTimeout(() => estadoAccion.textContent = "Cargando resultado…", 300);
  try {
    const json = accion.startsWith("interrogar-")
      ? await pedir(base + "/interrogar", postJson({ emisor: accion.split("-")[1] }))
      : await pedir(base + rutas[accion]);
    if (json.ok) presentar(accion, json.data);
    else fallo(accion, json);
  } catch (error) {
    console.error(error);
    fallo(accion, { error: "No se pudo cargar la carta. Vuelve a intentarlo." });
  } finally {
    clearTimeout(espera);
    estadoAccion.textContent = "";
    cargandoAccion = false;
  }
}

for (const boton of document.querySelectorAll(".acciones [data-accion]")) {
  boton.addEventListener("click", () => consultar(boton.dataset.accion));
}
for (const [accion, datos] of inicial.cartas || []) colocar(accion, datos);

// Delegación para botones generados dinámicamente (en la ventana o en el tablero).
document.addEventListener("click", async e => {
  const solicitar = e.target.closest(".solicitar");
  if (solicitar) {
    solicitar.disabled = true;
    const destino = solicitar.nextElementSibling;
    try {
      const json = await pedir(base + "/pruebas", postJson({ prueba_id: solicitar.dataset.prueba }));
      destino.innerHTML = json.ok
        ? "<p class='texto-resultado'>" + esc(json.data.resultado) + "</p>"
        : "<p class='error'>" + esc(json.error) + "</p>";
      if (json.ok) {
        resultados.set(solicitar.dataset.prueba, json.data.resultado);
        colocar("pruebas", pruebasDisponibles);
      } else solicitar.disabled = false;
    } catch (err) {
      destino.innerHTML = "<p class='error'>No se pudo solicitar la prueba.</p>";
      solicitar.disabled = false;
    }
    return;
  }

  const elegir = e.target.closest(".elegir");
  if (elegir && !guardandoDiagnostico) {
    guardandoDiagnostico = true;
    const destino = document.getElementById("veredicto");
    try {
      const json = await pedir(base + "/diagnostico", postJson({ enfermedad: elegir.dataset.enf }));
      if (json.ok) {
        veredicto = json.data;
        estadoConsulta.textContent = "diagnóstico emitido";
        colocar("diagnostico");
        mostrarVeredicto()?.focus();
      } else {
        destino.innerHTML = "<p class='error'>" + esc(json.error) + "</p>";
      }
    } catch (err) {
      destino.innerHTML = "<p class='error'>No se pudo emitir el diagnóstico.</p>";
    } finally {
      guardandoDiagnostico = false;
    }
  }
});
