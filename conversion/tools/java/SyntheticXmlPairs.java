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
 * CARLOS EMR Project
 * https://github.com/carlos-emr/carlos
 */
package io.github.carlos_emr.carlos.demographic.pageUtil;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import io.github.carlos_emr.carlos.commn.model.Demographic;
import io.github.carlos_emr.carlos.form.engine.store.Answer;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.HexFormat;
import java.util.List;
import java.util.Map;

/** The two test processes read the same fixed fictional patient and answers. */
final class SyntheticXmlPairs {
    private static final String FIXTURE_SHA256 =
            "90feac54795cd8b223223279c343a25e153d31f9502f250aea7cb77a0b9aa87d";

    private SyntheticXmlPairs() {}

    static List<Map<String, Answer>> rows() throws Exception {
        Path work = Path.of("").toRealPath();
        byte[] data = Files.readAllBytes(work.resolve("fixtures.json"));
        var digest = java.security.MessageDigest.getInstance("SHA-256").digest(data);
        if (!HexFormat.of().formatHex(digest).equals(FIXTURE_SHA256))
            throw new IllegalArgumentException("Only the fixed fictional fixtures are accepted");
        var rows = new ArrayList<Map<String, Answer>>();
        for (JsonNode fixture : new ObjectMapper().readTree(data)) {
            var row = new HashMap<String, Answer>();
            fixture.fields().forEachRemaining(e -> {
                var value = e.getValue();
                if (value.isTextual()) row.put(e.getKey(), Answer.of(value.textValue()));
                else if (value.isBoolean() && value.booleanValue()) row.put(e.getKey(), Answer.YES);
                else throw new IllegalArgumentException("Unexpected synthetic input");
            });
            rows.add(row);
        }
        return rows;
    }

    static Demographic patient() {
        var person = new Demographic();
        person.setDemographicNo(101);
        person.setLastName("AllowedSynthetic");
        person.setFirstName("PatientOne");
        person.setHin("9000000101");
        person.setYearOfBirth("2024");
        person.setMonthOfBirth("01");
        person.setDateOfBirth("15");
        person.setSex("F");
        person.setPostal("M5V 1A1");
        return person;
    }
}
