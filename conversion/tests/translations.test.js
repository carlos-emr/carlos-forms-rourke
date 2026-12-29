/*
 * Copyright (c) 2026 CARLOS Contributors. All Rights Reserved.
 * SPDX-License-Identifier: AGPL-3.0-only
 */
'use strict';
const assert = require('node:assert/strict');
const {it} = require('node:test');
const path = require('node:path');
const corrections = require('../corrections/translations.json');

const root = path.join(__dirname, '../..');
const editions = [2000, 2006, 2009, 2017, 2020];

it('keeps the content licence of each original edition', () => {
    for (const year of editions) {
        const id = `rourke-${year}`;
        const original = require(path.join(root, id, 'manifest.json'));
        const form = require(path.join(root, 'authoring', id, 'form.json'));
        assert.equal(form.license, original.license, id);
    }
});

it('uses the corrected translations wherever the same question occurs (RCOR-22)', () => {
    const unused = new Set(Object.keys(corrections));
    for (const year of editions) {
        const directory = path.join(root, 'authoring', `rourke-${year}`, 'locale');
        const messages = language => require(path.join(directory, language + '.json')).messages;
        const english = messages('en');
        for (const [key, entry] of Object.entries(corrections)) {
            if (!Object.hasOwn(english, key)) continue;
            unused.delete(key);
            for (const [language, text] of Object.entries(entry)) {
                assert.equal(messages(language)[key], text, `${year} ${language} ${key}`);
            }
        }
        for (const language of ['es', 'fr', 'pl', 'pt-BR']) {
            for (const [key, text] of Object.entries(messages(language))) {
                assert.doesNotMatch(text, /[\u0080-\u009f\ufffd]|Â°|Î¼|°rés;|encounter\.formRourke/, `${year} ${language} ${key}`);
            }
        }
    }
    assert.deepEqual([...unused], []);
});
