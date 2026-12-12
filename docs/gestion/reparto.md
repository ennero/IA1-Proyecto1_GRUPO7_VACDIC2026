# Logic Detective: Diagnóstico y Farmacia — Guía de reparto del trabajo

**Proyecto 1 · Laboratorio de Inteligencia Artificial 1 · Escuela de Vacaciones Diciembre 2026**

Este documento define **qué** hace cada integrante y **cuándo** debe tenerlo listo, junto con las consideraciones y dependencias entre tareas. **No describe cómo implementar nada**: cada integrante generará su propio plan de implementación a partir del enunciado y de este documento.

> Regla de oro: si algo de este documento cambia (un nombre de predicado, un endpoint, una fecha), el cambio se acuerda en el grupo, se actualiza este archivo en el repositorio (`docs/gestion/reparto.md`) mediante un PR y se avisa a todos. Nadie cambia un contrato compartido por su cuenta.

---

## Índice

1. [Datos generales y fechas clave](#1-datos-generales-y-fechas-clave)
2. [Integrantes y roles](#2-integrantes-y-roles)
3. [Resumen de carga por integrante](#3-resumen-de-carga-por-integrante)
4. [Convenciones compartidas (punto de partida común)](#4-convenciones-compartidas-punto-de-partida-común)
5. [Tareas del Integrante 1 — Product Owner](#5-integrante-1--product-owner-capitán)
6. [Tareas del Integrante 2 — Ingeniero(a) de conocimiento](#6-integrante-2--ingenieroa-de-conocimiento)
7. [Tareas del Integrante 3 — Desarrollador(a) de aplicación](#7-integrante-3--desarrolladora-de-aplicación)
8. [Tareas del Integrante 4 — DevOps y calidad (QA)](#8-integrante-4--devops-y-calidad-qa)
9. [Tareas compartidas (los 4)](#9-tareas-compartidas-los-4)
10. [Alcance opcional (solo si el alcance obligatorio está cerrado)](#10-alcance-opcional)
11. [Calendario día a día](#11-calendario-día-a-día)
12. [Dependencias entre integrantes](#12-dependencias-entre-integrantes)
13. [Matriz de trazabilidad: requisito → tarea → responsable](#13-matriz-de-trazabilidad)
14. [Checklist final de entrega](#14-checklist-final-de-entrega)

---

## 1. Datos generales y fechas clave

| Concepto | Valor |
| :--- | :--- |
| Repositorio | `[IA1]Proyecto1_GRUPO#_VACDIC2026` (sustituir `#` por el número de grupo; ver consideración en T1.1) |
| Tutor en GitHub | `JorgeBa3` |
| Inicio del desarrollo | Martes 8 de diciembre de 2026 |
| Congelamiento de funcionalidades (*code freeze*) | Viernes 11 de diciembre, 23:59 |
| Entrega final (repositorio + UEDI) | Sábado 12 de diciembre de 2026 |
| Calificación (virtual) | Domingo 13 de diciembre de 2026 |
| Entrega en UEDI | **Individual**: cada integrante sube el proyecto por su cuenta |

**Significado de una "fecha de entrega" en este documento:** el PR de la tarea está **abierto a las 20:00** de ese día y **aprobado e integrado a `develop` antes de las 23:59**. Así quien revisa tiene margen y quien depende de esa tarea puede empezar a primera hora del día siguiente.

> Nota: el objetivo SMART del enunciado habla del 3 al 11 de diciembre y el cronograma del 3 al 12. Por eso todo el código queda congelado el 11 y el 12 se reserva para documentación, correcciones y entrega.

### Milestones del equipo (se crean en GitHub el 8 de diciembre)

| # | Nombre del milestone | Objetivo | Fecha límite |
| :---: | :--- | :--- | :---: |
| M1 | `M1 - Planificación y cimientos` | Repositorio, backlog, tablero, convenciones, contrato ejecutable de Prolog, esqueleto de la API, Docker y CI funcionando | 08/12/2026 |
| M2 | `M2 - Base de conocimiento` | Hechos de los 3 casos clínicos, conocimiento de enfermedades y catálogo de 15+ medicamentos; páginas de inicio y de investigación funcionando sobre hechos reales | 09/12/2026 |
| M3 | `M3 - Motor de inferencia` | Todas las reglas de inferencia en Prolog, pruebas automatizadas de Prolog y vistas de análisis conectadas | 10/12/2026 |
| M4 | `M4 - Integración, administración y despliegue` | Módulo administrativo, informe final, bitácora completa, suite de pruebas en verde y sistema desplegado en la nube | 11/12/2026 |
| M5 | `M5 - Documentación y entrega` | Manual de usuario, documentación técnica, diagramas, informe de participación, presentación y entrega | 12/12/2026 |

Un milestone está cumplido cuando **todos sus issues están cerrados** en su fecha. Al cierre de cada uno se toma una captura del tablero kanban (responsable: Integrante 1).

---

## 2. Integrantes y roles

| Integrante | Nombre | Rol | Responsabilidad principal |
| :---: | :--- | :--- | :--- |
| **I1** | _(completar)_ | **Product Owner (capitán)** | Visión del producto, backlog, milestones, tablero, coordinación, catálogo de medicamentos, módulo administrativo, manual de usuario, informe de participación y presentación |
| **I2** | _(completar)_ | **Ingeniero(a) de conocimiento** | Fuentes médicas, casos clínicos 1 y 2, conocimiento de enfermedades y **todas** las reglas de inferencia en Prolog, documentación de la base de conocimiento |
| **I3** | _(completar)_ | **Desarrollador(a) de aplicación** | API en Python, integración con PySwip, pantalla de inicio, módulo de consulta, bitácora, informe final del caso, diagrama de arquitectura |
| **I4** | _(completar)_ | **DevOps y calidad (QA)** | Docker y Compose, GitHub Actions, protección de rama, caso clínico 3, pruebas automatizadas, despliegue en la nube, guía de instalación |

Según el enunciado: **todos programan, todos revisan PRs de sus compañeros y todos deben poder explicar cualquier parte del sistema durante la calificación.**

---

## 3. Resumen de carga por integrante

Estimación aproximada en horas de trabajo efectivo entre el 8 y el 12 de diciembre (incluye revisiones de PR). Sirve para comprobar que la carga es equitativa.

| Integrante | Gestión y coordinación | Base de conocimiento (Prolog) | Aplicación (Python/web) | Infraestructura y pruebas | Documentación y entrega | **Total aprox.** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| I1 · Product Owner | 8 h | 6 h (catálogo de medicamentos) | 10 h (módulo administrativo) | — | 11 h | **≈ 35 h** |
| I2 · Conocimiento | — | 26 h | — | 3 h (corrección contra pruebas) | 6 h | **≈ 35 h** |
| I3 · Aplicación | — | — | 29 h | 1 h | 5 h | **≈ 35 h** |
| I4 · DevOps y QA | — | 5 h (caso clínico 3) | 1 h | 24 h | 5 h | **≈ 35 h** |

Las tareas que no pertenecen naturalmente a un rol (catálogo de medicamentos, caso clínico 3, módulo administrativo, diagramas, manual de usuario y secciones de la documentación técnica) se repartieron para que las cuatro cargas queden parejas.

---

## 4. Convenciones compartidas (punto de partida común)

Esta sección es el **contrato** del equipo. Todo lo que aquí aparece debe estar publicado en el repositorio el 8 de diciembre (T1.3) y es la referencia que todos usan en fases posteriores.

### 4.1 GitHub

| Elemento | Convención |
| :--- | :--- |
| Ramas principales | `main`: versión estable y entregable; solo recibe el merge final `develop → main` (release `v1.0`, 12/12) y el despliegue en la nube sale de ella. `develop`: **rama por defecto** del repositorio e integración diaria del equipo. Ambas protegidas (sin push directo) |
| Ramas de trabajo | Se crean **desde `develop`** y su PR va **hacia `develop`**: `feature/<n-issue>-<descripcion-corta>`, `fix/<n-issue>-<descripcion>`, `docs/<n-issue>-<descripcion>`, `devops/<n-issue>-<descripcion>`. Ejemplo: `feature/14-reglas-exclusion` |
| Flujo de ramas | `feature/*` → PR → `develop` → (al cerrar el alcance) PR `develop` → `main` → tag `v1.0`. Antes de abrir un PR, actualizar la rama con lo último de `develop` |
| Commits | Descriptivos, en español, con prefijo: `feat:`, `fix:`, `docs:`, `test:`, `ci:`, `refactor:`, `chore:`. Ejemplo: `feat(prolog): agrega regla de descarte por criterio de exclusión` |
| Identidad de commits | Cada integrante hace commits **con su propia cuenta** y con el correo de Git configurado igual al de su cuenta de GitHub; si no, los commits no se le atribuyen y afecta el informe de participación |
| Etiquetas (labels) | `prolog`, `python`, `devops`, `docs`, `bug` (obligatorias). Opcionales: `prioridad-alta`, `prioridad-media`, `prioridad-baja`, `opcional` |
| Issues | Redactados como historia de usuario: *"Como [usuario], quiero [acción] para [beneficio]"*, con **criterios de aceptación**, **responsable asignado**, **etiqueta** y **milestone** |
| Tablero (GitHub Projects) | Columnas exactas: `Backlog`, `Por hacer`, `En progreso`, `En revisión`, `Hecho` |
| Movimiento en el tablero | Al empezar un issue → `En progreso`; al abrir el PR → `En revisión`; al integrarse el PR → `Hecho` (automático al cerrarse el issue) |
| Pull requests | Uno por issue (o pocos issues muy relacionados), con destino `develop`. La descripción incluye `Closes #N`. Ningún issue se cierra a mano. `Closes #N` cierra el issue al integrar porque `develop` es la rama por defecto: no cambiarla |
| Revisión cruzada | Al menos **1 aprobación de un integrante distinto del autor**. Tiempo máximo de respuesta a una solicitud de revisión: **3 horas** en horario de trabajo |
| Revisor principal asignado | PRs de I1 → revisa **I2** · PRs de I2 → revisa **I4** · PRs de I3 → revisa **I1** · PRs de I4 → revisa **I3**. Si el revisor principal no responde en 3 h, revisa cualquier otro |
| Requisitos para integrar | En `develop` y en `main`: PR + 1 aprobación de otro integrante + flujo de GitHub Actions en verde |

### 4.2 Estructura de carpetas del repositorio

Cada integrante crea y mantiene únicamente las carpetas que le corresponden.

```
/
├── prolog/
│   ├── main.pl                     # Punto de carga único (I2)
│   ├── hechos/
│   │   ├── enfermedades.pl         # Conocimiento médico general (I2)
│   │   ├── caso_fiebre.pl          # Caso 1 (I2)
│   │   ├── caso_digestivo.pl       # Caso 2 (I2)
│   │   ├── caso_respiratorio.pl    # Caso 3 (I4)
│   │   └── medicamentos.pl         # Catálogo (I1)
│   └── reglas/
│       ├── diagnostico.pl          # Compatibilidad, criterios, descarte, probabilidad (I2)
│       ├── contradicciones.pl      # Contradicciones y síntomas de alarma (I2)
│       ├── tratamiento.pl          # Medicamentos indicados, descartados y alternativas (I2)
│       ├── explicacion.pl          # Reglas activadas, explicación y pistas (I2)
│       └── utilidades.pl           # Predicados auxiliares de listas y recursividad (I2)
├── app/                            # API, integración PySwip, vistas web (I3; módulo admin: I1)
├── data/                           # Archivos de trabajo locales; persistencia de la aplicación en PostgreSQL
├── tests/
│   ├── prolog/                     # Pruebas de la base de conocimiento (I4)
│   └── python/                     # Pruebas de la API (I4)
├── docs/
│   ├── reparto.md                  # Este documento
│   ├── convenciones.md             # Sección 4 de este documento
│   ├── manual_usuario.md
│   ├── documentacion_tecnica.md
│   ├── diagramas/
│   └── kanban/                     # Capturas del tablero por milestone
├── Dockerfile                      # I4
├── docker-compose.yml              # I4
├── .github/workflows/              # I4
├── .github/pull_request_template.md# I1
└── README.md                       # I1 (consolida), I4 (sección de instalación y URL pública)
```

### 4.3 Versiones y entorno

| Elemento | Acuerdo |
| :--- | :--- |
| Python | 3.11 |
| SWI-Prolog | 9.x (la misma versión en local, en Docker y en CI) |
| PySwip | Versión fijada en `requirements.txt`, compatible con SWI-Prolog 9.x |
| Framework web | Flask con plantillas Jinja2 (la interfaz se sirve desde Python, en un solo servicio) |
| Puerto interno de la aplicación | `5000` (Heroku indica el puerto con `PORT`) |
| Servicio en Docker Compose | Servicios `app` y `db`. PostgreSQL 18 usa un volumen Docker |
| Endpoint de salud | `GET /health` → `{"status": "ok"}` (lo usan CI y el despliegue) |
| Concurrencia | PySwip **no es seguro con varios hilos**: la aplicación corre con un solo proceso y un solo hilo, o serializa las llamadas a Prolog. I3 e I4 deben respetarlo |
| Codificación | UTF-8 en todos los archivos. Los archivos `.pl` declaran `:- encoding(utf8).` |
| Aviso académico | Visible en la pantalla de inicio y en el manual: *"Sistema con fines exclusivamente académicos; no sustituye el criterio de un profesional de la salud y no debe usarse con pacientes reales."* |

### 4.4 Contrato de la base de conocimiento (Prolog)

**Reglas de nombres**

* Identificadores en `snake_case`, minúsculas, **sin tildes ni ñ**: `dolor_retroocular`, `prueba_ns1`, `caso_fiebre`.
* Textos visibles para el usuario como átomos entre comillas simples, en español y con tildes: `'Dolor detrás de los ojos'`.
* Todo identificador que se muestre en la interfaz tiene su texto legible con `texto(Id, 'Texto')`.
* Los hechos de casos y del catálogo se declaran `dynamic` y `discontiguous`, para que el módulo administrativo pueda modificarlos.
* Identificadores de los casos: `caso_fiebre`, `caso_digestivo`, `caso_respiratorio`.

**Hechos de cada caso** (archivos `caso_*.pl`)

| Predicado | Significado | Valores permitidos |
| :--- | :--- | :--- |
| `caso(CasoId, Titulo, MotivoConsulta, Dificultad)` | Datos generales del caso | `Dificultad`: `basico`, `intermedio`, `avanzado` |
| `paciente(CasoId, Nombre, Edad, PesoKg, Sexo, Embarazo)` | Datos completos del paciente | `Sexo`: `f`, `m` · `Embarazo`: `si`, `no`, `no_aplica` |
| `alergia(CasoId, Sustancia)` | Alergias | Principio activo o familia (`aine`, `penicilinas`…) |
| `enfermedad_cronica(CasoId, Enfermedad)` | Enfermedades crónicas | Átomo |
| `tratamiento_actual(CasoId, PrincipioActivo)` | Medicamentos que ya toma | Átomo de principio activo |
| `candidata(CasoId, Enfermedad)` | Enfermedades candidatas | Mínimo 4 por caso |
| `evidencia(CasoId, EvidenciaId, Tipo, Estado)` | Síntomas, signos y resultados de pruebas | `Tipo`: `sintoma`, `signo`, `prueba` · `Estado`: `presente`, `ausente`. Mínimo 10 por caso |
| `resultado_prueba(CasoId, PruebaId, 'Texto del resultado')` | Texto que se muestra al solicitar una prueba | Una por cada evidencia de tipo `prueba` |
| `inicio_evidencia(CasoId, EvidenciaId, Dia)` | Línea temporal | `Dia`: entero, 1 = primer día de síntomas |
| `dias_evolucion(CasoId, Dias)` | Días transcurridos desde el inicio | Entero |
| `antecedente(CasoId, AntecedenteId, Tipo)` | Antecedentes y factores de riesgo | `Tipo`: `viaje`, `exposicion`, `alimento`, `contacto`, `cronico`, `otro`. Mínimo 5 por caso |
| `declaracion(CasoId, DeclId, Emisor, Sobre, Valor)` | Lo que dice el paciente o un familiar | `Emisor`: `paciente`, `familiar` · `Sobre`: un `EvidenciaId` o `AntecedenteId` · `Valor`: `si`, `no`. Mínimo 5 por caso |

**Conocimiento médico general** (`enfermedades.pl`)

| Predicado | Significado |
| :--- | :--- |
| `enfermedad(Enfermedad, NombreLegible)` | Las 12 enfermedades de los 3 casos |
| `sintoma_cardinal(Enfermedad, EvidenciaId)` | Síntomas cardinales |
| `evidencia_relacionada(Enfermedad, EvidenciaId)` | Evidencias que apoyan la enfermedad |
| `criterio_minimo(Enfermedad, ListaEvidencias, MinimoCoincidencias)` | Criterio mínimo de diagnóstico |
| `factor_riesgo(Enfermedad, AntecedenteId)` | Factores de riesgo |
| `evolucion(Enfermedad, DiaMin, DiaMax)` | Evolución temporal típica |
| `exclusion(Enfermedad, EvidenciaId, Estado)` | Hallazgo que descarta la enfermedad |
| `complicacion(Enfermedad, Complicacion)` | Enfermedades asociadas o complicaciones |
| `sintoma_alarma(EvidenciaId)` | Signos que obligan a referir a un médico |
| `regla(ReglaId, 'Descripción')` | Catálogo de reglas para la explicación (`r01`, `r02`…) |
| `texto(Id, 'Texto legible')` | Texto en español de cualquier identificador |

**Catálogo de medicamentos** (`medicamentos.pl`)

| Predicado | Significado |
| :--- | :--- |
| `medicamento(MedId, Nombre, PrincipioActivo, Familia)` | Mínimo 15 medicamentos |
| `indicacion(MedId, Enfermedad)` | Para qué enfermedad está indicado |
| `contraindicacion(MedId, Condicion)` | `Condicion`: una enfermedad (p. ej. `dengue`), una enfermedad crónica o `embarazo` |
| `interaccion(MedId, PrincipioActivo)` | Interacción con un principio activo que el paciente ya toma |
| `edad_minima(MedId, Anios)` | Edad mínima de uso |
| `dosis_referencia(MedId, 'Texto de la dosis')` | Dosis de referencia que se muestra al usuario |
| `dosis_mg_kg(MedId, MgPorKg, MaxMgDia)` | Solo si se implementa el cálculo de dosis (opcional) |

**Predicados inferidos que consume Python** (responsable: I2; consumidores: I3, I4). Deben devolver solo átomos, números, textos o listas de ellos (sin términos compuestos), para que la integración con PySwip sea directa.

| # | Predicado | Qué infiere |
| :---: | :--- | :--- |
| 1 | `compatible_por_sintomas(CasoId, Enfermedad)` | Compatibles con los síntomas presentes |
| 2 | `compatible_por_antecedentes(CasoId, Enfermedad)` | Compatibles con antecedentes y factores de riesgo |
| 3 | `compatible_por_evolucion(CasoId, Enfermedad)` | Compatibles con la evolución temporal |
| 4 | `cumple_criterios_minimos(CasoId, Enfermedad)` | Cumplen los criterios mínimos |
| 5 | `diagnostico_descartado(CasoId, Enfermedad, EvidenciaId)` | Descartados por un criterio de exclusión y por qué evidencia |
| 6 | `no_descartable(CasoId, Enfermedad)` | Diagnósticos que no pueden descartarse |
| 7 | `contradiccion_declaraciones(CasoId, DeclId1, DeclId2)` | Declaraciones que se contradicen entre sí |
| 8 | `contradiccion_evidencia(CasoId, DeclId, EvidenciaId)` | Declaración que contradice una evidencia clínica |
| 9 | `alarma(CasoId, EvidenciaId)` y `requiere_referencia(CasoId)` | Síntomas de alarma y necesidad de referir |
| 10 | `evidencias_de(CasoId, Enfermedad, ListaEvidencias)` | Evidencias relacionadas con cada enfermedad |
| 11 | `complicacion_posible(CasoId, Enfermedad, Complicacion)` | Enfermedades asociadas o complicaciones |
| 12 | `probabilidad(CasoId, Enfermedad, Nivel, Puntaje)` | `Nivel`: `alta`, `media`, `baja`, `descartada` |
| 13 | `diagnostico_mas_probable(CasoId, Enfermedad)` | Diagnóstico final del sistema |
| 14 | `medicamento_indicado(CasoId, MedId)` | Indicados para el diagnóstico más probable |
| 15 | `medicamento_descartado(CasoId, MedId, Motivo, Detalle)` y `alternativa(CasoId, MedIdDescartado, MedIdAlternativo)` | `Motivo`: `alergia`, `contraindicacion`, `edad`, `embarazo`, `interaccion` · alternativa con otro principio activo |
| 16 | `explicacion(CasoId, Conclusion, ListaReglaIds)` | Reglas activadas para el diagnóstico y la recomendación |
| — | `tratamiento_recomendado(CasoId, ListaMedIds)` | Lista de medicamentos seguros; lista vacía + `requiere_referencia` = referir a un médico |
| — | `linea_temporal(CasoId, ListaOrdenada)` | Evidencias ordenadas por día de inicio |
| — | `pista(CasoId, 'Texto de la pista')` | Pista para el usuario |
| — | `listar_base(Tipo, Lista)` | Exporta los hechos cargados para la vista "Base de conocimiento" del módulo administrativo |

**Acuerdo de razonamiento:** Prolog razona siempre sobre el caso completo; es la interfaz la que decide qué mostrar según las acciones de investigación que el usuario ya realizó.

### 4.5 Contrato de la API (Python)

Todas las respuestas tienen la forma `{"ok": true, "data": ...}` o `{"ok": false, "error": "mensaje"}`. Los identificadores coinciden con los átomos de Prolog.

**Módulo de consulta** (responsable: I3)

| Método y ruta | Acción del enunciado |
| :--- | :--- |
| `GET /api/casos` | Casos disponibles (con dificultad) |
| `POST /api/consultas` `{caso_id}` | Iniciar una consulta; devuelve `consulta_id` |
| `GET /api/consultas` | Estado de los casos iniciados o completados (pantalla de inicio) |
| `GET /api/consultas/{id}` | Motivo de consulta y datos del paciente |
| `GET /api/consultas/{id}/candidatas` | Lista de enfermedades candidatas |
| `POST /api/consultas/{id}/interrogar` `{emisor}` | Interrogar al paciente o a un familiar |
| `GET /api/consultas/{id}/antecedentes` | Antecedentes y factores de riesgo |
| `GET /api/consultas/{id}/examen` | Síntomas y signos |
| `GET /api/consultas/{id}/pruebas` · `POST .../pruebas` `{prueba_id}` | Pruebas disponibles · solicitar una prueba y ver su resultado |
| `GET /api/consultas/{id}/criterios` | Criterios que cumple cada enfermedad |
| `GET /api/consultas/{id}/exclusiones` | Criterios de exclusión |
| `GET /api/consultas/{id}/linea-temporal` | Línea temporal de los síntomas |
| `GET /api/consultas/{id}/contradicciones` | Contradicciones detectadas |
| `GET /api/consultas/{id}/pista` | Pista del sistema |
| `GET /api/consultas/{id}/probabilidades` | Nivel de probabilidad de cada diagnóstico |
| `POST /api/consultas/{id}/diagnostico` `{enfermedad}` | Emitir el diagnóstico final (marca la consulta como completada) |
| `GET /api/consultas/{id}/tratamiento` | Tratamiento recomendado y medicamentos descartados |
| `GET /api/consultas/{id}/explicacion` | Explicación lógica |
| `GET /api/consultas/{id}/bitacora` | Bitácora de la consulta |
| `GET /api/consultas/{id}/informe` | Informe final del caso |

**Módulo administrativo** (responsable: I1)

| Método y ruta | Acción del enunciado |
| :--- | :--- |
| `GET/POST /api/admin/casos` · `GET/PUT/DELETE /api/admin/casos/{caso_id}` | Crear y editar casos clínicos |
| `GET/POST/PUT/DELETE /api/admin/casos/{caso_id}/{paciente\|candidatas\|evidencias\|antecedentes\|declaraciones}` | Registrar paciente, enfermedades, síntomas, pruebas, antecedentes y declaraciones |
| `GET/POST /api/admin/medicamentos` · `GET/PUT/DELETE /api/admin/medicamentos/{med_id}` | Administrar medicamentos (principio activo, indicaciones, contraindicaciones, interacciones, dosis) |
| `GET /api/admin/base-conocimiento` | Visualizar la base de conocimiento cargada en Prolog |

**Rutas de la interfaz web**

| Ruta | Pantalla | Responsable |
| :--- | :--- | :---: |
| `/` | Inicio | I3 |
| `/consulta/<consulta_id>` | Módulo de consulta | I3 |
| `/consulta/<consulta_id>/informe` | Informe final del caso | I3 |
| `/admin`, `/admin/casos`, `/admin/medicamentos`, `/admin/base-conocimiento` | Módulo administrativo | I1 |

**Persistencia.** Compose prepara PostgreSQL con un volumen local. En producción se usará Heroku Postgres. Queda pendiente que Flask use `DATABASE_URL` para guardar consultas, bitácoras y cambios del módulo administrativo. La integración se valida con las migraciones y una prueba de reinicio que confirme que Prolog vuelve a usar los hechos guardados.

**Bitácora:** cada acción del usuario genera un registro con `fecha_hora`, `consulta_id`, `accion` (mismo nombre que el endpoint: `interrogar`, `solicitar_prueba`, `pista`…) y `detalle`.

---

## 5. Integrante 1 — Product Owner (capitán)

| ID | Tarea (qué) | Entrega | Milestone | Etiqueta |
| :--- | :--- | :---: | :---: | :---: |
| T1.1 | Crear el repositorio, invitar a los 3 integrantes y al tutor, configurar etiquetas | **08/12, antes de las 11:00** | M1 | `devops` |
| T1.2 | Crear los 5 milestones, el tablero kanban y el backlog completo de issues | 08/12 | M1 | `docs` |
| T1.3 | Publicar en el repo las convenciones (este documento en `docs/gestion/reparto.md`, la sección 4 en `docs/tecnica/convenciones.md`), la plantilla de PR y el README inicial con visión del producto | 08/12 | M1 | `docs` |
| T1.4 | Investigar y redactar el catálogo de al menos 15 medicamentos con sus fuentes, y modelarlo en `prolog/hechos/medicamentos.pl` | 09/12 | M2 | `prolog` |
| T1.5 | Diagrama de flujo del sistema (v1 de diseño; versión final al cierre) | v1: 09/12 · final: 12/12 | M2 / M5 | `docs` |
| T1.6 | Módulo administrativo completo: endpoints `/api/admin/*` y pantallas `/admin/*` | 11/12 | M4 | `python` |
| T1.7 | Captura del tablero kanban al cierre de cada milestone | 08, 09, 10, 11 y 12/12 | Todos | `docs` |
| T1.8 | Manual de usuario: secciones de Inicio y Módulo administrativo, más consolidación del documento completo | 12/12 | M5 | `docs` |
| T1.9 | Documentación técnica: introducción (sistemas expertos y MYCIN), roles del equipo, evolución del kanban por milestone, fuentes de los medicamentos y consolidación del documento | 12/12 | M5 | `docs` |
| T1.10 | Informe de distribución del trabajo y porcentaje de participación | 12/12 | M5 | `docs` |
| T1.11 | Presentación del producto (máximo 5 minutos) con guion de demostración | 12/12 (se presenta el 13/12) | M5 | `docs` |
| T1.12 | Seguimiento diario, verificación de entregables, versión final `v1.0` y aviso de entrega en UEDI | Continuo; cierre 12/12 | Todos | `docs` |

### Consideraciones por tarea

**T1.1 Repositorio**
* GitHub solo admite letras, números, `-`, `_` y `.` en el nombre del repositorio: los corchetes y el `#` serán reemplazados. Confirmar con el tutor el nombre aceptado y usar el número real del grupo.
* Si el repositorio es **privado**, la protección de rama solo está disponible con GitHub Pro/Team (gratis para estudiantes con GitHub Education). Si el propietario no la tiene, el repositorio debe ser público o transferirse a quien sí la tenga. Resolverlo antes de que I4 haga T4.3.
* Dar a I4 permisos de administrador (necesarios para protección de rama y secretos de Actions).
* Agregar al tutor `JorgeBa3` como colaborador.

**T1.2 Backlog, milestones y tablero**
* El backlog debe existir desde el primer día: crear **un issue por cada tarea** de las secciones 5 a 10 de este documento, con su ID (`T2.6`, etc.) en el título.
* Cada issue: historia de usuario, criterios de aceptación, responsable, etiqueta y milestone según las tablas de este documento.
* Usar exactamente los nombres de milestone y columnas de la sección 1 y 4.1.
* Prioridad: lo que desbloquea a otros (T2.1, T3.1, T4.1) va primero.

**T1.3 Convenciones**
* La plantilla de PR debe incluir: `Closes #`, resumen del cambio, cómo se probó y casilla "pasa el CI".
* El README inicial incluye: visión del producto, a qué usuario va dirigido (estudiantes de medicina/farmacia y docentes que practican diagnóstico diferencial), integrantes, roles y aviso académico.

**T1.4 Catálogo de medicamentos**
* Respetar exactamente los predicados de la sección 4.4.
* Cubrir **las 12 enfermedades candidatas** con al menos un medicamento indicado cada una.
* Incluir obligatoriamente casos que el motor debe descartar: un AINE (ibuprofeno) contraindicado en `dengue`; al menos uno con `edad_minima`; al menos uno no apto en embarazo; al menos una `interaccion` con el `tratamiento_actual` del caso 3; al menos una familia que coincida con la `alergia` del caso 3; y una alternativa con otro principio activo para cada descarte.
* Antes de escribir, acordar con I2 (casos 1 y 2) e I4 (caso 3) los átomos de enfermedades, alergias, enfermedades crónicas y tratamientos actuales, para que coincidan.
* Registrar las fuentes médicas de cada medicamento (se usan en T1.9).

**T1.5 Diagrama de flujo**
* Debe mostrar el recorrido del usuario (inicio → seleccionar caso → acciones de investigación → diagnóstico → tratamiento → informe) y cómo cada acción consulta el motor de inferencia.
* Guardarlo en `docs/tecnica/diagramas/` en formato imagen y, si es posible, editable.

**T1.6 Módulo administrativo**
* Se apoya en el esqueleto de API y en el servicio PySwip de I3 (T3.1); no crear una segunda conexión a Prolog.
* Debe cubrir: crear/editar casos; registrar paciente, enfermedades, síntomas, pruebas, antecedentes y declaraciones; administrar medicamentos con principio activo, indicaciones, contraindicaciones, interacciones y dosis; y visualizar la base de conocimiento (usa `listar_base/2` de I2).
* Los cambios deben reflejarse en los hechos de Prolog y sobrevivir a un reinicio (ver persistencia en 4.5).
* Avisar a I4 de los endpoints terminados para que agregue sus pruebas.

**T1.7 Capturas del kanban**
* Tomarlas al cierre de cada milestone (noche del día del milestone), guardarlas en `docs/gestion/kanban/` como `M1_08-12.png`, `M2_09-12.png`, etc.

**T1.8 Manual de usuario**
* Incluye capturas de pantalla, pasos detallados y resolución de problemas comunes. Recibe la sección del módulo de consulta de I3 (T3.8) y la de problemas comunes de I4 (T4.9).
* Las capturas se toman del sistema desplegado en la nube (T4.7), no de una versión local.

**T1.9 Documentación técnica**
* Recibe las secciones de I2 (T2.8), I3 (T3.7) e I4 (T4.8) a más tardar el 12/12 a las 12:00.
* Debe contener todo lo que pide la sección 3.3: guías de instalación, diagramas y arquitectura, roles, evolución del kanban, hechos y reglas, fuentes médicas.

**T1.10 Informe de participación**
* Porcentajes que suman 100 %, respaldados con issues, PRs, revisiones y commits de cada integrante, y con el registro de reuniones diarias (sección 9).
* Comunicar al tutor cualquier incumplimiento en cuanto ocurra, no solo al final.

**T1.11 Presentación**
* Máximo 5 minutos: problema, usuario, propuesta de valor, por qué es mejor que la alternativa y demostración en vivo sobre la URL pública.
* Ensayarla en la sesión de transferencia de conocimiento del 12/12.

**T1.12 Seguimiento y entrega**
* Revisar el tablero cada mañana; si una tarea que desbloquea a otro se retrasa, reasignar apoyo ese mismo día.
* Verificar la sección 14 antes de crear la versión `v1.0`.

---

## 6. Integrante 2 — Ingeniero(a) de conocimiento

| ID | Tarea (qué) | Entrega | Milestone | Etiqueta |
| :--- | :--- | :---: | :---: | :---: |
| T2.1 | **Contrato ejecutable de Prolog**: `main.pl` y todos los archivos de reglas con los predicados de la sección 4.4 devolviendo datos de ejemplo fijos | **08/12** | M1 | `prolog` |
| T2.2 | Investigación de fuentes médicas de las 12 enfermedades (síntomas, criterios, exclusiones, evolución, complicaciones, signos de alarma) | 08/12 | M1 | `docs` |
| T2.3 | Conocimiento médico general en `enfermedades.pl` (las 12 enfermedades, criterios, exclusiones, evolución, complicaciones, alarmas, catálogo de reglas, textos) | 09/12 | M2 | `prolog` |
| T2.4 | Caso clínico 1 — Fiebre y dolor de cuerpo (`caso_fiebre.pl`) | 09/12 | M2 | `prolog` |
| T2.5 | Caso clínico 2 — Malestar digestivo (`caso_digestivo.pl`) | 09/12 | M2 | `prolog` |
| T2.6 | Reglas de diagnóstico: inferencias 1 a 6 y 10 a 13 de la sección 4.4, más `linea_temporal` | 10/12 | M3 | `prolog` |
| T2.7 | Reglas de contradicciones, alarma, tratamiento, explicación y pistas: inferencias 7, 8, 9, 14, 15 y 16, más `tratamiento_recomendado`, `pista` y `listar_base` | 10/12 | M3 | `prolog` |
| T2.8 | Documentación de la base de conocimiento para la documentación técnica: explicación de hechos y reglas, tabla de conceptos de Prolog, reglas activadas por caso y fuentes médicas | 11/12 | M4 | `docs` |
| T2.9 | Corrección de reglas según los resultados de las pruebas de I4 | 11/12 | M4 | `bug` |

### Consideraciones por tarea

**T2.1 Contrato ejecutable** (es lo que permite que I3 e I4 trabajen sin esperar)
* Todos los predicados inferidos de la sección 4.4 deben existir con su aridad exacta y responder con algún dato de ejemplo, aunque todavía no razonen.
* `main.pl` carga todos los archivos de `hechos/` y `reglas/`, incluido `caso_respiratorio.pl` (I4) y `medicamentos.pl` (I1) aunque estén vacíos al inicio.
* Desde que se integra, **la firma de los predicados no cambia** sin acuerdo del grupo.

**T2.2 Fuentes médicas**
* Registrar cada fuente (nombre, enlace, fecha de consulta); van en T2.8.
* Si el grupo decide sustituir algún caso propuesto, el capitán debe obtener antes la autorización del tutor.

**T2.3, T2.4, T2.5 Hechos**
* Mínimos por caso: 4 candidatas, 10 evidencias (síntomas, signos y pruebas), 5 antecedentes o factores de riesgo, 5 declaraciones.
* Paciente con datos completos: edad, peso, embarazo, alergias, enfermedades crónicas y medicamentos que ya toma.
* Incluir a propósito: al menos una declaración que contradiga otra y al menos una que contradiga una evidencia en cada caso; al menos un síntoma de alarma en algún caso.
* Caso 1: el diseño debe permitir descartar (o no) el dengue antes de recomendar un AINE.
* Caso 2: debe apoyarse en tiempo de evolución, alimentos consumidos y resultados de laboratorio.
* Compartir con I1 e I4, el 08/12, la lista de átomos de enfermedades, evidencias y antecedentes para que el catálogo y el caso 3 usen los mismos nombres.
* Entregar a I4 el 09/12 el **resultado esperado** de cada caso (diagnóstico más probable, descartados, contradicciones, medicamentos recomendados y descartados) para que escriba las pruebas.

**T2.6 y T2.7 Reglas**
* Toda deducción vive en Prolog; Python solo consulta.
* La base de conocimiento debe demostrar de forma identificable: hechos, reglas, consultas, variables, predicados, **listas, recursividad, unificación, negación y cortes**. Cada concepto debe aparecer al menos en una regla que se pueda señalar en la calificación.
* Cada caso debe activar **al menos 10 reglas de inferencia**.
* Cada regla tiene un `ReglaId` en `regla/2`, que es lo que devuelve `explicacion/3`.
* Siempre debe recomendarse al menos un medicamento seguro, o indicarse que el paciente debe ser referido a un médico.
* Medicamentos descartados: por alergia, contraindicación, edad, embarazo o interacción, con alternativa de otro principio activo cuando exista.
* Usa el catálogo de I1 (T1.4) y el caso 3 de I4 (T4.4), ambos listos el 09/12.

**T2.8 Documentación**
* Tabla "concepto de Prolog → predicado y archivo donde se demuestra".
* Tabla "caso → reglas activadas (mínimo 10)".
* Entregar a I1 a más tardar el 12/12 a las 12:00 (idealmente el 11/12).

**T2.9 Correcciones**
* Meta: 100 % de las pruebas de I4 en verde; el mínimo del enunciado es 80 % de consultas correctas.

---

## 7. Integrante 3 — Desarrollador(a) de aplicación

| ID | Tarea (qué) | Entrega | Milestone | Etiqueta |
| :--- | :--- | :---: | :---: | :---: |
| T3.1 | Esqueleto de la aplicación Flask, servicio único de conexión a Prolog con PySwip, `GET /health`, plantilla base y `requirements.txt` | **08/12** | M1 | `python` |
| T3.2 | Pantalla de inicio: nombre y descripción, propósito, casos disponibles (con dificultad), iniciar consulta, acceso al módulo administrativo, estado de casos iniciados/completados y aviso académico | 09/12 | M2 | `python` |
| T3.3 | Módulo de consulta, parte de investigación: seleccionar caso, motivo y datos del paciente, candidatas, interrogar, antecedentes, examen, pruebas y línea temporal (descubrimiento progresivo) | 09/12 | M2 | `python` |
| T3.4 | Módulo de consulta, parte de análisis: criterios, exclusiones, contradicciones, pista, probabilidades, diagnóstico final, tratamiento y medicamentos descartados, explicación lógica | 10/12 | M3 | `python` |
| T3.5 | Bitácora de consulta (registro de cada acción y su vista) | 10/12 | M3 | `python` |
| T3.6 | Informe final del caso (diagnóstico, tratamiento, medicamentos descartados, reglas activadas, diagnóstico del usuario vs. del sistema) | 11/12 | M4 | `python` |
| T3.7 | Documentación técnica: diagrama de arquitectura, descripción de componentes y de la API | 11/12 | M4 | `docs` |
| T3.8 | Manual de usuario: sección del módulo de consulta con capturas | 12/12, 12:00 | M5 | `docs` |

### Consideraciones por tarea

**T3.1 Esqueleto**
* Es lo que necesita I1 para el módulo administrativo e I4 para Docker y CI: debe integrarse el 08/12.
* Un único punto de acceso a Prolog que cargue `prolog/main.pl`; I1 lo reutiliza.
* Respetar la sección 4.3 (Flask, puerto 5000, un solo hilo para PySwip, `/health`).
* Convertir lo que devuelve PySwip a tipos de Python simples (texto, números, listas) antes de responder en JSON.

**T3.2 y T3.3**
* Se construyen sobre los hechos del contrato (4.4); con el contrato ejecutable de I2 se puede avanzar antes de tener los casos reales.
* El usuario no recibe toda la información al inicio: cada elemento se revela solo tras la acción de investigación correspondiente.
* Cada acción llama a la bitácora (T3.5) usando los nombres de acción de 4.5.
* Mostrar siempre los textos legibles (`texto/2`), nunca los átomos.

**T3.4 Análisis**
* Ninguna conclusión se calcula en Python: todo viene de los predicados inferidos de I2.
* Las reglas reales llegan el 10/12; mientras tanto se trabaja contra el contrato ejecutable.
* Si el motor indica `requiere_referencia`, la interfaz lo muestra claramente junto al tratamiento.

**T3.5 Bitácora**
* Persistir en PostgreSQL mediante `DATABASE_URL`. Formato de registro de la sección 4.5.

**T3.6 Informe final**
* Debe incluir como mínimo: diagnóstico, tratamiento y medicamentos descartados (requisito obligatorio), más la explicación de reglas activadas.
* Si se hace la exportación a PDF (opcional), parte de este informe.

**T3.7 Documentación técnica**
* Diagrama de componentes: interfaz web → API Flask → PySwip → motor Prolog, y persistencia en PostgreSQL.
* Entregar a I1 a más tardar el 12/12 a las 12:00.

**T3.8 Manual de usuario**
* Capturas tomadas del sistema desplegado (T4.7), paso a paso de una consulta completa.

---

## 8. Integrante 4 — DevOps y calidad (QA)

| ID | Tarea (qué) | Entrega | Milestone | Etiqueta |
| :--- | :--- | :---: | :---: | :---: |
| T4.1 | `Dockerfile` y `docker-compose.yml` funcionales (Python + SWI-Prolog + PySwip), con PostgreSQL y volumen local | **08/12** | M1 | `devops` |
| T4.2 | Flujo de GitHub Actions: construcción y ejecución de pruebas de Prolog y de Python en cada PR | **08/12** | M1 | `devops` |
| T4.3 | Reglas de protección de `develop` y `main`: PR obligatorio, 1 aprobación de otro integrante y CI en verde | 08/12 | M1 | `devops` |
| T4.4 | Caso clínico 3 — Problema respiratorio (`caso_respiratorio.pl`) | 09/12 | M2 | `prolog` |
| T4.5 | Pruebas automatizadas de la base de conocimiento: mínimo 10 casos de prueba que cubran los 3 casos y las 16 inferencias | 10/12 | M3 | `prolog` |
| T4.6 | Pruebas automatizadas de la API (consulta y administración) | 11/12 | M4 | `python` |
| T4.7 | Heroku Cedar, despliegue Docker del sistema y paso de CD (despliegue automático al integrar en `main`, es decir, en cada merge `develop → main`) | 11/12 | M4 | `devops` |
| T4.8 | Documentación técnica: guía de instalación (local y en la nube), diagrama de despliegue, CI/CD y resultados de las pruebas | 12/12, 12:00 | M5 | `docs` |
| T4.9 | Manual de usuario: sección de resolución de problemas comunes | 12/12, 12:00 | M5 | `docs` |

### Consideraciones por tarea

**T4.1 Docker**
* Requiere el `requirements.txt` y la ruta de arranque de I3 (T3.1), ambos del 08/12; coordinar con I3 durante ese día.
* La versión de SWI-Prolog debe ser la de la sección 4.3, la misma en Docker y en CI.
* Usar el puerto 5000 en local y el puerto `PORT` que asigna Heroku en producción.

**T4.2 CI**
* Las pruebas corren dentro de la misma imagen Docker para evitar diferencias de entorno.
* El nombre del *job* debe ser estable (por ejemplo `ci / pruebas`), porque es el que se marca como obligatorio en T4.3.
* El primer flujo debe ejecutarse al menos una vez para que aparezca como opción en la protección de rama.

**T4.3 Protección de rama**
* Depende de que T1.1 haya resuelto el plan de GitHub (ver consideración de T1.1) y de tener permisos de administrador.
* Activar también "no permitir push directo" para todos, incluidos administradores.

**T4.4 Caso 3**
* Mismos mínimos y mismo formato que los casos 1 y 2 (sección 4.4 y consideraciones de T2.3–T2.5).
* El paciente debe tener una alergia o un tratamiento previo que limite los medicamentos posibles; acordarlo con I1 para que el catálogo lo refleje.
* Usar los átomos de enfermedades y evidencias que define I2 en `enfermedades.pl`.
* Entregar a I2 el resultado esperado del caso 3, igual que I2 hace con los casos 1 y 2.

**T4.5 Pruebas de Prolog**
* Mínimo 10 casos de prueba (se recomiendan más), con el resultado esperado entregado por I2 (casos 1 y 2) y el propio (caso 3).
* Cubrir: diagnóstico más probable de cada caso, descartes, contradicciones de ambos tipos, alarma/referencia, medicamentos descartados por cada motivo y alternativa.
* Se escriben antes de que lleguen las reglas reales; fallarán contra el contrato ejecutable y deben pasar cuando I2 integre T2.6 y T2.7.
* Reportar a I2 cada fallo como issue con etiqueta `bug`.

**T4.6 Pruebas de la API**
* Cubrir al menos un endpoint por acción del módulo de consulta y el CRUD del módulo administrativo.
* Coordinar con I3 e I1 el orden en que van quedando listos los endpoints.

**T4.7 Despliegue**
* La cuenta y la app Cedar de Heroku pueden prepararse antes. El despliegue final necesita el sistema integrado y la validación de PostgreSQL.
* La credencial `HEROKU_API_KEY` se configura como secreto de GitHub Actions.
* La aplicación debe quedar accesible hasta después de la calificación del 13/12. Publicar la URL pública en el README.
* Avisar a I1 e I3 en cuanto esté desplegado: lo necesitan para las capturas del manual.

**T4.8 y T4.9 Documentación**
* Incluir una lista de consultas de ejemplo con su resultado esperado (derivada de las pruebas), útil para la calificación.
* Entregar a I1 a más tardar el 12/12 a las 12:00.

---

## 9. Tareas compartidas (los 4)

| ID | Tarea (qué) | Responsable | Fecha |
| :--- | :--- | :--- | :---: |
| TC.1 | Reunión diaria de 15 minutos (avance, bloqueos, tablero); I1 deja registro breve como evidencia | Todos (registra I1) | 08 al 12/12, 09:00 |
| TC.2 | Revisión cruzada de PRs según la tabla de revisores de 4.1 | Todos | Continuo |
| TC.3 | Commits descriptivos desde la cuenta propia de cada integrante | Todos | Continuo |
| TC.4 | Mantener actualizados sus propios issues en el tablero | Todos | Continuo |
| TC.5 | Sesión de transferencia de conocimiento: cada uno explica su parte (15 min) y se ensaya la presentación, para que todos puedan defender cualquier parte del sistema | Todos | 12/12, 16:00 |
| TC.6 | Prueba de humo final sobre la URL pública (cada uno recorre un caso completo) | Todos | 12/12 |
| TC.7 | Entrega individual en UEDI | Cada integrante | 12/12 |

---

## 10. Alcance opcional

Solo se inicia si el milestone M4 está cerrado o el responsable va adelantado. No bloquea ninguna entrega obligatoria. Etiqueta `opcional`.

| ID | Funcionalidad opcional | Responsable | Fecha límite |
| :--- | :--- | :---: | :---: |
| TO.1 | Niveles de dificultad visibles en el inicio y sistema de puntuación según pruebas y preguntas realizadas | I1 | 11/12 |
| TO.2 | Cálculo de dosis según peso y edad del paciente (usa `dosis_mg_kg/3`) | I2 | 11/12 |
| TO.3 | Exportación del informe en PDF e historial de casos resueltos | I3 | 11/12 |
| TO.4 | Selección aleatoria del caso al iniciar la aplicación | I4 | 11/12 |

La "pista al sistema" **no** es opcional: está en el módulo de consulta obligatorio (T2.7 y T3.4).

---

## 11. Calendario día a día

| Día | I1 · Product Owner | I2 · Conocimiento | I3 · Aplicación | I4 · DevOps y QA |
| :--- | :--- | :--- | :--- | :--- |
| **Mar 08/12** | T1.1 (antes de 11:00), T1.2, T1.3, T1.7 (M1) | T2.1, T2.2 | T3.1 | T4.1, T4.2, T4.3 |
| **Mié 09/12** | T1.4, T1.5 v1, T1.7 (M2) | T2.3, T2.4, T2.5; inicio de T2.6 | T3.2, T3.3 | T4.4; inicio de T4.5 |
| **Jue 10/12** | T1.6 (inicio), T1.7 (M3) | T2.6, T2.7 | T3.4, T3.5 | T4.5; inicio de T4.6 y preparación de Heroku (T4.7) |
| **Vie 11/12** | T1.6 (cierre), T1.7 (M4), opcional TO.1 | T2.8, T2.9, opcional TO.2 | T3.6, T3.7, opcional TO.3 | T4.6, T4.7, opcional TO.4 |
| **Sáb 12/12** | T1.5 final, T1.8, T1.9, T1.10, T1.11, T1.12, T1.7 (M5) | Apoyo en documentación y revisiones | T3.8 | T4.8, T4.9 |
| **Sáb 12/12 (todos)** | TC.5 a las 16:00, TC.6 y TC.7 | | | |
| **Dom 13/12** | Presentación del producto y calificación (todos presentes) | | | |

```mermaid
gantt
    title Logic Detective — Plan del 8 al 12 de diciembre de 2026
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    section I1 · Product Owner
    Repo, backlog, milestones, convenciones (T1.1-T1.3) :i1a, 2026-12-08, 1d
    Catálogo de medicamentos + diagrama v1 (T1.4-T1.5)   :i1b, 2026-12-09, 1d
    Módulo administrativo (T1.6)                         :i1c, 2026-12-10, 2d
    Manual, doc técnica, informe, presentación           :i1d, 2026-12-12, 1d
    section I2 · Conocimiento
    Contrato ejecutable + fuentes (T2.1-T2.2)            :i2a, 2026-12-08, 1d
    Enfermedades + casos 1 y 2 (T2.3-T2.5)               :i2b, 2026-12-09, 1d
    Reglas de inferencia (T2.6-T2.7)                     :i2c, 2026-12-10, 1d
    Documentación KB + correcciones (T2.8-T2.9)          :i2d, 2026-12-11, 1d
    section I3 · Aplicación
    Esqueleto Flask + PySwip (T3.1)                      :i3a, 2026-12-08, 1d
    Inicio + investigación (T3.2-T3.3)                   :i3b, 2026-12-09, 1d
    Análisis + bitácora (T3.4-T3.5)                      :i3c, 2026-12-10, 1d
    Informe final + arquitectura (T3.6-T3.7)             :i3d, 2026-12-11, 1d
    Manual sección consulta (T3.8)                       :i3e, 2026-12-12, 1d
    section I4 · DevOps y QA
    Docker, CI, protección de rama (T4.1-T4.3)           :i4a, 2026-12-08, 1d
    Caso 3 (T4.4)                                        :i4b, 2026-12-09, 1d
    Pruebas Prolog (T4.5)                                :i4c, 2026-12-10, 1d
    Pruebas API + despliegue (T4.6-T4.7)                 :i4d, 2026-12-11, 1d
    Instalación y problemas comunes (T4.8-T4.9)          :i4e, 2026-12-12, 1d
```

---

## 12. Dependencias entre integrantes

### 12.1 ¿Quién puede empezar sin depender de nadie?

| Integrante | ¿Arranca solo el 08/12? | Detalle |
| :--- | :---: | :--- |
| I1 | **Sí** | Crea el repositorio y todo lo de gestión; es el primer eslabón |
| I2 | **Sí** | La investigación (T2.2) y el contrato ejecutable (T2.1) solo necesitan el repositorio creado (T1.1, antes de las 11:00) |
| I3 | **Sí** | El esqueleto (T3.1) solo necesita el repositorio creado |
| I4 | **Sí** | Docker y CI solo necesitan el repositorio; coordina con I3 el mismo día para `requirements.txt` |

### 12.2 Tabla de dependencias por tarea

| Tarea | Depende de | ¿Bloquea si se retrasa? | Qué hacer mientras tanto |
| :--- | :--- | :--- | :--- |
| T2.1, T3.1, T4.1, T4.2 | T1.1 (08/12, 11:00) | Sí, pocas horas | Investigar y preparar trabajo en local |
| T4.1 | T3.1 (`requirements.txt`, arranque) — mismo día | No | Preparar la imagen con SWI-Prolog y Python |
| T4.3 | T4.2 ejecutado una vez + plan de GitHub resuelto en T1.1 | No | — |
| T1.4 | Átomos de enfermedades compartidos por I2 (08/12) | No | Investigar medicamentos |
| T4.4 | Átomos de enfermedades compartidos por I2 (08/12) | No | Investigar el caso respiratorio |
| T3.2, T3.3 | T2.1 (contrato ejecutable, 08/12) | No | — |
| T2.6, T2.7 | T2.3–T2.5 (propios), T1.4 (I1, 09/12) y T4.4 (I4, 09/12) | **Excepción a la regla lineal:** I2 depende de dos integrantes, pero ambos entregan el mismo día 09/12 | Empezar por las reglas de diagnóstico con los casos 1 y 2, que no dependen de nadie |
| T3.4 | T2.1 para avanzar; T2.6–T2.7 (10/12) para resultados reales | No | Trabajar contra el contrato ejecutable |
| T4.5 | Resultados esperados de I2 (09/12); T2.6–T2.7 (10/12) para que pasen | No | Escribir las pruebas antes de las reglas |
| T1.6 | T3.1 (08/12) y `listar_base` de T2.7 (10/12) | No | La vista de la base de conocimiento es lo último del módulo |
| T3.6 | T3.4 y T3.5 (propias) | No | — |
| T4.6 | Endpoints de T3.3–T3.5 y T1.6 | No | Probar los endpoints a medida que se integran |
| T4.7 | Sistema integrado del 11/12 | No | Preparar Heroku y el paso de CD el 10/12 |
| T2.9 | Resultados de T4.5 | No | T2.8 |
| T1.8, T3.8 | T4.7 (URL pública, 11/12) | No | Redactar los pasos sin capturas |
| T1.9 | T2.8, T3.7, T4.8 (12/12, 12:00) | Sí, al final | Redactar las secciones propias |
| T1.10 | Todo el trabajo cerrado | — | Recopilar evidencias desde el 08/12 |

### 12.3 Cadena principal

```
08/12  I1 crea el repositorio (T1.1)
         ├─► I2 contrato ejecutable (T2.1) ──► I3 y I4 trabajan sin esperar las reglas reales
         ├─► I3 esqueleto Flask + PySwip (T3.1) ──► I4 Docker/CI (T4.1-T4.2) y, más tarde, I1 admin (T1.6)
         └─► I4 Docker + CI + protección de rama (T4.1-T4.3)
09/12  I2 casos 1 y 2 · I4 caso 3 · I1 catálogo  ──► I2 reglas (T2.6-T2.7)
10/12  I2 reglas reales ──► pasan las pruebas de I4 (T4.5) y se ven en la consulta de I3 (T3.4)
11/12  Sistema integrado ──► I4 despliega (T4.7) ──► I1 e I3 toman capturas para el manual
12/12  I2, I3, I4 entregan sus secciones a las 12:00 ──► I1 consolida, informe, presentación ──► entrega
```

---

## 13. Matriz de trazabilidad

Cada requisito del enunciado y de la rúbrica tiene un responsable. Si algo no aparece aquí, no se está entregando.

### 13.1 Alcance obligatorio y motor de inferencia

| Requisito | Tarea | Responsable |
| :--- | :--- | :---: |
| Interfaz funcional en Python (web) | T3.1–T3.6, T1.6 | I3, I1 |
| Toda la lógica de inferencia en Prolog | T2.6, T2.7 | I2 |
| 3 casos clínicos con paciente completo | T2.4, T2.5, T4.4 | I2, I4 |
| Por caso: 4 candidatas, 10 evidencias, 5 antecedentes, 5 declaraciones | T2.4, T2.5, T4.4 | I2, I4 |
| Por caso: 10 reglas de inferencia | T2.6, T2.7, T2.8 | I2 |
| Catálogo de 15+ medicamentos (principio activo, indicaciones, contraindicaciones, interacciones, dosis) | T1.4 | I1 |
| Consultas sobre enfermedades, evidencias, exclusión, factores de riesgo, diagnósticos y medicamentos | T2.6, T2.7, T3.3, T3.4 | I2, I3 |
| Las 16 inferencias mínimas del motor | T2.6, T2.7 | I2 |
| Uso de hechos, reglas, consultas, variables, predicados, listas, recursividad, unificación, negación y cortes | T2.6, T2.7, T2.8 | I2 |
| Detectar contradicciones entre evidencias y declaraciones | T2.7 | I2 |
| Recomendar al menos un medicamento seguro o referir a un médico | T2.7 | I2 |
| Justificar cada conclusión con las reglas activadas | T2.7, T3.4 | I2, I3 |
| Informe final del caso | T3.6 | I3 |

### 13.2 Pantallas y módulos

| Requisito | Tarea | Responsable |
| :--- | :--- | :---: |
| Inicio: nombre, descripción, propósito, casos, iniciar consulta, acceso admin, estado de casos | T3.2 | I3 |
| Consulta: seleccionar caso, motivo y datos del paciente, candidatas, interrogar, antecedentes, síntomas y signos, pruebas, línea temporal | T3.3 | I3 |
| Consulta: criterios, exclusiones, contradicciones, pista, probabilidades, diagnóstico final, tratamiento y descartados, explicación | T3.4 | I3 |
| Descubrimiento progresivo de la información | T3.3 | I3 |
| Bitácora de cada acción | T3.5 | I3 |
| Admin: crear/editar casos y registrar paciente, enfermedades, síntomas, pruebas, antecedentes, declaraciones | T1.6 | I1 |
| Admin: medicamentos con principio activo, indicaciones, contraindicaciones, interacciones y dosis | T1.6 | I1 |
| Admin: visualizar la base de conocimiento y reflejar cambios en Prolog | T1.6, T2.7 (`listar_base`) | I1, I2 |

### 13.3 Gestión, infraestructura y calidad

| Requisito | Tarea | Responsable |
| :--- | :--- | :---: |
| Repositorio con el nombre indicado y tutor invitado | T1.1 | I1 |
| Backlog de historias de usuario con criterios, responsable y etiqueta desde el inicio | T1.2 | I1 |
| Milestones con nombre, objetivo y fecha | T1.2 | I1 |
| Tablero kanban con las 5 columnas | T1.2 | I1 |
| Capturas del tablero al cierre de cada milestone | T1.7 | I1 |
| Issues cerrados solo por PR con `Closes #N` | TC.2, TC.4 | Todos |
| Revisión cruzada (1 aprobación de otro integrante) | TC.2 | Todos |
| Commits descriptivos de los 4 integrantes | TC.3 | Todos |
| Ramas `develop` y `main` protegidas (PR + aprobación + CI) | T4.3 | I4 |
| Docker y Docker Compose funcionales | T4.1 | I4 |
| Flujo de GitHub Actions con pruebas automatizadas | T4.2 | I4 |
| CI/CD básico | T4.2, T4.7 | I4 |
| Mínimo 10 casos de prueba; 80 %+ de consultas correctas | T4.5, T2.9 | I4, I2 |
| Pruebas documentadas con sus resultados | T4.8 | I4 |
| Despliegue Docker en Heroku accesible | T4.7 | I4 |

### 13.4 Entregables (sección 3.3) y requisitos de la rúbrica (sección 9.1)

| Entregable o requisito | Tarea | Responsable |
| :--- | :--- | :---: |
| Código fuente (interfaz, base de conocimiento, pruebas) | Secciones 5 a 8 | Todos |
| Archivos de despliegue (`Dockerfile`, `docker-compose.yml`, pipeline) | T4.1, T4.2, T4.7 | I4 |
| Manual de usuario (capturas, pasos, problemas comunes) | T1.8, T3.8, T4.9 | I1, I3, I4 |
| Doc. técnica: guías de instalación | T4.8 | I4 |
| Doc. técnica: diagramas y arquitectura | T3.7, T4.8, T1.5 | I3, I4, I1 |
| Doc. técnica: roles del equipo y evolución del kanban | T1.9 | I1 |
| Doc. técnica: hechos y reglas de la base de conocimiento | T2.8 | I2 |
| Doc. técnica: fuentes médicas | T2.8, T1.9 | I2, I1 |
| Backlog y tablero (enlace + capturas) | T1.2, T1.7 | I1 |
| Informe de distribución del trabajo (100 %) | T1.10 | I1 |
| Diagrama de flujo | T1.5 | I1 |
| Presentación del producto (máx. 5 min) | T1.11 | I1 |
| Investigación preliminar (sistemas expertos, MYCIN, PySwip, fuentes médicas) | T1.9, T3.1, T2.2 | I1, I3, I2 |
| Todos pueden explicar cualquier parte | TC.5 | Todos |
| Entrega individual en UEDI | TC.7 | Todos |

---

## 14. Checklist final de entrega

Responsable de verificarlo: **I1**, el 12/12 antes de crear la versión `v1.0`.

- [ ] Todos los issues de M1 a M5 cerrados mediante PR; los opcionales cerrados o movidos fuera de los milestones.
- [ ] `develop` y `main` protegidas, `develop` integrada en `main` mediante PR y el último flujo de GitHub Actions en verde.
- [ ] Commits, PRs y revisiones de los 4 integrantes visibles en el historial.
- [ ] 3 casos clínicos con los mínimos de la sección 13.1 y catálogo de 15+ medicamentos.
- [ ] 10+ casos de prueba pasando.
- [ ] Sistema accesible en la URL pública de la VM, publicada en el README.
- [ ] `Dockerfile` y `docker-compose.yml` levantan el sistema desde cero.
- [ ] Manual de usuario con capturas, pasos y problemas comunes.
- [ ] Documentación técnica completa (instalación, diagramas, arquitectura, roles, evolución del kanban, hechos y reglas, fuentes médicas, pruebas).
- [ ] Diagrama de flujo final en `docs/tecnica/diagramas/`.
- [ ] 5 capturas del kanban en `docs/gestion/kanban/`.
- [ ] Informe de participación con porcentajes que suman 100 % y evidencias.
- [ ] Presentación de 5 minutos ensayada.
- [ ] Cada integrante subió el proyecto en UEDI.
