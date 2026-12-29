# Copyright (c) 2026 CARLOS Contributors. All Rights Reserved.
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Regression checks for the offline comparison. No CARLOS install or external schemas required."""

import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

from lxml import etree as xml

TOOLS = Path(__file__).resolve().parents[1] / "tools"
sys.path.insert(0, str(TOOLS))
from check_2009_schema import PACKAGE, XS, check
from compare_2009_xml import compare_documents
from verify_2009_exports import CASES, fixtures, report


class RequiredDestinationsTest(unittest.TestCase):
    def test_rejects_an_optional_slot_even_with_all_472_names(self):
        export = json.loads(PACKAGE.read_bytes())["exports"]["rourke-2009-xml"]
        self.assertIs(export["allFieldsRequired"], True)
        schema = xml.Element(XS + "schema", nsmap={"xs": XS[1:-1]},
                             targetNamespace="cdsrourke", elementFormDefault="qualified")
        xml.SubElement(schema, XS + "import", namespace="cds_dt_rourke")
        root = xml.SubElement(schema, XS + "element", name="patient")
        fields = xml.SubElement(xml.SubElement(root, XS + "complexType"), XS + "all")
        for rule in export["fields"]:
            for name in [rule["name"], *rule.get("integerList", {}).get("following", [])]:
                field = xml.SubElement(fields, XS + "element", name=name, type="xs:string", default="2")
                if name == "NNA18M5":
                    field.set("minOccurs", "0")
        self.assertEqual(len(fields), 472)
        with tempfile.TemporaryDirectory() as tmp:
            patient, types = Path(tmp, "patient.xsd"), Path(tmp, "types.xsd")
            patient.write_bytes(xml.tostring(schema))
            types.write_bytes(xml.tostring(xml.Element(XS + "schema", targetNamespace="cds_dt_rourke")))
            with self.assertRaisesRegex(SystemExit, "Unexpected optional destination .*NNA18M5"):
                check(export, patient, types)
            del export["allFieldsRequired"]
            for flag in ({}, {"allFieldsRequired": False}, {"allFieldsRequired": 1}):
                with self.subTest(flag=flag), self.assertRaisesRegex(SystemExit, "allFieldsRequired"):
                    check(export | flag, patient, types)


class ComparisonTest(unittest.TestCase):
    def setUp(self):
        schema = xml.XML(b"""
            <xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema"
                       targetNamespace="cdsrourke" elementFormDefault="qualified">
              <xs:element name="patient">
                <xs:complexType><xs:all>
                  <xs:element name="CODE" type="xs:positiveInteger"/>
                  <xs:element name="NOTE" type="xs:string"/>
                </xs:all></xs:complexType>
              </xs:element>
            </xs:schema>""")
        self.schema = xml.XMLSchema(schema)
        self.fields = {e.get("name"): e for e in schema.findall(f".//{XS}all/{XS}element")}

    def compare(self, left, right):
        with tempfile.TemporaryDirectory() as tmp:
            paths = [Path(tmp, name) for name in ("left.xml", "right.xml")]
            for path, body in zip(paths, [left, right]):
                path.write_text('<patient xmlns="cdsrourke" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
                                + body + '</patient>', encoding="utf-8")
            return compare_documents(*paths, self.schema, self.fields)

    def test_field_order_and_equality_are_independent_of_validity(self):
        result = self.compare("<CODE>1</CODE><NOTE/>", "<NOTE></NOTE><CODE>1</CODE>")
        self.assertTrue(result["legacyValid"] and result["packageValid"] and result["sameFields"])
        self.assertEqual(result["equal"], 2)
        result = self.compare("<NOTE/>", "<NOTE/>")
        self.assertTrue(result["sameFields"])
        self.assertFalse(result["legacyValid"] or result["packageValid"])
        self.assertEqual(result["missingBoth"], ["CODE"])

    def test_distinguishes_nil_empty_absent_and_invalid(self):
        result = self.compare('<CODE>0</CODE><NOTE xsi:nil="true"/>', "<CODE>1</CODE><NOTE/>")
        self.assertFalse(result["sameFields"] or result["legacyValid"])
        self.assertTrue(result["packageValid"])
        self.assertEqual(result["different"], ["CODE", "NOTE"])
        self.assertEqual(result["invalidLegacyDifferences"], ["CODE", "NOTE"])
        self.assertEqual(result["invalidPackageDifferences"], [])
        result = self.compare("<CODE>1</CODE>", "<NOTE/>")
        self.assertEqual(result["legacyOnly"], result["invalidPackageDifferences"])
        self.assertEqual(result["packageOnly"], result["invalidLegacyDifferences"])
        self.assertEqual(result["missingBoth"], [])

    def test_text_is_exact_and_never_in_the_report(self):
        result = self.compare("<CODE>1</CODE><NOTE>invented-only </NOTE>", "<CODE>01</CODE><NOTE>invented-only</NOTE>")
        self.assertEqual(result["different"], ["CODE", "NOTE"])
        summary = report(dict.fromkeys(CASES, result))
        self.assertNotIn("invented-only", json.dumps(summary))
        self.assertEqual(summary["differingDestinations"], 2)
        self.assertEqual(summary["differingInstances"], 16)
        self.assertEqual(summary["invalidLegacyInstances"], 0)
        with self.assertRaises(SystemExit):
            report({"first": result})

    def test_malformed_unrecognised_or_repeated_elements_stop_the_comparison(self):
        for body in ('<NOTE xmlns="other"/>', "<NOTE/><NOTE/>", "<NOTE><OTHER/></NOTE>",
                     '<NOTE xsi:nil="true">invented-only</NOTE>', '<NOTE mark="x"/>', "<UNKNOWN/>"):
            with self.assertRaises(SystemExit) as failure:
                self.compare(body, "<NOTE/>")
            self.assertNotIn("invented-only", str(failure.exception))
        with self.assertRaises(xml.XMLSyntaxError):
            self.compare("<NOTE>", "<NOTE/>")

    def test_fixtures_are_pinned_in_the_java_runner(self):
        data = fixtures()
        self.assertEqual([len(row) for row in json.loads(data)], [1, 427, 427, 424, 100, 429, 429, 429])
        self.assertIn(hashlib.sha256(data).hexdigest(), (TOOLS / "java/SyntheticXmlPairs.java").read_text())


if __name__ == "__main__":
    unittest.main()
