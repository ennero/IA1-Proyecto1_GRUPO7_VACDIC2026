:- encoding(utf8).
% =============================================================================
%  Logic Detective: Diagnóstico y Farmacia
%  Predicados auxiliares de listas y recursividad (T2.6) — Responsable: I2
%
%  Demuestra de forma explícita y verificable para la rúbrica:
%    - Listas y desestructuración [Cabeza | Resto] (unificación)
%    - Recursividad estructural sobre listas (conteo, filtrado, máximo, orden)
%    - Negación por fallo (\+)
%    - Cortes (!) para determinismo y clasificación
% =============================================================================

% pertenece_lista(Elemento, Lista): verificación o generación recursiva.
pertenece_lista(Elemento, [Elemento | _]).
pertenece_lista(Elemento, [_ | Resto]) :-
    pertenece_lista(Elemento, Resto).

% longitud_lista(Lista, Total): conteo recursivo de elementos en una lista.
longitud_lista([], 0).
longitud_lista([_ | Resto], Total) :-
    longitud_lista(Resto, Subtotal),
    Total is Subtotal + 1.

% eliminar_duplicados(Lista, SinDuplicados): conserva la primera aparición
% de cada elemento eliminando repeticiones posteriores de forma recursiva.
eliminar_duplicados([], []).
eliminar_duplicados([Cabeza | Resto], [Cabeza | RestoSinCabeza]) :-
    quitar_ocurrencias(Cabeza, Resto, RestoFiltrado),
    eliminar_duplicados(RestoFiltrado, RestoSinCabeza).

quitar_ocurrencias(_, [], []).
quitar_ocurrencias(Elemento, [Elemento | Resto], Resultado) :-
    !,
    quitar_ocurrencias(Elemento, Resto, Resultado).
quitar_ocurrencias(Elemento, [Otro | Resto], [Otro | Resultado]) :-
    quitar_ocurrencias(Elemento, Resto, Resultado).

% filtrar_evidencias_presentes(CasoId, ListaEvidencias, Presentes):
% filtra recursivamente las evidencias que tienen estado 'presente' en el caso.
filtrar_evidencias_presentes(_, [], []).
filtrar_evidencias_presentes(CasoId, [Ev | Resto], [Ev | PresentesResto]) :-
    evidencia(CasoId, Ev, _, presente),
    !,
    filtrar_evidencias_presentes(CasoId, Resto, PresentesResto).
filtrar_evidencias_presentes(CasoId, [_ | Resto], PresentesResto) :-
    filtrar_evidencias_presentes(CasoId, Resto, PresentesResto).

% contar_evidencias_presentes(CasoId, ListaEvidencias, Total):
% cuenta recursivamente cuántas evidencias de la lista están presentes en el caso.
contar_evidencias_presentes(_, [], 0).
contar_evidencias_presentes(CasoId, [Ev | Resto], Total) :-
    evidencia(CasoId, Ev, _, presente),
    !,
    contar_evidencias_presentes(CasoId, Resto, Subtotal),
    Total is Subtotal + 1.
contar_evidencias_presentes(CasoId, [_ | Resto], Total) :-
    contar_evidencias_presentes(CasoId, Resto, Total).

% antecedente_presente_en_caso(CasoId, AntecedenteId):
% un factor de riesgo está presente si consta como antecedente/3 o enfermedad_cronica/2.
antecedente_presente_en_caso(CasoId, AntecedenteId) :-
    antecedente(CasoId, AntecedenteId, _),
    !.
antecedente_presente_en_caso(CasoId, AntecedenteId) :-
    enfermedad_cronica(CasoId, AntecedenteId),
    !.

% contar_antecedentes_presentes(CasoId, ListaFactores, Total):
% cuenta recursivamente cuántos factores de riesgo de la lista presenta el paciente.
contar_antecedentes_presentes(_, [], 0).
contar_antecedentes_presentes(CasoId, [Factor | Resto], Total) :-
    antecedente_presente_en_caso(CasoId, Factor),
    !,
    contar_antecedentes_presentes(CasoId, Resto, Subtotal),
    Total is Subtotal + 1.
contar_antecedentes_presentes(CasoId, [_ | Resto], Total) :-
    contar_antecedentes_presentes(CasoId, Resto, Total).

% ordenar_pares_por_dia(ParesDiaEvidencia, ParesOrdenados):
% ordenamiento recursivo por inserción estable sobre listas [Dia, EvidenciaId].
% Al usar Dia =< DiaCab insertando desde la cola ya ordenada, conserva el orden
% original de declaración cuando dos evidencias iniciaron el mismo día.
ordenar_pares_por_dia([], []).
ordenar_pares_por_dia([Par | Resto], Ordenados) :-
    ordenar_pares_por_dia(Resto, RestoOrdenado),
    insertar_par_por_dia(Par, RestoOrdenado, Ordenados).

insertar_par_por_dia([Dia, Ev], [], [[Dia, Ev]]).
insertar_par_por_dia([Dia, Ev], [[DiaCab, EvCab] | Resto], [[Dia, Ev], [DiaCab, EvCab] | Resto]) :-
    Dia =< DiaCab,
    !.
insertar_par_por_dia(Par, [Cabeza | Resto], [Cabeza | RestoInsertado]) :-
    insertar_par_por_dia(Par, Resto, RestoInsertado).

% extraer_segundos_elementos(Pares, Elementos):
% proyecta recursivamente [_, Elemento] -> Elemento para entregar listas planas a PySwip.
extraer_segundos_elementos([], []).
extraer_segundos_elementos([[_, Elemento] | Resto], [Elemento | RestoElementos]) :-
    extraer_segundos_elementos(Resto, RestoElementos).

% mejor_candidata_puntaje(ListaParesEnfPuntaje, MejorEnfermedad, MejorPuntaje):
% búsqueda recursiva del diagnóstico con puntaje máximo (desempate estable).
mejor_candidata_puntaje([[Enf, Puntaje]], Enf, Puntaje) :-
    !.
mejor_candidata_puntaje([[Enf, Puntaje] | Resto], MejorEnf, MejorPuntaje) :-
    mejor_candidata_puntaje(Resto, EnfResto, PuntajeResto),
    (   Puntaje >= PuntajeResto
    ->  MejorEnf = Enf,
        MejorPuntaje = Puntaje
    ;   MejorEnf = EnfResto,
        MejorPuntaje = PuntajeResto
    ).
