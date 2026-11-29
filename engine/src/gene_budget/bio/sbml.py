"""Importação/exportação SBML mínima (v0.3).

Gera/consome SBML Level 2 Version 4 para circuitos simples (toggle switch).
Sem dependência de libsbml: usa xml.etree.ElementTree.
"""

from __future__ import annotations

import xml.etree.ElementTree as ET

from .circuits import ToggleSwitch

SBML_NS = "http://www.sbml.org/sbml/level2/version4"


def export_toggle_switch_sbml(circuit: ToggleSwitch | None = None) -> str:
    """Exporta um toggle switch para SBML (string XML)."""
    c = circuit or ToggleSwitch()
    sbml = ET.Element("sbml", xmlns=SBML_NS, level="2", version="4")
    model = ET.SubElement(sbml, "model", id="toggle_switch")
    ET.SubElement(model, "notes").text = (
        f"alpha1={c.alpha1}; alpha2={c.alpha2}; hill={c.hill}; "
        f"decay={c.decay}; km={c.km}"
    )

    # Espécies x e y
    species = ET.SubElement(model, "listOfSpecies")
    for sid in ("x", "y"):
        ET.SubElement(species, "species", id=sid, initialConcentration="1.0")

    ET.register_namespace("", SBML_NS)
    return ET.tostring(sbml, encoding="unicode")


def parse_sbml(xml: str) -> dict:
    """Analisa um documento SBML mínimo e extrai parâmetros do toggle switch."""
    root = ET.fromstring(xml)
    model = root.find(f"{{{SBML_NS}}}model")
    if model is None:
        raise ValueError("invalid SBML: missing <model>")
    notes = model.find(f"{{{SBML_NS}}}notes")
    params: dict[str, float] = {}
    if notes is not None and notes.text:
        for part in notes.text.split(";"):
            part = part.strip()
            if "=" in part:
                k, v = part.split("=", 1)
                try:
                    params[k.strip()] = float(v.strip())
                except ValueError:
                    continue
    return params


def import_toggle_switch_sbml(xml: str) -> ToggleSwitch:
    """Importa SBML mínimo e reconstrói um ToggleSwitch."""
    p = parse_sbml(xml)
    return ToggleSwitch(
        alpha1=p.get("alpha1", 4.0),
        alpha2=p.get("alpha2", 4.0),
        hill=p.get("hill", 2.0),
        decay=p.get("decay", 1.0),
        km=p.get("km", 0.15),
    )
