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
