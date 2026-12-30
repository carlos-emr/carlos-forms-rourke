#!/usr/bin/env python3
# Copyright (c) 2026 CARLOS Contributors. All Rights Reserved.
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Compare two synthetic exports by exact XML leaf name and text. Never print values."""

import argparse
import json
from pathlib import Path

from lxml import etree as xml

from check_2009_schema import load_schema, require, synthetic_document

NIL = "{http://www.w3.org/2001/XMLSchema-instance}nil"


def read(path, declarations, schema):
    parser = xml.XMLParser(no_network=True, resolve_entities=False, remove_comments=True)
    document = xml.parse(str(path), parser)
    root = document.getroot()
    require(not document.docinfo.doctype and root.tag == "{cdsrourke}patient"
            and not root.attrib and not (root.text or "").strip(), "Unexpected XML root")
    leaves = {}
    for child in root:
        nil = child.attrib == {NIL: "true"}
        require(child.tag in declarations and (not child.attrib or nil and not child.text) and not len(child)
                and not (child.tail or "").strip(), "Unexpected XML content")
        name = declarations[child.tag]
        require(name not in leaves, "Repeated element")
        leaves[name] = None if nil else child.text or ""
    require(leaves, "Empty document")
    return leaves, schema.validate(document)


def invalid_differences(schema, control, differences, leaves):
    """Test one substitution at a time, including absence, in a valid xs:all document."""
    rejected = []
    for name in sorted(differences):
        original = control.find("{cdsrourke}" + name)
        index = control.index(original)
        control.remove(original)
        if name in leaves:
            replacement = xml.Element(original.tag)
            if leaves[name] is None:
                replacement.set(NIL, "true")
            else:
                replacement.text = leaves[name]
            control.insert(index, replacement)
        if not schema.validate(control):
            rejected.append(name)
        if name in leaves:
            control.remove(replacement)
        control.insert(index, original)
    return rejected


def compare_documents(legacy, package, schema, fields):
    declarations = {"{cdsrourke}" + name: name for name in fields}
    a, a_valid = read(legacy, declarations, schema)
    b, b_valid = read(package, declarations, schema)
    shared = a.keys() & b.keys()
    changed = sorted(key for key in shared if a[key] != b[key])
    differences = set(changed) | (a.keys() ^ b.keys())
    control = synthetic_document(fields, fields, {})
    schema.assertValid(control)
    return {"legacyValid": a_valid, "packageValid": b_valid, "sameFields": a == b,
            "equal": len(shared) - len(changed), "different": changed,
            "missingBoth": sorted(fields.keys() - (a.keys() | b.keys())),
            "invalidLegacyDifferences": invalid_differences(schema, control, differences, a),
            "invalidPackageDifferences": invalid_differences(schema, control, differences, b),
            "legacyOnly": sorted(a.keys() - b.keys()), "packageOnly": sorted(b.keys() - a.keys())}


def compare(legacy, package, schema_path, types_path):
    return compare_documents(legacy, package, *load_schema(schema_path, types_path))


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
