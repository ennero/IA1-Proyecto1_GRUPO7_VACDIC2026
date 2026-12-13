## Issue relacionado

Closes #

## Resumen del cambio

<!-- Qué cambia y por qué, en 2 o 3 líneas. -->

## Tipo de cambio

- [ ] `feat` Nueva funcionalidad
- [ ] `fix` Corrección
- [ ] `docs` Documentación
- [ ] `test` Pruebas
- [ ] `ci` / `devops` Infraestructura
- [ ] `refactor` / `chore`

## Área

- [ ] Prolog (base de conocimiento / reglas)
- [ ] Python (API / vistas)
- [ ] DevOps (Docker / Actions / despliegue)
- [ ] Documentación

## ¿Cómo se probó?

<!-- Comandos, consultas de Prolog, endpoints o pantallas que se revisaron. -->

```
# ejemplo: swipl -g "diagnostico_mas_probable(caso_fiebre, E), writeln(E)" -t halt prolog/main.pl
```

## Checklist

- [ ] Pasa el CI (GitHub Actions en verde)
- [ ] Respeta los contratos de `docs/tecnica/convenciones.md` (nombres de predicados, endpoints, formato de respuesta)
- [ ] Commits descriptivos con prefijo (`feat:`, `fix:`, `docs:`…) desde mi propia cuenta
- [ ] La rama sigue el formato `tipo/<n-issue>-<descripcion>`, salió de `develop` y el PR apunta a `develop`
- [ ] Solicité revisión al revisor asignado (I1→I2 · I2→I4 · I3→I1 · I4→I3)
- [ ] Si cambié un contrato compartido, avisé al grupo y actualicé `docs/tecnica/convenciones.md`

## Capturas (si aplica)
