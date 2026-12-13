# Evidencia de la prueba pública de Heroku v9

El 12 de diciembre de 2026 se ejecutó en Chromium el recorrido automatizado de I4 sobre [Logic Detective en Heroku](https://logic-detective-grupo7-26b8eca6420d.herokuapp.com/). Se ensayó la imagen `f16034f4dff7` de [develop en 6059082](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/commit/60590826654831f84c441e7776bcb127b42d5fac) antes de la entrega final en main.

## Cómo comprobarlo

En el [extracto del router de Heroku](router.txt), cada fila conserva hora UTC, método, ruta y código HTTP. Se omitieron IP, identificadores de petición, cabeceras y parámetros. El extracto cubre las rutas sin extensión entre 23:52:14 y 23:53:49 UTC, seis horas más que Guatemala. Los números de consulta corresponden a los informes generados antes de reiniciar los datos.

| Expediente ficticio | Consulta | POST de diagnóstico (UTC) | GET del informe (UTC) | Informe de prueba |
| --- | --- | --- | --- | --- |
| Fiebre y dolor de cuerpo | 1 | 23:52:37 · 200 | 23:52:41 · 200 | [Informe en Markdown](caso_fiebre.md) |
| Problema respiratorio | 12 | 23:52:47 · 200 | 23:52:49 · 200 | [Informe en Markdown](caso_respiratorio.md) |
| Malestar digestivo | 2 | 23:52:56 · 200 | 23:52:57 · 200 | [Informe en Markdown](caso_digestivo.md) |

En los tres casos se recuperaron las 17 pistas en orden, se comprobó el diagnóstico contra la respuesta del motor y se verificó el registro del informe en la bitácora. Para este ensayo se adaptó [el recorrido local](../../../tests/qa/tablero.cjs) a la URL pública y se admitieron consultas adicionales en el historial compartido.

La API administrativa respondió 401 sin sesión y 200 tras autenticación. Se recorrieron las nueve vistas administrativas. Tras el respaldo lógico b003 se vaciaron las tres tablas y se reinició el dyno. La prueba de lectura de las 23:53:46 UTC confirmó cero consultas y tres casos base. Al reabrir el servicio es posible crear nuevas consultas.

## Capturas del caso de fiebre

[Examen](examen.webp) · [Petición de prueba](pruebas.webp) · [Probabilidades](probabilidades.webp) · [Diagnóstico](diagnostico.webp)

![Diagnóstico registrado en el ensayo](diagnostico.webp)

[Tablero a 390 px](tablero-390.webp) · [1440 px](tablero-1440.webp) · [1920 px](tablero-1920.webp)

![Recuperación de las 17 notas](tablero-1920.webp)

## Integridad y alcance

Desde este directorio ejecuta `sha256sum -c SHA256SUMS` para verificar los tres informes Markdown, las siete capturas convertidas a WebP y el extracto HTTP. La evidencia corresponde al ensayo automatizado sobre v9. El [issue #32](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/32) exige además el recorrido individual de cada integrante.
