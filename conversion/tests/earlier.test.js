/*
 * Copyright (c) 2026 CARLOS Contributors. All Rights Reserved.
 * SPDX-License-Identifier: AGPL-3.0-only
 */
'use strict';
/*
 * The 288 flags of the original table of April 2011 (RQ-01, RQ-04) retain their identifiers and raw values.
 * Current questions, rules, prints and reports must never interpret those codes.
 * node --test rourke/conversion/tests/earlier.test.js
 */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {it} = require('node:test');

const FORM = path.join(__dirname, '../../authoring/rourke-2009');
const read = name => JSON.parse(fs.readFileSync(path.join(FORM, name), 'utf8'));
const {columns, labels} = JSON.parse(fs.readFileSync(path.join(__dirname, '../overrides/rourke-2009.json'), 'utf8')).earlier;
const storage = read('storage.json');
const texts = value => typeof value === 'string' ? [value] : value && typeof value === 'object' ? [...Object.keys(value), ...Object.values(value).flatMap(texts)] : [];

it('keeps original identifiers and discloses zero and unknown codes without inferring a current answer', () => {
    const kept = new Map(storage.retained.map(entry => [entry.column, entry]));
    assert.equal(Object.keys(columns).length, 288);
    for (const name of Object.keys(columns)) {
        const item = kept.get(name);
        assert.equal(item.label.includes(name), true, name);
        if (name in labels) assert.equal(item.label, name);
        else assert.match(item.label, /, no \(/, name);
        assert.equal(Object.hasOwn(item, 'default'), false, name);
    }
    assert.equal(Object.keys(labels).length, 9);
});

it('never fills an answer of today from an earlier column', () => {
    const bound = new Set(Object.values(storage.fields).flatMap(field => texts(field)));
    const {retained, ...rest} = storage;
    const said = new Set([rest, ...fs.readdirSync(FORM).filter(name => name.endsWith('.json') && name !== 'storage.json').map(read)].flatMap(texts));
    for (const name of Object.keys(columns)) {
        assert.ok(!bound.has(name), `${name} is bound to a question`);
        assert.ok(!said.has(name), `${name} is named outside the kept columns`);
    }
});
