# Rourke Baby Record editions for CARLOS

**For review and for test sites with invented records only.** Nothing here has had a clinical review, and no form has been proved equal to the
original page. This repository contains no records of patients and no credentials.

## What is where

| Directory | Content |
|---|---|
| [`authoring/`](authoring/) | **The forms in the declarative format of CARLOS (specification v1).** Five directories: the editions of 2000, 2006, 2009, 2017 and 2020, each with readable JSON files. This is what the present engine installs. [`authoring/README.md`](authoring/README.md) lists them |
| `conversion/` | What belongs to these editions only: their rules, tests, corrections and reviews. The tools themselves are in [carlos-forms](https://github.com/carlos-emr/carlos-forms), in `conversion/` |
| [`legacy-eforms/`](legacy-eforms/) | Two Rourke eForms that were part of the CARLOS repository. They are not packages for the form engine |
| All other directories | Packages of the first native form engine, releases 1.2.x and 2.x. The present engine does not install them. They stay unchanged as the source of the conversion; [FIRST-ENGINE.md](FIRST-ENGINE.md) describes them |

The unnumbered chart entry **Rourke** is the edition of 2000 (`rourke-2000`). All other forms are in carlos-forms.

## Build and install

Rourke 2009 is at 3.0.6 and the other four editions are at 3.0.3. These packages require CARLOS with
`registration.chartExport` support. The chart export uses the existing four-guide selection for 2006, 2009,
2017 and 2020, and the answers sheet for 2000. It excludes growth charts. Install the updated engine first.

### 2009 XML review

**Synthetic review only.** [CARLOS #7676](https://github.com/carlos-emr/carlos/pull/7676)
removes the dedicated XML export. Its form download needs an approved installed
package declaring the 2009 XML format. This draft has no clinical approval or clinic release.

You can upgrade CARLOS independently of the 2009 package. Select **Reports**
in the CDS chart export to include the standard data summary for each eligible
saved visit. It remains available without a print package. Check the latest
summary’s Notes for the reason if its printed guides are absent. The first
summary PDF of an eligible untracked revision can carry `saved-form.xml`
with the captured fields even when there is no reader for its table.

For a separate XML download, open **Export forms**. Choose **FHIR R4 XML**
for all eligible revisions of an approved form. For a receiver expecting the
2011 Rourke format, choose this package’s named XML format. These formats
have separate schemas. [Prepare the 2009 test package](#prepare-the-2009-test-package)
to exercise the mapping on invented records.

The 2009 format exports one `cdsrourke` document per current record. It uses the 2011
schema and data types and this edition’s own questions and labels. No schema, Java
mapping or runtime code is included here.

There are 468 rules for all 472 destinations. Of these, 344 tick groups declare a default.
Thirty-five further destinations lack a corresponding assessment. They use the receiving
schema’s explicit unassessed code. Five screening slots share a single free-text question.
Only an explicit list of distinct numbers from 1 through 17 populates them. A short list
leaves unused slots absent. Prose, ranges, duplicates or more than five numbers leave the
entire answer in reconciliation. The schema requires every slot.

Version 3.0.6 requires an engine that supports `allFieldsRequired`. It leaves the XML
unchanged. If required elements are absent, the ZIP lists their names in declaration
order in `record-1-missing.txt`, without patient data. Each affected chart adds one
to `incompleteCharts` regardless of how many elements are missing. The separate
`record-1-omitted.txt` lists the identifiers of saved answers the XML could not represent.

With the [CARLOS review option](https://github.com/carlos-emr/carlos/pull/7676), the
standalone ZIP withholds incomplete XML by default. Select **Include incomplete XML
for review** to download it under `incomplete/`. Either way, `record-1-review.txt`
explains missing elements using the saved form and requested patient details. Data
may exist elsewhere in the chart. The report lists the 35 unassessed defaults
separately because those elements are present.

Select **Include saved form as FHIR R4** to include the original saved answers in
`source/record-1.fhir.json` even if the ZIP withholds the XML. This separate option
starts unchecked. The FHIR file includes identifying references and does not
change the XML or its validation result.

The following comparisons run the historical writer from a separate reference
build and the current package writer over the same invented answers. They compare
exact element names, text and nil markers. The sparse case contains only the
first birth-remarks tick. The next four cases select the specified
tick wherever present, with identical scalar inputs. The last three add the visible history,
a decimal birth weight and a screening response to the first-tick case.

| Fixture | Equal fields | Different values | Legacy only | Package only | Package passes 2011 schema |
|---|---:|---:|---:|---:|---|
| Sparse | 371 | 37 | 0 | 2 | No |
| First | 443 | 22 | 0 | 2 | No |
| Second | 441 | 24 | 0 | 2 | No |
| Third | 434 | 28 | 0 | 2 | No |
| Fourth | 433 | 27 | 0 | 2 | No |
| Five screening items | 443 | 22 | 0 | 7 | Yes |
| Two screening items | 443 | 22 | 0 | 4 | No |
| Free-text range | 443 | 22 | 0 | 2 | No |

None of the eight legacy documents passed the schema. None of the eight pairs matched
field for field. Of 227 differences across 65 destinations, 112 would violate the schema
if the legacy output were reproduced. [Run both writers on the fixed fixtures](docs/2009-clinical-review.md#repeat-the-eight-pairs)
and review the clinical questions before a clinic release.

The previous releases correct translated labels and units and identify
the Rourke content licence. The 2017 and 2020 layouts allow ten characters for the start of gestation. Keep earlier releases for
existing records. When reviewing an earlier answer, check the wording shown when it was recorded.

Rourke 2009 retains 288 historical BC fields under their original names. It displays stored numbers including zero separately from
current questions. The nine flags without a confirmed meaning use their raw identifiers.

Each ZIP declares the `carlos-modular` reader (version 1.0.0). Each ZIP includes its FHIR R4 Questionnaire, layout, clinical rules,
translations, storage mappings, print definitions, referenced images and PDFs, and licence notices as applicable. The manifest lists every
payload file and its SHA-256. A digest detects changed bytes. It does not establish who supplied a form or whether you may distribute it.

Use [carlos-forms at 67b5e59](https://github.com/carlos-emr/carlos-forms/tree/67b5e59b958d1d32b6f764e80a08750196926f7a/conversion)
or a revision that includes it for `conversion/tools/assemble.py`, the migration instructions and the shared test helpers.
Until [carlos-forms #1](https://github.com/carlos-emr/carlos-forms/pull/1) lands, check out its `fix/bc-birth-sum-2008-print-width` branch.

Use Python 3.10+ and the standalone native form toolkit. Set `TOOLKIT` to the extracted directory containing
`scripts/native-forms/pack.py`. Set `FORMS` to the directory of [carlos-forms](https://github.com/carlos-emr/carlos-forms) for the shared assembly scripts.
Build from the repository root. Only `authoring/`, the assembly tools and the toolkit are needed.

The images and PDFs of a form are in `authoring/<id>/media/` and travel inside its ZIP. CARLOS does not supply them: an image that
belongs to a form is not part of the application. Each file matches the SHA-256 in `authoring/<id>/review/media.json`. These files keep
the terms in the form's `LICENSE.md`. Read it before you use or distribute them or a package that contains them.

Set `OUT` to a new or empty private directory. To build one form, check it and preview installation on a test site, run

```sh
python3 "$FORMS"/conversion/tools/assemble.py . "$TOOLKIT" "$OUT" rourke-2017
python3 "$TOOLKIT/scripts/native-forms/pack.py" check "$OUT"/*.zip
carlos-ctl forms install --dry-run "$OUT"/*.zip
```

Omit the form id to build all five editions.
Use `--sources DIR` to take the files from `DIR/<id>/media/` instead. An explicit source has no fallback.
Missing or unusable required files stop the build before any ZIP is published. Use `--verify-sources` to reproduce the reviewed art
and reject a difference from the historical media list. New forms can be built without that list or any prior grant.

Review the site inventory and permissions in the installation plan. Use `carlos-ctl forms install` with the selected ZIPs and the
permissions the site approves. Adding `--review-grants` during assembly compares the requested permissions with
`authoring/grants-3.0.0.json` and writes `$OUT/grants-for-review.json` if they match. Inspect the contents and the actual packages before
using this proposal with `--grants`. It grants nothing on its own. Keep the original packages installed for historical records.
Never overwrite an existing release with different content.

### Prepare the 2009 test package

Start in this checkout with `FORMS` and `TOOLKIT` set as above. Use authorized
materials and a test site with invented records. Build a fresh copy with a
proposal for the site's permission review.

```sh
umask 077
OUT=$(mktemp -d)
python3 "$FORMS/conversion/tools/assemble.py" . "$TOOLKIT" "$OUT" rourke-2009 --verify-sources --review-grants
ZIP="$OUT/rourke-2009-3.0.6.zip"
GRANTS="$OUT/grants-for-review.json"
python3 "$TOOLKIT/scripts/native-forms/pack.py" check "$ZIP"
```

For this 3.0.6 draft, the SHA-256 of `manifest.json` is
`61d87233fc21562dd662d510381b76bc60f2c932f249db73dc44f9eaa7cb1e93`.
Check this against the manifest digest printed by the toolkit and recorded in
the proposal. Stop if either differs. Inspect the package, licence and each
requested permission. The proposal names the `formRourke2009` source, five
form addresses and the `Rourke2009` name. The addresses affect everyone at the site.

On the test site, check the proposal and preview the installation.

```sh
sudo carlos-ctl forms verify --grants "$GRANTS" "$ZIP"
sudo carlos-ctl forms install --dry-run --grants "$GRANTS" "$ZIP"
```

After the site approves the exact manifest and permissions and the dry run
confirms the source fits, install and inspect the resulting catalogue.

```sh
sudo carlos-ctl forms install --grants "$GRANTS" "$ZIP"
sudo carlos-ctl forms status
```

Check that the web server and command line both see the approved generation.
Start a fresh chart export with **Reports** and check the data summary and four
guides for a synthetic visit. In **Administration → Data Management → Export
forms**, choose the 2009 edition and XML and [check the review files](docs/2009-clinical-review.md#verify-the-schema-and-record-the-release-decision).
Keep earlier packages needed by saved visits. Site approval for this test does
not establish clinical suitability or recipient acceptance.

## What has been tested, and what has not

Tested, with invented records:

- The 3.0.1 packaging check compared the Questionnaires, companion files, licences and images against the 3.0.0 test packages. Only manifest metadata and Questionnaire versions changed.
- The rules of each form (initial values, calculations, questions before saving, old addresses) beside the functions of the original pages.
- Each correction of an original has a number and a test: `authoring/<form>/review/changes.md`.

**Not** tested or not finished:

- The comparison with the original application is not finished for any form. This is the proof that counts.
- No clinician has reviewed a form. Open questions are in [`conversion/open-decisions.md`](conversion/open-decisions.md).
- No package has been used with real records or in a real clinic.

### Regenerating review notes

For the historical conversion, add the absolute path of [the translation correction](conversion/ledger.json) to the `ledger` list
in `$FORMS/conversion/local.json`. The shared `notes.py` looks for edition tests in `$FORMS/conversion/*/conversion/tests/`.
If this checkout is elsewhere and `$FORMS/conversion/rourke/conversion` does not yet exist, create a link once from the Rourke
repository root, with `FORMS` set as above.

```sh
mkdir -p "$FORMS/conversion/rourke"
test -d "$FORMS/conversion/rourke/conversion" || ln -s "$PWD/conversion" "$FORMS/conversion/rourke/conversion"
```

After running `notes.py`, check that each edition's `review/changes.md` lists `translations.test.js` for RCOR-22.
Run `node --test conversion/tests/translations.test.js` from the Rourke repository root to check the
[corrected messages](conversion/corrections/translations.json) and the original licence.

## Known limitations of this publication

- `rourke-2000` uses the “All answers” list for chart export. The four growth charts
  retain their original artwork for separate printing.
- The standalone `rourke-2009` XML cannot represent every saved answer. See the
  [comparison and clinical review](docs/2009-clinical-review.md). The chart export
  includes a separate data summary alongside any printed guides.

## Rights

Clinical material in each directory is subject to the applicable Rourke Baby Record agreement. Public access to this repository grants no
additional right to reproduce, distribute, modify or use an edition. Read the `LICENSE.md` of each edition first.

Copyright (c) 2026 CARLOS Contributors. [AGPL-3.0-or-later](LICENSES/AGPL-3.0-or-later.txt)
covers the original CARLOS logic in the [2009 XML mapping](authoring/rourke-2009/exports.json),
the [synthetic XML inputs](conversion/tests/2009-inputs.json) and the original text
and tables in the [review worksheet](docs/2009-clinical-review.md) and this README’s
[XML review section](#2009-xml-review). The new chart
export tests and XML verification tools carry the same licence in their headers.
[REUSE.toml](REUSE.toml) records the grant for the JSON files without changing their contents.

This grant covers only CARLOS contributions. The Rourke wording, arrangement, guides
and artwork retain their existing terms. The 2011 schema and data types are external
inputs. Referencing their element names and codes grants no rights in those materials.
