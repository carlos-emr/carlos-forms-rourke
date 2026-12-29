# Rourke Baby Record: what is different from the original page

Written by `tools/notes.py`. The numbers are those of the review ledger of CARLOS (`docs/native-forms/corrections-for-review.md`), where the sources stand.

## Corrections

| Number | Kind | Correction | Records saved before | Tested in |
|---|---|---|---|---|
| RCOR-05 | validation | The button clears p4_manageableOk, p4_manageableNo, p4_soothabilityOk, p4_soothabilityNo, p4_comfortOk and p4_comfortNo. | Not changed. | `guides.test.js` |
| RCOR-06 | storage | Show stored text in every one-line box with all characters. The same correction as COR-43 in the general table. | Not changed. Text that is still in the record becomes visible again. | `corrections.test.js` |
| RCOR-08 | print | Print of c_birthWeight and c_dischargeWeight on every page that has them. Plain number below 100: “<number> kg”, and cover the paper's “g”. Plain number of 100 or more, or text with its own unit: the text as stored, cover the “g”, and note on the continuation page “entered in a box marked kg”. Never convert. | Not changed. New prints of old visits show the right unit. | `papers.test.js` |
| RCOR-10 | caption | Captions of the item at 6 months (all four editions) and at 9 and 18 months (2006, 2009) as on the paper. In 2009 at 6 months the second line of the caption already has the paper's text; only the first line “Breastfeeding (exclusive)*” is removed. The vitamin D line below the caption stays everywhere. One week to four months keep “(exclusive)”; 12 and 15 months already have a caption without it. Beside an answer that was saved before the correction, on the screen and where the print shows the item in words: “answered as: Breastfeeding (exclusive)”. Stored values and marks stay. If the remark cannot be built, do not make this correction and report it. | Not changed. An answer saved before the correction carries the remark “answered as: Breastfeeding (exclusive)”. | `guides.test.js` |
| RCOR-13 | caption | Visible words only: “Corneal light reflex …”. | Not changed. | `corrections.test.js`, `guides.test.js` |
| RCOR-15 | print | Add the words when a mark is printed for: 2009 p4_eyes24m (2 to 3 years) and p4_eyes48m (4 to 5 years), printed question “Eyes (red reflex)/Visual acuity*”, words “answered as: Eyes (red reflex)”; 2009 p2_corneal6m (6 months), printed question “Corneal light reflex/Cover-uncover test & inquiry**”, words “answered as: Corneal light reflex”; 2006 p3_corneal12m (12 months) and p4_corneal24m (2 to 3 years), printed question “Corneal light reflex/Cover-uncover test & inquiry”, words “answered as: Corneal light reflex”. Placing as in the row for Rourke 2020 above: beside the mark if it fits, otherwise † and the continuation page. No mark: no words. No other age and no other edition: there the screen and the paper agree. Marks, places and stored values do not change. This holds for every visit that was answered under the old question, so also for new visits until RQ-02 is decided. | Not changed. A new print of an old visit shows the words. Printed copies already sent can be read as if both tests were done. | `papers.test.js` |
| RCOR-17 | behaviour | A box takes only as many characters as its column holds, or the page says that the text does not fit; nothing is cut without a word | Not changed. | `corrections.test.js` |
| RCOR-20 | prefill | Mark male only when the chart says M and female only when it says F. Otherwise show a dash and mark nothing. A saved mark is not changed. | Not changed. A saved mark stays. | `corrections.test.js` |
| RCOR-21 | print | The print shows the answers on the page. A tick that was taken away is not on the paper, also before the record is saved. | Not affected. | `papers.test.js` |
| RCOR-22 | translation | Correct translated labels and units against the English messages in this edition. | Stored values stay unchanged. Review earlier answers against the wording shown when recorded. | `translations.test.js` |

Every paper copy also carries the confidentiality statement and page numbers (COR-94). CARLOS writes them, not this package.

## Kept without a place on a page

| Group | Answer | Column | Default of the column |
|---|---|---|---|
| Clinical answers | Nutrition at 1 week | `p1_nutrition1w` |  |
| Clinical answers | Nutrition at 2 weeks | `p1_nutrition2w` |  |
| Clinical answers | Nutrition at 1 month | `p1_nutrition1m` |  |
