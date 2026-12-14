# Contribuir a Logic Detective

Las propuestas y los fallos se organizan en GitHub Issues. Indica el módulo afectado y, si corresponde, qué caso o regla ayuda a reproducir el problema.

1. Parte de `develop` y crea una rama como `fix/123-validacion-expediente` o `docs/123-guia`.
2. Inicia el entorno con `./bootstrap.sh`. Mantén los ejemplos y las capturas libres de credenciales y datos reales de pacientes.
3. Ejecuta las pruebas relacionadas. Para cambios en inferencia, incluye la consulta SWI-Prolog que demuestra el comportamiento esperado. Consulta la [guía de pruebas](tests/README.md).
4. Selecciona `develop` como destino del PR. La rama predeterminada `main` contiene las entregas estables. Explica el cambio y cómo lo comprobaste. Incluye capturas para cambios visuales. El PR requiere CI y revisión de otra persona.

La [documentación de arquitectura y API](docs/tecnica/arquitectura.md) describe los componentes. Las [convenciones del equipo](docs/tecnica/convenciones.md) recogen los contratos y el flujo de ramas. Si encuentras un problema de seguridad, sigue [el canal de reportes sensibles](SECURITY.md).
