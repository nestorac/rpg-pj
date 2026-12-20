#!/usr/bin/env python3
"""Rellena la ficha PDF de D&D 5e a partir de datos de ejemplo."""

from pypdf import PdfReader, PdfWriter
from pypdf.generic import BooleanObject, NameObject

# Datos de la ficha de prueba (Thorin)
DATOS = {
    "CharacterName": "Thorin Hacha de Piedra",
    "PlayerName": "Néstor",
    "ClassLevel": "Guerrero 3",
    "Background": "Soldado",
    "Race ": "Enano",
    "Alignment": "Legal Bueno",
    "XP": "900",
    "ProfBonus": "+2",
    "STRscore": "16",
    "STRbonus": "+3",
    "DEXscore": "12",
    "DEXbonus": "+1",
    "CONscore": "16",
    "CONbonus": "+3",
    "INTscore": "10",
    "INTbonus": "+0",
    "WISscore": "13",
    "WISbonus": "+1",
    "CHAscore": "8",
    "CHAbonus": "-1",
    "AC": "16",
    "Initiative": "+1",
    "Speed": "25",
    "HPMax": "28",
    "HPCurrent": "28",
    "HDTotal": "3d10",
    "PersonalityTraits ": "Soy siempre educado y respetuoso, especialmente con los ancianos.",
    "Ideals": "Deber. Es mi deber proteger a los míos.",
    "Bonds": "Lucharé hasta el final por mi clan y por la montaña.",
    "Flaws": "Confío demasiado en mi fuerza y subestimo a los rivales astutos.",
    "Features and Traits": "Competencias: Armaduras ligeras, medias y pesadas; escudos; armas simples y marciales; herramientas de herrero.\nIdiomas: Común, Enano.",
    "Equipment": "Hacha de batalla\nHacha de mano\nBallesta ligera + 20 virotes\nCota de malla\nEscudo\nMochila de explorador\nHerramientas de herrero\n15 mo",
    "CharacterAppearance": "Enano de mediana edad, barba trenzada con anillos de hierro, cicatriz en la ceja izquierda.",
    "Backstory": "Thorin sirvió como soldado en la guardia de su clan durante años. Tras una emboscada orca en la que perdió a varios compañeros, juró no volver a subestimar a sus enemigos.",
    "Allies": "Clan de la Roca Roja\nCompañeros de armas de la última campaña",
    # Habilidades (valores)
    "Athletics": "+5",
    "Perception": "+3",
    "Passive": "13",
    # Ataques (simplificado)
    "Wpn Name": "Hacha de batalla",
    "Wpn1 AtkBonus": "+5",
    "Wpn1 Damage": "1d8+3 cortante",
    "Wpn Name 2": "Hacha de mano",
    "Wpn2 AtkBonus": "+5",
    "Wpn2 Damage": "1d6+3 cortante",
}

def rellenar(pdf_entrada, pdf_salida):
    reader = PdfReader(pdf_entrada)
    writer = PdfWriter()
    writer.append(reader)

    # Rellenar campos
    for page in writer.pages:
        writer.update_page_form_field_values(page, DATOS)

    # Asegurar que los valores se muestren
    if "/AcroForm" in writer._root_object:
        writer._root_object["/AcroForm"].update(
            {NameObject("/NeedAppearances"): BooleanObject(True)}
        )

    with open(pdf_salida, "wb") as f:
        writer.write(f)
    print(f"PDF rellenado guardado en: {pdf_salida}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) != 3:
        print("Uso: rellenar.py <entrada.pdf> <salida.pdf>")
        sys.exit(1)
    rellenar(sys.argv[1], sys.argv[2])
