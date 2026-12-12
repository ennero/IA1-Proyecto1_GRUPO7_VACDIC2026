# Pruebas automatizadas

Las pruebas verifican que la base de conocimiento infiera lo esperado y que la API y la interfaz respondan correctamente. GitHub Actions las ejecuta en cada pull request.

## Estructura

| Ruta | Qué comprueba |
| --- | --- |
| `prolog/contrato.pl` | Que cada predicado inferido del contrato exista con su firma. |
| `prolog/inferencia_test.pl` | Las inferencias de los tres casos: candidatas, descartes, contradicciones, alarmas, probabilidad, tratamiento y explicación. |
| `prolog/caso_respiratorio_test.pl` | La estructura de los hechos del caso respiratorio. |
| `python/test_salud.py`, `test_inicio.py` | Salud del servicio y pantalla de inicio. |
| `python/test_investigacion.py`, `test_analisis.py` | Investigación y análisis del módulo de consulta. |
| `python/test_bitacora.py`, `test_informe_pagina.py` | Bitácora, informe y su página imprimible. |
| `python/test_admin.py`, `test_admin_seguridad.py` | Administración: CRUD y validaciones, sesión, bloqueo por intentos, origen ajeno y reversión de cambios fallidos. |
| `qa/estado_persistido.py` | Guion de CI que guarda y compara el estado de una consulta antes y después de recrear el contenedor. |

## Cómo ejecutarlas

Con la aplicación levantada (`docker compose up --build --wait`), desde la raíz del repositorio:

```bash
# Python (API e interfaz)
docker compose exec -T app python -m unittest discover -s tests/python -v

# Prolog (contrato e inferencias)
docker compose exec -T app swipl -q \
  -g "consult('prolog/main.pl'), consult(['tests/prolog/contrato.pl', 'tests/prolog/inferencia_test.pl']), run_tests" -t halt
```

Para probar solo los hechos del caso respiratorio, sin la aplicación:

```bash
swipl -q -g "consult('prolog/hechos/caso_respiratorio.pl'), consult('tests/prolog/caso_respiratorio_test.pl'), run_tests" -t halt
```

## Más información

- [Operación y QA](../docs/tecnica/operacion-y-qa.md): qué verifica el CI y la lista de comprobaciones para la entrega.
- [Prueba de humo de M5](../docs/tecnica/entrega-m5.md)
