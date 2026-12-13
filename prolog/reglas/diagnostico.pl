:- encoding(utf8).
% =============================================================================
%  Logic Detective: Diagnóstico y Farmacia
%  Reglas de inferencia diagnóstica y línea temporal (T2.6) — Responsable: I2
%
%  Contrato: docs/tecnica/convenciones.md, sección 4.4.
%  Predicados públicos consumidos por Python (sin términos compuestos):
%    1. compatible_por_sintomas(CasoId, Enfermedad)
%    2. compatible_por_antecedentes(CasoId, Enfermedad)
%    3. compatible_por_evolucion(CasoId, Enfermedad)
%    4. cumple_criterios_minimos(CasoId, Enfermedad)
%    5. diagnostico_descartado(CasoId, Enfermedad, EvidenciaId)
%    6. no_descartable(CasoId, Enfermedad)
%   10. evidencias_de(CasoId, Enfermedad, ListaEvidencias)
%   11. complicacion_posible(CasoId, Enfermedad, Complicacion)
%   12. probabilidad(CasoId, Enfermedad, Nivel, Puntaje)
%   13. diagnostico_mas_probable(CasoId, Enfermedad)
%    —  linea_temporal(CasoId, ListaOrdenada)
% =============================================================================

% -----------------------------------------------------------------------------
%  1. compatible_por_sintomas(CasoId, Enfermedad) — Regla r01
%     Una enfermedad candidata es compatible por síntomas si presenta al menos
%     un síntoma cardinal con estado 'presente' en el caso.
% -----------------------------------------------------------------------------
compatible_por_sintomas(CasoId, Enfermedad) :-
    candidata(CasoId, Enfermedad),
    tiene_sintoma_cardinal_presente(CasoId, Enfermedad).

tiene_sintoma_cardinal_presente(CasoId, Enfermedad) :-
    sintoma_cardinal(Enfermedad, EvidenciaId),
    evidencia(CasoId, EvidenciaId, _, presente),
    !.

% -----------------------------------------------------------------------------
%  2. compatible_por_antecedentes(CasoId, Enfermedad) — Regla r03
%     Una enfermedad candidata es compatible por antecedentes si el paciente
%     presenta al menos un factor de riesgo asociado a ella.
% -----------------------------------------------------------------------------
compatible_por_antecedentes(CasoId, Enfermedad) :-
    candidata(CasoId, Enfermedad),
    tiene_factor_riesgo_presente(CasoId, Enfermedad).

tiene_factor_riesgo_presente(CasoId, Enfermedad) :-
    factor_riesgo(Enfermedad, AntecedenteId),
    antecedente_presente_en_caso(CasoId, AntecedenteId),
    !.

% -----------------------------------------------------------------------------
%  3. compatible_por_evolucion(CasoId, Enfermedad) — Regla r04
%     Los días de evolución del caso caen dentro del rango típico [DiaMin, DiaMax].
% -----------------------------------------------------------------------------
compatible_por_evolucion(CasoId, Enfermedad) :-
    candidata(CasoId, Enfermedad),
    dias_evolucion(CasoId, Dias),
    evolucion(Enfermedad, DiaMin, DiaMax),
    Dias >= DiaMin,
    Dias =< DiaMax.

% -----------------------------------------------------------------------------
%  4. cumple_criterios_minimos(CasoId, Enfermedad) — Regla r05
%     Cuenta recursivamente cuántas evidencias del criterio mínimo de la
%     enfermedad están presentes y verifica que alcancen el umbral requerido.
% -----------------------------------------------------------------------------
cumple_criterios_minimos(CasoId, Enfermedad) :-
    candidata(CasoId, Enfermedad),
    criterio_minimo(Enfermedad, ListaRequerida, MinimoCoincidencias),
    eliminar_duplicados(ListaRequerida, ListaUnica),
    contar_evidencias_presentes(CasoId, ListaUnica, Coincidencias),
    Coincidencias >= MinimoCoincidencias.

% -----------------------------------------------------------------------------
%  5. diagnostico_descartado(CasoId, Enfermedad, EvidenciaId) — Regla r06
%     Una candidata queda descartada cuando una evidencia del caso coincide con
%     el estado excluyente ('presente' o 'ausente') de exclusion/3.
% -----------------------------------------------------------------------------
diagnostico_descartado(CasoId, Enfermedad, EvidenciaId) :-
    candidata(CasoId, Enfermedad),
    exclusion(Enfermedad, EvidenciaId, EstadoExcluyente),
    evidencia(CasoId, EvidenciaId, _, EstadoExcluyente).

% -----------------------------------------------------------------------------
%  6. no_descartable(CasoId, Enfermedad) — Regla r07
%     Usa negación por fallo (\+): candidata que no tiene ningún criterio de
%     exclusión activado en el caso.
% -----------------------------------------------------------------------------
no_descartable(CasoId, Enfermedad) :-
    candidata(CasoId, Enfermedad),
    \+ diagnostico_descartado(CasoId, Enfermedad, _).

% -----------------------------------------------------------------------------
%  10. evidencias_de(CasoId, Enfermedad, ListaEvidencias) — Regla r02
%      Devuelve la lista plana (sin duplicados) de evidencias presentes en el
%      caso que respaldan a la enfermedad candidata.
% -----------------------------------------------------------------------------
evidencias_de(CasoId, Enfermedad, ListaEvidencias) :-
    candidata(CasoId, Enfermedad),
    findall(Ev, evidencia_relacionada(Enfermedad, Ev), Relacionadas),
    eliminar_duplicados(Relacionadas, RelacionadasUnicas),
    filtrar_evidencias_presentes(CasoId, RelacionadasUnicas, ListaEvidencias).

% -----------------------------------------------------------------------------
%  11. complicacion_posible(CasoId, Enfermedad, Complicacion) — Regla r08
%      Complicaciones o enfermedades asociadas de las candidatas viables
%      (no descartadas y con compatibilidad sintomática).
% -----------------------------------------------------------------------------
complicacion_posible(CasoId, Enfermedad, Complicacion) :-
    no_descartable(CasoId, Enfermedad),
    compatible_por_sintomas(CasoId, Enfermedad),
    complicacion(Enfermedad, Complicacion).

% -----------------------------------------------------------------------------
%  12. probabilidad(CasoId, Enfermedad, Nivel, Puntaje) — Regla r09
%      Calcula un puntaje ponderado entero de 0 a 100 para cada candidata:
%        - Si tiene criterio de exclusión activado -> Nivel = descartada, Puntaje = 0
%        - Si es no_descartable -> suma de 5 componentes:
%            * Evidencias relacionadas presentes: hasta 40 pts
%            * Síntomas cardinales presentes:     hasta 20 pts
%            * Factores de riesgo presentes:      hasta 15 pts
%            * Evolución temporal compatible:     10 pts
%            * Criterios mínimos cumplidos:       15 pts
%      Nivel con cortes (!): alta (>= 70), media (>= 35), baja (< 35).
% -----------------------------------------------------------------------------
probabilidad(CasoId, Enfermedad, Nivel, Puntaje) :-
    candidata(CasoId, Enfermedad),
    evaluar_probabilidad_candidata(CasoId, Enfermedad, Nivel, Puntaje).

evaluar_probabilidad_candidata(CasoId, Enfermedad, descartada, 0) :-
    diagnostico_descartado(CasoId, Enfermedad, _),
    !.
evaluar_probabilidad_candidata(CasoId, Enfermedad, Nivel, Puntaje) :-
    puntaje_evidencias_relacionadas(CasoId, Enfermedad, PEvidencias),
    puntaje_sintomas_cardinales(CasoId, Enfermedad, PCardinales),
    puntaje_factores_riesgo(CasoId, Enfermedad, PRiesgo),
    puntaje_evolucion_temporal(CasoId, Enfermedad, PEvolucion),
    puntaje_criterios_minimos(CasoId, Enfermedad, PCriterios),
    PuntajeBruto is PEvidencias + PCardinales + PRiesgo + PEvolucion + PCriterios,
    acotar_puntaje(PuntajeBruto, Puntaje),
    clasificar_nivel_puntaje(Puntaje, Nivel).

puntaje_evidencias_relacionadas(CasoId, Enfermedad, Puntos) :-
    findall(Ev, evidencia_relacionada(Enfermedad, Ev), ListaRel),
    eliminar_duplicados(ListaRel, Unicas),
    longitud_lista(Unicas, Total),
    Total > 0,
    !,
    contar_evidencias_presentes(CasoId, Unicas, Presentes),
    Puntos is round(40 * Presentes / Total).
puntaje_evidencias_relacionadas(_, _, 0).

puntaje_sintomas_cardinales(CasoId, Enfermedad, Puntos) :-
    findall(Ev, sintoma_cardinal(Enfermedad, Ev), ListaCard),
    eliminar_duplicados(ListaCard, Unicas),
    longitud_lista(Unicas, Total),
    Total > 0,
    !,
    contar_evidencias_presentes(CasoId, Unicas, Presentes),
    Puntos is round(20 * Presentes / Total).
puntaje_sintomas_cardinales(_, _, 0).

puntaje_factores_riesgo(CasoId, Enfermedad, Puntos) :-
    findall(Factor, factor_riesgo(Enfermedad, Factor), ListaFactores),
    eliminar_duplicados(ListaFactores, Unicos),
    longitud_lista(Unicos, Total),
    Total > 0,
    !,
    contar_antecedentes_presentes(CasoId, Unicos, Presentes),
    Puntos is round(15 * Presentes / Total).
puntaje_factores_riesgo(_, _, 0).

puntaje_evolucion_temporal(CasoId, Enfermedad, 10) :-
    compatible_por_evolucion(CasoId, Enfermedad),
    !.
puntaje_evolucion_temporal(_, _, 0).

puntaje_criterios_minimos(CasoId, Enfermedad, 15) :-
    cumple_criterios_minimos(CasoId, Enfermedad),
    !.
puntaje_criterios_minimos(_, _, 0).

acotar_puntaje(Bruto, 100) :-
    Bruto > 100,
    !.
acotar_puntaje(Bruto, 0) :-
    Bruto < 0,
    !.
acotar_puntaje(Bruto, Bruto).

clasificar_nivel_puntaje(Puntaje, alta) :-
    Puntaje >= 70,
    !.
clasificar_nivel_puntaje(Puntaje, media) :-
    Puntaje >= 35,
    !.
clasificar_nivel_puntaje(_, baja).

% -----------------------------------------------------------------------------
%  13. diagnostico_mas_probable(CasoId, Enfermedad) — Regla r10
%      Exige un máximo positivo único entre las candidatas que cumplen
%      los mínimos y no tienen exclusiones. Un empate deja el caso abierto.
% -----------------------------------------------------------------------------
diagnostico_mas_probable(CasoId, Enfermedad) :-
    caso(CasoId, _, _, _),
    findall(
        [Cand, Puntaje],
        (   no_descartable(CasoId, Cand),
            cumple_criterios_minimos(CasoId, Cand),
            probabilidad(CasoId, Cand, _, Puntaje),
            Puntaje > 0
        ),
        CandidatasPuntuadas
    ),
    CandidatasPuntuadas \= [],
    mejor_candidata_puntaje(CandidatasPuntuadas, Enfermedad, Maximo),
    \+ (member([Otra, Maximo], CandidatasPuntuadas), Otra \= Enfermedad).

% -----------------------------------------------------------------------------
%  linea_temporal(CasoId, ListaOrdenada)
%      Devuelve la lista plana de identificadores de evidencias presentes en
%      el caso, ordenadas ascendentemente por día de inicio mediante inserción
%      recursiva estable.
% -----------------------------------------------------------------------------
linea_temporal(CasoId, ListaOrdenada) :-
    caso(CasoId, _, _, _),
    findall(
        [Dia, EvidenciaId],
        (   inicio_evidencia(CasoId, EvidenciaId, Dia),
            evidencia(CasoId, EvidenciaId, _, presente)
        ),
        ParesDiaEvidencia
    ),
    ordenar_pares_por_dia(ParesDiaEvidencia, ParesOrdenados),
    extraer_segundos_elementos(ParesOrdenados, ListaConPosiblesDuplicados),
    eliminar_duplicados(ListaConPosiblesDuplicados, ListaOrdenada).
