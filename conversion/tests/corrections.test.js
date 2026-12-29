/*
 * Copyright (c) 2026 CARLOS Contributors. All Rights Reserved.
 * SPDX-License-Identifier: AGPL-3.0-only
 */
'use strict';
/*
 * Corrections that every edition of the Rourke Baby Record shares, by their numbers in the review ledger. node --test rourke/conversion/tests/corrections.test.js
 * The answers are made up (FAKE). BROWSER=1 also opens a browser. FORM_TESTS names the directory of the shared test helpers when they are not in tests/ of the converter.
 */
const assert = require('node:assert/strict');
const path = require('node:path');
const {it} = require('node:test');
const {browse, read, use} = require(path.join(process.env.FORM_TESTS ?? path.join(__dirname, '../../../tests'), 'pressed-form.cjs'));

const EDITIONS = [2000, 2006, 2009, 2017, 2020];
const questions = year => read(`rourke-${year}`, 'form').pages.flatMap(({items}) => items ?? []);
const texts = year => { const {controls} = read(`rourke-${year}`, 'layout'); return questions(year).filter(({id, type, readOnly}) => ['string', 'text'].includes(type) && !readOnly && controls[id] && controls[id].control !== 'hidden'); };
const refused = (form, item) => form.model.findings(['save'], {submission: 'save'}).some(({cells}) => cells.some(({id}) => id === item)) || Boolean(form.model.problem(form.model.cell(item)));

it('a text keeps every character (RCOR-06)', async () => {
    for (const year of EDITIONS) {
        const {id} = texts(year).find(({maxLength}) => !maxLength || maxLength > 30), text = `FAKE 0941 É"ç'<b>&à;%;`, form = await use(`rourke-${year}`);
        await form.type(id, text);
        assert.equal(form.text(id), text, `${year} ${id}`);
        assert.deepEqual((await use(`rourke-${year}`, {saved: {[id]: text}})).changes(), {}, `${year}: opening changes nothing`);
    }
});

it('a text that is longer than its column is not cut and not stored (RCOR-17)', async () => {
    for (const year of EDITIONS) {
        const limited = texts(year).filter(({maxLength}) => maxLength), signature = limited.find(({id}) => /signature/i.test(id)) ?? limited[0], form = await use(`rourke-${year}`), text = 'x'.repeat(signature.maxLength + 10);
        await form.type(signature.id, text);
        assert.equal(form.text(signature.id), text);
        assert.ok(refused(form, signature.id), `${year} ${signature.id}`);
    }
});

it('2017 saves by itself every 20 seconds, as 2020 (RCOR-18)', () => {
    for (const year of EDITIONS) assert.deepEqual(read(`rourke-${year}`, 'behaviour').lifecycle.autosave, year >= 2017 ? {mode: 'revision', seconds: 20} : undefined);
});

it('the start of the pregnancy is a whole date with the day first (RCOR-19)', async () => {
    for (const year of [2017, 2020]) {
        assert.equal(read(`rourke-${year}`, 'layout').controls.c_startOfGestation.size, 'dd/mm/yyyy'.length);
        const typed = async text => { const form = await use(`rourke-${year}`); await form.type('c_startOfGestation', text); return form; };
        const right = await typed('14/02/2026');
        assert.deepEqual([right.text('c_startOfGestation'), refused(right, 'c_startOfGestation')], ['2026-02-14', false]);
        for (const text of ['14/2/26', '2/14/26', '30/2/26', '05/2026', '2026', 'unknown', '30/02/2026']) {
            const wrong = await typed(text);
            assert.deepEqual([wrong.text('c_startOfGestation'), refused(wrong, 'c_startOfGestation')], [text, true], `${year} ${text}`);
        }
    }
});

it('only F and M of the chart mark a sex, and a saved mark stays (RCOR-20)', async () => {
    for (const year of EDITIONS) {
        const marks = ['c_male', 'c_female'].filter(id => questions(year).some(question => question.id === id));
        for (const [sex, expected] of [[null, []], ['X', []], ['M', ['c_male']], ['F', ['c_female']]]) {
            const form = await use(`rourke-${year}`, {facts: {'patient.sex': sex}});
            assert.deepEqual(marks.filter(id => form.text(id)), expected.filter(id => marks.includes(id)), `${year} ${sex}`);
        }
        if (marks.length) {
            const form = await use(`rourke-${year}`, {saved: {c_male: 'X'}, facts: {'patient.sex': 'F'}});
            assert.equal(form.text('c_male'), 'X', `${year}: a saved mark stays`);
        }
    }
});

it('all ten characters of the start of the pregnancy can be read in the box (RCOR-19)', {skip: !process.env.BROWSER}, async () => {
    for (const year of [2017, 2020]) {
        const {field, close} = await browse(`rourke-${year}`, {});
        try {
            await field('c_startOfGestation').fill('28/08/2026');
            const [needed, there] = await field('c_startOfGestation').evaluate(box => [box.scrollWidth, box.clientWidth]);
            assert.ok(needed <= there, `${year}: the text needs ${needed} pixels, the box has ${there}`);
        } finally {
            await close();
        }
    }
});
