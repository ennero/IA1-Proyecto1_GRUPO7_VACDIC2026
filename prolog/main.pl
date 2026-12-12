:- encoding(utf8).
% =============================================================================
%  Logic Detective: Diagnóstico y Farmacia
%  Punto de carga único de la base de conocimiento (T2.1) — Responsable: I2
%
%  Contrato: docs/tecnica/convenciones.md, secciones 4.2 y 4.4.
% =============================================================================

% Declaraciones compartidas para todos los hechos de la base de conocimiento.
% Permiten cláusulas distribuidas en múltiples archivos y edición dinámica
% desde el módulo administrativo.
:- multifile
    caso/4, paciente/6, alergia/2, enfermedad_cronica/2, tratamiento_actual/2,
    candidata/2, evidencia/4, resultado_prueba/3, inicio_evidencia/3,
    dias_evolucion/2, antecedente/3, declaracion/5,
    enfermedad/2, sintoma_cardinal/2, evidencia_relacionada/2,
    criterio_minimo/3, factor_riesgo/2, evolucion/3, exclusion/3,
    complicacion/2, sintoma_alarma/1, regla/2, texto/2,
    medicamento/4, indicacion/2, contraindicacion/2, interaccion/2,
    edad_minima/2, dosis_referencia/2, dosis_mg_kg/3.

:- dynamic
    caso/4, paciente/6, alergia/2, enfermedad_cronica/2, tratamiento_actual/2,
    candidata/2, evidencia/4, resultado_prueba/3, inicio_evidencia/3,
    dias_evolucion/2, antecedente/3, declaracion/5,
    enfermedad/2, sintoma_cardinal/2, evidencia_relacionada/2,
    criterio_minimo/3, factor_riesgo/2, evolucion/3, exclusion/3,
    complicacion/2, sintoma_alarma/1, regla/2, texto/2,
    medicamento/4, indicacion/2, contraindicacion/2, interaccion/2,
    edad_minima/2, dosis_referencia/2, dosis_mg_kg/3.

:- discontiguous
    caso/4, paciente/6, alergia/2, enfermedad_cronica/2, tratamiento_actual/2,
    candidata/2, evidencia/4, resultado_prueba/3, inicio_evidencia/3,
    dias_evolucion/2, antecedente/3, declaracion/5,
    enfermedad/2, sintoma_cardinal/2, evidencia_relacionada/2,
    criterio_minimo/3, factor_riesgo/2, evolucion/3, exclusion/3,
    complicacion/2, sintoma_alarma/1, regla/2, texto/2,
    medicamento/4, indicacion/2, contraindicacion/2, interaccion/2,
    edad_minima/2, dosis_referencia/2, dosis_mg_kg/3.

% Carga un archivo relativo al directorio de main.pl en el módulo user.
% Si un archivo externo opcional aún no estuviera presente, no falla la carga.
cargar_modulo_relativo(DirectorioBase, RutaRelativa) :-
    atomic_list_concat([DirectorioBase, '/', RutaRelativa], RutaAbsoluta),
    (   exists_file(RutaAbsoluta)
    ->  load_files(user:RutaAbsoluta, [encoding(utf8)])
    ;   true
    ).

:- prolog_load_context(directory, Dir),
   cargar_modulo_relativo(Dir, 'hechos/enfermedades.pl'),
   cargar_modulo_relativo(Dir, 'hechos/medicamentos.pl'),
   cargar_modulo_relativo(Dir, 'hechos/caso_fiebre.pl'),
   cargar_modulo_relativo(Dir, 'hechos/caso_digestivo.pl'),
   cargar_modulo_relativo(Dir, 'hechos/caso_respiratorio.pl'),
   cargar_modulo_relativo(Dir, 'reglas/utilidades.pl'),
   cargar_modulo_relativo(Dir, 'reglas/diagnostico.pl'),
   cargar_modulo_relativo(Dir, 'reglas/contradicciones.pl'),
   cargar_modulo_relativo(Dir, 'reglas/tratamiento.pl'),
   cargar_modulo_relativo(Dir, 'reglas/explicacion.pl').
