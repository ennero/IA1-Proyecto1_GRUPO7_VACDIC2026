# Convenciones del equipo — Logic Detective

> Extraído de la sección 4 de `docs/gestion/reparto.md`. Es el contrato compartido: cualquier cambio se acuerda en el grupo y entra por PR.


Esta sección es el **contrato** del equipo. Todo lo que aquí aparece debe estar publicado en el repositorio el 8 de diciembre (T1.3) y es la referencia que todos usan en fases posteriores.

## 4.1 GitHub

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

## 4.2 Estructura de carpetas del repositorio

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
│   ├── README.md                   # Índice de la documentación
│   ├── gestion/                    # Reparto, informe de participación, kanban (con capturas) y reuniones
│   ├── conocimiento/               # Base de conocimiento, átomos, fuentes médicas y casos esperados
│   ├── tecnica/                    # Este documento, operación y QA, y diagramas
│   └── usuario/                    # Manual de usuario (con capturas) y solución de problemas
├── Dockerfile                      # I4
├── docker-compose.yml              # I4
├── .github/workflows/              # I4
├── .github/pull_request_template.md# I1
└── README.md                       # I1 (consolida), I4 (sección de instalación y URL pública)
```

## 4.3 Versiones y entorno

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

## 4.4 Contrato de la base de conocimiento (Prolog)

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

## 4.5 Contrato de la API (Python)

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
| `GET /api/consultas/{id}/informe` | Informe final tras registrar la elección. Antes devuelve 409 |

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
| `/consulta/<consulta_id>/informe` | Informe final tras registrar la elección. Antes redirige al tablero | I3 |
| `/admin`, `/admin/casos`, `/admin/medicamentos`, `/admin/base-conocimiento` | Módulo administrativo | I1 |

**Persistencia.** Compose prepara PostgreSQL con un volumen local. En producción se usa Heroku Postgres. Flask guarda con `DATABASE_URL` las consultas y la bitácora (tablas `consultas` y `bitacora`) y los cambios del módulo administrativo (tabla `admin_hechos`, una instantánea JSON de los predicados editables que se recarga en Prolog al arrancar). Sin `DATABASE_URL` la instantánea se guarda en `data/admin_hechos.json`.

**Acceso administrativo.** Las rutas `/admin/*` y `/api/admin/*` exigen iniciar sesión en `/admin/login` con `ADMIN_USER` (por defecto `admin`) y `ADMIN_PASSWORD`. La sesión es una cookie firmada con `SECRET_KEY` (`HttpOnly`, `SameSite=Lax`, `Secure` en Heroku) que dura 8 h. Las pantallas sin sesión redirigen al login y la API responde 401 JSON. Para scripts también se acepta HTTP Basic. Tras 5 intentos fallidos desde una IP en 5 min se responde 429. Sin `ADMIN_PASSWORD`, o en Heroku con la `SECRET_KEY` por defecto, el módulo responde 503. Compose define `admin-local` solo para desarrollo. Las escrituras (`POST`, `PUT`) exigen `Content-Type: application/json` y un `Origin` igual al del sitio; cada cambio es atómico (si falla o no se puede guardar, Prolog vuelve al estado anterior). El id de un elemento se puede indicar en la ruta (`.../evidencias/{id}`), en `?id=` o en el cuerpo. Además del contrato, existe `GET /api/admin/enfermedades` para poblar el selector de candidatas.

**Bitácora:** cada acción del usuario genera un registro con `fecha_hora`, `consulta_id`, `accion` (mismo nombre que el endpoint: `interrogar`, `solicitar_prueba`, `pista`…) y `detalle`.

---

