#!/usr/bin/env python3
# Copyright (c) 2026 CARLOS Contributors. All Rights Reserved.
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Check package destinations, mapped codes and a synthetic document against the 2011 schema."""

import argparse
import json
from pathlib import Path

from lxml import etree as xml


PACKAGE = Path(__file__).resolve().parents[2] / "authoring/rourke-2009/exports.json"
XS = "{http://www.w3.org/2001/XMLSchema}"
SCREEN = [f"NNA18M{i}" for i in range(1, 6)]


def require(ok, reason):
    if not ok:
        raise SystemExit(reason)


def load_schema(schema_path, types_path):
    parser = xml.XMLParser(no_network=True, resolve_entities=False)
    tree = xml.parse(str(schema_path), parser)
    imports = tree.findall(XS + "import")
    require(len(imports) == 1 and imports[0].get("namespace") == "cds_dt_rourke",
            "Expected the 2011 Rourke schema and its data types import")
    imports[0].set("schemaLocation", types_path.resolve().as_uri())
    schema = xml.XMLSchema(tree)
    root = tree.find(XS + "element")
    require(tree.getroot().get("targetNamespace") == "cdsrourke" and root is not None
            and root.get("name") == "patient", "Wrong XML root")
    declarations = {item.get("name"): item for item in root.findall(
        f"{XS}complexType/{XS}all/{XS}element")}
    require(len(declarations) == 472, "Expected the 472 destinations in the 2011 release")
    return schema, declarations


def synthetic_document(declarations, names, unassessed):
    """Build a complete, fictional control for single-field validation."""
    ns = "{cdsrourke}"
    doc = xml.Element(ns + "patient", nsmap={None: "cdsrourke"})
    sample = {"xs:date": "2025-01-01", "cdsd:dob": "2024-01"}
    values = {"FSA": "X0X", **dict(zip(SCREEN, ["1", "3", "6", "12", "17"])), **unassessed}
    for name in names:
        declaration = declarations[name]
        default = declaration.get("default", sample.get(declaration.get("type"), "1"))
        xml.SubElement(doc, ns + name).text = values.get(name, default)
    return doc


def check_codes(schema, doc, declarations, rules):
    """Exercise each package option independently of the control's schema defaults."""
    for rule in rules:
        name = rule["name"]
        codes = [option["code"] for option in rule.get("firstTicked", [])]
        codes.extend(rule.get("codes", {}).values())
        if "firstTicked" in rule:
            require(rule.get("ifUnticked") == declarations[name].get("default"),
                    f"Unexpected unticked default for {name}")
        if "ifUnticked" in rule:
            codes.append(rule["ifUnticked"])
        if not codes:
            continue
        field = doc.find("{cdsrourke}" + name)
        original = field.text
        try:
            for code in codes:
                # An empty element can inherit the schema default and hide an absent code.
                require(isinstance(code, str) and code.strip(), f"Empty package code for {name}")
                field.text = code
                require(schema.validate(doc), f"Invalid package code for {name}")
        finally:
            field.text = original


def check(export, schema_path, types_path):
    require(export.get("allFieldsRequired") is True,
            "Set allFieldsRequired to true for the 472 required XML destinations")
    schema, declarations = load_schema(schema_path, types_path)
    require(export["namespace"] == "cdsrourke" and export["element"] == "patient", "Wrong XML root")

    names = []
    unassessed = {}
    for rule in export["fields"]:
        name = rule["name"]
        names.append(name)
        if name == SCREEN[0] or "integerList" in rule:
            require(rule == {"name": SCREEN[0], "answer": "p4_nippisingattained",
                             "integerList": {"following": SCREEN[1:], "minimum": 1, "maximum": 17}},
                    "Review the screening source, slot order and limits")
            names.extend(rule["integerList"]["following"])
        if "unassessed" in rule:
            require(rule == {"name": name, "unassessed": "2"}
                    and name in declarations and declarations[name].get("default") == "2",
                    f"Unexpected unassessed code for {name}")
            unassessed[name] = rule["unassessed"]
    require(len(names) == len(set(names)), "Duplicate XML destination")
    require(set(names) == set(declarations),
            f"Package and schema differ at {sorted(set(names) ^ set(declarations))}")
    require(len(unassessed) == 35, "Review the 35 unassessed destinations")

    # Exercise the schema in memory. This does not run CARLOS or read patient data.
    doc = synthetic_document(declarations, names, unassessed)
    schema.assertValid(doc)
    for element in list(doc):
        doc.remove(element)
        require(not schema.validate(doc), f"Unexpected optional destination {element.tag}")
        doc.append(element)
    check_codes(schema, doc, declarations, export["fields"])
    for value in ("", "0", "18", "-1", "unknown"):
        doc.find("{cdsrourke}" + SCREEN[-1]).text = value
        require(not schema.validate(doc), "Unexpected screening value accepted")
    print("472 required destinations, mapped codes, unticked defaults, "
          "35 unassessed defaults and 5 screening slots checked.")


if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("schema", type=Path, help="2011 patient XML schema")
    args.add_argument("types", type=Path, help="2011 data types schema")
    paths = args.parse_args()
    package = json.loads(PACKAGE.read_text(encoding="utf-8"))
    check(package["exports"]["rourke-2009-xml"], paths.schema, paths.types)
