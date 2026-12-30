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
REFERENCE_REVISION = "fe36b4c7da064b42d8d87e743bed4e2a402cdd1a"
LEGACY_ACTION = Path("io/github/carlos_emr/carlos/demographic/pageUtil/RourkeExport2Action.class")
PACKAGE_WRITER = Path("io/github/carlos_emr/carlos/form/engine/lifecycle/OutsideFormExport.class")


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


def reference_build(checkout):
    """Only accept a separate local build of the pinned historical CARLOS revision."""
    checkout = checkout.resolve()

    def git(*args):
        result = subprocess.run(["git", "--no-optional-locks", *args], cwd=checkout, stdout=subprocess.PIPE,
                                stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL, timeout=30)
        require(result.returncode == 0, "Cannot verify the reference checkout")
        return result.stdout.rstrip(b"\n")

    require(git("rev-parse", "--show-toplevel") == os.fsencode(checkout)
            and git("rev-parse", "HEAD") == REFERENCE_REVISION.encode()
            and not git("status", "--porcelain", "--untracked-files=normal"),
            f"Use a clean reference checkout at {REFERENCE_REVISION}")
    classes = checkout / "target/classes"
    dependencies = checkout / "target/test.cp"
    for path in (classes / LEGACY_ACTION, dependencies):
        require(path.is_file() and path.resolve() == path, "Build the reference in its own target directory")
    return classes, dependencies


def maven_classpath(classes, dependencies):
    entries = dependencies.read_text().strip().split(os.pathsep)
    require(all(path.is_absolute() and path.is_file() and path.suffix == ".jar" for path in map(Path, entries)),
            "Use absolute paths to local Maven dependency jars")
    require(os.pathsep not in str(classes.resolve()), "Unexpected classpath separator in build path")
    return [str(classes.resolve()), *entries]


def run_writer(directory, name, entries, data, *args, jvm_options=()):
    directory.mkdir(mode=0o700)
    require(os.pathsep not in str(directory), "Unexpected classpath separator in temporary path")
    classpath = os.pathsep.join((str(directory), *entries))
    (directory / "fixtures.json").write_bytes(data)
    # Run in a new, private working directory. Never forward Java diagnostics or generated documents.
    for label, command in [
        ("compilation", ["javac", "-proc:none", "-cp", classpath, "-d", str(directory),
                         str(HERE / "java/SyntheticXmlPairs.java"), str(HERE / f"java/{name}.java")]),
        ("execution", ["java", *jvm_options, "-Duser.timezone=UTC", "-Djava.io.tmpdir=" + str(directory),
                       "-cp", classpath, "io.github.carlos_emr.carlos.demographic.pageUtil." + name, *args]),
    ]:
        status = subprocess.run(command, cwd=directory, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                                stdin=subprocess.DEVNULL, timeout=180)
        require(status.returncode == 0, f"{name} failed at {label}. Check the JDK, build and fixed input set.")


def run_writers(directory, package, classes, dependencies, reference):
    old_classes, old_dependencies = reference_build(reference)
    require((classes / PACKAGE_WRITER).is_file() and not (classes / LEGACY_ACTION).exists(),
            "Use a clean build of the current CARLOS package writer")
    old = maven_classpath(old_classes, old_dependencies)
    current = maven_classpath(classes, dependencies)
    require(not any(Path(entry).name.startswith("cds_rourke-") for entry in current),
            "Use the current build's Maven dependencies for the package writer")
    # The historical fixture mocks static services. Load its Mockito dependency at
    # startup so the test never needs to attach an agent to a running JVM.
    mockito = [entry for entry in old[1:] if Path(entry).name.startswith("mockito-core-")]
    require(len(mockito) == 1, "Include the reference build's Mockito test dependency")
    data = fixtures()
    run_writer(directory / "legacy", "SyntheticLegacyXml", old, data, jvm_options=["-javaagent:" + mockito[0]])
    run_writer(directory / "current", "SyntheticPackageXml", current, data, str(package.resolve()))
    return old_classes / LEGACY_ACTION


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
    parser.add_argument("--reference-checkout", required=True, type=Path,
                        help=f"Clean CARLOS checkout at {REFERENCE_REVISION} with target/classes and target/test.cp")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as workspace:
        root = Path(workspace)
        legacy = run_writers(root, args.package, args.classes, args.dependencies, args.reference_checkout)
        result = report({case: compare(root / f"legacy/pair-{i}/legacy.xml", root / f"current/pair-{i}/package.xml",
                                      args.schema, args.types) for i, case in enumerate(CASES)})
    result["referenceRevision"] = REFERENCE_REVISION
    for key, source in {
        "manifest": args.package / "manifest.json", "schema": args.schema, "types": args.types,
        "legacyAction": legacy, "packageWriter": args.classes / PACKAGE_WRITER,
    }.items():
        result[key + "Sha256"] = hashlib.sha256(source.read_bytes()).hexdigest()
    print(json.dumps(result, sort_keys=True))
    return 0 if result["sameFields"] and result["legacyValid"] and result["packageValid"] else 1


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, TypeError, xml.Error, subprocess.TimeoutExpired):
        raise SystemExit("Cannot run the paired synthetic checks with these inputs.") from None
