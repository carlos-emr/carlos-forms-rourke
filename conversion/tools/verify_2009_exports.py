#!/usr/bin/env python3
# Copyright (c) 2026 CARLOS Contributors. All Rights Reserved.
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Compare the two actual CARLOS XML writers off-line using only fixed fictional inputs."""

import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile

from lxml import etree as xml

from check_2009_schema import require
from compare_2009_xml import compare

HERE = Path(__file__).resolve().parent
CASES = ("sparse", "first", "second", "third", "fourth", "fiveItems", "twoItems", "range")


def fixtures():
    """The baseline inputs stay fixed even when the proposed export rules change."""
    inputs = json.loads((HERE.parent / "tests/2009-inputs.json").read_bytes())
    result = [{"p1_birthRemarksr1": True}]
    for index in range(4):
        marks = {group[index]: True for group in inputs["groups"] if index < len(group)}
        result.append({**inputs["scalars"], **marks})
    for items in ("1, 3, 6, 12, 17", "2; 9", "2 to 9"):
        result.append(dict(result[1], c_riskFactors="Synthetic history", c_birthWeight="3.6255",
                           p4_nippisingattained=items))
    return json.dumps(result, separators=(",", ":"), sort_keys=True).encode("ascii")


def run_writers(directory, package, classes, dependencies):
    entries = dependencies.read_text().strip().split(os.pathsep)
    require(all(Path(entry).is_absolute() for entry in entries), "Use absolute Maven classpath entries")
    classpath = os.pathsep.join((str(directory), str(classes.resolve()), *entries))
    (directory / "fixtures.json").write_bytes(fixtures())
    # Run in a new, private working directory. Never forward Java diagnostics or generated documents.
    for label, command in [
        ("compilation", ["javac", "-proc:none", "-cp", classpath, "-d", str(directory),
                         str(HERE / "java/SyntheticXmlPairs.java")]),
        ("synthetic writers", ["java", "-Duser.timezone=UTC", "-Djava.io.tmpdir=" + str(directory),
                               "-cp", classpath, "io.github.carlos_emr.carlos.demographic.pageUtil.SyntheticXmlPairs",
                               str(package.resolve())]),
    ]:
        status = subprocess.run(command, cwd=directory, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                                stdin=subprocess.DEVNULL, timeout=180)
        require(status.returncode == 0, f"Failed at {label}. Check the JDK, build and fixed input set.")


def report(pairs):
    require(list(pairs) == list(CASES), "Expected all eight fixtures in order")
    different = Counter()
    invalid = Counter()
    for result in pairs.values():
        for category in ("different", "legacyOnly", "packageOnly"):
            different.update(result[category])
        invalid.update(result["invalidLegacyDifferences"])
    return {"sameFields": all(row["sameFields"] for row in pairs.values()),
            "legacyValid": all(row["legacyValid"] for row in pairs.values()),
            "packageValid": all(row["packageValid"] for row in pairs.values()),
            "differingDestinations": len(different), "differingInstances": sum(different.values()),
            "invalidLegacyDestinations": len(invalid), "invalidLegacyInstances": sum(invalid.values()),
            "cases": pairs}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("package", "classes", "dependencies", "schema", "types"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as workspace:
        root = Path(workspace)
        run_writers(root, args.package, args.classes, args.dependencies)
        result = report({case: compare(root / f"pair-{i}/legacy.xml", root / f"pair-{i}/package.xml",
                                      args.schema, args.types) for i, case in enumerate(CASES)})
    compiled = args.classes / "io/github/carlos_emr/carlos"
    for key, source in {
        "manifest": args.package / "manifest.json", "schema": args.schema, "types": args.types,
        "legacyAction": compiled / "demographic/pageUtil/RourkeExport2Action.class",
        "packageWriter": compiled / "form/engine/lifecycle/OutsideFormExport.class",
    }.items():
        result[key + "Sha256"] = hashlib.sha256(source.read_bytes()).hexdigest()
    print(json.dumps(result, sort_keys=True))
    return 0 if result["sameFields"] and result["legacyValid"] and result["packageValid"] else 1


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, TypeError, xml.Error, subprocess.TimeoutExpired):
        raise SystemExit("Cannot run the paired synthetic checks with these inputs.") from None
