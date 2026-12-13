:- encoding(utf8).
% =============================================================================
%  Logic Detective: Diagnóstico y Farmacia
%  Reglas de tratamiento, descartes y alternativas (T2.7) — Responsable: I2
%
%  Contrato: docs/tecnica/convenciones.md, sección 4.4.
%  Predicados públicos consumidos por Python (sin términos compuestos):
%   14. medicamento_indicado(CasoId, MedId)
%   15. medicamento_descartado(CasoId, MedId, Motivo, Detalle)
%       y alternativa(CasoId, MedIdDescartado, MedIdAlternativo)
%    —  tratamiento_recomendado(CasoId, ListaMedIds)
% =============================================================================

% Auxiliar recursivo local de deduplicación estable (independiente del orden de carga).
lista_unica_tratamiento([], []).
lista_unica_tratamiento([Cabeza | Resto], [Cabeza | RestoSinCabeza]) :-
    omitir_repetidos_tratamiento(Cabeza, Resto, Filtrado),
    lista_unica_tratamiento(Filtrado, RestoSinCabeza).

omitir_repetidos_tratamiento(_, [], []).
omitir_repetidos_tratamiento(Elem, [Elem | Resto], Resultado) :-
    !,
    omitir_repetidos_tratamiento(Elem, Resto, Resultado).
omitir_repetidos_tratamiento(Elem, [Otro | Resto], [Otro | Resultado]) :-
    omitir_repetidos_tratamiento(Elem, Resto, Resultado).

% -----------------------------------------------------------------------------
%  14. medicamento_indicado(CasoId, MedId) — Regla r14
%      Medicamentos del catálogo indicados para el diagnóstico más probable.
% -----------------------------------------------------------------------------
medicamento_indicado(CasoId, MedId) :-
    diagnostico_mas_probable(CasoId, Enfermedad),
    findall(
        M,
        (indicacion(M, Enfermedad), medicamento(M, _, _, _)),
        IndicadosBrutos
    ),
    lista_unica_tratamiento(IndicadosBrutos, IndicadosUnicos),
    miembro_tratamiento(MedId, IndicadosUnicos).

% -----------------------------------------------------------------------------
%  15a. medicamento_descartado(CasoId, MedId, Motivo, Detalle) — Reglas r15..r19
%       Evalúa los 5 motivos obligatorios de descarte farmacológico sobre los
%       medicamentos indicados para el caso:
%         - alergia          (r15): principio activo o familia terapéutica
%         - contraindicacion (r16): diagnóstico, enfermedad crónica o candidata
%                                   no descartable (p. ej. dengue ante AINE)
%         - edad             (r17): edad del paciente < edad_minima del fármaco
%         - embarazo         (r18): paciente gestante con fármaco contraindicado
%         - interaccion      (r19): interacción con tratamiento_actual/2
% -----------------------------------------------------------------------------
medicamento_descartado(CasoId, MedId, Motivo, Detalle) :-
    medicamento_indicado(CasoId, MedId),
    motivo_descarte_farmacologico(CasoId, MedId, Motivo, Detalle).

% r15: Alergia al principio activo o a la familia farmacológica
motivo_descarte_farmacologico(CasoId, MedId, alergia, Sustancia) :-
    medicamento(MedId, _, PrincipioActivo, Familia),
    alergia(CasoId, Sustancia),
    coincide_alergia_medicamento(Sustancia, PrincipioActivo, Familia).

% r16: Contraindicación con diagnóstico, condición crónica o candidata no descartable
motivo_descarte_farmacologico(CasoId, MedId, contraindicacion, Condicion) :-
    contraindicacion(MedId, Condicion),
    Condicion \= embarazo,
    condicion_clinica_activa(CasoId, Condicion).

% r17: Edad inferior a la edad mínima segura
motivo_descarte_farmacologico(CasoId, MedId, edad, EdadMinima) :-
    paciente(CasoId, _, Edad, _, _, _),
    edad_minima(MedId, EdadMinima),
    Edad < EdadMinima.

% r18: Embarazo en curso
motivo_descarte_farmacologico(CasoId, MedId, embarazo, embarazo) :-
    paciente(CasoId, _, _, _, _, si),
    contraindicacion(MedId, embarazo).

% r19: Interacción con medicamento que el paciente ya toma
motivo_descarte_farmacologico(CasoId, MedId, interaccion, PrincipioActual) :-
    tratamiento_actual(CasoId, PrincipioActual),
    interaccion(MedId, PrincipioActual).

coincide_alergia_medicamento(Sustancia, Sustancia, _) :-
    !.
coincide_alergia_medicamento(Sustancia, _, Sustancia).

% Verifica sin duplicar si una condición contraindicada aplica al paciente
% (diagnóstico principal, enfermedad crónica o candidata no descartable),
% funcionando de forma segura tanto con Condicion ligada como libre.
condicion_clinica_activa(CasoId, Condicion) :-
    findall(C, fuente_condicion_activa(CasoId, C), Brutas),
    lista_unica_tratamiento(Brutas, Unicas),
    miembro_tratamiento(Condicion, Unicas).

fuente_condicion_activa(CasoId, Condicion) :-
    diagnostico_mas_probable(CasoId, Condicion).
fuente_condicion_activa(CasoId, Condicion) :-
    enfermedad_cronica(CasoId, Condicion).
fuente_condicion_activa(CasoId, Condicion) :-
    no_descartable(CasoId, Condicion).

% -----------------------------------------------------------------------------
%  tratamiento_recomendado(CasoId, ListaMedIds) — Regla r20
%      Lista plana y sin duplicados de medicamentos indicados que NO presentan
%      ningún motivo de descarte para el paciente (usa negación por fallo \+).
% -----------------------------------------------------------------------------
medicamento_seguro_para_caso(CasoId, MedId) :-
    medicamento_indicado(CasoId, MedId),
    \+ medicamento_descartado(CasoId, MedId, _, _).

tratamiento_recomendado(CasoId, ListaMedIds) :-
    caso(CasoId, _, _, _),
    findall(MedId, medicamento_seguro_para_caso(CasoId, MedId), Seguros),
    lista_unica_tratamiento(Seguros, ListaMedIds).

% -----------------------------------------------------------------------------
%  15b. alternativa(CasoId, MedIdDescartado, MedIdAlternativo) — Regla r20
%       Para cada medicamento indicado que fue descartado, sugiere un
%       medicamento seguro indicado para el mismo caso que tenga DISTINTO
%       principio activo, priorizando mediante corte (!) aquellos que cumplen
%       el mismo propósito terapéutico antes de ofrecer otra clase segura.
% -----------------------------------------------------------------------------
alternativa(CasoId, MedIdDescartado, MedIdAlternativo) :-
    caso(CasoId, _, _, _),
    findall(M, medicamento_descartado(CasoId, M, _, _), Descartados),
    lista_unica_tratamiento(Descartados, DescartadosUnicos),
    miembro_tratamiento(MedIdDescartado, DescartadosUnicos),
    elegir_alternativa_segura(CasoId, MedIdDescartado, MedIdAlternativo).

miembro_tratamiento(Elem, [Elem | _]).
miembro_tratamiento(Elem, [_ | Resto]) :-
    miembro_tratamiento(Elem, Resto).

elegir_alternativa_segura(CasoId, MedIdDescartado, MedIdAlternativo) :-
    medicamento(MedIdDescartado, _, PrincipioDesc, FamiliaDesc),
    medicamento_seguro_para_caso(CasoId, MedIdAlternativo),
    medicamento(MedIdAlternativo, _, PrincipioAlt, FamiliaAlt),
    PrincipioAlt \= PrincipioDesc,
    familias_mismo_proposito(FamiliaDesc, FamiliaAlt),
    !.
elegir_alternativa_segura(CasoId, MedIdDescartado, MedIdAlternativo) :-
    medicamento(MedIdDescartado, _, PrincipioDesc, _),
    medicamento_seguro_para_caso(CasoId, MedIdAlternativo),
    medicamento(MedIdAlternativo, _, PrincipioAlt, _),
    PrincipioAlt \= PrincipioDesc,
    !.

% Agrupación de familias terapéuticas con propósito clínico equivalente
familias_mismo_proposito(Familia, Familia) :-
    !.
familias_mismo_proposito(Fam1, Fam2) :-
    grupo_terapeutico(Grupo, Fam1),
    grupo_terapeutico(Grupo, Fam2),
    !.

grupo_terapeutico(analgesia_antipiresis, analgesico_antipiretico).
grupo_terapeutico(analgesia_antipiresis, aine).
grupo_terapeutico(analgesia_antipiresis, salicilatos).

grupo_terapeutico(antiparasitario_intestinal, nitroimidazoles).
grupo_terapeutico(antiparasitario_intestinal, aminoglucosidos).

grupo_terapeutico(antibacteriano, penicilinas).
grupo_terapeutico(antibacteriano, macrolidos).
grupo_terapeutico(antibacteriano, tetraciclinas).

grupo_terapeutico(alivio_nasal, descongestionante).
grupo_terapeutico(alivio_nasal, corticoide_nasal).
grupo_terapeutico(alivio_nasal, lavado_nasal).

grupo_terapeutico(control_acidez, inhibidor_bomba_protones).
grupo_terapeutico(control_acidez, antagonista_h2).
grupo_terapeutico(control_acidez, antiacido).
