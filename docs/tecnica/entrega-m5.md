# Prueba de humo de M5

La evidencia de la revisión final se registra en [#32](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/32). Cada integrante anota la fecha, URL pública, versión, caso, resultado y capturas. Para ensayar, usa el [manual de usuario](../usuario/manual/README.md).

| Paso | Resultado esperado |
| --- | --- |
| Abrir la página inicial por HTTPS | Aparecen los tres casos y se carga el icono de la pestaña. |
| Iniciar un caso desde una tarjeta o con **Caso aleatorio** | Se abre una consulta. Volver a elegir ese caso recupera la consulta existente. |
| Investigar y solicitar una prueba | Aparece el resultado. Cerrar con **Esc** conserva el hallazgo y devuelve el foco al botón. |
| Cambiar a **Analizar** en móvil | Se muestran las acciones de esa etapa sin desplazamiento horizontal. |
| Emitir un diagnóstico | Aparece el veredicto y queda disponible **Abrir informe final**. |
| Abrir el informe y exportar | La vista imprimible muestra el diagnóstico y permite guardar el PDF desde el navegador. |
| Revisar **Mis consultas** y **Bitácora** | El caso figura como completado y se conservan las acciones registradas. |
| Verificar administración | Validar acceso sin sesión, acceso autorizado y persistencia de una edición tras el reinicio. |

El [workflow de CI](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/actions/workflows/ci.yml) comprueba la API, las inferencias y la persistencia de la bitácora al recrear el servicio web. El recorrido grupal en Heroku debe hacerse sobre la versión de entrega.

## Ensayo local

En Chromium se recorrió el caso de fiebre desde el inicio hasta el informe y la bitácora. Se verificó el foco al cerrar con **Esc** y el acceso al informe después de emitir el diagnóstico. Inicio, Mis consultas, el expediente y el informe se revisaron a 320, 390, 768, 1024 y 1440 píxeles. Se generó un PDF A4 desde Chromium.

El [ensayo del tablero del 12 de diciembre](qa-tablero.md) amplió la cobertura a los tres expedientes y siete anchos.

![Tablero de hallazgos en un dispositivo de 390 píxeles](../usuario/manual/capturas/07-movil.webp)

## Validación del despliegue

Se verificó la autenticación de administración y la persistencia de una
edición temporal en PostgreSQL al reiniciar el único dyno Basic. Las tres
consultas existentes y sus bitácoras coincidieron antes y después del
reinicio. El caso temporal se eliminó y el catálogo volvió a sus tres casos.
La [ejecución de CD en main](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/actions/runs/48899631512)
publicó la imagen Docker probada.

## Recorrido en Heroku del 11 de diciembre de 2026

- **Entorno:** [URL pública de Logic Detective](https://logic-detective-grupo7-26b8eca6420d.herokuapp.com/), Heroku v8. La v8 actualizó la configuración administrativa sobre la imagen que el pipeline publicó en v7.
- **Caso:** Problema respiratorio, [consulta #4](https://logic-detective-grupo7-26b8eca6420d.herokuapp.com/consulta/4).
- **Resultado:** recorrido público aprobado en Chromium. El catálogo mostró tres casos, `/health` respondió `{"status":"ok"}` y las API de casos y consultas respondieron correctamente.

| Comprobación | Resultado observado |
| --- | --- |
| Investigar | Se retomó la consulta, se interrogó a la paciente ficticia y se solicitó la oximetría. La saturación simulada fue de 98 %. Esc conservó el hallazgo y devolvió el foco a **Pruebas**. |
| Analizar | A 390 px se mostraron las acciones sin desplazamiento horizontal. El análisis señaló rinitis alérgica como primera candidata. |
| Concluir e imprimir | El diagnóstico elegido coincidió con el del sistema. Se abrió el informe final y se generó un PDF de tres páginas con Chromium. |
| Mis consultas y bitácora | El caso se mostró como **Completada**. Al volver a abrirlo, la bitácora seguía mostrando las acciones de investigación, diagnóstico e informe. |
| Administración | Sin sesión, `/admin` redirigió al login. Con sesión autenticada, el panel y las vistas de casos, enfermedades y medicamentos devolvieron HTTP 200. |

La consulta respiratoria quedó completada en el historial compartido. Esta ejecución verificó la administración en modo de lectura. La edición temporal y el reinicio del dyno se documentaron en la validación de despliegue anterior.

![Bitácora del caso respiratorio en Heroku](capturas/entrega-m5/humo-m5-bitacora.png)

![Informe final del caso respiratorio en Heroku](capturas/entrega-m5/humo-m5-informe.png)

## Repetición en producción con PostgreSQL vacío

**Fecha y hora local:** 11 de diciembre de 2026, alrededor de las 21:49 (Guatemala).
**Entorno:** Heroku v8 y Chromium sobre la [URL pública](https://logic-detective-grupo7-26b8eca6420d.herokuapp.com/).

Antes del borrado se completó el respaldo lógico de Heroku `b001`. Se vaciaron las tablas `consultas`, `bitacora` y `admin_hechos`, con 3, 49 y 1 filas respectivamente. Se conservó el esquema y se reiniciaron las secuencias. Tras reiniciar el dyno, `/health` respondió correctamente, `/api/consultas` devolvió una lista vacía y el catálogo mostró los tres casos base. También cargó el icono de la pestaña.

### Recorrido público

**Caso aleatorio** creó una consulta. Se recorrieron los tres casos y se comprobó que volver a elegir cada uno retomaba la misma consulta. En cada recorrido se interrogó al paciente simulado, se solicitó una prueba y se verificó que **Esc** devolviera el foco a **Pruebas**. A 390 px, **Analizar** se mostró sin desplazamiento horizontal. Los tres veredictos coincidieron con el motor, los tres informes se exportaron a PDF A4 y el historial mostró los tres casos completados.

| Caso | Consulta temporal | Diagnóstico | PDF | Bitácora |
| --- | --- | --- | --- | --- |
| Fiebre y dolor de cuerpo | #1 | [Influenza](capturas/entrega-m5/repeticion/caso_fiebre-veredicto.png) | 4 páginas | 7 acciones |
| Problema respiratorio | #4 | [Rinitis alérgica](capturas/entrega-m5/repeticion/caso_respiratorio-veredicto.png) | 3 páginas | 7 acciones |
| Malestar digestivo | #6 | [Amebiasis](capturas/entrega-m5/repeticion/caso_digestivo-veredicto.png) | 3 páginas | 7 acciones |

[Inicio con datos vacíos](capturas/entrega-m5/repeticion/inicio-vacio.png) · [Historial con los tres casos completados](capturas/entrega-m5/repeticion/tres-casos-completados.png)

### Administración, persistencia y limpieza

Sin sesión, el navegador fue redirigido al login y la API administrativa devolvió HTTP 401. Con sesión, se abrieron el panel y las vistas de casos, enfermedades y medicamentos. Se creó y editó un caso temporal y se verificó que Prolog mostrara la edición en el catálogo público. Después de reiniciar el dyno, la edición, las tres consultas y las tres bitácoras coincidieron con el estado guardado antes del reinicio. El caso temporal se eliminó y el cierre de sesión volvió a bloquear el acceso a la API.

Se retiraron los datos generados por la prueba. Las tres tablas quedaron nuevamente con **0 filas**. Después del último reinicio, `/health` respondió correctamente, `/api/consultas` devolvió una lista vacía y `/api/casos` devolvió los tres casos base. Los identificadores de la tabla anterior corresponden a consultas temporales de la prueba. [Captura del historial vacío al cierre](capturas/entrega-m5/repeticion/historial-final-vacio.png)

## Ensayo público del 12 de diciembre de 2026

El PR #89 ya estaba integrado. Para ensayar antes de la integración del PR #90 se publicó manualmente el commit `60590826654831f84c441e7776bcb127b42d5fac` de `develop` en [Logic Detective](https://logic-detective-grupo7-26b8eca6420d.herokuapp.com/). Heroku registró la versión **v9** a las 17:52 de Guatemala, con imagen `f16034f4dff7`. La CI del [PR de entrega](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/actions/runs/49041831083) había aprobado ese código. La etiqueta oficial se reserva para el commit de main.

Se verificaron un dyno web Basic, PostgreSQL 18.4 disponible y conexión con SSL requerido. El control público verificó los recursos del tablero, archivo, historial y acceso restringido. En Chromium se adaptó el recorrido de QA a la URL pública y se admitieron consultas adicionales del historial compartido.

| Caso | Diagnóstico coincidente | Notas recuperadas | Páginas A4 |
| --- | --- | --- | --- |
| Fiebre y dolor de cuerpo | Influenza | 17 | 4 |
| Problema respiratorio | Rinitis alérgica | 17 | 2 |
| Malestar digestivo | Amebiasis intestinal | 17 | 3 |

Pasaron la selección aleatoria, bitácora, siete anchos del tablero y nueve vistas de administración con sesión. Se conservó el respaldo lógico `b002` previo al despliegue y se completó `b003` en mantenimiento tras los recorridos. Se vaciaron cuatro consultas, 159 acciones y una instantánea administrativa, reiniciando secuencias. Después de reiniciar el dyno las tres tablas tenían cero filas. Se desactivó mantenimiento y pasó otra vez el control HTTP con cero consultas y los tres casos originales.

Los respaldos están sujetos a la retención del proveedor.

## Verificación de cierre de TC.6

El [índice de evidencias de v9](evidencia-heroku-v9/README.md) enlaza los tres informes Markdown, las siete capturas y las trazas HTTP. Los registros muestran que el servidor aceptó los diagnósticos y entregó los informes de las consultas 1, 12 y 2. Los identificadores corresponden a expedientes compartidos y no permiten identificar a cada integrante.

Antes de solicitar el cierre de [#32](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/32), I4 repitió la verificación pública de lectura. Pasaron los controles de salud, archivo de casos, historial, recursos del tablero y autenticación administrativa. Las 11 sumas SHA-256 coincidieron. Se pueden repetir ambas comprobaciones desde la raíz del repositorio.

```bash
python3 tests/qa/humo_publico.py https://logic-detective-grupo7-26b8eca6420d.herokuapp.com/
(cd docs/tecnica/evidencia-heroku-v9 && sha256sum -c SHA256SUMS)
```

El criterio de aceptación exige que cada integrante complete un caso en la URL pública. La revisión del PR de cierre debe confirmar ese punto con el equipo antes de integrarlo.

## Despliegue de main en Heroku v10

El [PR #90](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/90) integró la entrega en `727670de1c51c1001929a4faf7a6ae9bd8df9104`. La [ejecución de Actions](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/actions/runs/49067975139) pasó 93 pruebas de Python, 45 de Prolog, persistencia y humo. Heroku ejecutó la imagen web `03af278a85f7` en el stack `container` con PostgreSQL administrado. El recorrido interactivo anterior corresponde a v9. En v10 se repitió el humo de lectura con los recursos de v1.0.

La [publicación v1.0](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/releases/tag/v1.0) ya existía cuando se ejecutó el último trabajo. Se adjuntaron posteriormente los dos archivos del artefacto `heroku-image` de esa ejecución, tras comprobar el commit, la suma del archivo y la identidad de la imagen. El tag conserva su destino.

| Comprobación | SHA-256 |
| --- | --- |
| Archivo `image.tar` | `324918aaa478d84bd45bb6c3254bac0888b9ee705a77b70eb5ca6f19b544f971` |
| Configuración Docker | `03af278a85f772d34f8b533e9ffb79f90b327c6c637626eebd4a5126376f3096` |

## Verificación de las correcciones del issue 99

El 12 de diciembre de 2026 se probó el código del [issue #99](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/99) en contenedores locales con PostgreSQL 18 aislado, sobre la imagen de v1.0 con el código de la rama montado en solo lectura. La publicación en Heroku de estas correcciones queda sujeta a la revisión, la integración en main y el humo del pipeline.

| Prueba | Resultado local |
| --- | --- |
| Python, `unittest discover` | 96 de 96. La página de informe redirige y la API devuelve 409 antes de concluir. Una visita denegada deja la bitácora intacta. El informe inconcluso muestra la referencia sin atribuirle una alarma. |
| SWI-Prolog | 6 de estructura, 18 de contrato y 25 de inferencia. Los tres casos mantienen el diagnóstico esperado. Cinco declaraciones distintas corresponden al paciente en cada uno. |
| Casos límite con `snapshot/1` | Antecedentes y evolución solos, o dos candidatas con 100 puntos, dejan el diagnóstico inconcluso y la lista de recomendaciones vacía. Sin indicaciones para influenza hay referencia sin alarma. |
| Chromium con [tablero.cjs](../../tests/qa/tablero.cjs) | Tres expedientes, 17 pistas por caso, siete anchos, informe imprimible, bitácora, selección aleatoria y nueve vistas de administración. |
| Persistencia y humo | La consulta, la bitácora y el caso editado coincidieron antes y después de reiniciar la web. Pasó el humo HTTP contra el código de la rama. |
| Publicación simulada | [entrega.sh de v1.0.1](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/blob/v1.0.1/tests/qa/entrega.sh) comprobó creación, reintentos, adjuntos parciales, borradores, archivos alterados y protección de tags. |

Para repetir las pruebas, usa el [entorno aislado de QA](operacion-y-qa.md) y el [recorrido de Chromium](qa-tablero.md). El humo compara los recursos servidos con los archivos locales del commit probado. Ejecutarlo contra otra versión detecta la diferencia.

## Trazabilidad de actividades de cierre manual

Esta tabla enlaza evidencia existente. Los enlaces documentan el trabajo y conservan los cierres originales en GitHub.

| Actividad | Evidencia |
| --- | --- |
| #12 · Seguimiento y versión | [Kanban](../gestion/kanban.md), [PR #90](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/90) y publicación v1.0 |
| #21 y #22 · Contenedores y CI | [PR #46](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/46), [PR #51](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/51) y ejecución enlazada arriba |
| #23 · Protección de main | [Convenciones](convenciones.md) y [configuración de protección](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/settings/branches) con revisión de otra persona y comprobaciones `entorno` y `pruebas` |
| #30 · Reuniones | [Registro del equipo](../gestion/reuniones.md) |
| #35 · Historial e informe | [PR #73](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/pull/73) y recorrido de Chromium |
