const consultaId = document.querySelector(".investigacion").dataset.consulta;
const base = "/api/consultas/" + consultaId;
const hallazgos = document.getElementById("hallazgos");
const estadoConsulta = document.getElementById("estado-consulta");

// Ventana (modal) donde se despliega el resultado al pulsar una acción.
const modalMarco = document.getElementById("modal-resultado");
const modalCuerpo = document.getElementById("modal-cuerpo");
let nodoActual = null;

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
modalMarco.addEventListener("close", () => {
  if (nodoActual) {
    nodoActual.firstElementChild.removeAttribute("id");
    colocarEnTablero(nodoActual, true);
  }
  nodoActual = null;
});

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

function tarjeta(accion) {
  let art = document.getElementById("hallazgo-" + accion);
  if (!art) {
    art = document.createElement("article");
    art.className = "hallazgo";
    art.id = "hallazgo-" + accion;
    art.dataset.accion = accion;
  }
  return art;
}

// Coloca la tarjeta en el tablero. Si ya tenía un lugar, lo conserva (no salta).
function colocarEnTablero(art, brillo) {
  const pista = hallazgos.querySelector(".pista-inicial");
  if (pista) pista.remove();
  if (art._ancla && art._ancla.parentNode === hallazgos) {
    hallazgos.insertBefore(art, art._ancla);
  } else {
    hallazgos.appendChild(art);
  }
  art._ancla = null;
  const boton = document.querySelector('.acciones [data-accion="' + art.dataset.accion + '"]');
  if (boton) boton.classList.toggle("vista", !art.querySelector(".error"));
  document.getElementById("total-cartas").textContent = hallazgos.childElementCount;
  if (brillo) {
    art.style.setProperty("--brillo-color", colorDeAccion(art.dataset.accion));
    art.classList.remove("recien");
    void art.offsetWidth;
    art.classList.add("recien");
    art.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "instant" : "smooth", block: "nearest" });
    setTimeout(() => art.classList.remove("recien"), 1200);
  }
}

function abrirModal(art) {
  art._ancla = art.parentNode === hallazgos ? art.nextSibling : null;
  modalCuerpo.replaceChildren(art);
  nodoActual = art;
  modalMarco.showModal();
}

function pintar(accion, cuerpoHtml) {
  const art = tarjeta(accion);
  art.innerHTML = "<h3 id='titulo-resultado'>" + esc(TITULOS[accion] || accion) + "</h3>" + cuerpoHtml;
  modalMarco.style.setProperty("--marco-acento", colorDeAccion(accion));
  abrirModal(art);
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
    "<li>" + esc(x.texto) + " " + badge("v-" + x.valor, VALOR[x.valor] || x.valor) + "</li>"),
  "antecedentes": d => lista(d, a =>
    "<li>" + esc(a.texto) + " <span class='tipo tipo-" + esc(a.tipo) + "'>" +
    esc(TIPO_ANT[a.tipo] || a.tipo) + "</span></li>"),
  "examen": d => lista(d, e =>
    "<li>" + esc(e.texto) + " " + badge("e-" + e.estado, ESTADO[e.estado] || e.estado) + "</li>"),
  "pruebas": d => d.length
    ? "<ul class='lista-hallazgo'>" + d.map(p =>
        "<li><span>" + esc(p.texto) + "</span>" +
        "<button type='button' class='solicitar' data-prueba='" + esc(p.id) + "'>Solicitar</button>" +
        "<div class='resultado' id='res-" + esc(p.id) + "'></div></li>").join("") + "</ul>"
    : "<p class='vacio'>No hay pruebas disponibles.</p>",
  "linea-temporal": d => lista(d, t =>
    "<li><span class='dia'>Día " + (t.dia ?? "?") + "</span> " + esc(t.texto) + "</li>"),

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
  const clase = v.acierto ? "acierto" : "difiere";
  const titulo = v.acierto ? "✓ Tu diagnóstico coincide con el del sistema" : "✕ Tu diagnóstico difiere del sistema";
  return "<div class='veredicto " + clase + "'><p class='veredicto-titulo'>" + titulo + "</p>" +
    "<p>Tu diagnóstico: <strong>" + esc(v.diagnostico_usuario.texto) + "</strong></p>" +
    "<p>Diagnóstico del sistema: <strong>" + sis + "</strong></p></div>";
}

function fallo(accion, json) {
  pintar(accion, "<p class='error'>" + esc(json.error || "Error") + "</p>");
}

const rutas = {
  "paciente": "", "candidatas": "/candidatas", "antecedentes": "/antecedentes",
  "examen": "/examen", "pruebas": "/pruebas", "linea-temporal": "/linea-temporal",
  "probabilidades": "/probabilidades", "criterios": "/criterios",
  "exclusiones": "/exclusiones", "contradicciones": "/contradicciones",
  "pista": "/pista", "tratamiento": "/tratamiento", "explicacion": "/explicacion"
};

async function ejecutar(accion) {
  try {
    if (accion === "interrogar-paciente" || accion === "interrogar-familiar") {
      const emisor = accion === "interrogar-paciente" ? "paciente" : "familiar";
      const json = await pedir(base + "/interrogar", postJson({ emisor }));
      return json.ok ? pintar(accion, render.declaraciones(json.data)) : fallo(accion, json);
    }
    if (accion === "diagnostico") {
      const json = await pedir(base + "/candidatas");
      return json.ok ? pintar(accion, render.diagnostico(json.data)) : fallo(accion, json);
    }
    if (accion === "bitacora") {
      const json = await pedir(base + "/bitacora");
      return json.ok ? pintar(accion, render.bitacora(json.data)) : fallo(accion, json);
    }
    const json = await pedir(base + rutas[accion]);
    return json.ok ? pintar(accion, render[accion](json.data)) : fallo(accion, json);
  } catch (e) {
    fallo(accion, { error: "No se pudo contactar al servidor." });
  }
}

const estadoAccion = document.getElementById("estado-accion");
let cargandoAccion = false;
document.querySelectorAll(".acciones [data-accion]").forEach(boton =>
  boton.addEventListener("click", async () => {
    if (cargandoAccion || guardandoDiagnostico) return;
    cargandoAccion = true;
    estadoAccion.textContent = "Cargando resultado…";
    try {
      await ejecutar(boton.dataset.accion);
    } finally {
      cargandoAccion = false;
      estadoAccion.textContent = "";
    }
  }));

let guardandoDiagnostico = false;

// Delegación para botones generados dinámicamente (en la ventana o en el tablero).
document.addEventListener("click", async e => {
  const solicitar = e.target.closest(".solicitar");
  if (solicitar) {
    solicitar.disabled = true;
    const destino = document.getElementById("res-" + solicitar.dataset.prueba);
    try {
      const json = await pedir(base + "/pruebas", postJson({ prueba_id: solicitar.dataset.prueba }));
      destino.innerHTML = json.ok
        ? "<p class='texto-resultado'>" + esc(json.data.resultado) + "</p>"
        : "<p class='error'>" + esc(json.error) + "</p>";
      if (!json.ok) solicitar.disabled = false;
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
        destino.innerHTML = renderVeredicto(json.data);
        estadoConsulta.textContent = "diagnóstico emitido";
        const enlace = document.getElementById("enlace-informe");
        enlace.hidden = false;
        const abrirInforme = enlace.cloneNode(true);
        abrirInforme.removeAttribute("id");
        destino.appendChild(abrirInforme);
        abrirInforme.focus();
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
