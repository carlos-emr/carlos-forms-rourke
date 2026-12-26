# Authoring directories in the declarative format

**For review and for test sites with invented records only.** They are generated from the packages in the directories above by the
conversion tools and are still being compared with the original pages. The packages above are unchanged.

`conversion/tools/assemble.py` of the general forms puts the pictures back and packs these directories. `grants.json` names the packages that
the engine has accepted, each with the digest of its manifest and with what a site has to allow for it: `carlos-ctl forms install --grants`.

A form is readable JSON: `form.json` has the questions, `layout.json` the page, `behaviour.json` what happens on it, `storage.json` the
columns of the original table, `reports.json` the paper form. Pictures and paper forms are listed in `review/media.json`, not included.
The clinical content keeps the terms in the `LICENSE.md` of each form.

"Open" counts parts of the previous page that have no counterpart yet. Zero does not mean that the form is proved equal to the original.

| Form | Pages | Questions | Paper form | Open |
|---|---:|---:|---|---:|
| rourke-2000 | 3 | 401 | yes | 0 |
| rourke-2006 | 4 | 618 | yes | 0 |
| rourke-2009 | 4 | 1218 | yes | 0 |
| rourke-2017 | 4 | 1507 | yes | 0 |
| rourke-2020 | 4 | 1553 | yes | 0 |
