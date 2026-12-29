# Rourke Baby Record: what is different from the original page

Written by `tools/notes.py`. The numbers are those of the review ledger of CARLOS (`docs/native-forms/corrections-for-review.md`), where the sources stand.

## Corrections

| Number | Kind | Correction | Records saved before | Tested in |
|---|---|---|---|---|
| RCOR-02 | calculation | Show completed calendar days, weeks, months or years between birth date and today, on all four guides of 2009 and 2017, with the same function as 2020. | Not affected. The box is not saved. | `guides.test.js` |
| RCOR-03 | validation | Put p1_hepatitisVaccine1mOk and p1_hepatitisVaccine1mNo in one group for new answers. A saved row with both set must show both and must not change on opening or on saving another answer. | Not changed. An old record with both marks shows both, for a clinician to settle. | `guides.test.js` |
| RCOR-06 | storage | Show stored text in every one-line box with all characters. The same correction as COR-43 in the general table. | Not changed. Text that is still in the record becomes visible again. | `corrections.test.js` |
| RCOR-07 | print | Print a cross at 128,516 for p1_fontanelles1wNo, as at two weeks and one month. | Not changed. A new print of an old visit shows the cross. | `papers.test.js` |
| RCOR-08 | print | Print of c_birthWeight and c_dischargeWeight on every page that has them. Plain number below 100: “<number> kg”, and cover the paper's “g”. Plain number of 100 or more, or text with its own unit: the text as stored, cover the “g”, and note on the continuation page “entered in a box marked kg”. Never convert. | Not changed. New prints of old visits show the right unit. | `papers.test.js` |
| RCOR-09 | print | Print c_riskFactors at 125,68 on guides II and III (“Family history:”) and at 124,65 on guide IV (“Risk factors/Family history:”). An older c_famHistory text follows in the same box. Guide I is right. Do not move or join stored values. | Not changed. A new print of an old visit shows the text under its own heading. | `papers.test.js` |
| RCOR-10 | caption | Captions of the item at 6 months (all four editions) and at 9 and 18 months (2006, 2009) as on the paper. In 2009 at 6 months the second line of the caption already has the paper's text; only the first line “Breastfeeding (exclusive)*” is removed. The vitamin D line below the caption stays everywhere. One week to four months keep “(exclusive)”; 12 and 15 months already have a caption without it. Beside an answer that was saved before the correction, on the screen and where the print shows the item in words: “answered as: Breastfeeding (exclusive)”. Stored values and marks stay. If the remark cannot be built, do not make this correction and report it. | Not changed. An answer saved before the correction carries the remark “answered as: Breastfeeding (exclusive)”. | `guides.test.js` |
| RCOR-11 | caption | Caption of p3_shufflesOk, p3_shufflesOkConcerns and p3_shufflesNotDiscussed: “Crawls or ‘bum’ shuffles”. The 15-month item p3_crawlsStairs stays. Remark beside an answer saved before the correction, on the screen and where the print shows the item in words. Print place stays 284,477. If the remark cannot be built, do not make this correction and report it. | Not changed. An answer saved before the correction carries the remark “answered as: Crawls up a few stairs/steps”. | `guides.test.js` |
| RCOR-13 | caption | Visible words only: “Corneal light reflex …”. | Not changed. | `corrections.test.js`, `guides.test.js` |
| RCOR-15 | print | Add the words when a mark is printed for: 2009 p4_eyes24m (2 to 3 years) and p4_eyes48m (4 to 5 years), printed question “Eyes (red reflex)/Visual acuity*”, words “answered as: Eyes (red reflex)”; 2009 p2_corneal6m (6 months), printed question “Corneal light reflex/Cover-uncover test & inquiry**”, words “answered as: Corneal light reflex”; 2006 p3_corneal12m (12 months) and p4_corneal24m (2 to 3 years), printed question “Corneal light reflex/Cover-uncover test & inquiry”, words “answered as: Corneal light reflex”. Placing as in the row for Rourke 2020 above: beside the mark if it fits, otherwise † and the continuation page. No mark: no words. No other age and no other edition: there the screen and the paper agree. Marks, places and stored values do not change. This holds for every visit that was answered under the old question, so also for new visits until RQ-02 is decided. | Not changed. A new print of an old visit shows the words. Printed copies already sent can be read as if both tests were done. | `papers.test.js` |
| RCOR-17 | behaviour | A box takes only as many characters as its column holds, or the page says that the text does not fit; nothing is cut without a word | Not changed. | `corrections.test.js` |
| RCOR-20 | prefill | Mark male only when the chart says M and female only when it says F. Otherwise show a dash and mark nothing. A saved mark is not changed. | Not changed. A saved mark stays. | `corrections.test.js` |
| RCOR-22 | translation | Correct translated labels and units against the English messages in this edition. | Stored values stay unchanged. Review earlier answers against the wording shown when recorded. | `translations.test.js` |

Every paper copy also carries the confidentiality statement and page numbers (COR-94). CARLOS writes them, not this package.

## Kept without a place on a page

Shown below the form when something is recorded there.

| Group | Answer | Column | Default of the column |
|---|---|---|---|
| Clinical answers | Family history | `c_famHistory` | |
| Details of the record | Page of the last visit | `c_lastVisited` |  |
| Clinical answers | Reaches: OK | `p3_reachesOk` | 0 |
| Clinical answers | Reaches: no | `p3_reachesNo` | 0 |
| Clinical answers | No bottles in bed, no juice or water, 6 months: no | `p2_liquids6mNo` | 0 |
| Clinical answers | Stool pattern & urine output, 1 week, no (earlier table) | `p1_stoolUrine1wNo` | 0 |
| Clinical answers | Stool pattern & urine output, 2 weeks, no (earlier table) | `p1_stoolUrine2wNo` | 0 |
| Clinical answers | Stool pattern & urine output, 1 month, no (earlier table) | `p1_stoolUrine1mNo` | 0 |
| Clinical answers | Car seat, page 1, no (earlier table) | `p1_carSeatNo` | 0 |
| Clinical answers | Sleep position/bed sharing/room sharing, no (earlier table) | `p1_sleepPosNo` | 0 |
| Clinical answers | Crib safety, no (earlier table) | `p1_cribSafetyNo` | 0 |
| Clinical answers | Firearm safety/removal, page 1, no (earlier table) | `p1_firearmSafetyNo` | 0 |
| Clinical answers | Carbon monoxide/ Smoke detectors, page 1, no (earlier table) | `p1_smokeSafetyNo` | 0 |
| Clinical answers | Hot water < 49°C, page 1, no (earlier table) | `p1_hotWaterNo` | 0 |
| Clinical answers | Choking/safe toys, page 1, no (earlier table) | `p1_safeToysNo` | 0 |
| Clinical answers | Sleeping/crying, no (earlier table) | `p1_sleepCryNo` | 0 |
| Clinical answers | Soothability/responsiveness, page 1, no (earlier table) | `p1_soothabilityNo` | 0 |
| Clinical answers | Assess home visit need, no (earlier table) | `p1_homeVisitNo` | 0 |
| Clinical answers | Parenting/bonding, page 1, no (earlier table) | `p1_bondingNo` | 0 |
| Clinical answers | Parental fatigue/postpartum depression, page 1, no (earlier table) | `p1_pFatigueNo` | 0 |
| Clinical answers | Family conflict/stress, page 1, no (earlier table) | `p1_famConflictNo` | 0 |
| Clinical answers | Siblings, page 1, no (earlier table) | `p1_siblingsNo` | 0 |
| Clinical answers | Second hand smoke, page 1, no (earlier table) | `p1_2ndSmokeNo` | 0 |
| Clinical answers | Inquiry on complimentary/alternative medicine, no (earlier table) | `p1_altMedNo` | 0 |
| Clinical answers | Counsel on pacifier use, no (earlier table) | `p1_pacifierNo` | 0 |
| Clinical answers | Fever advice / thermometers, page 1, no (earlier table) | `p1_feverNo` | 0 |
| Clinical answers | No OTC cough/cold medn, page 1, no (earlier table) | `p1_noCoughMedNo` | 0 |
| Clinical answers | Temperature control and overdressing, page 1, no (earlier table) | `p1_tmpControlNo` | 0 |
| Clinical answers | Sun exposure/sunscreens/insect repellent, page 1, no (earlier table) | `p1_sunExposureNo` | 0 |
| Clinical answers | PKU and thyroid, 1 week: ticked (earlier table) | `p1_pkuThyroid1w` | 0 |
| Clinical answers | Hemoglobinopathy, 1 week: ticked (earlier table) | `p1_hemoScreen1w` | 0 |
| Clinical answers | Hepatitis B vaccine, 1 week: ticked (earlier table) | `p1_hepatitisVaccine1w` | 0 |
| Clinical answers | Hepatitis B vaccine, 1 month: ticked (earlier table) | `p1_hepatitisVaccine1m` | 0 |
| Clinical answers | No bottles in bed, 6 months, no (earlier table) | `p2_bottle6mNo` | 0 |
| Clinical answers | Iron containing foods, 6 months, no (earlier table) | `p2_iron6mNo` | 0 |
| Clinical answers | Fruits and vegetables to follow, 6 months, no (earlier table) | `p2_vegFruit6mNo` | 0 |
| Clinical answers | No egg white, nuts, or honey, 6 months, no (earlier table) | `p2_egg6mNo` | 0 |
| Clinical answers | Choking/safe food, 6 months, no (earlier table) | `p2_choking6mNo` | 0 |
| Clinical answers | Car seat, page 2, no (earlier table) | `p2_carSeatNo` | 0 |
| Clinical answers | Sleep position/bed sharing/co-sleeping/crib safety, no (earlier table) | `p2_sleepPosNo` | 0 |
| Clinical answers | Poisons*:PCC#, page 2, no (earlier table) | `p2_poisonsNo` | 0 |
| Clinical answers | Firearm safety/removal, page 2, no (earlier table) | `p2_firearmSafetyNo` | 0 |
| Clinical answers | Electric plugs/cords, page 2, no (earlier table) | `p2_electricNo` | 0 |
| Clinical answers | Carbon monoxide/ Smoke detectors, page 2, no (earlier table) | `p2_smokeSafetyNo` | 0 |
| Clinical answers | Hot water <49oC/bath safety, no (earlier table) | `p2_hotWaterNo` | 0 |
| Clinical answers | Falls (stairs, walkers, change table), no (earlier table) | `p2_fallsNo` | 0 |
| Clinical answers | Choking/safe toys, page 2, no (earlier table) | `p2_safeToysNo` | 0 |
| Clinical answers | Sleeping/crying/ Night waking, page 2, no (earlier table) | `p2_sleepCryNo` | 0 |
| Clinical answers | Soothability/responsiveness, page 2, no (earlier table) | `p2_soothabilityNo` | 0 |
| Clinical answers | High risk infants/assess home visit need, no (earlier table) | `p2_homeVisitNo` | 0 |
| Clinical answers | Parenting/bonding, page 2, no (earlier table) | `p2_bondingNo` | 0 |
| Clinical answers | Parental fatigue/postpartum depression, page 2, no (earlier table) | `p2_pFatigueNo` | 0 |
| Clinical answers | Family conflict/stress, page 2, no (earlier table) | `p2_famConflictNo` | 0 |
| Clinical answers | Siblings, page 2, no (earlier table) | `p2_siblingsNo` | 0 |
| Clinical answers | Child care**/return to work, no (earlier table) | `p2_childCareNo` | 0 |
| Clinical answers | Second hand smoke, page 2, no (earlier table) | `p2_2ndSmokeNo` | 0 |
| Clinical answers | Teething/ Dental cleaning/Flouride, no (earlier table) | `p2_teethingNo` | 0 |
| Clinical answers | OTC/complementary/alternative medicine, no (earlier table) | `p2_altMedNo` | 0 |
| Clinical answers | Pacifier use, page 2, no (earlier table) | `p2_pacifierNo` | 0 |
| Clinical answers | Temperature control and overdressing, page 2, no (earlier table) | `p2_tmpControlNo` | 0 |
| Clinical answers | Fever advice / thermometers, page 2, no (earlier table) | `p2_feverNo` | 0 |
| Clinical answers | Sun exposure/sunscreens/insect repellent, page 2, no (earlier table) | `p2_sunExposureNo` | 0 |
| Clinical answers | Pesticide exposure, page 2, no (earlier table) | `p2_pesticidesNo` | 0 |
| Clinical answers | Encourage reading, page 2, no (earlier table) | `p2_readingNo` | 0 |
| Clinical answers | No OTC cough/cold medn, page 2, no (earlier table) | `p2_noCoughMedNo` | 0 |
| Clinical answers | Follows movement with eyes, no (earlier table) | `p2_eyesNo` | 0 |
| Clinical answers | Coos - throaty, gurgling sounds, no (earlier table) | `p2_coosNo` | 0 |
| Clinical answers | Responds to people with excitement (leg movement/panting/vocalizing), no (earlier table) | `p2_respondsNo` | 0 |
| Clinical answers | Lifts head up while lying on tummy, no (earlier table) | `p2_headUpTummyNo` | 0 |
| Clinical answers | Cuddled, no (earlier table) | `p2_cuddledNo` | 0 |
| Clinical answers | Sequences 2 or more sucks before swallowing/breathing, no (earlier table) | `p2_2sucksNo` | 0 |
| Clinical answers | Smiles responsively, no (earlier table) | `p2_smilesNo` | 0 |
| Clinical answers | No parent/caregiver concerns, 2 months, no (earlier table) | `p2_noParentsConcerns2mNo` | 0 |
| Clinical answers | Turns head toward sounds, no (earlier table) | `p2_turnsHeadNo` | 0 |
| Clinical answers | Laughs/smiles responsively, no (earlier table) | `p2_laughsNo` | 0 |
| Clinical answers | Holds head steady when supported at the chest or waist in a sitting position, no (earlier table) | `p2_headSteadyNo` | 0 |
| Clinical answers | Holds an object briefly when placed in hand, no (earlier table) | `p2_holdsObjNo` | 0 |
| Clinical answers | No parent/caregiver concerns, 4 months, no (earlier table) | `p2_noParentsConcerns4mNo` | 0 |
| Clinical answers | Follows a moving toy or person with eye, no (earlier table) | `p2_movingObjNo` | 0 |
| Clinical answers | Vocalizes pleasure and displeasure, no (earlier table) | `p2_vocalizesNo` | 0 |
| Clinical answers | Makes sounds while you talk to him/her, no (earlier table) | `p2_makesSoundNo` | 0 |
| Clinical answers | Rolls from back to side, no (earlier table) | `p2_rollsNo` | 0 |
| Clinical answers | Sits with support (e.g. pillows), no (earlier table) | `p2_sitsNo` | 0 |
| Clinical answers | Reaches/grasps objects, no (earlier table) | `p2_reachesGraspsNo` | 0 |
| Clinical answers | No parent/caregiver concerns, 6 months, no (earlier table) | `p2_noParentsConcerns6mNo` | 0 |
| Clinical answers | Fontanelles, 2 months, no (earlier table) | `p2_fontanelles2mNo` | 0 |
| Clinical answers | Eyes (red reflex), 2 months, no (earlier table) | `p2_eyes2mNo` | 0 |
| Clinical answers | Corneal light reflex, 2 months, no (earlier table) | `p2_corneal2mNo` | 0 |
| Clinical answers | Hearing inquiry/screening, 2 months, no (earlier table) | `p2_hearing2mNo` | 0 |
| Clinical answers | Heart, 2 months, no (earlier table) | `p2_heart2mNo` | 0 |
| Clinical answers | Hips, 2 months, no (earlier table) | `p2_hips2mNo` | 0 |
| Clinical answers | Muscle tone, 2 months, no (earlier table) | `p2_muscleTone2mNo` | 0 |
| Clinical answers | Fontanelles, 4 months, no (earlier table) | `p2_fontanelles4mNo` | 0 |
| Clinical answers | Eyes (red reflex), 4 months, no (earlier table) | `p2_eyes4mNo` | 0 |
| Clinical answers | Corneal light reflex, 4 months, no (earlier table) | `p2_corneal4mNo` | 0 |
| Clinical answers | Hearing inquiry/screening, 4 months, no (earlier table) | `p2_hearing4mNo` | 0 |
| Clinical answers | Hips, 4 months, no (earlier table) | `p2_hips4mNo` | 0 |
| Clinical answers | Muscle tone, 4 months, no (earlier table) | `p2_muscleTone4mNo` | 0 |
| Clinical answers | Fontanelles, 6 months, no (earlier table) | `p2_fontanelles6mNo` | 0 |
| Clinical answers | Eyes (red reflex), 6 months, no (earlier table) | `p2_eyes6mNo` | 0 |
| Clinical answers | Corneal light reflex, 6 months, no (earlier table) | `p2_corneal6mNo` | 0 |
| Clinical answers | Hearing inquiry/screening, 6 months, no (earlier table) | `p2_hearing6mNo` | 0 |
| Clinical answers | Hips, 6 months, no (earlier table) | `p2_hips6mNo` | 0 |
| Clinical answers | Muscle tone, 6 months, no (earlier table) | `p2_muscleTone6mNo` | 0 |
| Clinical answers | Risk factors for TB, 6 months: ticked (earlier table) | `p2_tb6m` | 0 |
| Clinical answers | Hepatitis B vaccine, 6 months: ticked (earlier table) | `p2_hepatitisVaccine6m` | 0 |
| Clinical answers | No bottles in bed, 9 months, no (earlier table) | `p3_bottle9mNo` | 0 |
| Clinical answers | Avoid sweetened liquids, 9 months, no (earlier table) | `p3_liquids9mNo` | 0 |
| Clinical answers | Cereal, meat/alternatives, fruits, vegetables, 9 months, no (earlier table) | `p3_cereal9mNo` | 0 |
| Clinical answers | 1rst introduction cow's milk products, 9 months, no (earlier table) | `p3_introCowMilk9mNo` | 0 |
| Clinical answers | No egg white, nuts, or honey, 9 months, no (earlier table) | `p3_egg9mNo` | 0 |
| Clinical answers | Choking/safe food, 9 months, no (earlier table) | `p3_choking9mNo` | 0 |
| Clinical answers | Encourage standard cup instead of bottle, 12 months, no (earlier table) | `p3_cup12mNo` | 0 |
| Clinical answers | Appetite reduced, 12 months, no (earlier table) | `p3_appetite12mNo` | 0 |
| Clinical answers | Choking/safe food, 12 months, no (earlier table) | `p3_choking12mNo` | 0 |
| Clinical answers | Choking/safe food, 15 months, no (earlier table) | `p3_choking15mNo` | 0 |
| Clinical answers | Encourage standard cup instead of bottle, 15 months, no (earlier table) | `p3_cup15mNo` | 0 |
| Clinical answers | Car seat (infant), no (earlier table) | `p3_carSeatNo` | 0 |
| Clinical answers | Poisons*:PCC#, page 3, no (earlier table) | `p3_poisonsNo` | 0 |
| Clinical answers | Firearm safety/removal, page 3, no (earlier table) | `p3_firearmSafetyNo` | 0 |
| Clinical answers | Carbon monoxide/ Smoke detectors, page 3, no (earlier table) | `p3_smokeSafetyNo` | 0 |
| Clinical answers | Hot water < 49°C, page 3, no (earlier table) | `p3_hotWaterNo` | 0 |
| Clinical answers | Electric plugs/cords, page 3, no (earlier table) | `p3_electricNo` | 0 |
| Clinical answers | Falls/stairs/walkers, no (earlier table) | `p3_fallsNo` | 0 |
| Clinical answers | Choking/safe toys, page 3, no (earlier table) | `p3_safeToysNo` | 0 |
| Clinical answers | Sleeping/crying/ Night waking, page 3, no (earlier table) | `p3_sleepCryNo` | 0 |
| Clinical answers | Soothability/responsiveness, page 3, no (earlier table) | `p3_soothabilityNo` | 0 |
| Clinical answers | High risk children/assess home visit need, no (earlier table) | `p3_homeVisitNo` | 0 |
| Clinical answers | Parenting, no (earlier table) | `p3_parentingNo` | 0 |
| Clinical answers | Parental fatigue/depression, no (earlier table) | `p3_pFatigueNo` | 0 |
| Clinical answers | Family conflict/stress, page 3, no (earlier table) | `p3_famConflictNo` | 0 |
| Clinical answers | Siblings, page 3, no (earlier table) | `p3_siblingsNo` | 0 |
| Clinical answers | Child care/return to work, no (earlier table) | `p3_childCareNo` | 0 |
| Clinical answers | Second hand smoke, page 3, no (earlier table) | `p3_2ndSmokeNo` | 0 |
| Clinical answers | Teething/ Dental cleaning / Flouride / Dentist, no (earlier table) | `p3_teethingNo` | 0 |
| Clinical answers | Complimentary/alternative medicine, page 3, no (earlier table) | `p3_altMedNo` | 0 |
| Clinical answers | Pacifier use, page 3, no (earlier table) | `p3_pacifierNo` | 0 |
| Clinical answers | Fever advice / thermometers, page 3, no (earlier table) | `p3_feverNo` | 0 |
| Clinical answers | No OTC cough/cold medn, page 3, no (earlier table) | `p3_coughMedNo` | 0 |
| Clinical answers | Active healthy living/screen time, page 3, no (earlier table) | `p3_activeNo` | 0 |
| Clinical answers | Encourage reading, page 3, no (earlier table) | `p3_readingNo` | 0 |
| Clinical answers | Footwear, no (earlier table) | `p3_footwearNo` | 0 |
| Clinical answers | Sun exposure/sunscreens/insect repellent, page 3, no (earlier table) | `p3_sunExposureNo` | 0 |
| Clinical answers | Check serum lead if at risk, no (earlier table) | `p3_checkSerumNo` | 0 |
| Clinical answers | Pesticide exposure, page 3, no (earlier table) | `p3_pesticidesNo` | 0 |
| Clinical answers | Looks for an object seen hidden, no (earlier table) | `p3_hiddenToyNo` | 0 |
| Clinical answers | Babbles a series of different sounds (eg. baba, duhduh), no (earlier table) | `p3_soundsNo` | 0 |
| Clinical answers | Responds differently to different people, no (earlier table) | `p3_responds2peopleNo` | 0 |
| Clinical answers | Makes sounds/gestures to get attention or help, no (earlier table) | `p3_makeSoundsNo` | 0 |
| Clinical answers | Sits without support, no (earlier table) | `p3_sitsNo` | 0 |
| Clinical answers | Stands with support when helped into standing position, no (earlier table) | `p3_standsNo` | 0 |
| Clinical answers | Opposes thumb and fingers when grasps objects, no (earlier table) | `p3_thumbNo` | 0 |
| Clinical answers | Plays social games with you (eg. nose touching, peek-a-boo), no (earlier table) | `p3_playGamesNo` | 0 |
| Clinical answers | Cries or shouts for attention, 9 months, no (earlier table) | `p3_attention9mNo` | 0 |
| Clinical answers | No parent/caregiver concerns, 9 months, no (earlier table) | `p3_noParentsConcerns9mNo` | 0 |
| Clinical answers | Responds to own name, no (earlier table) | `p3_respondsNo` | 0 |
| Clinical answers | Understands simple requests, eg. Where is the ball?, no (earlier table) | `p3_simpleRequestsNo` | 0 |
| Clinical answers | Makes at least 1 consonant/vowel combination, no (earlier table) | `p3_consonantNo` | 0 |
| Clinical answers | Says 3 or more words (do not have to be clear), no (earlier table) | `p3_says3wordsNo` | 0 |
| Clinical answers | Crawls or ‘bum’ shuffles, no (earlier table) | `p3_shufflesNo` | 0 |
| Clinical answers | Pulls to stand/walks holding on, no (earlier table) | `p3_pull2standNo` | 0 |
| Clinical answers | Shows distress when separated from parent/caregiver, no (earlier table) | `p3_showDistressNo` | 0 |
| Clinical answers | Follows your gaze to jointly reference an object, no (earlier table) | `p3_followGazeNo` | 0 |
| Clinical answers | No parent/caregiver concerns, 12 months, no (earlier table) | `p3_noParentsConcerns12mNo` | 0 |
| Clinical answers | Says 5 or more words (words do not have to be clear), no (earlier table) | `p3_says5wordsNo` | 0 |
| Clinical answers | Picks up and eats finger foods, no (earlier table) | `p3_fingerFoodsNo` | 0 |
| Clinical answers | Walks sideways holding onto furniture, no (earlier table) | `p3_walksSidewaysNo` | 0 |
| Clinical answers | Shows fear of strange people/places, no (earlier table) | `p3_showsFearStrangersNo` | 0 |
| Clinical answers | Crawls up stairs/steps, no (earlier table) | `p3_crawlsStairsNo` | 0 |
| Clinical answers | Tries to squat to pick up toys from the floor, no (earlier table) | `p3_squatsNo` | 0 |
| Clinical answers | No parent/caregiver concerns, 15 months, no (earlier table) | `p3_noParentsConcerns15mNo` | 0 |
| Clinical answers | Fontanelles, 9 months, no (earlier table) | `p3_fontanelles9mNo` | 0 |
| Clinical answers | Eyes (red reflex), 9 months, no (earlier table) | `p3_eyes9mNo` | 0 |
| Clinical answers | Corneal, 9 months, no (earlier table) | `p3_corneal9mNo` | 0 |
| Clinical answers | Hearing inquiry/screening, 9 months, no (earlier table) | `p3_hearing9mNo` | 0 |
| Clinical answers | Hips, 9 months, no (earlier table) | `p3_hips9mNo` | 0 |
| Clinical answers | Fontanelles, 12 months, no (earlier table) | `p3_fontanelles12mNo` | 0 |
| Clinical answers | Eyes (red reflex), 12 months, no (earlier table) | `p3_eyes12mNo` | 0 |
| Clinical answers | Corneal, 12 months, no (earlier table) | `p3_corneal12mNo` | 0 |
| Clinical answers | Hearing inquiry/screening, 12 months, no (earlier table) | `p3_hearing12mNo` | 0 |
| Clinical answers | Tonsil size/Teeth, 12 months, no (earlier table) | `p3_tonsil12mNo` | 0 |
| Clinical answers | Hips, 12 months, no (earlier table) | `p3_hips12mNo` | 0 |
| Clinical answers | Fontanelles, 15 months, no (earlier table) | `p3_fontanelles15mNo` | 0 |
| Clinical answers | Eyes (red reflex), 15 months, no (earlier table) | `p3_eyes15mNo` | 0 |
| Clinical answers | Corneal, 15 months, no (earlier table) | `p3_corneal15mNo` | 0 |
| Clinical answers | Hearing inquiry/screening, 15 months, no (earlier table) | `p3_hearing15mNo` | 0 |
| Clinical answers | Tonsil size/Teeth, 15 months, no (earlier table) | `p3_tonsil15mNo` | 0 |
| Clinical answers | Hips, 15 months, no (earlier table) | `p3_hips15mNo` | 0 |
| Clinical answers | Anti-HBs and HBsAg, 9 months: ticked (earlier table) | `p3_antiHB9m` | 0 |
| Clinical answers | Hemoglobin, 9 months: ticked (earlier table) | `p3_hemoglobin9m` | 0 |
| Clinical answers | Hemoglobin, 12 months: ticked (earlier table) | `p3_hemoglobin12m` | 0 |
| Clinical answers | No bottles, 18 months, no (earlier table) | `p4_bottle18mNo` | 0 |
| Clinical answers | Gradual transition to lower fat diet, 24 months, no (earlier table) | `p4_lowerfatdiet24mNo` | 0 |
| Clinical answers | Car seat (child), 18 months, no (earlier table) | `p4_carSeat18mNo` | 0 |
| Clinical answers | Bath safety, no (earlier table) | `p4_bathSafetyNo` | 0 |
| Clinical answers | Choking/safe toys, page 4, no (earlier table) | `p4_safeToysNo` | 0 |
| Clinical answers | Parent/child interaction, 18 months, no (earlier table) | `p4_parentChild18mNo` | 0 |
| Clinical answers | Discipline/Parenting skills programs, 18 months, no (earlier table) | `p4_discipline18mNo` | 0 |
| Clinical answers | Parental fatigue/stress/depression, 18 months, no (earlier table) | `p4_pFatigue18mNo` | 0 |
| Clinical answers | High-risk children, 18 months, no (earlier table) | `p4_highRisk18mNo` | 0 |
| Clinical answers | Socializing/peer play opportunities, 18 months, no (earlier table) | `p4_socializing18mNo` | 0 |
| Clinical answers | Wean from pacifier, 18 months, no (earlier table) | `p4_weanPacifier18mNo` | 0 |
| Clinical answers | Dental care/Dentist, no (earlier table) | `p4_dentalCareNo` | 0 |
| Clinical answers | Toilet learning, 18 months, no (earlier table) | `p4_toiletLearning18mNo` | 0 |
| Clinical answers | Encourage reading, 18 months, no (earlier table) | `p4_encourageReading18mNo` | 0 |
| Clinical answers | Car seat (child/booster), 24 months, no (earlier table) | `p4_carSeat24mNo` | 0 |
| Clinical answers | Bike Helmets, no (earlier table) | `p4_bikeHelmetsNo` | 0 |
| Clinical answers | Firearm safety/removal, page 4, no (earlier table) | `p4_firearmSafetyNo` | 0 |
| Clinical answers | Carbon monoxide/ Smoke detectors, page 4, no (earlier table) | `p4_smokeSafetyNo` | 0 |
| Clinical answers | Matches, no (earlier table) | `p4_matchesNo` | 0 |
| Clinical answers | Water Safety, no (earlier table) | `p4_waterSafetyNo` | 0 |
| Clinical answers | Parent/child interaction, 24 months, no (earlier table) | `p4_parentChild24mNo` | 0 |
| Clinical answers | Discipline/Parenting skills programs, 24 months, no (earlier table) | `p4_discipline24mNo` | 0 |
| Clinical answers | High-risk children, 24 months, no (earlier table) | `p4_highRisk24mNo` | 0 |
| Clinical answers | Parental fatigue/depression, 24 months, no (earlier table) | `p4_pFatigue24mNo` | 0 |
| Clinical answers | Family conflict/stress, page 4, no (earlier table) | `p4_famConflictNo` | 0 |
| Clinical answers | Siblings, page 4, no (earlier table) | `p4_siblingsNo` | 0 |
| Clinical answers | Second hand smoke, page 4, no (earlier table) | `p4_2ndSmokeNo` | 0 |
| Clinical answers | Dental cleaning/fluoride/Dentist, no (earlier table) | `p4_dentalCleaningNo` | 0 |
| Clinical answers | Complimentary/alternative medicine, page 4, no (earlier table) | `p4_altMedNo` | 0 |
| Clinical answers | Toilet learning, 24 months, no (earlier table) | `p4_toiletLearning24mNo` | 0 |
| Clinical answers | Active healthy living/screen time, page 4, no (earlier table) | `p4_activeNo` | 0 |
| Clinical answers | Socializing opportunities, 24 months, no (earlier table) | `p4_socializing24mNo` | 0 |
| Clinical answers | Encourage reading, page 4, no (earlier table) | `p4_readingNo` | 0 |
| Clinical answers | No OTC cough/cold medn, 24 months, no (earlier table) | `p4_noCough24mNo` | 0 |
| Clinical answers | No pacifiers, 24 months, no (earlier table) | `p4_noPacifier24mNo` | 0 |
| Clinical answers | Asses day care/preschool needs/school readiness, no (earlier table) | `p4_dayCareNo` | 0 |
| Clinical answers | Sun exposure/sunscreens/insect repellent, page 4, no (earlier table) | `p4_sunExposureNo` | 0 |
| Clinical answers | Pesticide exposure, page 4, no (earlier table) | `p4_pesticidesNo` | 0 |
| Clinical answers | Serum lead if at risk, no (earlier table) | `p4_checkSerumNo` | 0 |
| Clinical answers | Child's behaviour is usually manageable, no (earlier table) | `p4_manageableNo` | 0 |
| Clinical answers | Interested in other children, no (earlier table) | `p4_otherChildrenNo` | 0 |
| Clinical answers | Usually easy to soothe, no (earlier table) | `p4_soothabilityNo` | 0 |
| Clinical answers | Comes for comfort when distressed, no (earlier table) | `p4_comfortNo` | 0 |
| Clinical answers | Points to several different body parts, no (earlier table) | `p4_pointsNo` | 0 |
| Clinical answers | Tries to get your attention to show you something, no (earlier table) | `p4_getAttnNo` | 0 |
| Clinical answers | Points to what he/she wants, no (earlier table) | `p4_points2wantNo` | 0 |
| Clinical answers | Looks for toy when asked or pointed in direction, no (earlier table) | `p4_looks4toyNo` | 0 |
| Clinical answers | Turns/responds when name is called, no (earlier table) | `p4_recsNameNo` | 0 |
| Clinical answers | Imitates speech sounds and gestures, no (earlier table) | `p4_initSpeechNo` | 0 |
| Clinical answers | Says 20 or more words (words do not have to be clear), no (earlier table) | `p4_says20wordsNo` | 0 |
| Clinical answers | Produces 4 consonants, e.g. B D G H N W, no (earlier table) | `p4_4consonantsNo` | 0 |
| Clinical answers | Walks alone, no (earlier table) | `p4_walksbackNo` | 0 |
| Clinical answers | Feeds self with spoon with little spilling, no (earlier table) | `p4_feedsSelfNo` | 0 |
| Clinical answers | Removes hat/socks without help, no (earlier table) | `p4_removesHatNo` | 0 |
| Clinical answers | No parent/caregiver concerns, 18 months, no (earlier table) | `p4_noParentsConcerns18mNo` | 0 |
| Clinical answers | 2w Sentence, no (earlier table) | `p4_2wSentenceNo` | 0 |
| Clinical answers | Understands 1 and 2 step directions, no (earlier table) | `p4_one2stepdirectionsNo` | 0 |
| Clinical answers | Walks backward 2 steps without support, no (earlier table) | `p4_walksbackwardNo` | 0 |
| Clinical answers | Tries to run, no (earlier table) | `p4_runsNo` | 0 |
| Clinical answers | Puts objects into small container, no (earlier table) | `p4_smallContainerNo` | 0 |
| Clinical answers | Uses toys for pretend play (eg. give doll a drink), no (earlier table) | `p4_pretendsPlayNo` | 0 |
| Clinical answers | Continues to develop new skills, no (earlier table) | `p4_newSkillsNo` | 0 |
| Clinical answers | No parent/caregiver concerns, 24 months, no (earlier table) | `p4_noParentsConcerns24mNo` | 0 |
| Clinical answers | Understands 3-part directions, no (earlier table) | `p4_3directionsNo` | 0 |
| Clinical answers | Asks and answers lots of questions (eg." What are you doing?"), no (earlier table) | `p4_asksQuestionsNo` | 0 |
| Clinical answers | Walks up/down stairs alternating feet, no (earlier table) | `p4_upDownStairsNo` | 0 |
| Clinical answers | Undoes buttons and zippers, no (earlier table) | `p4_undoesZippersNo` | 0 |
| Clinical answers | Tries to comfort someone who is upset, no (earlier table) | `p4_tries2comfortNo` | 0 |
| Clinical answers | No parent/caregiver concerns, 48 months, no (earlier table) | `p4_noParentsConcerns48mNo` | 0 |
| Clinical answers | Understands 2 and 3 step directions (eg. “Pick up your hat and shoes and put them in the …, no (earlier table) | `p4_2directionsNo` | 0 |
| Clinical answers | Uses sentences with 5 or more words, no (earlier table) | `p4_5ormoreWordsNo` | 0 |
| Clinical answers | Walks up stairs using handrail, no (earlier table) | `p4_walksUpStairsNo` | 0 |
| Clinical answers | Twists lids off jars or turns knobs, no (earlier table) | `p4_twistslidsNo` | 0 |
| Clinical answers | Turns pages one at a time, no (earlier table) | `p4_turnsPagesNo` | 0 |
| Clinical answers | Shares some of the time, no (earlier table) | `p4_sharesSometimeNo` | 0 |
| Clinical answers | Plays make-believe games with actions and words (eg. pretending to cook a meal, fix a car), no (earlier table) | `p4_playMakeBelieveNo` | 0 |
| Clinical answers | Listens to music or stories for 5-10 minutes with adults, no (earlier table) | `p4_listenMusikNo` | 0 |
| Clinical answers | No parent/caregiver concerns, 36 months, no (earlier table) | `p4_noParentsConcerns36mNo` | 0 |
| Clinical answers | Counts out loud or on fingers to answer "How many are there?", no (earlier table) | `p4_countsOutloudNo` | 0 |
| Clinical answers | Speaks clearly in adult-like sentences most of the time, no (earlier table) | `p4_speaksClearlyNo` | 0 |
| Clinical answers | Throws and catches a ball, no (earlier table) | `p4_throwsCatchesNo` | 0 |
| Clinical answers | Hops on 1 foot several times, no (earlier table) | `p4_hops1footNo` | 0 |
| Clinical answers | Dresses and undresses with little help, no (earlier table) | `p4_dressesUndressesNo` | 0 |
| Clinical answers | Cooperates with adult requests most of the time, no (earlier table) | `p4_obeysAdultNo` | 0 |
| Clinical answers | Retells the sequence of a story, no (earlier table) | `p4_retellsStoryNo` | 0 |
| Clinical answers | Separates easily from parent/caregiver, no (earlier table) | `p4_separatesNo` | 0 |
| Clinical answers | No parent/caregiver concerns, 60 months, no (earlier table) | `p4_noParentsConcerns60mNo` | 0 |
| Clinical answers | Fontanelles closed, no (earlier table) | `p4_fontanellesClosedNo` | 0 |
| Clinical answers | Eyes (red reflex), 18 months, no (earlier table) | `p4_eyes18mNo` | 0 |
| Clinical answers | Corneal light reflex/Cover-uncover test & inquiry, 18 months, no (earlier table) | `p4_corneal18mNo` | 0 |
| Clinical answers | Hearing inquiry, 18 months, no (earlier table) | `p4_hearing18mNo` | 0 |
| Clinical answers | Tonsil size/Teeth, 18 months, no (earlier table) | `p4_tonsil18mNo` | 0 |
| Clinical answers | Blood pressure, 24 months, no (earlier table) | `p4_bloodpressure24mNo` | 0 |
| Clinical answers | Eyes (red reflex), 24 months, no (earlier table) | `p4_eyes24mNo` | 0 |
| Clinical answers | Corneal light reflex/Cover-uncover test & inquiry, 24 months, no (earlier table) | `p4_corneal24mNo` | 0 |
| Clinical answers | Hearing inquiry, 24 months, no (earlier table) | `p4_hearing24mNo` | 0 |
| Clinical answers | Tonsil size/Teeth, 24 months, no (earlier table) | `p4_tonsil24mNo` | 0 |
| Clinical answers | Blood pressure, 48 months, no (earlier table) | `p4_bloodpressure48mNo` | 0 |
| Clinical answers | Eyes (red reflex), 48 months, no (earlier table) | `p4_eyes48mNo` | 0 |
| Clinical answers | Corneal light reflex/Cover-uncover test & inquiry, 48 months, no (earlier table) | `p4_corneal48mNo` | 0 |
| Clinical answers | Hearing inquiry, 48 months, no (earlier table) | `p4_hearing48mNo` | 0 |
| Clinical answers | Tonsil size/Teeth, 48 months, no (earlier table) | `p4_tonsil48mNo` | 0 |
