/*
 * Copyright (c) 2026 CARLOS Contributors. All Rights Reserved.
 * SPDX-License-Identifier: AGPL-3.0-or-later
 *
 * This program is free software: you can redistribute it and/or modify
 * it under the terms of the GNU Affero General Public License as
 * published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.
 *
 * This program is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
 * GNU Affero General Public License for more details.
 *
 * You should have received a copy of the GNU Affero General Public License
 * along with this program. If not, see <https://www.gnu.org/licenses/>.
 *
 * CARLOS EMR Project
 * https://github.com/carlos-emr/carlos
 */
'use strict';

const assert = require('node:assert/strict');
const {it} = require('node:test');

for (const year of [2000, 2006, 2009, 2017, 2020]) {
    it(`exports the complete ${year} record in order without growth charts`, () => {
        const {chartExport} = require(`../../authoring/rourke-${year}/registration.json`);
        const {reports} = require(`../../authoring/rourke-${year}/reports.json`);
        const report = reports[chartExport.report];
        const selection = report.selections[chartExport.selection];
        const expected = year === 2000 ? ['answers'] : ['page1', 'page2', 'page3', 'page4'];
        assert.equal(selection.when, undefined);
        assert.deepEqual(selection.sheets, expected);
        const sheets = report.sheets.filter(sheet => selection.sheets.includes(sheet.id));
        assert.deepEqual(sheets.map(sheet => sheet.id), expected);
        for (const sheet of sheets) assert.equal(sheet.when, undefined);
    });
}

it('binds the draft outside format only to existing scalar answers in the 2009 edition', () => {
    const spec = require('../../authoring/rourke-2009/exports.json').exports['rourke-2009-xml'];
    const pages = require('../../authoring/rourke-2009/form.json').pages;
    const questions = new Map(pages.flatMap(page => page.items.map(item => [item.id, item.type])));
    assert.equal(spec.records, 'latestOfEach');
    assert.equal(spec.allFieldsRequired, true);
    assert.equal(spec.namespace, 'cdsrourke');
    assert.equal(spec.element, 'patient');
    const fields = new Map(spec.fields.map(field => [field.name, field]));
    assert.equal(fields.size, spec.fields.length);
    const slots = spec.fields.flatMap(field => [field.name, ...(field.integerList?.following || [])]);
    assert.equal(fields.size, 468);
    assert.equal(slots.length, 472);
    assert.equal(new Set(slots).size, slots.length);
    assert.equal(spec.fields.filter(field => field.unassessed === '2').length, 35);
    assert.equal(spec.fields.filter(field => field.ifUnticked !== undefined).length, 344);
    assert.deepEqual(fields.get('NNA18M1'), {
        name: 'NNA18M1', answer: 'p4_nippisingattained',
        integerList: {following: ['NNA18M2', 'NNA18M3', 'NNA18M4', 'NNA18M5'], minimum: 1, maximum: 17}
    });
    assert.deepEqual(fields.get('FAMH').textLines, ['c_riskFactors', 'c_famHistory']);
    for (const id of fields.get('FAMH').textLines) assert.equal(questions.get(id), 'text');
    for (const id of ['WTB', 'WTD']) assert.deepEqual(fields.get(id).scale, {factor: 1000, below: 100});
    for (const id of ['APGAR1', 'APGAR5']) assert.equal(fields.get(id).omitCode, '-1');
    assert.equal(fields.get('CBC2M').firstTicked[0].answer, 'p2_cuddledOk');
    assert.equal(fields.get('ETC2M').unassessed, '2');
    assert.deepEqual(fields.get('RFAC').firstTicked.map(item => item.code), ['1', '2', '3']);
    assert.equal(spec.fields.filter(field => field.date === 'isoUtc').length, 12);
    for (const field of fields.values()) {
        if (field.answer) assert.ok(questions.has(field.answer), field.name);
        if (field.date) assert.equal(questions.get(field.answer), 'date', field.name);
        if (field.number) assert.equal(questions.get(field.answer), 'string', field.name);
        for (const tick of field.firstTicked || []) assert.equal(questions.get(tick.answer), 'boolean', field.name);
    }
    assert.deepEqual(fields.get('RFAC').firstTicked.map(item => item.answer), ['p1_2ndhandsmoke', 'p1_alcohol', 'p1_drugs']);
    assert.equal(fields.get('DOB').patient, 'birthMonth');
    assert.equal(fields.get('EYE1M').firstTicked[0].answer, 'p1_eyes1mOk');
    assert.equal(fields.get('EYE2M').firstTicked[0].answer, 'p2_eyes2mOk');
    assert.equal(fields.get('WALK18M').firstTicked[0].answer, 'p4_walksbackOk');
    assert.equal(fields.get('WABA2Y').firstTicked[0].answer, 'p4_walksbackwardOk');
});
