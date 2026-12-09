:- encoding(utf8).
% =============================================================================
%  Logic Detective: Diagnóstico y Farmacia
%  Explicación lógica, pistas y listado de base — Contrato ejecutable (T2.1)
%  Las reglas reales de inferencia se implementan en T2.7 sin cambiar firmas.
%
%  Predicados cubiertos (sección 4.4 de docs/convenciones.md):
%   16. explicacion(CasoId, Conclusion, ListaReglaIds)
%    —  pista(CasoId, TextoPista)
%    —  listar_base(Tipo, Lista)
% =============================================================================

% 16. explicacion(CasoId, Conclusion, ListaReglaIds)
explicacion(caso_fiebre, dengue, [r01, r02, r03, r04, r05]).
explicacion(caso_fiebre, tratamiento, [r06]).

explicacion(caso_digestivo, amebiasis, [r01, r02, r03, r04, r05]).
explicacion(caso_digestivo, tratamiento, [r06]).

explicacion(caso_respiratorio, rinitis_alergica, [r01, r02, r03, r04, r05]).
explicacion(caso_respiratorio, tratamiento, [r06]).

% pista(CasoId, 'Texto de la pista')
pista(caso_fiebre,
    'Revise el antecedente de viaje reciente y solicite la prueba rápida NS1 antes de considerar un AINE.').
pista(caso_digestivo,
    'Compare los diez días de evolución con el resultado del examen coproparasitológico y verifique si hay embarazo.').
pista(caso_respiratorio,
    'Contraste lo que declara la paciente sobre exposición al polen y estornudos con lo que observó su familiar.').

% listar_base(Tipo, Lista)
% Devuelve listas de identificadores atómicos para la vista administrativa.
listar_base(casos, [caso_fiebre, caso_digestivo, caso_respiratorio]).
listar_base(enfermedades, [
    dengue, influenza, covid19, faringitis_bacteriana,
    gastroenteritis_viral, intoxicacion_alimentaria, amebiasis, gastritis,
    resfriado_comun, rinitis_alergica, sinusitis, bronquitis
]).
listar_base(medicamentos, [
    paracetamol_500, ibuprofeno_400, naproxeno_250, acido_acetilsalicilico_500,
    oseltamivir_75, nirmatrelvir_ritonavir, amoxicilina_500, azitromicina_500,
    doxiciclina_100, sales_rehidratacion_oral, loperamida_2, ondansetron_4,
    metronidazol_500, tinidazol_500, paromomicina_250, omeprazol_20,
    famotidina_20, antiacido_al_mg, loratadina_10, cetirizina_10,
    fluticasona_nasal, pseudoefedrina_60, solucion_salina_nasal,
    dextrometorfano_15, ambroxol_30, salbutamol_inhalador
]).
listar_base(reglas, [r01, r02, r03, r04, r05, r06]).
