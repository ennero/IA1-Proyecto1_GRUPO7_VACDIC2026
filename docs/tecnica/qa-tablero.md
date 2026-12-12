# Pruebas del tablero de hallazgos

Ensayo del 12 de diciembre de 2026 en Guatemala. La aplicación de pruebas usó contenedores Podman, PostgreSQL 18 aislado, Python 3.11.18, PySwip 0.3.2 y SWI-Prolog 9.0.4. Las capturas muestran pacientes ficticios. El [manual de usuario](../usuario/manual/README.md) describe cómo usar el tablero.

## Resultados por tarea

| Issues | Verificación | Resultado local |
| --- | --- | --- |
| #21, #22 | Entorno e integración | La aplicación respondió en el puerto 5000. El recorrido de escritura se ejecutó en el 5097. GitHub Actions valida Docker Compose en cada PR. |
| #24 | Hechos del caso respiratorio | 6 pruebas aprobadas. Se revisaron los datos del paciente y los mínimos de candidatas, evidencias, antecedentes y declaraciones. |
| #25 | Contratos e inferencias | 18 firmas y 21 pruebas de inferencia aprobadas. Cubren los tres casos y las 16 inferencias. |
| #26 | Aplicación y API | 92 pruebas de Python aprobadas. Incluyen seguridad, CRUD, investigación, análisis, informe y recuperación de las pistas. |
| #27 | Persistencia | Al recrear el servicio web con el mismo PostgreSQL coincidieron los datos de la consulta completada, la bitácora y la edición del caso de prueba. |
| #36, #87 | Navegación y presentación | Chromium abrió un caso aleatorio, recorrió los tres expedientes, comprobó las nueve vistas de administración y abrió los formularios de alta disponibles. |
| #23, #47 | GitHub | Ambas ramas exigen una aprobación de otra persona y los controles `entorno` y `pruebas`. La asignación del autor se comprueba en el PR una vez abierto. |
| #19, #28, #29 | Documentación | [Arquitectura y API](arquitectura.md), [operación](operacion-y-qa.md), [manual](../usuario/manual/README.md) y [solución de problemas](../usuario/solucion-de-problemas.md). |

## Recorrido del navegador

| Expediente | Elección que coincidió con el motor | Pistas recuperadas | Informe |
| --- | --- | --- | --- |
| Fiebre y dolor de cuerpo | Influenza | 17 de 17 | PDF A4 |
| Problema respiratorio | Rinitis alérgica | 17 de 17 | PDF A4 |
| Malestar digestivo | Amebiasis intestinal | 17 de 17 | PDF A4 |

Se comprobó que **Esc** devuelve el foco al control original, que los resultados de pruebas siguen disponibles al recargar y que volver desde **Mis consultas** conserva el orden de las notas. Se verificó el registro del informe en la bitácora. Los PDF se generaron localmente y se comprobó su tamaño.

El tablero mostró una columna a 320 y 390 px, dos a 768 y 1024 px y tres a 1366, 1440 y 1920 px. Se comprobaron la altura uniforme y la ausencia de desplazamiento horizontal de la página. Administración se probó a 320, 390, 1024 y 1440 px.

![Notas de investigación en escritorio](../usuario/manual/capturas/09-tablero.webp)

## Repetir las pruebas

Usa una base desechable con los tres casos originales. El recorrido escribe diagnósticos, pruebas y bitácoras. Ejecuta los comandos desde la raíz. Si ya usas el puerto 5000, utiliza un servicio de QA aislado en otro puerto y ajusta `PUERTO_QA`. Playwright es una herramienta externa de pruebas y no se carga en la aplicación.

1. Levanta el entorno de [operación y QA](operacion-y-qa.md) y ejecuta las suites antes de detenerlo. La secuencia completa de CI, incluida la comparación de persistencia, está en [ci.yml](../../.github/workflows/ci.yml).
2. Para probar los hechos por separado y repetir el navegador con las credenciales locales predeterminadas de Compose, ejecuta lo siguiente.

```bash
docker compose exec -T app swipl -q -g "consult('prolog/hechos/caso_respiratorio.pl'),consult('tests/prolog/caso_respiratorio_test.pl'),run_tests" -t halt
python3 tests/qa/humo_publico.py http://127.0.0.1:5000
qa_dir=$(mktemp -d)
npm install --prefix "$qa_dir" playwright
"$qa_dir/node_modules/.bin/playwright" install chromium
NODE_PATH="$qa_dir/node_modules" PUERTO_QA=5000 node tests/qa/tablero.cjs
```

Si cambiaste las credenciales, exporta `ADMIN_USER` y `ADMIN_PASSWORD` en la terminal de QA. Los PDF y las capturas van a `data/qa` o a la carpeta que indique `EVIDENCIA`. El script de navegador termina con código distinto de cero si falla una comprobación. El uso de la base de pruebas evita alterar el historial del grupo.

## Publicación y prueba de humo del issue #32

El despliegue se ejecuta al integrar en `main`. Tras confirmar el dyno y la salud de la versión, Actions ejecuta el siguiente control sobre la URL devuelta por Heroku. También se ejecuta en Compose antes de empaquetar la imagen. Para repetirlo, usa el mismo commit que se publicó.

```bash
python3 tests/qa/humo_publico.py https://logic-detective-grupo7-26b8eca6420d.herokuapp.com/
```

El control usa solo GET. Comprueba salud, los tres casos base, selección aleatoria visible, historial, acceso restringido a administración y coincidencia byte a byte del CSS, JavaScript y textura. Abre el tablero de una consulta existente si la hay. Un fallo del control adicional marca el trabajo en rojo. La recuperación automática del despliegue corresponde al chequeo de salud previo.

Durante el ensayo local, la URL pública todavía servía la v8 y devolvía HTTP 404 para la textura nueva. Los resultados de este documento corresponden al entorno local. El [recorrido de cada integrante](entrega-m5.md) queda registrado en [#32](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/32) con fecha, versión, URL, caso, resultado y evidencia tras publicar la entrega.
