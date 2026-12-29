/*
 * Copyright (c) 2026 CARLOS Contributors. All Rights Reserved.
 * SPDX-License-Identifier: AGPL-3.0-only
 */
'use strict';
/*
 * The Rourke Baby Record of 2000, 2006, 2009, 2017 and 2020 beside the functions of the original pages: node --test rourke/conversion/tests/guides.test.js
 * FORM_TESTS names the directory of the shared test helpers when they are not in tests/ of the converter. Every person in these tests is made up (FAKE).
 */
process.env.TZ = 'America/Toronto';
const assert = require('node:assert/strict');
const path = require('node:path');
const {describe, it} = require('node:test');
const {original, read, use} = require(path.join(process.env.FORM_TESTS ?? path.join(__dirname, '../../../tests'), 'pressed-form.cjs'));

const YEARS = [2000, 2006, 2009, 2017, 2020];
const VISITS = ['p1_%1w', 'p1_%2w', 'p1_%1m', 'p2_%2m', 'p2_%4m', 'p2_%6m', 'p3_%9m', 'p3_%12m', 'p3_%15m', 'p4_%18m', 'p4_%24m', 'p4_%48m'];
/** The page with the functions of an edition: [file, index of the original pages] */
const PAGES = {2006: ['formrourke2006p1.jsp', 1], 2009: ['formrourke2009complete.jsp', 1], 2017: ['formrourke2017complete.jsp', 1], 2020: ['formrourke2020complete.jsp', 0]};
const BABY = {'patient.birthDate': '2026-01-15', 'patient.fullName': 'FAKE-Moss, FAKE-Robin', 'patient.formattedName': 'FAKE-Moss, FAKE-Robin (FAKE-Bee)', 'patient.sex': 'F', today: '2026-03-01'};
const guide = (year, {facts, ...options} = {}) => use(`rourke-${year}`, {facts: {...BABY, ...facts}, ...options});
const REFUSED = 'Measurements must be numeric and observation dates for each measurement are required';
const nodes = function* (value) {
    if (Array.isArray(value)) for (const child of value) yield* nodes(child);
    else if (value && typeof value === 'object') { yield value; yield* nodes(Object.values(value)); }
};
const layout = year => read(`rourke-${year}`, 'layout');
/** English words of a text of the package, which can be the name of a message */
const english = (year, text) => typeof text === 'string' ? text : read(`rourke-${year}`, 'locale/en').messages[text.text] ?? '';

for (const year of YEARS) describe(`rourke-${year}`, () => {
    it('starts with the name, the birth date and what else the original took from the chart', async () => {
        const form = await guide(year);
        assert.equal(form.text('c_pName'), year < 2009 ? 'FAKE-Moss, FAKE-Robin' : 'FAKE-Moss, FAKE-Robin (FAKE-Bee)');
        assert.equal(form.text('c_birthDate'), '2026-01-15');
        if (year >= 2009) assert.deepEqual([form.text('c_fsa'), form.text('c_APGAR1min'), form.text('c_APGAR5min')], ['A1A', '-1', '-1']);
        if (year >= 2017) assert.deepEqual([form.text('c_male'), form.text('c_female')], [null, 'x']);
    });

    it('cuts a name that is longer than its column, and marks no sex that the chart does not say', async () => {
        const long = 'FAKE-' + 'x'.repeat(90);
        const form = await guide(year, {facts: {'patient.formattedName': long, 'patient.fullName': long, 'patient.sex': 'X', 'patient.postal': 'A1A 1'}});
        const {maxLength} = form.model.question('c_pName');
        assert.ok(maxLength > 0 && maxLength < long.length);
        assert.equal(form.text('c_pName'), long.slice(0, maxLength));
        assert.deepEqual(form.problems('save'), []);
        if (year >= 2017) assert.deepEqual([form.text('c_male'), form.text('c_female')], [null, null]);
        if (year >= 2009) assert.equal(form.text('c_fsa'), null, 'five characters are no postal code');
    });

    it('leaves the birth date empty and says so when the chart has none or one of tomorrow', async () => {
        for (const birth of [null, '2026-03-02']) assert.equal((await guide(year, {facts: {'patient.birthDate': birth}})).text('c_birthDate'), null);
        const {missing} = read(`rourke-${year}`, 'behaviour').prefill.find(({item}) => item === 'c_birthDate');
        const said = async facts => (await guide(year, {facts: {'patient.birthDate': null, 'patient.birthYear': null, 'patient.birthMonth': null, 'patient.birthDay': null, ...facts}})).say(missing);
        assert.equal(await said({}), 'The chart has no complete date of birth. Correct it in the chart, then open this form again.');
        assert.equal(await said({'patient.birthYear': '2026', 'patient.birthDay': '15'}), 'The chart has no complete date of birth (year 2026, day 15). Correct it in the chart, then open this form again.');
    });

    it('offers today\'s name, birth date and postal code for a saved record', () => {
        const items = read(`rourke-${year}`, 'behaviour').chartRefresh?.items.map(({item}) => item);
        assert.deepEqual(items, year === 2000 ? undefined : year === 2006 ? ['c_pName', 'c_birthDate'] : ['c_pName', 'c_birthDate', 'c_fsa']);
    });

    if (year !== 2000) it('offers no name of which the chart has only one part', async () => {
        const {value} = read(`rourke-${year}`, 'behaviour').chartRefresh.items.find(({item}) => item === 'c_pName'), saved = {c_pName: 'FAKE-Moss, FAKE-Robin'};
        const offered = async facts => (await guide(year, {saved, facts})).model.value(value, {});
        assert.ok((await offered({'patient.firstName': 'FAKE-Robin', 'patient.lastName': 'FAKE-Moss'})).startsWith('FAKE-Moss, FAKE-Robin'));
        for (const part of ['patient.firstName', 'patient.lastName']) assert.equal(await offered({'patient.firstName': 'FAKE-Robin', 'patient.lastName': 'FAKE-Moss', [part]: null}) ?? null, null, part);
    });

    it('says when the known parts of an incomplete birth date in the chart are not the ones of the record (G46)', async () => {
        const note = [...nodes(layout(year).pages)].find(({items}) => JSON.stringify(items?.[0] ?? '').startsWith('{"kind":"value","value":{"concat":["The chart has another date'));
        const seen = async (facts, saved = {c_birthDate: '2026-01-15'}) => {
            const {model} = await guide(year, {saved, facts: {'patient.birthDate': null, 'patient.birthYear': null, 'patient.birthMonth': null, 'patient.birthDay': null, ...facts}});
            return model.holds(note.when, {}) ? model.value(note.items[0].value, {}) : null;
        };
        assert.equal(await seen({'patient.birthYear': '2025', 'patient.birthMonth': '01'}), 'The chart has another date of birth, which is not complete: year 2025, month 01.');
        assert.equal(await seen({'patient.birthYear': '2026', 'patient.birthDay': '16'}), 'The chart has another date of birth, which is not complete: year 2026, day 16.');
        for (const facts of [{}, {'patient.birthYear': '2026'}, {'patient.birthYear': '2026', 'patient.birthMonth': '01'}, {'patient.birthMonth': '1'}]) assert.equal(await seen(facts), null, JSON.stringify(facts));
        assert.equal(await seen({'patient.birthYear': '2025'}, {p1_pConcern1w: 'FAKE'}), null, 'the record has no date');
        assert.equal(await seen({'patient.birthDate': '2025-01-15', 'patient.birthYear': '2025'}), null, 'a whole date is offered instead');
    });

    it('starts without a finding that nobody gave', async () => {
        const form = await guide(year), items = read(`rourke-${year}`, 'form').pages.flatMap(({items}) => items);
        const isGiven = new Set(['c_male', 'c_female', 'c_pName', 'c_birthDate', 'c_fsa', 'c_APGAR1min', 'c_APGAR5min', 'c_lastVisited']);
        const answered = items.filter(({id}) => !isGiven.has(id) && !id.endsWith('NotDiscussed') && ![null, '', 'false'].includes(form.text(id)));
        assert.deepEqual(answered.map(({id}) => id), []);
    });

    it('answers the addresses of its original pages with the same page', () => {
        const pages = Object.fromEntries(read(`rourke-${year}`, 'registration').aliases.paths.map(({path, page}) => [path.toLowerCase(), page]));
        const names = {2000: ['formrourkep', 'formrourke'], 2020: ['formrourke2020p']}[year] ?? [`formrourke${year}p`];
        for (const name of names) for (const page of year === 2000 ? [1, 2, 3] : [1, 2, 3, 4]) assert.equal(pages[`/form/${name}${page}`], `page-${page}`, name + page);
    });

    if (year === 2006) it('prints each page and all of them with their own buttons, and saves nothing', async () => {
        const commands = read('rourke-2006', 'behaviour').commands, used = new Set([...nodes(layout(2006).pages)].map(({command}) => command?.name ?? command));
        for (const [command, selection] of [['printPage1', 'page1'], ['printPage2', 'page2'], ['printPage3', 'page3'], ['printPage4', 'page4'], ['printAll', 'all']]) {
            const form = await guide(year, {saved: {p1_pConcern1w: 'FAKE'}});
            assert.ok(used.has(command), command);
            await form.push(command);
            assert.deepEqual([form.printed, commands[command].steps.map(({save}) => save)], [[selection], ['never']]);
        }
    });

    if (year === 2006 || year === 2020) it('empties exactly the group of each clear command', async () => {
        const commands = Object.entries(read(`rourke-${year}`, 'behaviour').commands).filter(([, {steps}]) => steps[0].do === 'clear');
        assert.equal(commands.length, year === 2006 ? 106 : 12);
        const types = new Map(read(`rourke-${year}`, 'form').pages.flatMap(({items}) => items).map(({id, type}) => [id, type]));
        const answer = item => types.get(item) === 'boolean' ? 'true' : types.get(item) === 'date' ? '2026-02-01' : '7';
        const all = commands.flatMap(([, {steps}]) => steps[0].items), saved = Object.fromEntries(all.map(item => [item, answer(item)]));
        for (const [name, {steps}] of commands) {
            const form = await guide(year, {saved}), {items} = steps[0];
            await form.push(name);
            for (const item of items) assert.ok([null, 'false'].includes(form.text(item)), `${name} ${item} ${form.text(item)}`);
            assert.deepEqual(Object.keys(form.changes()).filter(item => !items.includes(item)), [], name);
        }
    });

    if (year === 2020) it('lets an archived visit be read only', () => {
        assert.deepEqual(read('rourke-2020', 'storage').record.readOnlyWhen, {column: 'archived', not: ['0']});
    });

    it('asks before saving with the words of the original, and saves by itself only in 2017 and 2020', async () => {
        const {autosave, confirmSave} = read(`rourke-${year}`, 'behaviour').lifecycle, form = await guide(year);
        assert.equal(form.say(confirmSave.save), 'Are you sure you want to save this form?');
        assert.equal(form.say(confirmSave.saveExit), 'Are you sure you wish to save and close this window?');
        assert.deepEqual(autosave, year >= 2017 ? {mode: 'revision', seconds: 20} : undefined);
    });

    it('opens every page from the first one', () => {
        const {pages, navigation} = layout(year);
        if (year === 2009) return assert.equal(navigation.show, 'spread');
        if (year >= 2017) return assert.deepEqual([navigation.style, navigation.combined], ['tabs', 'All']);
        const linked = new Set([...nodes(pages[0])].filter(({command}) => command?.name === 'page').map(({command}) => command.with.page));
        for (const {id} of pages.slice(1)) assert.ok(linked.has(id), id);
    });

    it('draws the growth charts, after a question when the chart has no sex F or M', async () => {
        const saved = {c_birthDate: '2026-01-15'};
        for (const [command, selection] of [['lengthWeight', 'lengthWeight'], ['head', 'head']]) {
            const buttons = [...nodes(layout(year).pages)].filter(node => node.command === command);
            assert.ok(buttons.length >= 4);
            assert.ok(buttons.every(({when}) => JSON.stringify(when) === (year === 2000 ? undefined : '{"not":{"record":"isNew"}}')), 'only a saved record had the buttons from 2006 on');
            const form = await guide(year, {saved});
            await form.push(command);
            assert.deepEqual(form.printed, [selection]);
            const other = await guide(year, {saved, facts: {'patient.sex': 'X'}});
            const said = await other.push(command, 'Boys');
            assert.deepEqual([said.map(([kind]) => kind), other.printed], [['choose'], [selection + 'Boys']]);
        }
    });

    it('draws every visit at its own date, the first one too, whatever other dates the record has', async () => {
        const {plots} = read(`rourke-${year}`, 'reports'), birth = Date.UTC(2020, 0, 15), dates = {};
        const day = days => new Date(birth + days * 864e5).toISOString().slice(0, 10);
        for (const {id, type} of read(`rourke-${year}`, 'form').pages.flatMap(({items}) => items)) if (type === 'date') dates[id] = day(2000);
        const points = Object.values(plots).flatMap(({x: {label}, series}) => series.flatMap(({points}) => Array.isArray(points) ? points.map(point => [/years/.test(label) ? 12 : 1, point]) : []));
        const own = points.map(([unit, {x, y}]) => [unit, x, JSON.stringify(y).match(/"item":"(p\d_)(?:ht|wt|hc)(\w+)"/)]).filter(([, , found]) => found)
            .map(([unit, x, [, page, visit]]) => [`${page}date${visit}`, unit, x]);
        const visits = [...new Set(own.map(([date]) => date))];
        assert.ok(visits.length >= (year === 2000 ? 10 : 11) && visits[0] === 'p1_date1w', visits.join());
        visits.forEach((date, at) => { assert.ok(date in dates, date); dates[date] = day(20 * (at + 1)); });
        const {model} = await guide(year, {saved: {...dates, c_birthDate: '2020-01-15'}});
        for (const [date, unit, x] of own) {
            if (/_(wt|ht)/.test(JSON.stringify(x))) continue; // weight for length has no age
            const age = unit * model.value(x, {}), expected = 20 * (visits.indexOf(date) + 1) / 30.4375;
            assert.ok(Math.abs(age - expected) < 0.1, `${date}: ${age} instead of ${expected}`);
        }
    });

    if (year === 2000) return;

    const [file, root] = PAGES[year];
    const lengths = VISITS.flatMap((visit, at) => ['ht', 'hc'].slice(0, at === 11 ? 1 : 2).map(stem => visit.replace('%', stem)));
    const weights = VISITS.map(visit => visit.replace('%', 'wt'));

    it('takes a visit date from the calendar or a double click, not from the keyboard', async () => {
        const {controls} = layout(year), questions = new Map(read(`rourke-${year}`, 'form').pages.flatMap(({items}) => items).map(item => [item.id, item]));
        // Double-click uses the clinic clock, which must agree with the chart fixture.
        const form = await guide(year, {clinic: {today: BABY.today, now: BABY.today + 'T16:00:00Z'}});
        for (const visit of VISITS) {
            const item = visit.replace('%', 'date');
            assert.deepEqual([questions.get(item).type, questions.get(item).readOnly, controls[item].date], ['date', undefined, {order: 'day-first', separator: '/', typed: false}], item);
            await form.press(item);
            assert.equal(form.text(item), '2026-03-01');
            await form.press(item);
            assert.equal(form.text(item), null);
        }
    });

    it('converts pounds and feet as the original page did', async () => {
        for (const [name, items, typed] of [['wtEnglish2Metric', ['c_birthWeight', ...weights], ['7.9', '11', '0.5']], ['htEnglish2Metric', ['c_length', ...lengths], ['5\'8"', '1\'', '1\'9']]])
            for (const text of typed) {
                const form = await guide(year), item = items[typed.indexOf(text)];
                await form.type(item, text);
                const page = original(file, [name, ...year === 2020 ? [] : name[0] === 'w' ? ['isNumber'] : []], {box: text}, {root});
                page.call(name, 'box');
                const plain = words => words.map(([kind, message]) => [kind, message.replace(/\s+/g, ' ')]);
                assert.deepEqual(plain(await form.press(item)), plain(page.said), `${item} ${text}`);
                assert.equal(form.text(item), String(page.boxes.box.value), `${item} ${text}`);
            }
        for (const item of ['c_dischargeWeight', ...weights, 'c_headCirc', ...lengths]) {
            const form = await guide(year);
            await form.type(item, /weight|_wt/i.test(item) ? '10' : '2\'');
            await form.press(item);
            assert.equal(form.text(item), /weight|_wt/i.test(item) ? '4.5' : '61', item);
        }
    });

    it('keeps the value when the clinician says no, and says what is wrong with other words', async () => {
        const form = await guide(year);
        await form.type('p1_wt1w', '10');
        await form.press('p1_wt1w', false);
        assert.equal(form.text('p1_wt1w'), '10');
        for (const [item, text] of [['p1_wt1w', 'x'], ['p1_ht1w', '54'], ['p1_wt1w', ''], ['p1_ht1w', ''],
            // G37: a sign, a blank or a unit is no number. The original read as far as it could and wrote the rest away.
            ['p1_wt1w', '-7.9'], ['p1_wt1w', '7.9 lb'], ['p1_wt1w', '7 9'], ['p1_wt1w', '1.2.3'], ['p1_ht1w', '-5\'8"'], ['p1_ht1w', '5\' 8"'], ['p1_ht1w', '5\'8" or so'], ['p1_ht1w', '5\'-8"']]) {
            await form.type(item, text);
            assert.deepEqual((await form.press(item)).map(([kind]) => kind), ['alert'], `${item} ${text}`);
            assert.equal(form.text(item) ?? '', text);
        }
    });

    it('refuses a measurement that is no number or has no date of its visit, only where something was changed', async () => {
        for (const visit of VISITS) for (const stem of ['ht', 'wt', 'hc'].slice(0, visit === VISITS[11] ? 2 : 3)) {
            const item = visit.replace('%', stem), date = visit.replace('%', 'date'), form = await guide(year);
            await form.type(item, '3.4');
            assert.deepEqual(form.problems('save'), [['error', REFUSED]], item);
            await form.type(date, '2026-02-01');
            assert.deepEqual(form.problems('save'), [], item);
            for (const [text, isGood] of [['.5', true], ['5.', true], ['7 lb', false], ['.', false]]) {
                await form.type(item, text);
                assert.equal(form.problems('save').length, isGood ? 0 : 1, `${item} ${text}`);
            }
        }
        const old = await guide(year, {saved: {p1_wt1w: '7 lb 8 oz'}});
        await old.type('p1_wt2w', '4');
        await old.type('p1_date2w', '2026-02-01');
        assert.deepEqual(old.problems('save'), [], 'an old text of another visit does not stop the save');
    });

    it('draws no chart of measurements that could not be saved', async () => {
        const form = await guide(year, {saved: {p1_wt1w: '3.4'}});
        assert.deepEqual([await form.push('head'), form.printed], [[['alert', REFUSED]], []]);
    });

    it('has the captions of the paper from six months on, and says what an older answer was given to (RCOR-10)', async () => {
        const changed = year < 2017 ? ['p2_breastFeeding6m', 'p3_breastFeeding9m', 'p4_breastFeeding18m'] : ['p2_breastFeeding6m'];
        const words = node => typeof node === 'string' ? node : node.kind === 'text' ? english(year, node.text) : (node.items ?? []).filter(child => !child.when).map(words).join('');
        const rows = [...nodes(layout(year).pages)].filter(({tag, items}) => tag === 'tr' && !items?.some(item => [...nodes(item)].some(({tag}) => tag === 'tr')));
        const row = item => rows.find(candidate => [...nodes(candidate)].some(node => node.item === item));
        const ok = item => year === 2006 ? item : item + 'Ok';
        for (const item of ['p1_breastFeeding1w', 'p2_breastFeeding4m']) assert.match(words(row(ok(item))), /Breastfeeding \(exclusive\)\*/);
        for (const item of changed) {
            assert.match(words(row(ok(item))), /Breastfeeding\*/);
            assert.doesNotMatch(words(row(ok(item))), /exclusive/);
            const remark = [...nodes(row(ok(item)))].find(({items}) => items?.[0] === 'answered as: Breastfeeding (exclusive)*');
            const seen = async options => (await guide(year, options)).model.holds(remark.when, {});
            assert.equal(await seen({saved: {[ok(item)]: 'true'}, record: {firstRelease: null}}), true);
            assert.equal(await seen({saved: {p1_pConcern1w: 'FAKE'}, record: {firstRelease: null}}), false, 'not answered');
            assert.equal(await seen({saved: {[ok(item)]: 'true'}, record: {firstRelease: '3.0.0'}}), false, 'answered to the new words');
            const months = item.match(/(\d+)m$/)[1];
            const choices = year === 2006 ? {'': ''} : {Ok: ', OK', OkConcerns: ', concerns', No: ', no', NotDiscussed: ', not discussed'};
            for (const [suffix, choice] of Object.entries(choices)) {
                const label = layout(year).controls[item + suffix].label;
                assert.equal(english(year, label), `Breastfeeding, ${months} months${choice}`, item + suffix);
            }
        }
    });

    if (year === 2006) {
        it('clears the no of soothability with the others (RCOR-05)', async () => {
            const group = ['p4_manageableOk', 'p4_manageableNo', 'p4_soothabilityOk', 'p4_soothabilityNo', 'p4_comfortOk', 'p4_comfortNo'];
            // Editing either half clears its partner. A historical record can contain both.
            const form = await guide(year, {saved: Object.fromEntries(group.map(item => [item, 'true']))});
            const name = Object.entries(read('rourke-2006', 'behaviour').commands).find(([, {steps}]) => steps[0].items?.includes('p4_soothabilityNo'))[0];
            for (const item of group) assert.equal(form.isYes(item), true, item);
            await form.push(name);
            for (const item of group) assert.equal(form.isYes(item), false, item);
        });
        return;
    }

    it('gives a new record "not discussed" and an old one nothing', async () => {
        const items = Object.keys(layout(year).controls).filter(item => item.endsWith('NotDiscussed'));
        assert.ok(items.length > 300);
        const fresh = await guide(year), old = await guide(year, {saved: {p1_pConcern1w: 'FAKE'}});
        for (const item of items) assert.deepEqual([fresh.isYes(item), old.isYes(item)], [true, false], item);
        assert.ok(![...nodes(layout(year).pages)].some(({attributes}) => /No answer was recorded/.test(attributes?.title)), 'words of the page before anything was answered');
    });

    it('shows completed units of the age (RCOR-02)', async () => {
        const values = [...nodes(layout(year).pages[0])].filter(({region}) => region?.startsWith('age-')).map(node => [node.region.split('-').at(-1), node.items[0]]);
        const units = ['days', 'weeks', 'months', 'years'];
        // The 2020 layout has a full set for each possible initial unit.
        assert.deepEqual(values.map(([unit]) => unit), year === 2020 ? [...units, ...units, ...units] : units);
        for (const [birth, today, expected] of [['2026-12-10', '2027-01-15', ['36 days', '5 weeks', '1 months', '0 years']], ['2026-07-15', '2027-07-15', ['365 days', '52 weeks', '12 months', '1 years']], ['2026-03-02', '2026-03-01', ['N/A', 'N/A', 'N/A', 'N/A']]]) {
            const {model, say} = await guide(year, {saved: {c_birthDate: birth}, facts: {today}});
            for (const [unit, {value, empty}] of values) assert.equal(model.value(value, {}) ?? say(empty), expected[units.indexOf(unit)], `${birth} ${today}`);
        }
    });

    if (year === 2020) it('shows the age at first in the unit that fits: days before one month, months before two years, then years', async () => {
        const shown = [...nodes(layout(2020).pages[0])].filter(({kind, tag, when, items}) => kind === 'element' && tag === 'span' && when && items.some(({region}) => region?.startsWith('age-')));
        assert.equal(shown.length, 3);
        for (const [birth, today, unit] of [['2026-01-31', '2026-02-28', 'days'], ['2026-01-31', '2026-03-01', 'months'], ['2026-01-15', '2026-02-14', 'days'], ['2026-01-15', '2026-02-15', 'months'],
            ['2024-01-31', '2026-01-30', 'months'], ['2024-01-31', '2026-01-31', 'years'], [null, '2026-01-31', 'days']]) {
            const {model} = await guide(2020, {saved: birth ? {c_birthDate: birth} : {p1_pConcern1w: 'FAKE'}, facts: {today, ...birth ? {} : {'patient.birthDate': null}}});
            const first = shown.filter(({when}) => model.holds(when, {})).map(({items}) => items.filter(({collapsed}) => !collapsed).map(({region}) => region.split('-').at(-1)));
            assert.deepEqual(first, [[unit]], `${birth} ${today}`);
        }
    });

    it('colours a caption by its answer and level of evidence, as setColour did', async () => {
        const toned = [...nodes(layout(year).pages)].filter(({styleWhen}) => styleWhen?.some(({classes}) => classes[0].startsWith('evidence-')));
        assert.ok(toned.length > 300);
        const row = [...nodes(layout(year).pages)].find(({tag, items}) => tag === 'tr' && items.some(cell => cell.styleWhen && items[0].items?.[0]?.item === 'p1_breastFeeding1wOk'));
        const {styleWhen} = row.items.find(cell => cell.styleWhen);
        const colour = async item => { const {model} = await guide(year, {saved: {[item]: 'true'}}); return styleWhen.filter(({when}) => model.holds(when, {})).map(({classes}) => classes[0]); };
        assert.deepEqual([await colour('p1_breastFeeding1wOk'), await colour('p1_breastFeeding1wOkConcerns'), await colour('p1_breastFeeding1wNotDiscussed')], [[], ['evidence-red'], ['evidence-amber']]);
    });

    if (year === 2009) it('takes one answer for the hepatitis B vaccine at one month, and keeps two that are stored (RCOR-03)', async () => {
        const [ok, no] = ['p1_hepatitisVaccine1mOk', 'p1_hepatitisVaccine1mNo'];
        const form = await guide(year);
        await form.type(ok, 'true');
        await form.type(no, 'true');
        assert.deepEqual([form.isYes(ok), form.isYes(no)], [false, true]);
        const old = await guide(year, {saved: {[ok]: 'true', [no]: 'true'}});
        await old.type('p1_pConcern1w', 'FAKE');
        assert.deepEqual([old.isYes(ok), old.isYes(no), Object.keys(old.changes())], [true, true, ['p1_pConcern1w']]);
        const shuffles = english(year, layout(year).controls.p3_shufflesOkConcerns.label);
        assert.match(shuffles, /Crawls or \u2018bum\u2019 shuffles/, 'RCOR-11');
    });

    if (year === 2020) it('answers one column with one button, each on its own page', async () => {
        const bulk = Object.entries(read('rourke-2020', 'behaviour').commands).filter(([name]) => name.startsWith('all'));
        assert.equal(bulk.length, 60);
        for (const [name, {steps}] of bulk.slice(0, 12)) {
            const form = await guide(year), items = steps[0].assign.map(({item}) => item);
            await form.push(name);
            for (const item of items) {
                assert.equal(form.isYes(item), true, item);
                const other = item.replace(/(Ok|Yes)$/, 'NotDiscussed');
                if (other !== item && other in layout(year).controls) assert.equal(form.isYes(other), false, other);
            }
            assert.equal(new Set(items.map(item => item.slice(0, 2))).size, 1);
        }
    });
});

it('keeps the notes of one and two months apart in 2000 (RCOR-04), with the captions of the native package (RCOR-12)', async () => {
    const {fields} = read('rourke-2000', 'storage'), words = JSON.stringify([layout(2000).pages, read('rourke-2000', 'locale/en')]);
    assert.deepEqual([fields.p1_nutrition1m.column, fields.p1_nutrition2m.column], ['p1_nutrition1m', 'p1_nutrition2m']);
    for (const caption of ['Homogenized milk', 'Sucks well on nipple']) assert.ok(words.includes(caption), caption);
});

it('writes corneal as the later editions do (RCOR-13)', () => {
    for (const year of [2006, 2009]) assert.doesNotMatch(JSON.stringify([layout(year), read(`rourke-${year}`, 'form'), read(`rourke-${year}`, 'reports'), read(`rourke-${year}`, 'locale/en')]), /cormeal/i);
});

it('asks a visit of 2000 that was saved on the numeric pages with their own questions, before and after an edit (G39)', async () => {
    const [{alternate, origins, when}, ...more] = read('rourke-2000', 'registration').presentations;
    assert.deepEqual([alternate, origins, more], ['numeric', ['carlos', 'oscar19', 'unknown'], []]);
    for (const [mark, isNumeric] of [['1', true], ['2', true], ['3', true], ['p1', false], ['p3', false], [null, false], ['FAKE', false]]) {
        const {model} = await guide(2000, {saved: {p1_pConcern1w: 'FAKE', ...mark && {c_lastVisited: mark}}});
        assert.equal(model.holds(when, {}), isNumeric, mark);
    }
    const questions = place => read('rourke-2000', place + 'form').pages.map(({items}) => items.map(({id}) => id));
    const [later, numeric] = [questions(''), questions('alternates/numeric/')], own = numeric.flat().filter(id => !later.flat().includes(id));
    assert.equal(own.length, 19);
    assert.deepEqual(numeric.map(items => items.some(id => own.includes(id))), [true, true, true]);
    const [fields, kept] = [read('rourke-2000', 'alternates/numeric/storage').fields, read('rourke-2000', 'storage').retained.map(({column}) => column)];
    for (const id of own) {
        assert.ok(kept.includes(fields[id].column), id + ' is kept and listed with a visit of the later pages');
        assert.ok([...nodes(read('rourke-2000', 'alternates/numeric/layout').pages)].some(({kind, item}) => kind === 'field' && item === id), id);
    }
    const graphs = [...nodes(read('rourke-2000', 'alternates/numeric/layout').pages)].filter(({command}) => command === 'lengthWeight' || command === 'head');
    assert.equal(graphs.length, 12, 'the numeric pages draw the growth too: twice both charts on each page');
});
