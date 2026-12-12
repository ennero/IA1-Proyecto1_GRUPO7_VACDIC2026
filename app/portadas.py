"""Catálogo local de ilustraciones. Las palabras solo orientan la selección visual."""
PORTADAS = {
    "01": ("Dolor de cabeza", "cabeza cefalea migrana jaqueca"),
    "02": ("Tos", "tos bronquitis gripe influenza"),
    "03": ("Dolor de pecho", "pecho toracico cardiaco corazon"),
    "04": ("Garganta", "garganta faringitis amigdalitis"),
    "05": ("Irritación ocular", "ojo ocular conjuntivitis vision"),
    "06": ("Dolor dental", "muela dental diente caries"),
    "07": ("Dolor de oído", "oido otitis audicion"),
    "08": ("Articulaciones", "muneca mano articular artritis"),
    "09": ("Dolor de cuello", "cuello espalda muscular cervical"),
    "10": ("Sed", "sed deshidratacion diabetes"),
    "11": ("Fiebre", "fiebre febril temperatura dengue"),
    "12": ("Malestar abdominal", "abdomen abdominal digestivo estomago gastritis diarrea vomito colico"),
    "13": ("Irritación de piel", "piel cutaneo erupcion sarpullido dermatitis picazon"),
    "14": ("Mareo", "mareo vertigo desmayo nausea"),
    "15": ("Falta de aire", "asma respirar respiratorio disnea pulmon"),
    "16": ("Cansancio", "sueno fatiga agotamiento anemia insomnio"),
    "17": ("Radiografía", "radiografia rayos fractura"),
    "18": ("Laboratorio", "laboratorio muestra analisis infeccion"),
    "19": ("Estornudos", "estornudo rinitis alergia nasal congestion resfriado"),
    "20": ("Detective clínico", ""),
}

ORIGINALES = {
    "caso_fiebre": "Fiebre y dolor de cuerpo",
    "caso_respiratorio": "Problema respiratorio",
    "caso_digestivo": "Malestar digestivo",
}


def archivo(portada):
    if portada in ORIGINALES:
        return f"img/{portada}.webp"
    return f"img/portadas/{portada if portada in PORTADAS else '20'}.webp"
