# Rourke Baby Record: what is different from the original page

Written by `tools/notes.py`. The numbers are those of the review ledger of CARLOS (`docs/native-forms/corrections-for-review.md`), where the sources stand.

## Corrections

| Number | Kind | Correction | Records saved before | Tested in |
|---|---|---|---|---|
| RCOR-01 | calculation | gestational age in weeks = floor(days between start of gestation and birth date / 7), on calendar dates; 0 when the birth is before the start. | Not changed. The number is calculated for each print, so a new print of an old record can show one week more than the earlier print. | `papers.test.js` |
| RCOR-06 | storage | Show stored text in every one-line box with all characters. The same correction as COR-43 in the general table. | Not changed. Text that is still in the record becomes visible again. | `corrections.test.js` |
| RCOR-08 | print | Print of c_birthWeight and c_dischargeWeight on every page that has them. Plain number below 100: “<number> kg”, and cover the paper's “g”. Plain number of 100 or more, or text with its own unit: the text as stored, cover the “g”, and note on the continuation page “entered in a box marked kg”. Never convert. | Not changed. New prints of old visits show the right unit. | `papers.test.js` |
| RCOR-10 | caption | Captions of the item at 6 months (all four editions) and at 9 and 18 months (2006, 2009) as on the paper. In 2009 at 6 months the second line of the caption already has the paper's text; only the first line “Breastfeeding (exclusive)*” is removed. The vitamin D line below the caption stays everywhere. One week to four months keep “(exclusive)”; 12 and 15 months already have a caption without it. Beside an answer that was saved before the correction, on the screen and where the print shows the item in words: “answered as: Breastfeeding (exclusive)”. Stored values and marks stay. If the remark cannot be built, do not make this correction and report it. | Not changed. An answer saved before the correction carries the remark “answered as: Breastfeeding (exclusive)”. | `guides.test.js` |
| RCOR-14 | print | Print of p1_femoralPulses1w and p1_femoralPulses2w: when a check mark or a cross is printed beside “Femoral pulses”, add “answered as: Abdomen/Femoral pulses”. Print of p1_umbilicus1w and p1_umbilicus2w: when a mark is printed beside “Abdomen/Umbilicus”, add “answered as: Umbilicus”. Put the words beside the mark if they fit without covering anything; otherwise print the sign † directly beside the mark, and on the continuation page “† Page 1, <age>: Femoral pulses – answered as: Abdomen/Femoral pulses” (the other row in the same way). No mark (nothing chosen, or “not discussed”): no words. Marks, places and stored values do not change. This holds for every visit that was answered under the old question, so also for new visits until RQ-03 is decided. If the question for new records changes, the words are printed only for visits answered before the change. | Not changed. A new print of an old visit shows the words. Printed copies already sent do not have them. | `papers.test.js` |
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
| Clinical answers | Page 5, Rota, row 1: date given | `p5_1GiveDtRota` |  |
| Clinical answers | Page 5, Rota, row 1: expiry date | `p5_1ExpDtRota` |  |
| Clinical answers | Page 5, Rota, row 1: injection | `p5_1InjeRota` |  |
| Clinical answers | Page 5, Rota, row 1: lot number | `p5_1LotNRota` |  |
| Clinical answers | Page 5, Rota, row 1: initials | `p5_1InitialRota` |  |
| Clinical answers | Page 5, Rota, row 1: comments | `p5_1CommentsRota` |  |
| Clinical answers | Page 5, Hib, row 1: date given | `p5_1GiveDtHib` |  |
| Clinical answers | Page 5, Hib, row 1: expiry date | `p5_1ExpDtHib` |  |
| Clinical answers | Page 5, Hib, row 1: injection | `p5_1InjeHib` |  |
| Clinical answers | Page 5, Hib, row 1: lot number | `p5_1LotNHib` |  |
| Clinical answers | Page 5, Hib, row 1: initials | `p5_1InitialHib` |  |
| Clinical answers | Page 5, Hib, row 1: comments | `p5_1CommentsHib` |  |
| Clinical answers | Page 5, Pneu, row 1: date given | `p5_1GiveDtPneu` |  |
| Clinical answers | Page 5, Pneu, row 1: expiry date | `p5_1ExpDtPneu` |  |
| Clinical answers | Page 5, Pneu, row 1: injection | `p5_1InjePneu` |  |
| Clinical answers | Page 5, Pneu, row 1: lot number | `p5_1LotNPneu` |  |
| Clinical answers | Page 5, Pneu, row 1: initials | `p5_1InitialPneu` |  |
| Clinical answers | Page 5, Pneu, row 1: comments | `p5_1CommentsPneu` |  |
| Clinical answers | Page 5, MenCon, row 1: date given | `p5_1GiveDtMenCon` |  |
| Clinical answers | Page 5, MenCon, row 1: expiry date | `p5_1ExpDtMenCon` |  |
| Clinical answers | Page 5, MenCon, row 1: injection | `p5_1InjeMenCon` |  |
| Clinical answers | Page 5, MenCon, row 1: lot number | `p5_1LotNMenCon` |  |
| Clinical answers | Page 5, MenCon, row 1: initials | `p5_1InitialMenCon` |  |
| Clinical answers | Page 5, MenCon, row 1: comments | `p5_1CommentsMenCon` |  |
| Clinical answers | Page 5, Hepa, row 1: date given | `p5_1GiveDtHepa` |  |
| Clinical answers | Page 5, Hepa, row 1: expiry date | `p5_1ExpDtHepa` |  |
| Clinical answers | Page 5, Hepa, row 1: injection | `p5_1InjeHepa` |  |
| Clinical answers | Page 5, Hepa, row 1: lot number | `p5_1LotNHepa` |  |
| Clinical answers | Page 5, Hepa, row 1: initials | `p5_1InitialHepa` |  |
| Clinical answers | Page 5, Hepa, row 1: comments | `p5_1CommentsHepa` |  |
| Clinical answers | Page 5, MMR, row 1: date given | `p5_1GiveDtMMR` |  |
| Clinical answers | Page 5, MMR, row 1: expiry date | `p5_1ExpDtMMR` |  |
| Clinical answers | Page 5, MMR, row 1: injection | `p5_1InjeMMR` |  |
| Clinical answers | Page 5, MMR, row 1: lot number | `p5_1LotNMMR` |  |
| Clinical answers | Page 5, MMR, row 1: initials | `p5_1InitialMMR` |  |
| Clinical answers | Page 5, MMR, row 1: comments | `p5_1CommentsMMR` |  |
| Clinical answers | Page 5, Varicella, row 1: date given | `p5_1GiveDtVaricella` |  |
| Clinical answers | Page 5, Varicella, row 1: expiry date | `p5_1ExpDtVaricella` |  |
| Clinical answers | Page 5, Varicella, row 1: injection | `p5_1InjeVaricella` |  |
| Clinical answers | Page 5, Varicella, row 1: lot number | `p5_1LotNVaricella` |  |
| Clinical answers | Page 5, Varicella, row 1: initials | `p5_1InitialVaricella` |  |
| Clinical answers | Page 5, Varicella, row 1: comments | `p5_1CommentsVaricella` |  |
| Clinical answers | Page 5, dTapIpv, row 1: date given | `p5_1GiveDtdTapIpv` |  |
| Clinical answers | Page 5, dTapIpv, row 1: expiry date | `p5_1ExpDtdTapIpv` |  |
| Clinical answers | Page 5, DTaPIpv, row 1: injection | `p5_1InjeDTaPIpv` |  |
| Clinical answers | Page 5, DTaPIpv, row 1: lot number | `p5_1LotNDTaPIpv` |  |
| Clinical answers | Page 5, DTaPIpv, row 1: initials | `p5_1InitialDTaPIpv` |  |
| Clinical answers | Page 5, DTaPIpv, row 1: comments | `p5_1CommentsDTaPIpv` |  |
| Clinical answers | Page 5, dTap, row 1: date given | `p5_1GiveDtdTap` |  |
| Clinical answers | Page 5, dTap, row 1: expiry date | `p5_1ExpDtdTap` |  |
| Clinical answers | Page 5, DTap, row 1: injection | `p5_1InjeDTap` |  |
| Clinical answers | Page 5, DTap, row 1: lot number | `p5_1LotNDTap` |  |
| Clinical answers | Page 5, DTap, row 1: initials | `p5_1InitialDTap` |  |
| Clinical answers | Page 5, DTap, row 1: comments | `p5_1CommentsDTap` |  |
| Clinical answers | Page 5, Influenza, row 1: NACI | `p5_1NaciInfluenza` |  |
| Clinical answers | Page 5, Influenza, row 1: date given | `p5_1GiveDtInfluenza` |  |
| Clinical answers | Page 5, Influenza, row 1: expiry date | `p5_1ExpDtInfluenza` |  |
| Clinical answers | Page 5, Influenza, row 1: injection | `p5_1InjeInfluenza` |  |
| Clinical answers | Page 5, Influenza, row 1: lot number | `p5_1LotNInfluenza` |  |
| Clinical answers | Page 5, Influenza, row 1: initials | `p5_1InitialInfluenza` |  |
| Clinical answers | Page 5, Influenza, row 1: comments | `p5_1CommentsInfluenza` |  |
| Clinical answers | Page 5, Hpv, row 1: date given | `p5_1GiveDtHpv` |  |
| Clinical answers | Page 5, Hpv, row 1: expiry date | `p5_1ExpDtHpv` |  |
| Clinical answers | Page 5, HPV, row 1: injection | `p5_1InjeHPV` |  |
| Clinical answers | Page 5, HPV, row 1: lot number | `p5_1LotNHPV` |  |
| Clinical answers | Page 5, HPV, row 1: initials | `p5_1InitialHPV` |  |
| Clinical answers | Page 5, HPV, row 1: comments | `p5_1CommentsHPV` |  |
| Clinical answers | Page 5, Other, row 1: date given | `p5_1GiveDtOther` |  |
| Clinical answers | Page 5, Other, row 1: expiry date | `p5_1ExpDtOther` |  |
| Clinical answers | Page 5, Other, row 1: injection | `p5_1InjeOther` |  |
| Clinical answers | Page 5, Other, row 1: lot number | `p5_1LotNOther` |  |
| Clinical answers | Page 5, Other, row 1: initials | `p5_1InitialOther` |  |
| Clinical answers | Page 5, Other, row 1: comments | `p5_1CommentsOther` |  |
| Clinical answers | Page 5, Other, row 1: NACI | `p5_1NaciOther` |  |
| Clinical answers | Page 5, Rota, row 2: date given | `p5_2GiveDtRota` |  |
| Clinical answers | Page 5, Rota, row 2: expiry date | `p5_2ExpDtRota` |  |
| Clinical answers | Page 5, Rota, row 2: injection | `p5_2InjeRota` |  |
| Clinical answers | Page 5, Rota, row 2: lot number | `p5_2LotNRota` |  |
| Clinical answers | Page 5, Rota, row 2: initials | `p5_2InitialRota` |  |
| Clinical answers | Page 5, Rota, row 2: comments | `p5_2CommentsRota` |  |
| Clinical answers | Page 5, Hib, row 2: date given | `p5_2GiveDtHib` |  |
| Clinical answers | Page 5, Hib, row 2: expiry date | `p5_2ExpDtHib` |  |
| Clinical answers | Page 5, Hib, row 2: injection | `p5_2InjeHib` |  |
| Clinical answers | Page 5, Hib, row 2: lot number | `p5_2LotNHib` |  |
| Clinical answers | Page 5, Hib, row 2: initials | `p5_2InitialHib` |  |
| Clinical answers | Page 5, Hib, row 2: comments | `p5_2CommentsHib` |  |
| Clinical answers | Page 5, Pneu, row 2: date given | `p5_2GiveDtPneu` |  |
| Clinical answers | Page 5, Pneu, row 2: expiry date | `p5_2ExpDtPneu` |  |
| Clinical answers | Page 5, Pneu, row 2: injection | `p5_2InjePneu` |  |
| Clinical answers | Page 5, Pneu, row 2: lot number | `p5_2LotNPneu` |  |
| Clinical answers | Page 5, Pneu, row 2: initials | `p5_2InitialPneu` |  |
| Clinical answers | Page 5, Pneu, row 2: comments | `p5_2CommentsPneu` |  |
| Clinical answers | Page 5, MenCon, row 2: date given | `p5_2GiveDtMenCon` |  |
| Clinical answers | Page 5, MenCon, row 2: expiry date | `p5_2ExpDtMenCon` |  |
| Clinical answers | Page 5, MenCon, row 2: injection | `p5_2InjeMenCon` |  |
| Clinical answers | Page 5, MenCon, row 2: lot number | `p5_2LotNMenCon` |  |
| Clinical answers | Page 5, MenCon, row 2: initials | `p5_2InitialMenCon` |  |
| Clinical answers | Page 5, MenCon, row 2: comments | `p5_2CommentsMenCon` |  |
| Clinical answers | Page 5, Hepa, row 2: date given | `p5_2GiveDtHepa` |  |
| Clinical answers | Page 5, Hepa, row 2: expiry date | `p5_2ExpDtHepa` |  |
| Clinical answers | Page 5, Hepa, row 2: injection | `p5_2InjeHepa` |  |
| Clinical answers | Page 5, Hepa, row 2: lot number | `p5_2LotNHepa` |  |
| Clinical answers | Page 5, Hepa, row 2: initials | `p5_2InitialHepa` |  |
| Clinical answers | Page 5, Hepa, row 2: comments | `p5_2CommentsHepa` |  |
| Clinical answers | Page 5, MMR, row 2: date given | `p5_2GiveDtMMR` |  |
| Clinical answers | Page 5, MMR, row 2: expiry date | `p5_2ExpDtMMR` |  |
| Clinical answers | Page 5, MMR, row 2: injection | `p5_2InjeMMR` |  |
| Clinical answers | Page 5, MMR, row 2: lot number | `p5_2LotNMMR` |  |
| Clinical answers | Page 5, MMR, row 2: initials | `p5_2InitialMMR` |  |
| Clinical answers | Page 5, MMR, row 2: comments | `p5_2CommentsMMR` |  |
| Clinical answers | Page 5, Varicella, row 2: date given | `p5_2GiveDtVaricella` |  |
| Clinical answers | Page 5, Varicella, row 2: expiry date | `p5_2ExpDtVaricella` |  |
| Clinical answers | Page 5, Varicella, row 2: injection | `p5_2InjeVaricella` |  |
| Clinical answers | Page 5, Varicella, row 2: lot number | `p5_2LotNVaricella` |  |
| Clinical answers | Page 5, Varicella, row 2: initials | `p5_2InitialVaricella` |  |
| Clinical answers | Page 5, Varicella, row 2: comments | `p5_2CommentsVaricella` |  |
| Clinical answers | Page 5, Influenza, row 2: NACI | `p5_2NaciInfluenza` |  |
| Clinical answers | Page 5, Influenza, row 2: date given | `p5_2GiveDtInfluenza` |  |
| Clinical answers | Page 5, Influenza, row 2: expiry date | `p5_2ExpDtInfluenza` |  |
| Clinical answers | Page 5, Influenza, row 2: injection | `p5_2InjeInfluenza` |  |
| Clinical answers | Page 5, Influenza, row 2: lot number | `p5_2LotNInfluenza` |  |
| Clinical answers | Page 5, Influenza, row 2: initials | `p5_2InitialInfluenza` |  |
| Clinical answers | Page 5, Influenza, row 2: comments | `p5_2CommentsInfluenza` |  |
| Clinical answers | Page 5, Hpv, row 2: date given | `p5_2GiveDtHpv` |  |
| Clinical answers | Page 5, Hpv, row 2: expiry date | `p5_2ExpDtHpv` |  |
| Clinical answers | Page 5, HPV, row 2: injection | `p5_2InjeHPV` |  |
| Clinical answers | Page 5, HPV, row 2: lot number | `p5_2LotNHPV` |  |
| Clinical answers | Page 5, HPV, row 2: initials | `p5_2InitialHPV` |  |
| Clinical answers | Page 5, HPV, row 2: comments | `p5_2CommentsHPV` |  |
| Clinical answers | Page 5, Rota, row 3: date given | `p5_3GiveDtRota` |  |
| Clinical answers | Page 5, Rota, row 3: expiry date | `p5_3ExpDtRota` |  |
| Clinical answers | Page 5, Rota, row 3: injection | `p5_3InjeRota` |  |
| Clinical answers | Page 5, Rota, row 3: lot number | `p5_3LotNRota` |  |
| Clinical answers | Page 5, Rota, row 3: initials | `p5_3InitialRota` |  |
| Clinical answers | Page 5, Rota, row 3: comments | `p5_3CommentsRota` |  |
| Clinical answers | Page 5, Hib, row 3: date given | `p5_3GiveDtHib` |  |
| Clinical answers | Page 5, Hib, row 3: expiry date | `p5_3ExpDtHib` |  |
| Clinical answers | Page 5, Hib, row 3: injection | `p5_3InjeHib` |  |
| Clinical answers | Page 5, Hib, row 3: lot number | `p5_3LotNHib` |  |
| Clinical answers | Page 5, Hib, row 3: initials | `p5_3InitialHib` |  |
| Clinical answers | Page 5, Hib, row 3: comments | `p5_3CommentsHib` |  |
| Clinical answers | Page 5, Pneu, row 3: date given | `p5_3GiveDtPneu` |  |
| Clinical answers | Page 5, Pneu, row 3: expiry date | `p5_3ExpDtPneu` |  |
| Clinical answers | Page 5, Pneu, row 3: injection | `p5_3InjePneu` |  |
| Clinical answers | Page 5, Pneu, row 3: lot number | `p5_3LotNPneu` |  |
| Clinical answers | Page 5, Pneu, row 3: initials | `p5_3InitialPneu` |  |
| Clinical answers | Page 5, Pneu, row 3: comments | `p5_3CommentsPneu` |  |
| Clinical answers | Page 5, MenCon, row 3: date given | `p5_3GiveDtMenCon` |  |
| Clinical answers | Page 5, MenCon, row 3: expiry date | `p5_3ExpDtMenCon` |  |
| Clinical answers | Page 5, MenCon, row 3: injection | `p5_3InjeMenCon` |  |
| Clinical answers | Page 5, MenCon, row 3: lot number | `p5_3LotNMenCon` |  |
| Clinical answers | Page 5, MenCon, row 3: initials | `p5_3InitialMenCon` |  |
| Clinical answers | Page 5, MenCon, row 3: comments | `p5_3CommentsMenCon` |  |
| Clinical answers | Page 5, Hepa, row 3: date given | `p5_3GiveDtHepa` |  |
| Clinical answers | Page 5, Hepa, row 3: expiry date | `p5_3ExpDtHepa` |  |
| Clinical answers | Page 5, Hepa, row 3: injection | `p5_3InjeHepa` |  |
| Clinical answers | Page 5, Hepa, row 3: lot number | `p5_3LotNHepa` |  |
| Clinical answers | Page 5, Hepa, row 3: initials | `p5_3InitialHepa` |  |
| Clinical answers | Page 5, Hepa, row 3: comments | `p5_3CommentsHepa` |  |
| Clinical answers | Page 5, Influenza, row 3: NACI | `p5_3NaciInfluenza` |  |
| Clinical answers | Page 5, Influenza, row 3: date given | `p5_3GiveDtInfluenza` |  |
| Clinical answers | Page 5, Influenza, row 3: expiry date | `p5_3ExpDtInfluenza` |  |
| Clinical answers | Page 5, Influenza, row 3: injection | `p5_3InjeInfluenza` |  |
| Clinical answers | Page 5, Influenza, row 3: lot number | `p5_3LotNInfluenza` |  |
| Clinical answers | Page 5, Influenza, row 3: initials | `p5_3InitialInfluenza` |  |
| Clinical answers | Page 5, Influenza, row 3: comments | `p5_3CommentsInfluenza` |  |
| Clinical answers | Page 5, Hpv, row 3: date given | `p5_3GiveDtHpv` |  |
| Clinical answers | Page 5, Hpv, row 3: expiry date | `p5_3ExpDtHpv` |  |
| Clinical answers | Page 5, HPV, row 3: injection | `p5_3InjeHPV` |  |
| Clinical answers | Page 5, HPV, row 3: lot number | `p5_3LotNHPV` |  |
| Clinical answers | Page 5, HPV, row 3: initials | `p5_3InitialHPV` |  |
| Clinical answers | Page 5, HPV, row 3: comments | `p5_3CommentsHPV` |  |
| Clinical answers | Page 5, Hib, row 4: date given | `p5_4GiveDtHib` |  |
| Clinical answers | Page 5, Hib, row 4: expiry date | `p5_4ExpDtHib` |  |
| Clinical answers | Page 5, Hib, row 4: injection | `p5_4InjeHib` |  |
| Clinical answers | Page 5, Hib, row 4: lot number | `p5_4LotNHib` |  |
| Clinical answers | Page 5, Hib, row 4: initials | `p5_4InitialHib` |  |
| Clinical answers | Page 5, Hib, row 4: comments | `p5_4CommentsHib` |  |
| Clinical answers | Page 5, Pneu, row 4: date given | `p5_4GiveDtPneu` |  |
| Clinical answers | Page 5, Pneu, row 4: expiry date | `p5_4ExpDtPneu` |  |
| Clinical answers | Page 5, Pneu, row 4: injection | `p5_4InjePneu` |  |
| Clinical answers | Page 5, Pneu, row 4: lot number | `p5_4LotNPneu` |  |
| Clinical answers | Page 5, Pneu, row 4: initials | `p5_4InitialPneu` |  |
| Clinical answers | Page 5, Pneu, row 4: comments | `p5_4CommentsPneu` |  |
| Details of the record | Archived | `archived` | 0 |
