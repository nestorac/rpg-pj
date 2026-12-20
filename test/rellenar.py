#!/usr/bin/env python3
"""Rellena la ficha PDF de D&D 5e a partir de un archivo Markdown."""

import re
import sys
from pathlib import Path
from pypdf import PdfReader, PdfWriter
from pypdf.generic import BooleanObject, NameObject

def extraer_campo(texto, etiqueta):
    """Extrae el valor de un campo en formato **Etiqueta:** valor"""
    patron = rf"\*\*{re.escape(etiqueta)}:\*\*\s*(.+)"
    m = re.search(patron, texto)
    return m.group(1).strip() if m else ""

def extraer_tabla_caracteristicas(texto):
    """Extrae puntuaciones y modificadores de la tabla de características."""
    datos = {}
    # Busca líneas de la tabla
    lineas = re.findall(r"^\|\s*(\w+)\s*\|\s*(\d+)\s*\|\s*([+-]?\d+)\s*\|", texto, re.M)
    mapa = {
        "Fuerza": ("STRscore", "STRbonus"),
        "Destreza": ("DEXscore", "DEXbonus"),
        "Constitución": ("CONscore", "CONbonus"),
        "Inteligencia": ("INTscore", "INTbonus"),
        "Sabiduría": ("WISscore", "WISbonus"),
        "Carisma": ("CHAscore", "CHAbonus"),
    }
    for nombre, score, mod in lineas:
        if nombre in mapa:
            skey, mkey = mapa[nombre]
            datos[skey] = score
            datos[mkey] = mod if mod.startswith(("+", "-")) else f"+{mod}"
    return datos

def parsear_md(ruta_md):
    texto = Path(ruta_md).read_text(encoding="utf-8")
    datos = {}

    # Campos básicos
    datos["CharacterName"] = extraer_campo(texto, "Nombre del personaje")
    datos["PlayerName"] = extraer_campo(texto, "Nombre del jugador")
    datos["ClassLevel"] = extraer_campo(texto, "Clase y nivel")
    datos["Background"] = extraer_campo(texto, "Trasfondo")
    datos["Race "] = extraer_campo(texto, "Raza")
    datos["Alignment"] = extraer_campo(texto, "Alineamiento")
    datos["XP"] = extraer_campo(texto, "Puntos de experiencia")
    datos["ProfBonus"] = extraer_campo(texto, "Bonificador por competencia")

    # Características
    datos.update(extraer_tabla_caracteristicas(texto))

    # Combate
    datos["AC"] = extraer_campo(texto, "Clase de armadura").split()[0] if extraer_campo(texto, "Clase de armadura") else ""
    datos["Initiative"] = extraer_campo(texto, "Iniciativa")
    datos["Speed"] = extraer_campo(texto, "Velocidad").split()[0] if extraer_campo(texto, "Velocidad") else ""
    datos["HPMax"] = extraer_campo(texto, "Puntos de golpe máximos")
    datos["HPCurrent"] = extraer_campo(texto, "Puntos de golpe actuales")
    datos["HDTotal"] = extraer_campo(texto, "Dados de golpe")

    # Rasgos
    datos["PersonalityTraits "] = extraer_campo(texto, "Rasgos de personalidad")
    datos["Ideals"] = extraer_campo(texto, "Ideales")
    datos["Bonds"] = extraer_campo(texto, "Vínculos")
    datos["Flaws"] = extraer_campo(texto, "Defectos")

    # Textos largos
    m = re.search(r"## Otras competencias e idiomas\n\n(.*?)(?=\n##|\n---|\Z)", texto, re.S)
    if m:
        datos["Features and Traits"] = m.group(1).strip()

    m = re.search(r"## Equipo\n\n(.*?)(?=\n##|\n---|\Z)", texto, re.S)
    if m:
        datos["Equipment"] = m.group(1).strip().replace("- ", "")

    m = re.search(r"## Aspecto del personaje\n\n(.*?)(?=\n##|\n---|\Z)", texto, re.S)
    if m:
        datos["CharacterAppearance"] = m.group(1).strip()

    m = re.search(r"## Historia del personaje\n\n(.*?)(?=\n##|\n---|\Z)", texto, re.S)
    if m:
        datos["Backstory"] = m.group(1).strip()

    m = re.search(r"## Aliados y organizaciones\n\n(.*?)(?=\n##|\n---|\Z)", texto, re.S)
    if m:
        datos["Allies"] = m.group(1).strip().replace("- ", "")

    # Percepción pasiva
    m = re.search(r"\*\*Sabiduría \(Percepción\) pasiva:\*\*\s*(\d+)", texto)
    if m:
        datos["Passive"] = m.group(1)

    # Habilidades básicas (Athletics y Perception como ejemplo)
    m = re.search(r"Atletismo \(Fue\):\s*([+-]\d+)", texto)
    if m:
        datos["Athletics"] = m.group(1)
    m = re.search(r"Percepción \(Sab\):\s*([+-]\d+)", texto)
    if m:
        datos["Perception"] = m.group(1)

    return datos

def rellenar(pdf_entrada, pdf_salida, datos):
    reader = PdfReader(pdf_entrada)
    writer = PdfWriter()
    writer.append(reader)

    for page in writer.pages:
        writer.update_page_form_field_values(page, datos)

    if "/AcroForm" in writer._root_object:
        writer._root_object["/AcroForm"].update(
            {NameObject("/NeedAppearances"): BooleanObject(True)}
        )

    Path(pdf_salida).parent.mkdir(parents=True, exist_ok=True)
    with open(pdf_salida, "wb") as f:
        writer.write(f)
    print(f"PDF rellenado guardado en: {pdf_salida}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Uso: rellenar.py <ficha.md> <salida.pdf>")
        sys.exit(1)

    md_path = sys.argv[1]
    pdf_out = sys.argv[2]
    pdf_in = Path(__file__).parent / "ficha.pdf"

    datos = parsear_md(md_path)
    rellenar(str(pdf_in), pdf_out, datos)
