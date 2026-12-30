<!--
Copyright (c) 2026 CARLOS Contributors. All Rights Reserved.
SPDX-License-Identifier: AGPL-3.0-or-later
-->

# Rourke 2009 XML clinical review

**Open for review. Use invented records only.** For each decision, record the reviewer,
date, rationale, package version, schema revision and test evidence. This worksheet
covers the [draft XML rules](../authoring/rourke-2009/exports.json). The four printed
guides and chart data summary are separate from this XML. Select **Reports** in
the CDS chart export for the standard data summary even while setting up the
package. [Build and preview the 2009 draft](../README.md#prepare-the-2009-test-package)
before testing the standalone download with invented records.

## Which questions did the 2009 edition ask?

Compare the [displayed wording](../authoring/rourke-2009/locale/en.json) and
[visit layout](../authoring/rourke-2009/layout.json) with the **2011** patient schema
and data types. A similar question at a different age cannot establish an assessment.
For each of the 35 destinations below, can the recipient accept the schema's activity
default `2` (not discussed) when the edition lacks an equivalent question? The proposed
`unassessed` rule makes that distinction explicit in the package. The XML code alone
cannot tell the recipient why an assessment is absent.

| Visit | Proposed unassessed destinations | Evidence to check |
| --- | --- | --- |
| 1 week to 1 month | `ABPO1W1M` | Family conflict does not establish abuse potential. |
| 2 months | `VASC2M`, `HHU2M`, `ETC2M` | Coos, prone head lift and calming by touch differ from varied cries, head control at the shoulder and enjoying cuddles. |
| 4 months | `THTS4M`, `LSAP4M`, `GRRE4M` | Turning to sound and reaching appear at 6 months. Responsive laughter has no specified audience. Holding an object placed in the hand does not establish reaching. |
| 6 months | `FMVO6M`, `LDNS6M`, `BBLS6M`, `ROLL6M`, `HTTM6M` | Tracking appears earlier and babbling later. Head turning, a side roll and reaching leave gaze at a new sound, a full roll and mouthing unconfirmed. |
| 9 months | `RPUH9M` | No displayed question specifies reaching to be picked up. |
| 12 months | `CHAT12M`, `SHOEM12M` | Does `p3_says3words` establish conversational use? Separation distress alone gives no range of emotions. |
| 15 months | `TMW15M`, `GSMS15M`, `RESOK15M`, `STAC2B15M`, `LORX15M` | A child below the five-word threshold may still attempt two words. Hat or sock removal and gaze following occur at other ages. No sound with pointing or block stacking item here. |
| 18 months | `P3BP18M`, `PRPL18M`, `IMI18M`, `TCON18M`, `WABA18M` | The body parts question has no count. Sound and gesture imitation has no frequency. The consonant threshold is four instead of three. Pretend play and backward steps appear at two years. |
| 2 years | `ONWW2Y`, `CPAA2Y` | No weekly word count or item for copying adult actions. |
| 3 years | `U2SD3Y` | A combined two- and three-step assessment does not give a separate two-step result. |
| 4 years | `ASKQ4Y`, `SF1T3S4Y`, `DP3P4Y`, `TOILD4Y` | Asking and answering are combined. Hopping at five and toilet learning discussions cannot establish balance duration or daytime continence. No drawing task here. |
| 5 years | `COTEN5Y`, `SHARW5Y`, `WALON5Y` | Counting objects gives no limit or colour and shape assessment. Sharing appears at three. No timed independent activity item here. |

For `CBC2M`, confirm the three `p2_cuddled…` controls against
`formRourke2009_2.formCuddled`. The question asks whether touch or rocking can calm
the child. Inferring enjoyment of cuddling from the short identifier would change its meaning.

## How should missing or ambiguous answers reach the recipient?

- **Screening.** Guide IV, `formRourke2009_4.msgNippissing`, asks for NDDS items
  not yet attained. The single `p4_nippisingattained` answer supplies `NNA18M1`
  through `NNA18M5` in entered order. Try `1, 3, 6, 12, 17`, a short list, an empty
  answer, duplicates, a range, prose, an out-of-range number and six items. Confirm
  handling of each exception with the recipient. Never invent, repeat or truncate
  items to fit.
- **Risk and history.** How should multiple marks be represented in the single `RFAC`
  field? The updated codes are 0 for no exposure, 1 for smoke, 2 for alcohol and 3 for
  drugs. A blank record does not establish zero exposure. Confirm whether `FAMH`
  should include both `c_riskFactors` and older `c_famHistory` text in guide order (RCOR-09).
- **Measurements.** `WTB` and `WTD` require grams. Which entries have reliable units?
  The accessible label for `c_birthWeight` says “cm Birth Wt” while the displayed
  suffix says “kg”. Should the label say “Birth weight (kg)”?
  Check plain numbers, unit suffixes and ambiguous historical values against
  [RCOR-08](../authoring/rourke-2009/review/changes.md). How should the
  recipient handle unset APGAR scores (`-1` falls outside 0–10) and fractional measurements?
- **Milk.** Does the recipient accept the 1% to 2% milk question for `HM2P2T3Y`
  and `M2P4T5Y`?
- **Earlier captions.** Check answers saved before the [caption corrections](../authoring/rourke-2009/review/changes.md).
  RCOR-10 concerns the word “exclusive” in the breastfeeding question at 6, 9 and
  18 months (`BFVD6M`, `BFVD9M`, `BFVD18M`). RCOR-11 concerns climbing steps
  versus crawling or shuffling at 12 months (`CRBU12M`). Can the recipient interpret
  those earlier answers from the XML codes alone, or do they need the original wording?

## Why the exports differ

Across the eight [paired synthetic checks](../README.md#2009-xml-review), 65 distinct
destinations differed at least once. All twelve visit dates now agree in the UTC test.
The package writes the saved calendar day with a UTC suffix. Confirm that convention
with the recipient.

| Count | Destinations | Decision to review |
|---:|---|---|
| 24 | CANF2T3Y, CANF4T5Y, CMV9M, COW9M, CUP12M, CUP15M, FNV6M, GRF2T3Y, IRN6M, NBIB6M, NBIB9M, NENH6M, NENH9M, NOBO18M, NSL6M, NSL9M, RA12M, SF12M, SF15M, SF6M, SF9M, SU1M, SU1W, SU2W | Use the specific nutrition type's 0–2 range and default. The old output sometimes uses 3 or a different code for the food guide. |
| 18 | ASKQ4Y, BBLS6M, ETC2M, FMVO6M, GRRE4M, HHU2M, HTTM6M, LDNS6M, LSAP4M, ROLL6M, RPUH9M, SHOEM12M, TCON18M, THTS4M, TMW15M, U2SD3Y, VASC2M, WABA18M | Earlier output reports an assessment on some fixtures. The questionnaire provides no direct match. See the trace above. |
| 12 | All PCON visits | The legacy sparse document marks these strings nil. The schema requires strings and disallows nil. Emit empty strings for missing text. |
| 1 | FAMH | Include both recorded history lines in display order, even when the earlier answer is the only one. Use an empty string if neither is present. |
| 1 | RFAC | Apply the revised exposure codes. For several positive exposures the first is sent, and the others remain in reconciliation. |
| 2 | WTB, WTD | Convert plain positive values below 100 from kilograms to grams before rounding. Leave unclear units for review. The old output rounds the original magnitude. |
| 2 | FONT2M, WSHF15M | Emit the corresponding questions and their schema defaults. The legacy documents lack both destinations. |
| 5 | NNA18M1 through NNA18M5 | Use only explicit screening items. The legacy documents lack all five slots. |

Also test the historical conflicting vaccination marks in RCOR-03. An exclusive group
with multiple marks must omit its result and reconcile both answers. No tick is a
substitute for a confirmed negative assessment.

## Set the schema paths

Before running any of the checks below, set these shell variables to the absolute
paths of your local 2011 schema files. Use the file declaring the `patient` element
in the `cdsrourke` namespace for `PATIENT_SCHEMA` and the file defining the imported
`cds_dt_rourke` types for `DATA_TYPES_SCHEMA`. Replace both example paths.

```sh
PATIENT_SCHEMA="/path/to/patient.xsd"
DATA_TYPES_SCHEMA="/path/to/e-Rourke_XMLSchema_dt.dtd"
```

## Repeat the eight pairs

The current [CARLOS #7676](https://github.com/carlos-emr/carlos/pull/7676) build
has no dedicated XML writer. For this offline test only, build a separate local
copy of [the historical revision](https://github.com/carlos-emr/carlos/commit/fe36b4c7da064b42d8d87e743bed4e2a402cdd1a).
Do not deploy the reference build or copy any of its classes or jars into CARLOS.

Use Git, Java 25, Maven, Python 3 with `lxml` and local copies of the 2011 schemas.
[Set the schema paths](#set-the-schema-paths) in the same shell. Set `CARLOS`
and `FORMS` to the absolute paths of trusted local CARLOS and carlos-forms
checkouts. Use a disposable CARLOS checkout with the historical commit available
locally and the build dependencies described in that repository. Start in the
root of this repository.

```sh
umask 077
WORK=$(mktemp -d)
git -C "$CARLOS" worktree add --detach "$WORK/reference" fe36b4c7da064b42d8d87e743bed4e2a402cdd1a
python3 "$FORMS/conversion/tools/assemble.py" . "$CARLOS" "$WORK/packages" rourke-2009
python3 -m zipfile -e "$WORK"/packages/*.zip "$WORK/plan"
(cd "$WORK/reference" && mvn -B clean compile dependency:build-classpath \
  -DincludeScope=test -Dmdep.outputFile="$WORK/reference/target/test.cp")
(cd "$CARLOS" && mvn -B clean compile dependency:build-classpath \
  -DincludeScope=test -Dmdep.outputFile="$WORK/current.cp")
python3 -B -m unittest discover -s conversion/tests
python3 -B conversion/tools/verify_2009_exports.py "$WORK/plan" "$CARLOS/target/classes" \
  "$WORK/current.cp" "$PATIENT_SCHEMA" "$DATA_TYPES_SCHEMA" \
  --reference-checkout "$WORK/reference" > "$WORK/comparison.json"
```

After inspecting the result, remove the disposable reference worktree with
`git -C "$CARLOS" worktree remove "$WORK/reference"`.

The test verifies the reference Git revision and clean worktree. It runs the
two writers in separate Java processes with independent Maven classpaths.
Only the historical process loads its Mockito test dependency as a startup
agent. Test doubles supply the old action with an in-memory patient and form
row. The runner verifies each assigned value and gives the package writer the same
answers and patient facts. There is no clinic connection or database round trip. The
[fixed input groups](../conversion/tests/2009-inputs.json) are independent of the
current mapping. The runner verifies their expanded digest before calling either
writer. It compares exact parsed names, text and nil markers in a private temporary
directory, then deletes the documents. The JSON contains counts, destination names,
the reference revision and hashes of the manifest, both schema files and the
two compiled entry points. Record the current CARLOS build revision separately.
Synchronized ticks exercise the formats.
They cannot establish which developmental question a code represents.

**The current comparison exits 1.** All eight pairs differ. The 3.0.5 draft and
CARLOS `08441a9d441` reproduced 227 differences across 65 names. Repeating the
comparison with 3.0.6 and CARLOS `19d67feca32` and `910eb1d962c` gave the same
field counts, differing names and validation results in every case. The separate
builds at `fe36b4c7da0` and `52d0747cf88` reproduced those results after the
dedicated writer was removed. For each difference, the checker substitutes one
side's value, nil marker or absence
into an otherwise valid synthetic document, then restores the control.

| Result of that single change | Instances |
| --- | ---: |
| Legacy nutrition code outside the allowed range | 72 |
| Legacy nil marker where nil is disallowed | 17 |
| Required element absent on the legacy side alone | 23 |
| Both substitutions pass, but carry different information | 115 |

In total, 112 legacy substitutions across 44 names fail the schema. All package
substitutions for these differences pass. The other 115 split into 90 developmental
assessments, 14 weights, six exposure codes, two food-guide codes and three combined
histories. Across the eight pairs, 98 additional required elements are missing
on both sides. The whole-document checks therefore remain separate. Only the
five-item package file validates, and no legacy file does. Matching the old
writer exactly would include its schema violations. The clinician and recipient
must resolve the differences before clinical use.

To compare two existing synthetic documents, [set the schema paths](#set-the-schema-paths)
and set `OLD_XML` and `NEW_XML` to the respective files. A nonzero exit means
the pair differs, validation failed or the files could not be compared. The tool
reports destination names and counts only.

```sh
python3 conversion/tools/compare_2009_xml.py "$OLD_XML" "$NEW_XML" "$PATIENT_SCHEMA" "$DATA_TYPES_SCHEMA"
```

## Verify the schema and record the release decision

All 472 elements are required, including **five** screening integers from 1 through 17.
Omitting an element fails validation even if it has a default. An incomplete screening
list cannot produce a valid file by leaving slots blank or inserting zero. Obtain the
recipient's decision on incomplete records before any clinical use.

For the 3.0.6 draft, test the browser ZIP with the two-item screening fixture.
Use the [updated CARLOS form download](https://github.com/carlos-emr/carlos/pull/7676).
With `allFieldsRequired` enabled, run it once with the default settings and once
with **Include incomplete XML for review** selected. Expect no XML in the first ZIP
and the unchanged document at `incomplete/record-1.xml` in the second. Check that
`incompleteCharts` counts the chart once in each ZIP. Compare both reports.

- `record-1-missing.txt` should include `NNA18M3`, `NNA18M4` and `NNA18M5` in order.
  Look for `LIST_TOO_SHORT (3)` in `record-1-review.txt`.
- Repeat with the free-text range. Check for five missing names, `LIST_NOT_USABLE (5)`
  and `p4_nippisingattained` in `record-1-omitted.txt`. The answer exists, but the
  mapping cannot safely infer individual selections.
- Check that `NO_SOURCE_QUESTION (35)` lists the explicit unassessed defaults. None
  of these destinations should appear in the missing list. The review should show
  identifiers and explanations without any saved values.

To check the exact screening answer, select **Include saved form as FHIR R4**.
Look in `source/record-1.fhir.json` for the item whose `linkId` is
`p4_nippisingattained`. Check that the answer matches the saved text even for
the range. This optional file includes the full saved form and identifying
references. Leave the option off when only the XML and review report are needed.

Checking element presence alone cannot establish schema validity.

The [Ontario and BC browser downloads](https://github.com/carlos-emr/carlos/blob/443c14aed16bdc883fb027749a666462dd9fd3b2/README.md#browser-downloads-of-individual-forms)
used sparser synthetic records than the eight fixed pairs. The two-item record
had 410 elements and 62 missing names, including the last three screening slots.
The range had 407 elements and 65 missing names, including all five slots. Both
records counted as incomplete when downloaded together.

Use Python 3 with `lxml`. [Set the schema paths](#set-the-schema-paths) and run
from the repository root.

```sh
python3 conversion/tools/check_2009_schema.py "$PATIENT_SCHEMA" "$DATA_TYPES_SCHEMA"
```

The check compares declared destinations, validates an invented complete document
and tests missing elements and invalid screening values. It substitutes each mapped
code into that document in turn. In 3.0.6 the schema accepted all 1,066 tick codes
and both patient translations. The 344 unticked and 35 unassessed defaults matched
the declarations. These checks establish which values the schema permits. A
clinician still needs to confirm which observations they represent. Run the
[eight pairs](#repeat-the-eight-pairs) separately to check actual exporter output.

- [ ] Clinician and recipient have resolved the questions above and documented the agreed interpretation of each difference.
- [ ] The new and old XML exports match field for field on the same invented records. Record any remaining mismatches as blockers.
- [ ] A clinic release of the 2009 package is available. Record its version and release link.

[CARLOS #7676](https://github.com/carlos-emr/carlos/pull/7676) removes the dedicated
XML export ahead of the original conditions in [CARLOS #7672](https://github.com/carlos-emr/carlos/issues/7672).
Field parity, clinical approval and a clinic release remain outstanding. The chart
export comparisons require their own evidence.
