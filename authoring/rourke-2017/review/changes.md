# Rourke Baby Record: what is different from the original page

Written by `tools/notes.py`. The numbers are those of the review ledger of CARLOS (`docs/native-forms/corrections-for-review.md`), where the sources stand.

## Corrections

| Number | Kind | Correction | Records saved before | Tested in |
|---|---|---|---|---|
| RCOR-01 | calculation | gestational age in weeks = floor(days between start of gestation and birth date / 7), on calendar dates; 0 when the birth is before the start. | Not changed. The number is calculated for each print, so a new print of an old record can show one week more than the earlier print. | `papers.test.js` |
| RCOR-02 | calculation | Show completed calendar days, weeks, months or years between birth date and today, on all four guides of 2009 and 2017, with the same function as 2020. | Not affected. The box is not saved. | `guides.test.js` |
| RCOR-06 | storage | Show stored text in every one-line box with all characters. The same correction as COR-43 in the general table. | Not changed. Text that is still in the record becomes visible again. | `corrections.test.js` |
| RCOR-08 | print | Print of c_birthWeight and c_dischargeWeight on every page that has them. Plain number below 100: “<number> kg”, and cover the paper's “g”. Plain number of 100 or more, or text with its own unit: the text as stored, cover the “g”, and note on the continuation page “entered in a box marked kg”. Never convert. | Not changed. New prints of old visits show the right unit. | `papers.test.js` |
| RCOR-10 | caption | Captions of the item at 6 months (all four editions) and at 9 and 18 months (2006, 2009) as on the paper. In 2009 at 6 months the second line of the caption already has the paper's text; only the first line “Breastfeeding (exclusive)*” is removed. The vitamin D line below the caption stays everywhere. One week to four months keep “(exclusive)”; 12 and 15 months already have a caption without it. Beside an answer that was saved before the correction, on the screen and where the print shows the item in words: “answered as: Breastfeeding (exclusive)”. Stored values and marks stay. If the remark cannot be built, do not make this correction and report it. | Not changed. An answer saved before the correction carries the remark “answered as: Breastfeeding (exclusive)”. | `guides.test.js` |
| RCOR-17 | behaviour | A box takes only as many characters as its column holds, or the page says that the text does not fit; nothing is cut without a word | Not changed. | `corrections.test.js` |
| RCOR-18 | behaviour | The page saves by itself every 20 seconds when something was changed, and asks before it is left with unsaved answers. | Not changed. | `corrections.test.js` |
| RCOR-19 | validation | Accept a whole date in the order day/month/year. Refuse any other text with a message and leave it in the box. The box must hold ten characters. | Not changed. | `corrections.test.js`, `every-form.test.js` |
| RCOR-20 | prefill | Mark male only when the chart says M and female only when it says F. Otherwise show a dash and mark nothing. A saved mark is not changed. | Not changed. A saved mark stays. | `corrections.test.js` |
| RCOR-22 | translation | Correct translated labels and units against the English messages in this edition. | Stored values stay unchanged. Review earlier answers against the wording shown when recorded. | `translations.test.js` |

Every paper copy also carries the confidentiality statement and page numbers (COR-94). CARLOS writes them, not this package.

## Kept without a place on a page

Shown below the form when something is recorded there.

| Group | Answer | Column | Default of the column |
|---|---|---|---|
| Details of the record | Sex: male | `c_male` | |
| Details of the record | Sex: female | `c_female` | |
| Details of the record | Page of the last visit | `c_lastVisited` |  |
| Clinical answers | Risk Factors | `c_riskFactors` |  |
