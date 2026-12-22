# Rourke Baby Record editions for CARLOS

**For review and for test sites with invented records only.** Nothing here has had a clinical review, and no form has been proved equal to the
original page. This repository contains no eForms, no records of patients and no credentials.

## What is where

| Directory | Content |
|---|---|
| [`authoring/`](authoring/) | **The forms in the declarative format of CARLOS (specification v1).** Five directories: the editions of 2000, 2006, 2009, 2017 and 2020, each with readable JSON files. This is what the present engine installs. [`authoring/README.md`](authoring/README.md) lists them |
| `conversion/` | What belongs to these editions only: their rules, tests, corrections and reviews. The tools themselves are in [carlos-forms](https://github.com/carlos-emr/carlos-forms), in `conversion/` |
| All other directories | Packages of the first native form engine, releases 1.2.x and 2.x. The present engine does not install them. They stay unchanged as the source of the conversion; [FIRST-ENGINE.md](FIRST-ENGINE.md) describes them |

The unnumbered chart entry **Rourke** is the edition of 2000 (`rourke-2000`). All other forms are in carlos-forms.

## Build and install

The directories in `authoring/` hold no pictures and no paper forms. One command fetches these from this repository and from a checkout of CARLOS,
checks every digest and packs the forms (5 packages):

    python3 <carlos-forms>/conversion/tools/assemble.py . <CARLOS checkout> <empty output directory>

Then, on a test site:

    carlos-ctl forms install --grants authoring/grants.json <output directory>/*

`grants.json` names each package with the digest of its manifest, and what a site has to allow for it: tables, settings and parts of the chart.
`authoring/inventory.json` lists the same for a person who decides about it. A package that differs from the digest is refused.

## What has been tested, and what has not

Tested, with invented records:

- The engine check of CARLOS accepts every package in `grants.json`: questions, expressions, columns of Ontario and British Columbia, paper forms.
- The rules of each form (initial values, calculations, questions before saving, old addresses) beside the functions of the original pages.
- Each correction of an original has a number and a test: `authoring/<form>/review/changes.md`.

**Not** tested or not finished:

- The comparison with the original application is not finished for any form. This is the proof that counts.
- No clinician has reviewed a form. Open questions are in [`conversion/open-decisions.md`](conversion/open-decisions.md).
- No package has been used with real records or in a real clinic.

## Known faults of this publication

The answers in the records are right. The prints named here must not be used. All of this is corrected in the next publication.

- `rourke-2000`: the points of the four growth charts are printed in the wrong place.
- `rourke-2000`: the paper is a list of the questions instead of the page. It prints "No" for every box that nobody ticked, about 260 lines, also
  for visits that have not taken place. Some names of the list are wrong: the box "Siblings" at 4 months is called "Teething", the boxes "Night
  waking/crying" are called "Sleeping", and the weight at birth is called "cm Birth Wt". The same wrong names stand in the history and in messages.
  On the page itself the words are right.
- `rourke-2009`, `rourke-2017` and `rourke-2020`: the added page "Recorded answers that the form itself does not show" prints a recorded "No" of the
  feeding questions as the topic followed by "Yes".
- `rourke-2017` and `rourke-2020`: on the same page the three answers about the birth history have one and the same name, so that nobody can tell
  which of them was recorded.

## Rights

Clinical material in each directory is subject to the applicable Rourke Baby Record agreement. Public access to this repository grants no
additional right to reproduce, distribute, modify or use an edition. Read the `LICENSE.md` of each edition first.
