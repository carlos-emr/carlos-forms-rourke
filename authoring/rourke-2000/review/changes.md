# Rourke Baby Record: what is different from the original page

Written by `tools/notes.py`. The numbers are those of the review ledger of CARLOS (`docs/native-forms/corrections-for-review.md`), where the sources stand.

## Corrections

| Number | Kind | Correction | Records saved before | Tested in |
|---|---|---|---|---|
| RCOR-04 | prefill | Bind the one-month box to p1_nutrition1m for reading and saving. | Not changed. Records from OSCAR 19 with the same note at both ages may have lost the first; earlier saved versions still hold it. | `guides.test.js` |
| RCOR-06 | storage | Show stored text in every one-line box with all characters. The same correction as COR-43 in the general table. | Not changed. Text that is still in the record becomes visible again. | `corrections.test.js` |
| RCOR-12 | caption | Keep the captions of the native package: p2_milk12m “Homogenized milk”, p1_sucks1m “Sucks well on nipple”. The 83 missing labels are row A06 of the differences register. | Not changed. The milk item was always printed as “Homogenized milk”. | `corrections.test.js`, `guides.test.js` |
| RCOR-17 | behaviour | A box takes only as many characters as its column holds, or the page says that the text does not fit; nothing is cut without a word | Not changed. | `corrections.test.js` |
| RCOR-20 | prefill | Mark male only when the chart says M and female only when it says F. Otherwise show a dash and mark nothing. A saved mark is not changed. | Not changed. A saved mark stays. | `corrections.test.js` |
| RCOR-22 | translation | Correct translated labels and units against the English messages in this edition. | Stored values stay unchanged. Review earlier answers against the wording shown when recorded. | `translations.test.js` |

Every paper copy also carries the confidentiality statement and page numbers (COR-94). CARLOS writes them, not this package.

## Kept without a place on a page

Shown below the form when something is recorded there.

| Group | Answer | Column | Default of the column |
|---|---|---|---|
| Details of the record | Page of the last visit | `c_lastVisited` | |
| Clinical answers | Immunization at 1 week: hepatitis B vaccine | `p1_hepB1w` | 0 |
| Clinical answers | Immunization at 1 month: give information, immunization | `p1_immuniz1m` | 0 |
| Clinical answers | Immunization at 1 month: give information, acetaminophen | `p1_acetaminophen1m` | 0 |
| Clinical answers | Immunization at 1 month: hepatitis B vaccine | `p1_hepB1m` | 0 |
| Clinical answers | Immunization at 2 months: give information, acetaminophen | `p1_acetaminophen2m` | 0 |
| Clinical answers | Immunization at 2 months: HIB | `p1_hib2m` | 0 |
| Clinical answers | Immunization at 2 months: aPDT polio | `p1_polio2m` | 0 |
| Clinical answers | Immunization at 4 months: HIB | `p2_hib4m` | 0 |
| Clinical answers | Immunization at 4 months: aPDT polio | `p2_polio4m` | 0 |
| Clinical answers | Immunization at 6 months: HIB | `p2_hib6m` | 0 |
| Clinical answers | Immunization at 6 months: aPDT polio | `p2_polio6m` | 0 |
| Clinical answers | Immunization at 6 months: hepatitis B vaccine | `p2_hepB6m` | 0 |
| Clinical answers | Immunization at 9 months: TB skin test | `p2_tbSkin9m` | 0 |
| Clinical answers | Immunization at 12 months: MMR | `p2_mmr12m` | 0 |
| Clinical answers | Immunization at 12 months: varicella vaccine | `p2_varicella12m` | 0 |
| Clinical answers | Immunization at 18 months: HIB | `p3_hib18m` | 0 |
| Clinical answers | Immunization at 18 months: aPDT polio | `p3_polio18m` | 0 |
| Clinical answers | Immunization at 4 years: MMR | `p3_mmr4y` | 0 |
| Clinical answers | Immunization at 4 years: aPDT polio | `p3_polio4y` | 0 |
