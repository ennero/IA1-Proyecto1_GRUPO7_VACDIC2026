// El servidor comparte el mismo criterio al sugerir y al guardar. Las respuestas
// antiguas no deben reemplazar un título más reciente ni una elección manual.
function selectorPortada(form, caso) {
  const catalogo = [...OP.portadas];
  if (caso && Object.hasOwn(OP.originales, caso.caso_id)) {
    catalogo.unshift({ id: caso.caso_id, titulo: "Retrato original", src: OP.originales[caso.caso_id] });
  }
  const titulo = form.elements.titulo;
  const valor = el("input", { type: "hidden", name: "portada", value: "auto" });
  const imagen = el("img", { alt: "" });
  const nombre = el("span", { "aria-live": "polite" });
  const abrir = el("button", { type: "button", clase: "boton-admin", "aria-haspopup": "dialog" }, "Elegir portada");
  const automatico = el("button", { type: "button", clase: "boton-admin" }, "Sugerir por título");
  const opciones = el("div", { clase: "galeria" });
  const cerrar = el("button", { type: "button", clase: "boton-admin" }, "Cerrar");
  const dialogo = el("dialog", { clase: "album", "aria-label": "Ilustraciones del caso" },
    el("header", {}, el("h3", {}, "Portadas disponibles"), cerrar), opciones);
  const selector = el("div", { clase: "portada-editor" }, valor, imagen,
    el("div", {}, nombre, abrir, automatico), dialogo);
  form.querySelector(".admin-botones").before(selector);

  let actual, demora, revision = 0;
  function mostrar(id, manual) {
    actual = catalogo.find(p => p.id === id);
    valor.value = manual ? id : "auto";
    nombre.textContent = (manual ? "Portada · " : "Sugerencia · ") + actual.titulo;
    imagen.src = actual.src;
  }

  async function consultar(galeria = false) {
    clearTimeout(demora);
    const turno = ++revision;
    const params = new URLSearchParams({ titulo: titulo.value });
    if (caso) params.set("caso_id", caso.caso_id);
    const respuesta = await api("/api/admin/portadas?" + params);
    if (turno !== revision || !form.isConnected) return;
    if (valor.value === "auto" || respuesta.usadas.includes(valor.value)) mostrar(respuesta.id, false);
    if (!galeria) return;
    opciones.replaceChildren();
    // Presentar la selección arriba, incluso cuando sea una escena genérica.
    const grupo = Boolean(actual.generica);
    for (const generica of [grupo, !grupo]) {
      const libres = catalogo.filter(p => Boolean(p.generica) === generica && !respuesta.usadas.includes(p.id));
      if (!libres.length) continue;
      if (generica === grupo) libres.unshift(...libres.splice(libres.indexOf(actual), 1));
      opciones.append(el("h4", {}, generica ? "Escenas de investigación" : "Retratos y estudios"));
      for (const p of libres) {
        const boton = el("button", { type: "button", "data-id": p.id, "aria-pressed": String(actual.id === p.id) },
          el("img", { alt: "", src: p.src }), p.titulo);
        boton.onclick = () => {
          mostrar(p.id, true);
          dialogo.close();
        };
        opciones.append(boton);
      }
    }
    if (!dialogo.open) dialogo.showModal();
    dialogo.scrollTop = 0;
    opciones.querySelector('[aria-pressed="true"]').focus({ preventScroll: true });
  }

  function sugerir() {
    valor.value = "auto";
    intentar(() => consultar());
  }
  titulo.addEventListener("input", () => {
    if (valor.value !== "auto") return;
    ++revision;
    clearTimeout(demora);
    demora = setTimeout(sugerir, 160);
  });
  automatico.onclick = sugerir;
  abrir.onclick = () => intentar(() => consultar(true));
  cerrar.onclick = () => dialogo.close();
  form.addEventListener("reset", () => queueMicrotask(sugerir));
  form.addEventListener("actualizar-portadas", () => intentar(() => consultar()));
  if (caso) mostrar(caso.portada, true);
  else sugerir();
}
