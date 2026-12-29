/*
 * Copyright (c) 2026 CARLOS Contributors. All Rights Reserved.
 * SPDX-License-Identifier: AGPL-3.0-only
 */
'use strict';
/*
 * Corrections of the paper of the Rourke Baby Record: what stands at which place for an answer. node --test rourke/conversion/tests/papers.test.js
 * The answers are made up (FAKE). FORM_TESTS names the directory of the shared test helpers when they are not in tests/ of the converter.
 */
const assert = require('node:assert/strict');
const path = require('node:path');
const {describe, it} = require('node:test');
const {read, use} = require(path.join(process.env.FORM_TESTS ?? path.join(__dirname, '../../../tests'), 'pressed-form.cjs'));

/** What one sheet has for these answers: [[kind, words or symbol, x, y]] */
async function drawn(year, sheet, saved, typed = {}) {
    const form = await use(`rourke-${year}`, {saved}), {model} = form;
    await form.fill(typed);
    const {marks} = Object.values(read(`rourke-${year}`, 'reports').reports)[0].sheets.find(({id}) => id === sheet);
    return marks.filter(({when}) => !when || model.holds(when, {})).map(({kind, symbol, value, text, x, y}) => [kind, symbol ?? text ?? (value && model.value(value, {})), x, y]).filter(([, words]) => words);
}
const at = (marks, x, y, room = 6) => marks.filter(([, , left, top]) => Math.abs(left - x) <= room && Math.abs(top - y) <= room).map(([kind, words]) => [kind, words]);
const notes = marks => marks.filter(([kind, words]) => kind === 'note' && !/entered in a box/.test(words)).map(([, words]) => words);

describe('paper of the Rourke Baby Record', () => {
    it('counts completed weeks of gestation on calendar dates (RCOR-01)', async () => {
        for (const year of [2017, 2020]) for (const [birth, weeks] of [['2026-09-17', '37 weeks'], ['2026-10-08', '40 weeks'], ['2026-10-09', '40 weeks'], ['2026-10-14', '40 weeks'], ['2025-12-31', undefined]]) {
            const marks = await drawn(year, 'page1', {c_startOfGestation: '2026-01-01', c_birthDate: birth});
            assert.deepEqual(marks.filter(([, words]) => /\d+ weeks/.test(words)).map(([, words]) => words), weeks ? [weeks] : [], `${year} ${birth}`); // G45: no age before the start
        }
    });

    it('has a cross for the fontanelles at one week (RCOR-07)', async () => {
        for (const [answer, expected] of [['No', [['mark', 'cross']]], ['Ok', [['mark', 'check']]], ['NotDiscussed', []]]) {
            const item = ['p1_fontanelles1w' + answer, 'p1_fontanelles1w'].find(name => read('rourke-2009', 'storage').fields[name]);
            assert.deepEqual(at(await drawn(2009, 'page1', {[item]: 'true'}), 128, 516, 1), expected, answer);
        }
    });

    it('prints a weight at birth in kilograms only when it can be one (RCOR-08)', async () => {
        for (const year of [2006, 2009, 2017, 2020]) for (const item of ['c_birthWeight', 'c_dischargeWeight']) {
            // Only the 2017 guide repeats the birth weight on the later sheets.
            const sheets = year === 2017 && item === 'c_birthWeight' ? ['page1', 'page2', 'page3', 'page4'] : ['page1'];
            for (const sheet of sheets) for (const [text, expected] of [['3.4', '3.4 kg'], ['3400', '3400'], ['7 lb 8', '7 lb 8']]) {
                const marks = await drawn(year, sheet, {[item]: text}), words = marks.filter(([kind, said]) => kind === 'text' && String(said).startsWith(text)).map(([, said]) => said);
                assert.deepEqual([...new Set(words)], [expected], `${year} ${item} ${sheet}`);
                assert.equal(marks.some(([kind, said]) => kind === 'note' && /entered in a box marked kg/.test(said)), expected !== '3.4 kg', `${year} ${item} ${sheet} ${text}`);
            }
        }
    });

    it('prints the family history under its own caption, with an older text behind it (RCOR-09)', async () => {
        for (const [sheet, x, y] of [['page2', 125, 78], ['page3', 125, 78], ['page4', 124, 75]]) {
            const both = await drawn(2009, sheet, {c_riskFactors: 'FAKE asthma', c_famHistory: 'FAKE older'});
            assert.deepEqual(at(both, x, y), [['text', 'FAKE asthma\nFAKE older']], sheet);
            assert.equal(both.filter(([, words]) => /FAKE/.test(words)).length, 1, 'and nowhere else');
        }
        assert.deepEqual(at(await drawn(2009, 'page1', {c_riskFactors: 'FAKE asthma'}), 126, 76), [['text', 'FAKE asthma']]);
    });

    it('says what was asked where the paper has another caption (RCOR-14, RCOR-15)', async () => {
        for (const [year, sheet, item, words, symbol, x, y] of [
            [2020, 'page1', 'p1_femoralPulses1wOkConcerns', 'Abdomen/Femoral pulses', 'cross', 83, 1492],
            [2020, 'page1', 'p1_femoralPulses2wOk', 'Abdomen/Femoral pulses', 'check', 610, 1489],
            [2020, 'page1', 'p1_umbilicus1wOk', 'Umbilicus', 'check', 273, 1467],
            [2020, 'page1', 'p1_umbilicus2wOk', 'Umbilicus', 'check', 800, 1467],
            [2009, 'page4', 'p4_eyes24mOk', 'Eyes (red reflex)', 'check', 285, 586],
            [2009, 'page4', 'p4_eyes48mOk', 'Eyes (red reflex)', 'check', 440, 586],
            [2009, 'page2', 'p2_corneal6mOkConcerns', 'Corneal light reflex', 'cross', 439, 575],
            [2006, 'page3', 'p3_corneal12m', 'Corneal light reflex', 'check', 269, 572],
            [2006, 'page4', 'p4_corneal24m', 'Corneal light reflex', 'check', 296, 596]
        ]) {
            const marks = await drawn(year, sheet, {[item]: 'true'}), said = notes(marks);
            assert.deepEqual(at(marks, x, y, 1), [['mark', symbol]], `${year} ${item}`);
            assert.equal(said.length, 1, `${year} ${item}`);
            assert.ok(said[0].endsWith('answered as: ' + words), said[0]);
        }
        assert.deepEqual(notes(await drawn(2020, 'page1', {p1_femoralPulses1wNotDiscussed: 'true'})), []);
        assert.deepEqual(notes(await drawn(2017, 'page1', {p1_femoralPulses1wOkConcerns: 'true'})), []);
        assert.deepEqual(notes(await drawn(2009, 'page4', {p4_eyes24mNotDiscussed: 'true'})), []);
        const whole = await drawn(2009, 'page4', {p4_corneal24mOk: 'true'});
        assert.deepEqual([notes(whole), at(whole, 285, 594, 1)], [[], [['mark', 'check']]], 'the page asks the same question as the paper here');
    });

    it('prints the page: a tick that was taken away or moved before the save is not where it was (RCOR-21)', async () => {
        assert.equal(Object.values(read('rourke-2006', 'reports').reports)[0].shows, 'current');
        const saved = {p3_corneal12m: 'true'}, crosses = marks => marks.filter(([kind]) => kind === 'mark').length;
        const [none, with_, without] = [await drawn(2006, 'page3', {}), await drawn(2006, 'page3', saved), await drawn(2006, 'page3', saved, {p3_corneal12m: 'false'})];
        assert.deepEqual([crosses(with_) - crosses(none), crosses(without) - crosses(none), notes(without)], [1, 0, []]);
    });
});
