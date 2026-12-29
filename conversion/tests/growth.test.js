/*
 * Copyright (c) 2026 CARLOS Contributors. All Rights Reserved.
 * SPDX-License-Identifier: AGPL-3.0-only
 */
'use strict';
/*
 * Growth sheets of the Rourke Baby Record: from which date of birth the ages are counted (G46). node --test rourke/conversion/tests/growth.test.js
 * The dates are made up (FAKE). FORM_TESTS names the directory of the shared test helpers when they are not in tests/ of the converter.
 */
process.env.TZ = 'America/Toronto';
const assert = require('node:assert/strict');
const path = require('node:path');
const {describe, it} = require('node:test');
const {read, use} = require(path.join(process.env.FORM_TESTS ?? path.join(__dirname, '../../../tests'), 'pressed-form.cjs'));

const CHART = '2020-03-15', RECORD = '2020-01-15';
const ASKED = 'This record has no usable date of birth. The ages on the chart would be counted from the date of birth in the chart of the patient, 2020/03/15. Draw it?';
const SAID = 'No usable birth date in this record: ages are counted from the birth date of the chart, 2020/03/15';
const COMMANDS = ['lengthWeight', 'head'];
const report = year => Object.values(read(`rourke-${year}`, 'reports').reports)[0];
const guide = (year, saved, facts) => use(`rourke-${year}`, {saved, facts: {'patient.birthDate': CHART, 'patient.sex': 'F', ...facts}});
/** A visit at 12 months of the birth date of the record. The table of 2000 has its visits on other pages. */
const [DATE, HEIGHT] = ['date12m', 'ht12m'].map(name => year => `p${year === 2000 ? 2 : 3}_${name}`);

/** Where the points of this visit stand on the axis of the age, in months: one number for each plot of a girl that has the visit */
function ages(year, form) {
    const plots = Object.entries(report(year).plots ?? read(`rourke-${year}`, 'reports').plots).filter(([name]) => name.startsWith('girl')).map(([, plot]) => plot);
    const points = plots.flatMap(({series}) => series).flatMap(({points: own}) => Array.isArray(own) ? own : own.points && Array.isArray(own.points) ? own.points : [])
        .filter(({x, y, when}) => x && JSON.stringify(y).includes(`"${HEIGHT(year)}"`) && !JSON.stringify(x).includes('_wt') && (!when || form.model.holds(when, {})));
    return points.map(({x}) => form.model.value(x, {}));
}
/** The remarks about the birth date on the sheets of a selection */
function remarks(year, form, selection) {
    const {sheets, selections} = report(year), chosen = (selections ?? read(`rourke-${year}`, 'reports').selections)[selection].sheets;
    return sheets.filter(({id, when}) => chosen.includes(id) && (!when || form.model.holds(when, {}))).map(({marks}) => marks
        .filter(({kind, when, value}) => kind === 'text' && when && JSON.stringify(value).includes('birth date') && form.model.holds(when, {})).map(({value}) => form.model.value(value, {})).join(' '));
}

for (const year of [2000, 2006, 2009, 2017, 2020]) describe(`rourke-${year}: the birth date of the growth sheets`, () => {
    it('is the one of the record, also when the chart has another one today', async () => {
        const form = await guide(year, {c_birthDate: RECORD, [DATE(year)]: '2021-01-15', [HEIGHT(year)]: '74'});
        const found = ages(year, form);
        assert.ok(found.length);
        for (const age of found) assert.ok(Math.abs(age - 12) < 0.05, `${age} months`);
        for (const command of COMMANDS) {
            assert.deepEqual(await form.push(command), []);
            assert.deepEqual(remarks(year, form, command).filter(Boolean), []);
        }
        assert.deepEqual(form.printed, COMMANDS);
    });

    it('is the one of the chart when the record has none, and the clinician and the paper say so', async () => {
        // The store gives 0000-00-00, NULL and 2020-00-15 in this column as no date.
        const form = await guide(year, {[DATE(year)]: '2021-03-15', [HEIGHT(year)]: '74'});
        const found = ages(year, form);
        assert.ok(found.length, 'the chart plots the visit using the fallback date');
        for (const age of found) assert.ok(Math.abs(age - 12) < 0.05, `${age} months`);
        for (const command of COMMANDS) {
            assert.deepEqual(await form.push(command, false), [['confirm', ASKED]]);
            assert.deepEqual(form.printed, [], 'nothing is drawn without the agreement');
        }
        for (const command of COMMANDS) assert.deepEqual(await form.push(command, true), [['confirm', ASKED]]);
        assert.deepEqual(form.printed, COMMANDS);
        for (const command of COMMANDS) {
            const sheets = remarks(year, form, command);
            assert.ok(sheets.length, `${command}: no fallback sheets`);
            for (const told of sheets) assert.equal(told, SAID);
        }
    });

    it('is asked for before the sex', async () => {
        const form = await guide(year, {[DATE(year)]: '2021-03-15'}, {'patient.sex': 'X'});
        const said = await form.push('head', true, 'Boys');
        assert.deepEqual([said.map(([kind]) => kind), form.printed], [['confirm', 'choose'], ['headBoys']]);
    });

    it('is nothing when neither has one, and a visit without a date has no age', async () => {
        const none = await guide(year, {[DATE(year)]: '2021-03-15', [HEIGHT(year)]: '74'}, {'patient.birthDate': null});
        assert.deepEqual(ages(year, none).filter(age => age !== null), []);
        const undated = await guide(year, {c_birthDate: RECORD, [HEIGHT(year)]: '74'});
        const found = ages(year, undated);
        assert.ok(found.length, 'the point is still there, so that the paper can name it');
        assert.deepEqual(found.filter(age => age !== null), []);
    });
});
