#!/usr/bin/env python3
# Copyright (c) 2026 CARLOS Contributors. All Rights Reserved.
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Compare two synthetic exports by exact XML leaf name and text. Never print values."""

import argparse
import json
from pathlib import Path

from lxml import etree as xml

from check_2009_schema import XS, require


def read(path, declarations, schema):
    parser = xml.XMLParser(no_network=True, resolve_entities=False, remove_comments=True)
    document = xml.parse(str(path), parser)
    root = document.getroot()
    require(not document.docinfo.doctype and root.tag == "{cdsrourke}patient"
            and not root.attrib and not (root.text or "").strip(), "Unexpected XML root")
    leaves = {}
    for child in root:
        nil = child.attrib == {"{http://www.w3.org/2001/XMLSchema-instance}nil": "true"}
        require(child.tag in declarations and (not child.attrib or nil and not child.text) and not len(child)
                and not (child.tail or "").strip(), "Unexpected XML content")
        name = declarations[child.tag]
        require(name not in leaves, "Repeated element")
        leaves[name] = None if nil else child.text or ""
    require(leaves, "Empty document")
    return leaves, schema.validate(document)


def compare(legacy, package, schema_path, types_path):
    tree = xml.parse(str(schema_path), xml.XMLParser(no_network=True, resolve_entities=False))
    tree.find(XS + "import").set("schemaLocation", types_path.resolve().as_uri())
    schema = xml.XMLSchema(tree)
    declarations = {"{cdsrourke}" + field.get("name"): field.get("name")
                    for field in tree.findall(f".//{XS}all/{XS}element")}
    require(len(declarations) == 472, "Expected the 2011 schema")
    a, a_valid = read(legacy, declarations, schema)
    b, b_valid = read(package, declarations, schema)
    shared = a.keys() & b.keys()
    changed = sorted(key for key in shared if a[key] != b[key])
    return {"legacyValid": a_valid, "packageValid": b_valid, "sameFields": a == b,
            "equal": len(shared) - len(changed), "different": changed,
            "legacyOnly": sorted(a.keys() - b.keys()), "packageOnly": sorted(b.keys() - a.keys())}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("legacy", "package", "schema", "types"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    try:
        result = compare(args.legacy, args.package, args.schema, args.types)
    except (ValueError, OSError, xml.Error, AttributeError):
        raise SystemExit("Cannot compare these synthetic documents and local schema files.") from None
    print(json.dumps(result))
    raise SystemExit(0 if result["sameFields"] and result["legacyValid"] and result["packageValid"] else 1)
