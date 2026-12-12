:- encoding(utf8).
% =============================================================================
%  Logic Detective: Diagnóstico y Farmacia
%  Reglas de contradicciones y signos de alarma (T2.7) — Responsable: I2
%
%  Contrato: docs/tecnica/convenciones.md, sección 4.4.
%  Predicados públicos consumidos por Python (sin términos compuestos):
%    7. contradiccion_declaraciones(CasoId, DeclId1, DeclId2)
%    8. contradiccion_evidencia(CasoId, DeclId, EvidenciaId)
%    9. alarma(CasoId, EvidenciaId) y requiere_referencia(CasoId)
% =============================================================================

% -----------------------------------------------------------------------------
%  7. contradiccion_declaraciones(CasoId, DeclId1, DeclId2) — Regla r11
%     Detecta mediante unificación de Sobre dos declaraciones del mismo caso
%     en las que una niega ('no') y otra confirma ('si') el mismo antecedente
%     o evidencia. Fijar (no, si) evita pares simétricos duplicados.
% -----------------------------------------------------------------------------
contradiccion_declaraciones(CasoId, DeclId1, DeclId2) :-
    declaracion(CasoId, DeclId1, _, Sobre, no),
    declaracion(CasoId, DeclId2, _, Sobre, si),
    DeclId1 \= DeclId2.

% -----------------------------------------------------------------------------
%  8. contradiccion_evidencia(CasoId, DeclId, EvidenciaId) — Regla r12
%     Detecta declaraciones cuyo valor ('no' o 'si') choca con el estado real
%     ('presente' o 'ausente') registrado en la evidencia clínica del caso.
% -----------------------------------------------------------------------------
contradiccion_evidencia(CasoId, DeclId, EvidenciaId) :-
    declaracion(CasoId, DeclId, _, EvidenciaId, ValorDeclarado),
    evidencia(CasoId, EvidenciaId, _, EstadoReal),
    valor_contradice_estado_clinico(ValorDeclarado, EstadoReal).

valor_contradice_estado_clinico(no, presente).
valor_contradice_estado_clinico(si, ausente).

% -----------------------------------------------------------------------------
%  9a. alarma(CasoId, EvidenciaId) — Regla r13
%      Identifica evidencias presentes en el caso catalogadas como signo o
%      síntoma de alarma médica.
% -----------------------------------------------------------------------------
alarma(CasoId, EvidenciaId) :-
    evidencia(CasoId, EvidenciaId, _, presente),
    sintoma_alarma(EvidenciaId).

% -----------------------------------------------------------------------------
%  9b. requiere_referencia(CasoId) — Regla r13
%      Un paciente debe ser referido a valoración médica presencial si presenta
%      al menos un signo de alarma o si no existe ningún medicamento seguro
%      disponible para su diagnóstico y perfil clínico.
% -----------------------------------------------------------------------------
requiere_referencia(CasoId) :-
    caso(CasoId, _, _, _),
    motivo_de_referencia_medica(CasoId).

motivo_de_referencia_medica(CasoId) :-
    alarma(CasoId, _),
    !.
motivo_de_referencia_medica(CasoId) :-
    \+ diagnostico_mas_probable(CasoId, _),
    !.
motivo_de_referencia_medica(CasoId) :-
    tratamiento_recomendado(CasoId, []),
    !.
