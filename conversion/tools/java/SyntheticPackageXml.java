/*
 * Copyright (c) 2026 CARLOS Contributors. All Rights Reserved.
 * SPDX-License-Identifier: AGPL-3.0-or-later
 *
 * This program is free software: you can redistribute it and/or modify
 * it under the terms of the GNU Affero General Public License as
 * published by the Free Software Foundation, either version 3 of the License,
 * or (at your option) any later version.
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
package io.github.carlos_emr.carlos.demographic.pageUtil;

import io.github.carlos_emr.carlos.form.engine.compiler.DefaultPackageCompiler;
import io.github.carlos_emr.carlos.form.engine.contract.DeclaredContracts;
import io.github.carlos_emr.carlos.form.engine.expression.DefaultExpressionCompiler;
import io.github.carlos_emr.carlos.form.engine.lifecycle.ExportedForm;
import io.github.carlos_emr.carlos.form.engine.lifecycle.OutsideFormExport;
import io.github.carlos_emr.carlos.form.engine.store.Answers;
import io.github.carlos_emr.carlos.form.engine.store.RecordRef;
import io.github.carlos_emr.carlos.form.engine.store.StoredRecord;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.ZoneOffset;
import java.util.List;
import java.util.Map;

/** Tests the installed-package writer using only the current CARLOS build. */
public final class SyntheticPackageXml {
    private SyntheticPackageXml() {}

    public static void main(String[] args) throws Exception {
        Path work = Path.of("").toRealPath();
        var rows = SyntheticXmlPairs.rows();
        var person = SyntheticXmlPairs.patient();
        var contracts = new DeclaredContracts();
        var plan = new DefaultPackageCompiler(new DefaultExpressionCompiler(), contracts, contracts)
                .compile(Path.of(args[0]).toRealPath());
        int index = 0;
        for (var row : rows) {
            Path output = Files.createDirectory(work.resolve("pair-" + index++));
            var saved = new StoredRecord(new RecordRef(plan.numbering(), 1), 101, "5", null, null,
                    plan.manifest(), "unknown", new Answers(row, Map.of()), List.of(), "fixture", true, true, true);
            var result = OutsideFormExport.write(new ExportedForm(plan, saved, ZoneOffset.UTC),
                    "rourke-2009-xml", Map.of("name", person.getFormattedName(), "birthMonth", "2024-01",
                            "healthNumber", person.getHin(), "sex", person.getSex(), "postalPrefix", "M5V"));
            Files.write(output.resolve("package.xml"), result.content());
        }
    }
}
