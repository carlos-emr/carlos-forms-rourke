# Copyright (c) 2026 CARLOS Contributors. All Rights Reserved.
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Regression checks for the offline comparison. No CARLOS install or external schemas required."""

import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from lxml import etree as xml

TOOLS = Path(__file__).resolve().parents[1] / "tools"
sys.path.insert(0, str(TOOLS))
from check_2009_schema import PACKAGE, XS, check, check_codes, synthetic_document
from compare_2009_xml import compare_documents
from verify_2009_exports import (CASES, LEGACY_ACTION, PACKAGE_WRITER, REFERENCE_REVISION,
                                 fixtures, reference_build, report, run_writers)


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


class PackageCodesTest(unittest.TestCase):
    def setUp(self):
        tree = xml.XML(b"""
            <xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema"
                       targetNamespace="cdsrourke" elementFormDefault="qualified">
              <xs:element name="patient">
                <xs:complexType><xs:all>
                  <xs:element name="CODE" type="xs:positiveInteger" default="1"/>
                </xs:all></xs:complexType>
              </xs:element>
            </xs:schema>""")
        self.schema = xml.XMLSchema(tree)
        self.fields = {"CODE": tree.find(f".//{XS}all/{XS}element")}
        self.doc = synthetic_document(self.fields, self.fields, {})
        self.schema.assertValid(self.doc)

    def test_checks_every_choice_and_translation_in_a_valid_control(self):
        for rule in ({"firstTicked": [{"answer": "a", "code": "2"}, {"answer": "b", "code": "3"}],
                      "ifUnticked": "1"}, {"codes": {"M": "2", "F": "3"}}):
            with self.subTest(rule=rule):
                check_codes(self.schema, self.doc, self.fields, [{"name": "CODE", **rule}])
                self.assertEqual(self.doc[0].text, "1")

    def test_rejects_invalid_later_choices_and_disputed_defaults_without_showing_values(self):
        for rule in ({"firstTicked": [{"answer": "a", "code": "1"}, {"answer": "b", "code": "0"}],
                      "ifUnticked": "1"},
                     {"codes": {"M": "1", "F": "invented-only"}},
                     {"codes": {"M": ""}},
                     {"firstTicked": [{"answer": "a", "code": "1"}]},
                     {"firstTicked": [{"answer": "a", "code": "1"}], "ifUnticked": "2"}):
            with self.subTest(rule=rule), self.assertRaisesRegex(SystemExit, "CODE") as failure:
                check_codes(self.schema, self.doc, self.fields, [{"name": "CODE", **rule}])
            self.assertNotIn("invented-only", str(failure.exception))
            self.assertEqual(self.doc[0].text, "1")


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


class SeparateBuildTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.reference = self.root / "reference"
        self.current = self.root / "current-build"
        self.mockito = self.reference / "mockito-core-5.23.0.jar"
        for checkout, writer in [(self.reference, LEGACY_ACTION), (self.current, PACKAGE_WRITER)]:
            compiled = checkout / "target/classes" / writer
            compiled.parent.mkdir(parents=True)
            compiled.touch()
            dependency = self.mockito if checkout == self.reference else checkout / "dependency.jar"
            dependency.touch()
            (checkout / "target/test.cp").write_text(str(dependency))
        self.commit = REFERENCE_REVISION
        self.status = b""
        self.calls = []

    def process(self, command, **kwargs):
        self.assertEqual(kwargs["stderr"], subprocess.DEVNULL)
        if command[0] == "git":
            self.assertEqual(kwargs["cwd"], self.reference)
            output = {"--show-toplevel": os.fsencode(self.reference), "HEAD": self.commit.encode(),
                      "--untracked-files=normal": self.status}[command[-1]]
        else:
            self.assertEqual(kwargs["stdout"], subprocess.DEVNULL)
            self.calls.append((command, kwargs["cwd"]))
            output = b""
        return subprocess.CompletedProcess(command, 0, output)

    def run_pair(self):
        return run_writers(self.root, self.root / "plan", self.current / "target/classes",
                           self.current / "target/test.cp", self.reference)

    def test_different_jvms_and_classpaths_read_identical_pinned_inputs(self):
        with patch("verify_2009_exports.subprocess.run", side_effect=self.process):
            legacy = self.run_pair()
        self.assertEqual(legacy, self.reference / "target/classes" / LEGACY_ACTION)
        self.assertEqual([cmd[0] for cmd, _ in self.calls], ["javac", "java", "javac", "java"])
        for index, (command, cwd) in enumerate(self.calls):
            checkout, name, folder = ((self.reference, "SyntheticLegacyXml", "legacy") if index < 2 else
                                      (self.current, "SyntheticPackageXml", "current"))
            self.assertEqual(cwd, self.root / folder)
            self.assertEqual((cwd / "fixtures.json").read_bytes(), fixtures())
            entries = command[command.index("-cp") + 1].split(os.pathsep)
            dependency = self.mockito if index < 2 else checkout / "dependency.jar"
            self.assertEqual(list(map(Path, entries)), [cwd, checkout / "target/classes", dependency])
            self.assertEqual("-javaagent:" + str(self.mockito) in command, index == 1)
            self.assertIn(name, " ".join(command))
            self.assertEqual(str(self.root / "plan") in command, index == 3)

    def test_wrong_or_dirty_checkout_and_mixed_classes_stop_before_java(self):
        with patch("verify_2009_exports.subprocess.run", side_effect=self.process):
            self.commit = "0" * 40
            with self.assertRaisesRegex(SystemExit, "clean reference"):
                self.run_pair()
            self.commit = REFERENCE_REVISION
            self.status = b" M tracked"
            with self.assertRaisesRegex(SystemExit, "clean reference"):
                self.run_pair()
            self.status = b""
            stale = self.current / "target/classes" / LEGACY_ACTION
            stale.parent.mkdir(parents=True)
            stale.touch()
            with self.assertRaisesRegex(SystemExit, "clean build"):
                self.run_pair()
            self.assertFalse(self.calls)

    def test_symlink_to_another_build_is_refused(self):
        path = self.reference / "target/test.cp"
        path.unlink()
        path.symlink_to(self.current / "target/test.cp")
        with patch("verify_2009_exports.subprocess.run", side_effect=self.process):
            with self.assertRaisesRegex(SystemExit, "own target"):
                reference_build(self.reference)

    def test_current_classpath_cannot_reintroduce_the_historical_build(self):
        retired = self.reference / "cds_rourke-1.0.jar"
        retired.touch()
        with patch("verify_2009_exports.subprocess.run", side_effect=self.process):
            for entry in [retired, self.reference / "target/classes", Path("relative.jar")]:
                with self.subTest(entry=entry):
                    (self.current / "target/test.cp").write_text(str(entry))
                    with self.assertRaisesRegex(SystemExit, "Maven"):
                        self.run_pair()
                    self.assertFalse(self.calls)

    def test_missing_or_duplicate_reference_agent_is_refused(self):
        plain = self.reference / "dependency.jar"
        plain.touch()
        with patch("verify_2009_exports.subprocess.run", side_effect=self.process):
            for entries in [[plain], [self.mockito, self.mockito]]:
                with self.subTest(entries=entries):
                    (self.reference / "target/test.cp").write_text(os.pathsep.join(map(str, entries)))
                    with self.assertRaisesRegex(SystemExit, "Mockito"):
                        self.run_pair()
                    self.assertFalse(self.calls)


if __name__ == "__main__":
    unittest.main()
