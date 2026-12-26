/*
 * Copyright (c) 2026 CARLOS Contributors. All Rights Reserved.
 * SPDX-License-Identifier: AGPL-3.0-only
 */
package io.github.carlos_emr.carlos.form.structured.row;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.SerializationFeature;
import io.github.carlos_emr.carlos.commn.model.Clinic;
import io.github.carlos_emr.carlos.commn.model.Demographic;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.LocalDate;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;

/** The visit tables of the previous engine: columns, entry pages and which page can edit which column. */
public final class DumpVisits {
    private DumpVisits() {}

    public static void main(String[] arguments) throws Exception {
        var out = new LinkedHashMap<String, Object>();
        for (var table : NativeVisitTable.values()) {
            var visit = new LinkedHashMap<String, Object>();
            visit.put("class", table.formClass);
            visit.put("table", table.schema.table());
            visit.put("primary", table.schema.primary());
            visit.put("columns", DumpRows.columns(table.schema));
            visit.put("entry", table.entry);
            visit.put("pages", table.pages);
            visit.put("alternate", table.alternate);
            visit.put("routes", table.routes);
            var editable = new TreeMap<String, List<Integer>>();
            for (String key : table.schema.columns().keySet()) {
                var pages = new ArrayList<Integer>();
                for (int page = 1; page <= table.pageCount; page++) if (table.editable(key, page, true)) pages.add(page);
                if (!pages.isEmpty()) editable.put(key, pages);
            }
            visit.put("editable", editable);
            visit.put("visible", table.schema.columns().keySet().stream().filter(key -> table.visible(key, false)).toList());
            visit.put("visibleNumeric", table.schema.columns().keySet().stream().filter(key -> table.visible(key, true)).toList());
            out.put("rourke-" + table.edition, visit);
        }
        Files.writeString(Path.of(arguments[0]), new ObjectMapper().enable(SerializationFeature.INDENT_OUTPUT).writeValueAsString(out));
        System.out.println(out.size() + " forms");
    }
}
