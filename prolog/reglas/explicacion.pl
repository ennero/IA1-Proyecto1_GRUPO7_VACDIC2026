:- encoding(utf8).
% =============================================================================
%  Logic Detective: Diagnóstico y Farmacia
%  Explicación lógica, pistas dinámicas y listado de base (T2.7) — Resp.: I2
%
%  Contrato: docs/tecnica/convenciones.md, sección 4.4.
%  Predicados públicos consumidos por Python (sin términos compuestos):
%   16. explicacion(CasoId, Conclusion, ListaReglaIds)
%    —  pista(CasoId, TextoPista)
%    —  listar_base(Tipo, Lista)
% =============================================================================

% Deduplicación recursiva local preservando orden de activación.
lista_unica_explicacion([], []).
lista_unica_explicacion([Cabeza | Resto], [Cabeza | RestoSinCabeza]) :-
    quitar_repetidos_explicacion(Cabeza, Resto, Filtrado),
    lista_unica_explicacion(Filtrado, RestoSinCabeza).

quitar_repetidos_explicacion(_, [], []).
quitar_repetidos_explicacion(Elem, [Elem | Resto], Resultado) :-
    !,
    quitar_repetidos_explicacion(Elem, Resto, Resultado).
quitar_repetidos_explicacion(Elem, [Otro | Resto], [Otro | Resultado]) :-
    quitar_repetidos_explicacion(Elem, Resto, Resultado).

% -----------------------------------------------------------------------------
%  16. explicacion(CasoId, Conclusion, ListaReglaIds)
%      Recopila dinámicamente los identificadores de regla (r01..r20) que se
%      activaron efectivamente para:
%        1) El diagnóstico más probable del caso (Conclusion = Enfermedad)
%        2) La recomendación terapéutica y seguridad (Conclusion = tratamiento)
% -----------------------------------------------------------------------------
explicacion(CasoId, Enfermedad, ListaReglaIds) :-
    diagnostico_mas_probable(CasoId, Enfermedad),
    findall(ReglaId, regla_diagnostica_activada(CasoId, Enfermedad, ReglaId), Reglas),
    lista_unica_explicacion(Reglas, ListaReglaIds),
    ListaReglaIds \= [].

explicacion(CasoId, tratamiento, ListaReglaIds) :-
    caso(CasoId, _, _, _),
    findall(ReglaId, regla_tratamiento_activada(CasoId, ReglaId), Reglas),
    lista_unica_explicacion(Reglas, ListaReglaIds),
    ListaReglaIds \= [].

% Reglas activadas durante el razonamiento diagnóstico (r01..r13)
regla_diagnostica_activada(CasoId, Enfermedad, r01) :-
    compatible_por_sintomas(CasoId, Enfermedad),
    regla(r01, _).
regla_diagnostica_activada(CasoId, Enfermedad, r02) :-
    evidencias_de(CasoId, Enfermedad, Evidencias),
    Evidencias \= [],
    regla(r02, _).
regla_diagnostica_activada(CasoId, Enfermedad, r03) :-
    compatible_por_antecedentes(CasoId, Enfermedad),
    regla(r03, _).
regla_diagnostica_activada(CasoId, Enfermedad, r04) :-
    compatible_por_evolucion(CasoId, Enfermedad),
    regla(r04, _).
regla_diagnostica_activada(CasoId, Enfermedad, r05) :-
    cumple_criterios_minimos(CasoId, Enfermedad),
    regla(r05, _).
regla_diagnostica_activada(CasoId, _, r06) :-
    once(diagnostico_descartado(CasoId, _, _)),
    regla(r06, _).
regla_diagnostica_activada(CasoId, Enfermedad, r07) :-
    no_descartable(CasoId, Enfermedad),
    regla(r07, _).
regla_diagnostica_activada(CasoId, Enfermedad, r08) :-
    once(complicacion_posible(CasoId, Enfermedad, _)),
    regla(r08, _).
regla_diagnostica_activada(CasoId, Enfermedad, r09) :-
    once(probabilidad(CasoId, Enfermedad, _, _)),
    regla(r09, _).
regla_diagnostica_activada(CasoId, Enfermedad, r10) :-
    diagnostico_mas_probable(CasoId, Enfermedad),
    regla(r10, _).
regla_diagnostica_activada(CasoId, _, r11) :-
    once(contradiccion_declaraciones(CasoId, _, _)),
    regla(r11, _).
regla_diagnostica_activada(CasoId, _, r12) :-
    once(contradiccion_evidencia(CasoId, _, _)),
    regla(r12, _).
regla_diagnostica_activada(CasoId, _, r13) :-
    once(alarma(CasoId, _)),
    regla(r13, _).

% Reglas activadas durante la evaluación terapéutica (r13..r20)
regla_tratamiento_activada(CasoId, r14) :-
    once(medicamento_indicado(CasoId, _)),
    regla(r14, _).
regla_tratamiento_activada(CasoId, r15) :-
    once(medicamento_descartado(CasoId, _, alergia, _)),
    regla(r15, _).
regla_tratamiento_activada(CasoId, r16) :-
    once(medicamento_descartado(CasoId, _, contraindicacion, _)),
    regla(r16, _).
regla_tratamiento_activada(CasoId, r17) :-
    once(medicamento_descartado(CasoId, _, edad, _)),
    regla(r17, _).
regla_tratamiento_activada(CasoId, r18) :-
    once(medicamento_descartado(CasoId, _, embarazo, _)),
    regla(r18, _).
regla_tratamiento_activada(CasoId, r19) :-
    once(medicamento_descartado(CasoId, _, interaccion, _)),
    regla(r19, _).
regla_tratamiento_activada(CasoId, r20) :-
    once((
        tratamiento_recomendado(CasoId, Meds), Meds \= []
    ;   alternativa(CasoId, _, _)
    )),
    regla(r20, _).
regla_tratamiento_activada(CasoId, r13) :-
    requiere_referencia(CasoId),
    regla(r13, _).

% -----------------------------------------------------------------------------
%  pista(CasoId, TextoPista)
%      Genera dinámicamente una pista de investigación clínica a partir de las
%      contradicciones detectadas y las pruebas diagnósticas del caso, sin
%      revelar directamente el nombre del diagnóstico final.
% -----------------------------------------------------------------------------
pista(CasoId, TextoPista) :-
    caso(CasoId, _, _, _),
    construir_pista_caso(CasoId, TextoPista).

construir_pista_caso(CasoId, TextoPista) :-
    contradiccion_declaraciones(CasoId, Decl1, _),
    declaracion(CasoId, Decl1, _, SobreDecl, _),
    texto_legible_id(SobreDecl, TxtSobre),
    contradiccion_evidencia(CasoId, _, EvidContradicha),
    texto_legible_id(EvidContradicha, TxtEvid),
    evidencia(CasoId, PruebaId, prueba, presente),
    texto_legible_id(PruebaId, TxtPrueba),
    !,
    atomic_list_concat([
        'Contraste las declaraciones sobre "', TxtSobre,
        '" con el hallazgo clínico de "', TxtEvid,
        '" y solicite "', TxtPrueba,
        '" antes de decidir el diagnóstico y tratamiento.'
    ], TextoPista).

construir_pista_caso(CasoId, TextoPista) :-
    contradiccion_declaraciones(CasoId, Decl1, _),
    declaracion(CasoId, Decl1, _, SobreDecl, _),
    texto_legible_id(SobreDecl, TxtSobre),
    !,
    atomic_list_concat([
        'Interrogue tanto al paciente como a su familiar: existen versiones opuestas respecto a "',
        TxtSobre, '".'
    ], TextoPista).

construir_pista_caso(CasoId, TextoPista) :-
    evidencia(CasoId, PruebaId, prueba, _),
    texto_legible_id(PruebaId, TxtPrueba),
    !,
    atomic_list_concat([
        'Examine los signos cardinales, revise las restricciones del paciente y solicite "',
        TxtPrueba, '" para confirmar su hipótesis.'
    ], TextoPista).

construir_pista_caso(_, 'Revise los antecedentes de riesgo, la evolución en días y las alergias o condiciones del paciente.').

texto_legible_id(Id, Texto) :-
    texto(Id, Texto),
    !.
texto_legible_id(Id, Texto) :-
    enfermedad(Id, Texto),
    !.
texto_legible_id(Id, Id).

% -----------------------------------------------------------------------------
%  listar_base(Tipo, Lista)
%      Exporta dinámicamente listas planas de identificadores cargados en la
%      base de conocimiento para la vista administrativa (/admin/base-conocimiento),
%      reflejando en tiempo real cualquier alta, edición o baja del administrador.
% -----------------------------------------------------------------------------
listar_base(casos, Lista) :-
    findall(CasoId, caso(CasoId, _, _, _), Bruta),
    lista_unica_explicacion(Bruta, Lista).

listar_base(enfermedades, Lista) :-
    findall(EnfId, enfermedad(EnfId, _), Bruta),
    lista_unica_explicacion(Bruta, Lista).

listar_base(medicamentos, Lista) :-
    findall(MedId, medicamento(MedId, _, _, _), Bruta),
    lista_unica_explicacion(Bruta, Lista).

listar_base(reglas, Lista) :-
    findall(ReglaId, regla(ReglaId, _), Bruta),
    lista_unica_explicacion(Bruta, Lista).

listar_base(alarmas, Lista) :-
    findall(EvId, sintoma_alarma(EvId), Bruta),
    lista_unica_explicacion(Bruta, Lista).

listar_base(evidencias, Lista) :-
    findall(EvId, evidencia(_, EvId, _, _), Bruta),
    lista_unica_explicacion(Bruta, Lista).

listar_base(antecedentes, Lista) :-
    findall(AntId, antecedente(_, AntId, _), Bruta),
    lista_unica_explicacion(Bruta, Lista).
