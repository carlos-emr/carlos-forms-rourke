# Authoring directories in the declarative format

**For review and for test sites with invented records only.** They are generated from the packages in the directories above by the
conversion tools and are still being compared with the original pages. The packages above are unchanged.

See the [build instructions](../README.md#build-and-install) for the standalone toolkit, authorized media and ZIP installation.
Release 3.0.1 packages include the standard declaration. Keep release 3.0.0 packages and their original manifest digests for existing records.
`grants-3.0.0.json` documents the earlier test permissions. Assembly does not depend on it.

A form is readable JSON: `form.json` has the questions, `layout.json` the page, `behaviour.json` what happens on it, `storage.json` the
columns of the original table, `reports.json` the paper form. `review/media.json` records optional comparison hashes for private images and PDFs.
The clinical content keeps the terms in the `LICENSE.md` of each form.

"Open" counts parts of the previous page that have no counterpart yet. Zero does not mean that the form is proved equal to the original.

| Form | Pages | Questions | Paper form | Open |
|---|---:|---:|---|---:|
| rourke-2000 | 3 | 401 | yes | 0 |
| rourke-2006 | 4 | 618 | yes | 0 |
| rourke-2009 | 4 | 1218 | yes | 0 |
| rourke-2017 | 4 | 1507 | yes | 0 |
| rourke-2020 | 4 | 1553 | yes | 0 |
