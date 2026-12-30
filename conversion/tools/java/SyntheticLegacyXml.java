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

import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.mockStatic;
import static org.mockito.Mockito.when;

import io.github.carlos_emr.CarlosProperties;
import io.github.carlos_emr.carlos.commn.dao.ClinicDAO;
import io.github.carlos_emr.carlos.commn.dao.DataExportDao;
import io.github.carlos_emr.carlos.commn.dao.DemographicDao;
import io.github.carlos_emr.carlos.commn.dao.OscarLogDao;
import io.github.carlos_emr.carlos.commn.dao.PartialDateDao;
import io.github.carlos_emr.carlos.commn.dao.forms.Rourke2009DAO;
import io.github.carlos_emr.carlos.form.OriginalFormTable;
import io.github.carlos_emr.carlos.form.engine.catalog.FormCatalog;
import io.github.carlos_emr.carlos.form.engine.store.Answer;
import io.github.carlos_emr.carlos.form.engine.store.RecordDirectory;
import io.github.carlos_emr.carlos.form.model.FormRourke2009;
import io.github.carlos_emr.carlos.log.LogAction;
import io.github.carlos_emr.carlos.managers.SecurityInfoManager;
import io.github.carlos_emr.carlos.utility.LoggedInInfo;
import io.github.carlos_emr.carlos.utility.SpringUtils;
import jakarta.persistence.Column;
import org.apache.struts2.ActionContext;
import org.springframework.mock.web.MockHttpServletRequest;
import org.springframework.mock.web.MockHttpServletResponse;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import java.util.Map;
import java.util.zip.ZipFile;

/** Runs only in the historical reference build with in-memory test doubles. */
public final class SyntheticLegacyXml {
    private SyntheticLegacyXml() {}

    /** Populate the old persistence model from the exact same synthetic inputs as the package. */
    private static FormRourke2009 legacyRow(Map<String, Answer> inputs) throws Exception {
        var row = new FormRourke2009();
        var pending = new java.util.HashSet<>(inputs.keySet());
        for (var getter : row.getClass().getMethods()) {
            if (!getter.getName().startsWith("get") || getter.getParameterCount() != 0) continue;
            var suffix = getter.getName().substring(3);
            var column = getter.getAnnotation(Column.class);
            var key = column != null && !column.name().isEmpty() ? column.name()
                    : Character.toLowerCase(suffix.charAt(0)) + suffix.substring(1);
            if (!pending.remove(key)) continue;
            String text = inputs.get(key).text();
            Object value = switch (getter.getReturnType().getName()) {
                case "java.lang.String" -> text;
                case "java.lang.Integer", "int" -> Integer.valueOf(text);
                case "java.sql.Date", "java.util.Date" -> java.sql.Date.valueOf(text);
                case "byte", "java.lang.Byte" -> {
                    if (inputs.get(key) != Answer.YES) throw new IllegalArgumentException("Expected a tick");
                    yield (byte) 1;
                }
                default -> throw new IllegalArgumentException("Unsupported fixture type");
            };
            row.getClass().getMethod("set" + suffix, getter.getReturnType()).invoke(row, value);
            if (!value.equals(getter.invoke(row))) throw new IllegalStateException("Fixture assignment changed");
        }
        if (!pending.isEmpty()) throw new IllegalStateException("Unassigned synthetic input");
        return row;
    }

    private static byte[] legacyXml(LoggedInInfo actor, Path work) throws Exception {
        var file = new RourkeExport2Action().make(actor, List.of("101"), work.toString());
        var archive = work.resolve(file).normalize();
        if (!work.equals(archive.getParent())) throw new IllegalStateException("Unexpected archive path");
        try (var zip = new ZipFile(archive.toFile())) {
            var entries = zip.stream().filter(e -> e.getName().endsWith(".xml")).toList();
            if (entries.size() != 1) throw new IllegalStateException("Expected one XML document");
            try (var in = zip.getInputStream(entries.getFirst())) {
                var xml = in.readNBytes(1 << 20);
                if (in.read() != -1) throw new IllegalStateException("Unexpected archive size");
                return xml;
            }
        }
    }

    public static void main(String[] args) throws Exception {
        Path work = Path.of("").toRealPath();
        var rows = SyntheticXmlPairs.rows();
        var person = SyntheticXmlPairs.patient();
        var actor = mock(LoggedInInfo.class);
        var request = new MockHttpServletRequest();
        request.getSession().setAttribute(LoggedInInfo.class.getName() + ".LOGGED_IN_INFO_KEY", actor);
        ActionContext.of().withServletRequest(request).withServletResponse(new MockHttpServletResponse()).bind();
        var access = mock(SecurityInfoManager.class);
        when(access.hasPrivilege(actor, "_demographic", "r", null)).thenReturn(true);
        when(access.hasPrivilege(actor, "_admin", "r", null)).thenReturn(true);
        when(access.isAllowedAccessToPatientRecord(actor, 101)).thenReturn(true);
        when(access.hasPrivilegeReadOnly(actor, "_demographic", SecurityInfoManager.READ, "101")).thenReturn(true);
        var patients = mock(DemographicDao.class);
        when(patients.getDemographic("101")).thenReturn(person);
        var forms = mock(Rourke2009DAO.class);
        var config = mock(CarlosProperties.class);
        try (var spring = mockStatic(SpringUtils.class); var settings = mockStatic(CarlosProperties.class)) {
            settings.when(CarlosProperties::getInstance).thenReturn(config);
            spring.when(() -> SpringUtils.getBean(DemographicDao.class)).thenReturn(patients);
            spring.when(() -> SpringUtils.getBean(Rourke2009DAO.class)).thenReturn(forms);
            spring.when(() -> SpringUtils.getBean(SecurityInfoManager.class)).thenReturn(access);
            spring.when(() -> SpringUtils.getBean(ClinicDAO.class)).thenReturn(mock(ClinicDAO.class));
            spring.when(() -> SpringUtils.getBean(DataExportDao.class)).thenReturn(mock(DataExportDao.class));
            spring.when(() -> SpringUtils.getBean(PartialDateDao.class)).thenReturn(mock(PartialDateDao.class));
            spring.when(() -> SpringUtils.getBean(OscarLogDao.class)).thenReturn(mock(OscarLogDao.class));
            var table = new OriginalFormTable(mock(RecordDirectory.class), mock(FormCatalog.class));
            spring.when(() -> SpringUtils.getBean(OriginalFormTable.class)).thenReturn(table);
            try (var audit = mockStatic(LogAction.class)) {
                int index = 0;
                for (var row : rows) {
                    Path output = Files.createDirectory(work.resolve("pair-" + index++));
                    when(config.getProperty("DOCUMENT_DIR")).thenReturn(output.toString());
                    when(forms.findAllDistinctForms(101)).thenReturn(List.of(legacyRow(row)));
                    Files.write(output.resolve("legacy.xml"), legacyXml(actor, output));
                }
            }
        }
    }
}
