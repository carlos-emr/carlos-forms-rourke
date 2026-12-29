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

Rourke 2009 is at 3.0.4 and the other four editions are at 3.0.3. These packages require CARLOS with
`registration.chartExport` support. The chart export uses the existing four-guide selection for 2006, 2009,
2017 and 2020, and the answers sheet for 2000. It excludes growth charts. Install the updated engine first.

### 2009 XML review

The 2009 draft also needs an engine supporting `exports.json`, `wholeText`, `birthMonth`,
patient code translations and `ifUnticked`. It describes one `cdsrourke` patient document per current
record. It is for synthetic comparison only. Keep the legacy export available.

The mapping was written from the 2011 schema, its type definitions and this edition’s own item IDs
and labels. No schema, Java mapping or runtime code is included here. Of the 472 possible XML
destinations, 432 have rules. These include 344 groups with an explicit default defined by
the receiving schema. The other 40 lack an unambiguous match, including earlier developmental
milestones and five separate screening numbers. One free-text response cannot reliably identify
five independent numeric values. Do not assign those results from a similar question.

One synthetic comparison ran the unchanged legacy action and the installed package writer against
the same saved answers. The table compares leaf names and text before normalizing dates. Each
test uses the indicated tick when present in a group, along with scalar values. The sparse case has
only the first birth-remarks tick.

| Fixture | Equal fields | Different values | Legacy only | Package only |
|---|---:|---:|---:|---:|
| Sparse | 324 | 24 | 60 | 2 |
| First | 416 | 14 | 35 | 2 |
| Second | 414 | 16 | 35 | 2 |
| Third | 389 | 38 | 35 | 2 |
| Fourth | 388 | 37 | 35 | 2 |

The comparison found differences in risk and nutrition codes, family history, the spelling of
dates (the old output adds a time-zone suffix), empty elements and older developmental defaults.
The package writes `FONT2M` and `WSHF15M` where the comparison export produced neither.
A first-ticked field can represent only one response. Check the accompanying omitted-answer list
and the complete chart summary. Do not infer a clinical result from an omitted field. Review the
disagreements with the receiving party and rerun comparisons before considering a clinic release.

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
permissions the site approves. For bulk review only, adding `--review-grants` during assembly compares the requested permissions with
`authoring/grants-3.0.0.json` and writes `$OUT/grants-for-review.json` if they match. Inspect the contents and the actual packages before
using this proposal with `--grants`. It grants nothing on its own. Keep the original packages installed for historical records.
Never overwrite an existing release with different content.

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

The answers in the records are right.

- `rourke-2000`: the "All answers" sheet prints a list of questions rather than page art (the four growth charts print on their original chart art).

## Rights

Clinical material in each directory is subject to the applicable Rourke Baby Record agreement. Public access to this repository grants no
additional right to reproduce, distribute, modify or use an edition. Read the `LICENSE.md` of each edition first.
