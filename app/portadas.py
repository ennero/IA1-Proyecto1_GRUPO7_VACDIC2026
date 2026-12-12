"""Catálogo local de ilustraciones. Las palabras solo orientan la selección visual."""
import re
import unicodedata

PORTADAS = {
    "01": ("Dolor de cabeza", "cabeza cefalea migrana jaqueca"),
    "02": ("Tos", "tos bronquitis gripe influenza gripa catarro bronquial"),
    "03": ("Dolor de pecho", "pecho toracico cardiaco corazon"),
    "04": ("Garganta", "garganta faringitis amigdalitis"),
    "05": ("Irritación ocular", "ojo ocular conjuntivitis vision"),
    "06": ("Dolor dental", "muela dental diente caries"),
    "07": ("Dolor de oído", "oido otitis audicion"),
    "08": ("Articulaciones", "muneca mano articular articulacion artritis rodilla"),
    "09": ("Dolor de cuello", "cuello espalda muscular cervical"),
    "10": ("Sed", "sed deshidratacion diabetes"),
    "11": ("Fiebre", "fiebre febril temperatura dengue calentura pirexia"),
    "12": ("Malestar abdominal", "abdomen abdominal digestivo estomago gastritis diarrea vomito colico intestinal gastroenteritis"),
    "13": ("Irritación de piel", "piel cutaneo cutanea erupcion sarpullido dermatitis picazon"),
    "14": ("Mareo", "mareo vertigo desmayo nausea"),
    "15": ("Falta de aire", "asma respirar respiratorio respiratoria disnea pulmon neumonia ahogo respiracion"),
    "16": ("Cansancio", "sueno fatiga agotamiento anemia insomnio"),
    "17": ("Radiografía", "radiografia rayos fractura"),
    "18": ("Laboratorio", "laboratorio muestra analisis infeccion"),
    "19": ("Estornudos", "estornudo rinitis alergia alergica nasal congestion resfriado"),
    "20": ("Detective clínico", ""),
}

ESCENAS = (
    "Lupa y mapa", "Teléfono", "Sombrero", "Bajo la farola", "Estetoscopio",
    "Botica", "Maletín", "Máquina de escribir", "El callejón", "Hospital",
    "Fotografías", "Lámpara", "Huella", "Cámara", "Cartas",
    "Pasillo", "Fichero", "Estación", "Ventana", "Pluma",
    "Reloj", "Microscopio", "Tubos de ensayo", "Prismáticos", "El médico",
    "Automóvil", "Llave", "Biblioteca", "El arco", "Consultorio",
)
PORTADAS.update({str(i): (titulo, "") for i, titulo in enumerate(ESCENAS, 21)})
GENERICAS = tuple(k for k, (_, palabras) in PORTADAS.items() if not palabras)

ORIGINALES = {
    "caso_fiebre": "Fiebre y dolor de cuerpo",
    "caso_respiratorio": "Problema respiratorio",
    "caso_digestivo": "Malestar digestivo",
}


def archivo(portada):
    if portada in ORIGINALES:
        return f"img/{portada}.webp"
    return f"img/portadas/{portada if portada in PORTADAS else '20'}.webp"


def _distancia(a, b):
    """Distancia de edición con intercambio de letras contiguas."""
    anterior = list(range(len(b) + 1))
    previa = None
    for i, x in enumerate(a, 1):
        fila = [i]
        for j, y in enumerate(b, 1):
            costo = min(fila[-1] + 1, anterior[j] + 1, anterior[j - 1] + (x != y))
            if i > 1 and j > 1 and x == b[j - 2] and y == a[i - 2]:
                costo = min(costo, previa[j - 2] + 1)
            fila.append(costo)
        previa, anterior = anterior, fila
    return anterior[-1]


def sugerir(titulo, usadas):
    """Prefiere coincidencias exactas. Las escenas neutras cubren los 30 casos."""
    normal = unicodedata.normalize("NFD", titulo.casefold())
    palabras = re.findall("[a-z]+", "".join(c for c in normal if not unicodedata.combining(c)))
    candidatas = []
    for clave, (_, terminos) in PORTADAS.items():
        if clave in usadas:
            continue
        for termino in terminos.split():
            for posicion, palabra in enumerate(palabras):
                if palabra in (termino, termino + "s", termino + "es"):
                    candidatas.append((0, posicion, clave))
                    break
                # Evitar falsos positivos con palabras breves como «tos» o «sed».
                limite = 2 if len(termino) >= 9 else 1
                if min(len(termino), len(palabra)) < 4 or abs(len(termino) - len(palabra)) > limite:
                    continue
                distancia = _distancia(palabra, termino)
                if distancia <= limite:
                    candidatas.append((distancia, posicion, clave))
    if candidatas:
        return min(candidatas)[2]
    return next(k for k in GENERICAS if k not in usadas)
