#!/usr/bin/env python3
# Copyright (c) 2026 CARLOS Contributors. All Rights Reserved.
# SPDX-License-Identifier: AGPL-3.0-only
"""Rules of the Rourke Baby Record editions: formrourke*.jsp, Frm*Rourke*Record. The words of the guides are not part of this program, see LICENSE.md of each package."""
import re
from pathlib import Path

from behaviour import Behaviour
from facts import FACT, no_birth_date
from forms import form
from package import HERE, read
from rules import walk

GRAPHS = {'Graph Length and Weight': 'lengthWeight', 'Graph Head Circumference': 'head'}
TODAY, SEX = {'fact': 'today'}, {'fact': 'patient.sex'}
UNMEASURED = 'Measurements must be numeric and observation dates for each measurement are required'
BEFORE = {'record': 'savedBefore', 'release': '3.0.0'}  # the first release with the words of the paper
EXCLUSIVE = 'Breastfeeding (exclusive)*'
BIRTH = {'if': [{'le': [FACT, TODAY]}, FACT, None]}  # calcDate of the original made a date of anything


class Guide(Behaviour):
    """What all editions share."""
    NAME = 'patient.formattedName'  # with the alias of the chart
    REFRESHED = {'c_pName': 'Name', 'c_birthDate': 'Birth Date'}
    VISITS = ('p1_%s1w', 'p1_%s2w', 'p1_%s1m', 'p2_%s2m', 'p2_%s4m', 'p2_%s6m', 'p3_%s9m', 'p3_%s12m', 'p3_%s15m', 'p4_%s18m', 'p4_%s24m', 'p4_%s48m')
    DATE_FORMAT = 'dd/mm/yyyy'
    WORDED = {}  # {question: (words of the original, words of the paper)}: RCOR-10, RCOR-11
    GROWTH_LINK, CHECKED = False, True
    PRINTED = None  # selection of the report that the button Print always had

    def originals(self, page, count):
        # From 2009 on one file includes the file of each page.
        return [f'formrourke{self.id[-4:]}p{page[-1]}', *super().originals(page, count)]

    def after_translation(self, form, texts):
        if not self.layout.suffix:
            form['license'] = self.layout.manifest['license']
            form['release'] = '3.0.3' if self.id == 'rourke-2009' else '3.0.2'
        # RCOR-22: editions reuse message keys. Never apply a translation to a changed question.
        corrections = read(Path(__file__).with_name('corrections') / 'translations.json')
        for key, entry in corrections.items():
            if key not in texts['en']:
                continue
            if texts['en'][key] != entry['en']:
                raise ValueError(f'{self.id}: review translations for {key}')
            for language, text in entry.items():
                if language != 'en':
                    texts.setdefault(language, {})[key] = text

    def retype(self):
        super().retype()
        self.number_text.clear()  # feet and inches are typed into these boxes, and a double click makes centimetres of them

    def rules(self, questions):
        new = lambda key, value, **more: self.prefills.update({key: {'item': key, 'value': value, **more}}) if key in questions else None
        new('c_pName', {'fact': self.NAME})
        new('c_birthDate', BIRTH, missing=no_birth_date())
        new('c_fsa', {'if': [{'ge': [{'length': {'fact': 'patient.postal'}}, 6]}, {'slice': [{'replace': [{'fact': 'patient.postal'}, ' ', '']}, 0, 3]}, None]})
        # A mark for the sex that the chart says. The original marked male for everything that is not F (open-decisions.md).
        new('c_male', {'if': [{'eq': [SEX, 'M']}, 'x', None]}, overflow='blank')
        new('c_female', {'if': [{'eq': [SEX, 'F']}, 'x', None]}, overflow='blank')
        for key in ('c_APGAR1min', 'c_APGAR5min'):
            if questions.get(key, {}).get('type') == 'choice':
                new(key, '-1')
        for key, field in self.fields.items():
            if field.get('emptyHint'):
                new(key, True)  # setDefaultValues, for a new record. An old one keeps the difference between "not discussed" and nothing recorded.
        shown = {key: label for key, label in self.REFRESHED.items() if key in questions}
        if shown:
            # The original replaced them when a record was opened, with the message "Synchronizing demographic information". A chart with one part of the
            # name has none that could stand for the whole name of the record.
            whole = {'c_pName': lambda value: {'if': [{'allAnswered': [{'fact': 'patient.lastName'}, {'fact': 'patient.firstName'}]}, value, None]}}
            self.refresh = {'items': [{'item': key, 'value': whole.get(key, lambda value: value)(self.prefills[key]['value']), 'label': label} for key, label in shown.items()]}
        self.lifecycle['confirmSave'] = {'save': self.message('Are you sure you want to save this form?'), 'saveExit': self.message('Are you sure you wish to save and close this window?')}
        self.measured(questions)

    def measured(self, questions):
        """checkMeasures: a measurement is a number and needs the date of its visit."""
        valid = []
        for number, visit in enumerate(self.VISITS, 1):
            date = visit % 'date'
            keys = [key for key in (visit % stem for stem in ('ht', 'wt', 'hc', 'bmi')) if key in questions]
            if not keys or questions.get(date, {}).get('type') != 'date':
                continue
            # The original asked isNaN, which also takes ".5" and "5.".
            usable = [{'or': [{'missing': {'item': key}}, {'answered': {'number': {'item': key}}},
                              {'and': [{'ne': [{'item': key}, '.']}, {'answered': {'number': {'concat': ['0', {'item': key}, '0']}}}]}]} for key in keys]
            valid.append({'and': [*usable, {'or': [{'answered': {'item': date}}, {'not': {'anyAnswered': [{'item': key} for key in keys]}}]}]})
            self.checks.append({'id': f'visit-{number}', 'items': [date, *keys], 'severity': 'error', 'scope': 'edited', 'message': self.message(UNMEASURED), 'valid': valid[-1]})
        self.derived['measured'] = {'value': {'and': valid}}
        lengths = [key for visit in self.VISITS for key in (visit % 'ht', visit % 'hc') if key in questions]
        weights = [key for visit in self.VISITS for key in (visit % 'wt',) if key in questions]
        if lengths:
            self.metric([*(key for key in ('c_length', 'c_headCirc') if key in questions), *lengths], [*(key for key in ('c_birthWeight', 'c_dischargeWeight') if key in questions), *weights])

    def metric(self, lengths, weights):
        """htEnglish2Metric, wtEnglish2Metric: a double click converts what was typed in the older units."""
        value = {'var': 'answer'}
        feet, rest = ({'at': [{'split': [value, "'"]}, index]} for index in (0, 1))
        inches = {'first': [{'at': [{'split': [rest, '"']}, 0]}, '0']}
        centimetres = {'text': {'round': [{'add': [{'mul': [{'number': feet}, 30.48]}, {'mul': [{'number': inches}, 2.54]}]}, 1]}}
        kilograms = {'text': {'round': [{'mul': [{'number': value}, 0.4536]}, 1]}}
        for name, keys, metric, words in (('toCentimetres', lengths, centimetres, self.LENGTH), ('toKilograms', weights, kilograms, self.WEIGHT)):
            unready, question = words(value, feet, inches, metric)
            self.commands[name] = {'arguments': {'answer': 'item'}, 'steps': [
                *({'do': 'alert', 'when': when, 'message': message, 'stop': True} for when, message in unready), {'do': 'confirm', 'message': {'value': {'concat': question}}},
                {'do': 'assign', 'assign': [{'item': value, 'value': metric}]}]}
            self.events.append({'on': 'doubleClick', 'items': keys, 'command': {'name': name, 'with': {'answer': {'var': 'item'}}}})

    # G37: only digits and one point are converted, and for a length the marks of feet and inches. The original read "-7.9" and "7.9 lb" as numbers.
    DIGITS = '0123456789.'

    @classmethod
    def plain(cls, metric, *parts):
        return {'and': [{'answered': metric}, {'consistsOf': [{'concat': list(parts)}, cls.DIGITS]}]}

    @classmethod
    def LENGTH(cls, value, feet, inches, metric):
        ways = [{'eq': [value, {'concat': [feet, "'", *rest]}]} for rest in ([], [inches], [inches, '"'])]
        return [({'not': {'and': [{'or': ways}, cls.plain(metric, feet, inches)]}}, "You must enter height in feet'inches format for conversion")], \
            ['Are you sure you want to change ', feet, ' feet ', inches, ' inch(es) to ', metric, 'cm?']

    @classmethod
    def WEIGHT(cls, value, feet, inches, metric):
        return [({'not': cls.plain(metric, value)}, 'Enter a weight in pounds, such as 7.9.')], ['Are you sure you want to change ', value, ' pounds to ', metric, 'kg?']

    # ---- charts of the growth

    def setup(self):
        super().setup()
        growth = read(f'{HERE}/reports/{self.layout.id}/growth-sources.json', {})
        self.derived.update(growth.get('derived', {}))
        self.operations.update(growth.get('operations', {}))

    def graph(self, name):
        """onGraph: the chart of the girls for F, of the boys for anything else. For a chart without a sex the clinician chooses."""
        known = {'in': [SEX, ['F', 'M']]}
        draw = lambda selection, when: {'do': 'print', 'when': when, 'report': 'print', 'selection': selection, 'save': 'never'}
        checked = [{'do': 'alert', 'when': {'not': {'derived': 'measured'}}, 'message': self.message(UNMEASURED), 'stop': True}] if self.CHECKED else []
        # G46: nobody may take the date of today's chart for the one of the record. An expression cannot tell a damaged date (2020-00-15) from an empty one yet, so both ask.
        borrowed = {'do': 'confirm', 'when': {'and': [{'missing': {'item': 'c_birthDate'}}, {'answered': FACT}]}, 'message': {'value': {'concat': [
            'This record has no usable date of birth. The ages on the chart would be counted from the date of birth in the chart of the patient, ', {'format': [FACT, 'yyyy/MM/dd']}, '. Draw it?']}}}
        return self.action(name, *checked, borrowed, draw(name, known), {'do': 'stop', 'when': known},
                           {'do': 'choose', 'title': 'The chart of this patient has no sex F or M. Which growth chart?', 'as': 'chart', 'options': [{'label': 'Girls', 'value': 'F'}, {'label': 'Boys', 'value': 'M'}]},
                           draw(name + 'Girls', {'eq': [{'var': 'chart'}, 'F']}), draw(name + 'Boys', {'eq': [{'var': 'chart'}, 'M']}), readOnly=True)

    # ---- asked by the layout converter

    def button(self, screen, node, text):
        if text == 'About':
            return self.about()
        if text == 'Print All':
            return self.print_command(screen, 'all')
        if text in GRAPHS:
            return self.graph(GRAPHS[text])
        return super().button(screen, node, text)

    def print_command(self, screen, selection=None):
        return super().print_command(screen, selection or self.PRINTED)

    def about(self):
        return self.action('about', {'do': 'alert', 'message': 'About Rourke: www.rourkebabyrecord.ca'}, readOnly=True)

    def special_display(self, screen, node, paper, source):
        if source['value'] == 'sex':
            made = {'kind': 'value', 'value': {'map': [SEX, {'F': 'Female', 'M': 'Male'}]}, 'empty': '\u2014', 'classes': []}
            self.displays['sex'] = [made['value']]
            if 'tag' in node:
                screen.decorate(made, node, paper, 'span')
            return screen.finish(made)
        return self.age(screen, node, paper) if source['value'] == 'age' else super().special_display(screen, node, paper, source)

    UNITS = ('days', 'weeks', 'months', 'years')

    def first_unit(self):
        """[(condition, unit that the age is shown in at first)]"""
        return [(None, 'days')]

    def age(self, screen, node, paper):
        """
        calcAge: the age in days, and in the next unit after each click. RCOR-02: completed units. The original wanted a double click, which a keyboard
        does not have.
        """
        birth, out = {'item': 'c_birthDate'}, []
        for when, first in self.first_unit():
            boxes = []
            for index, unit in enumerate(self.UNITS):
                after, reached = self.UNITS[(index + 1) % len(self.UNITS)], {'age': [birth, TODAY, unit]}
                name = lambda unit: f'age-{unit}' if when is None else f'age-{first}-{unit}'
                command = self.action(f'ageIn{after.capitalize()}' + ('' if when is None else 'From' + first.capitalize()), {'do': 'toggle', 'regions': [name(unit)], 'show': False},
                                      {'do': 'toggle', 'regions': [name(after)], 'show': True}, readOnly=True)
                box = {'kind': 'element', 'tag': 'span', 'region': name(unit), 'command': command, 'attributes': {'title': f'Show the age in {after}'}, 'classes': [],
                       'items': [{'kind': 'value', 'value': {'if': [{'missing': reached}, None, {'concat': [{'text': reached}, ' ' + unit]}]}, 'empty': 'N/A'}]}
                if unit != first:
                    box['collapsed'] = True
                screen.decorate(box, node, paper, 'span')
                boxes.append(screen.finish(box))
            out += boxes if when is None else [{'kind': 'element', 'tag': 'span', 'when': when, 'items': boxes}]
        return out

    def element(self, node, screen, source):
        """A caption that opens the notes of the guide, a page of the clinic's references or the measurements of the chart."""
        command = None
        if source.get('notes'):
            notes = self.flow['referenceNotes'].rsplit('/', 1)[-1]
            self.layout_media(notes)
            command = self.open_link('notes', 'asset', **{'with': {'path': 'assets/' + notes}, 'asset': 'assets/' + notes})
        elif source.get('reference'):
            topic = source['reference']
            command = self.open_link('reference' + topic.removeprefix('n_')[:1].upper() + topic.removeprefix('n_')[1:], 'reference', **{'with': {'name': 'resource', 'topic': topic}})
        elif source.get('kind') == 'caption' and source.get('target') in self.fields:
            kind = self.fields[source['target']]['measurement']
            command = {'name': 'measurement', 'with': {'answer': source['target'], 'kind': kind}}
        if command:
            node['command'] = command
            for name in ('role', 'tabindex'):
                node.get('attributes', {}).pop(name, None)
            if not node.get('attributes'):
                node.pop('attributes', None)
        return None

    def layout_media(self, name):
        self.screen.media[name] = f'{self.layout.path}/assets/{name}'

    def after_layout(self, out):
        tones = False
        for page in out['pages']:
            for node in walk(page):
                if node.get('tag') == 'tr':
                    tones |= self.tone(node)
                if node.get('kind') == 'field' and self.fields.get(node['item'], {}).get('emptyHint'):
                    node.get('attributes', {}).pop('title', None)  # the hint of the page before anything was answered
                    if node.get('attributes') == {}:
                        del node['attributes']
        if tones:
            out['styles'] += [{'select': '.evidence-amber', 'set': {'background-color': '#fdd017'}}, {'select': '.evidence-red', 'set': {'background-color': '#c11b17'}},
                              *({'select': f'.evidence-red {tag}', 'set': {'color': '#ffffff'}, 'important': True} for tag in ('span', 'i', 'b'))]

        for stem, words in self.WORDED.items():
            self.reworded(out, stem, *words)
        self.charted(out)
        self.unlike_the_chart(out)

    def unlike_the_chart(self, out):
        """G46: nothing is offered from a date of birth that is not whole, but its known parts can show that the record has another one."""
        own = {'item': 'c_birthDate'}
        parts = [(name, {'fact': f'patient.birth{name}'}, {'format': [own, form]}) for name, form in (('Year', 'yyyy'), ('Month', 'MM'), ('Day', 'dd'))]
        unlike = [{'and': [{'answered': part}, {'ne': [{'number': part}, {'number': mine}]}]} for _, part, mine in parts]
        holder, at = next((node['items'], at) for page in out['pages'] for node in walk(page) for at, child in enumerate(node.get('items', []))
                          if isinstance(child, dict) and child.get('kind') == 'field' and child['item'] == 'c_birthDate')
        known = {'join': [', ', *({'if': [{'answered': part}, {'concat': [name.lower() + ' ', part]}, None]} for name, part, _ in parts)]}
        holder.append({'kind': 'element', 'tag': 'div', 'when': {'and': [{'not': {'record': 'isNew'}}, {'answered': own}, {'missing': FACT}, {'or': unlike}]}, 'items': [
            {'kind': 'value', 'value': {'concat': ['The chart has another date of birth, which is not complete: ', known, '.']}}]})

    def reworded(self, out, stem, old, new):
        """The words of the paper. An answer to the old words says so."""
        keys = [key for key in out['controls'] if re.fullmatch(stem + '(Ok|OkConcerns|No|NotDiscussed)?', key)]
        row = next(node for page in out['pages'] for node in walk(page) if node.get('tag') == 'tr' and not any(child.get('tag') == 'tr' for item in node['items'] for child in walk(item))
                   and any(child.get('item') == keys[0] for child in walk(node)))
        holder, at = next((node['items'], at) for node in walk(row) for at, child in enumerate(node.get('items', [])) if isinstance(child, str) and old in child)
        holder[at] = holder[at].replace(old, new)
        if not new:
            # Only the first of two lines goes: its link and the line break behind it.
            lines = next(node['items'] for node in walk(row) if any(isinstance(child, dict) and child.get('items') is holder for child in node.get('items', [])))
            first = next(index for index, child in enumerate(lines) if child.get('items') is holder)
            lines[first + 1:first + 3] = [{**lines[first], 'items': lines[first + 2]['items']}]
            del lines[first]
        cell = next(child for child in row['items'] if any(node.get('items') is holder for node in walk(child))) if new else row['items'][-1]
        cell['items'].append({'kind': 'element', 'tag': 'div', 'when': {'and': [BEFORE, {'anyAnswered': [{'item': key} for key in keys]}]}, 'items': [f'answered as: {old}']})
        for key in keys:
            label = out['controls'][key]['label']
            if ' (exclusive)' in label:
                out['controls'][key]['label'] = label.replace(' (exclusive)', '')
            elif (name := self.NAMED.get(stem)) and name in label:
                out['controls'][key]['label'] = label.replace(name, new.strip())

    NAMED = {}

    def charted(self, out):
        """The charts of a new record had nothing to draw, so its page had no buttons for them. Before them stands the link to the growth form."""
        for page in out['pages']:
            for node in list(walk(page)):
                for at, child in enumerate(list(node.get('items', []))):
                    graphs = [button for button in child.get('items', []) if isinstance(button, dict) and button.get('command') in GRAPHS.values()] if isinstance(child, dict) else []
                    if not graphs:
                        continue
                    if self.SAVED_ONLY:
                        for button in graphs:
                            button['when'] = {'not': {'record': 'isNew'}}
                    if self.GROWTH_LINK:
                        link = {'kind': 'button', 'command': self.open_link('growthChart', 'form', **{'with': {'name': 'Growth 0-36m'}}), 'label': 'Growth Chart Avail', 'appearance': 'link',
                                'style': {'color': '#ff0000', 'font-weight': 'bold', 'text-decoration': 'underline'}, 'when': {'gt': [{'countRows': [{'result': 'growthRecord'}]}, 0]}}
                        node['items'].insert(at, {'kind': 'element', 'tag': child['tag'], 'items': [link]})

    SAVED_ONLY = True

    def tone(self, row):
        """setColour: the caption behind a group of answers gets the colour of the answer, by the level of evidence."""
        found, cells = False, [cell for cell in row.get('items', []) if isinstance(cell, dict) and cell.get('tag') == 'td']
        keys = []
        for cell in cells:
            inside = [node['item'] for node in walk(cell) if node.get('kind') == 'field']
            if inside:
                keys += inside
                continue
            shades = {}
            for key in keys:
                if self.fields[key].get('shade'):
                    shades.setdefault(self.fields[key]['shade'], []).append({'item': key})
            keys = []
            if not shades:
                continue
            cell['classes'] = [name for name in cell.get('classes', []) if not name.startswith(('amber', 'red'))]
            if not cell['classes']:
                del cell['classes']
            cell['styleWhen'] = [{'when': items[0] if len(items) == 1 else {'or': items}, 'classes': ['evidence-' + shade]} for shade, items in shades.items()]
            found = True
        return found


@form('rourke-2000')
class Guide2000(Guide):
    """Records that were last seen on the pages 1, 2 and 3 instead of p1, p2 and p3 have other questions (formrourke1.jsp to formrourke3.jsp)."""
    PRESENTED = True
    DATE_FORMAT, SAVED_ONLY, CHECKED = '', False, False
    NAME, REFRESHED = 'patient.fullName', {}  # FrmRourkeRecord wrote "last, first" once and never again

    def measured(self, questions):
        """No check and no conversion on these pages."""

    def printed_columns(self, screen, look):
        super().printed_columns(screen, look)
        if 'c_lastVisited' in screen.placed:
            return
        screen.page, screen.placed['c_lastVisited'] = 1, 1
        self.recorded_column(screen, 'c_lastVisited', 'hidden')
        screen.controls['c_lastVisited']['group'] = 'details'
        look['controls']['c_lastVisited'] = screen.controls['c_lastVisited']
        look['pages'][0]['items'].append({'kind': 'field', 'item': 'c_lastVisited'})

    def registration(self, out):
        out['presentations'] = [{'alternate': 'numeric', 'origins': ['carlos', 'oscar19', 'unknown'], 'when': {'in': [{'item': 'c_lastVisited'}, ['1', '2', '3']]}}]
        for path in out['aliases']['paths']:
            if path['path'][-1] in '123':
                path['page'] = f'page-{path["path"][-1]}'


@form('rourke-2006')
class Guide2006(Guide):
    NAME = 'patient.fullName'
    WORDED = {'p2_breastFeeding6m': (EXCLUSIVE, 'Breastfeeding* - initial introduction of solids'), 'p3_breastFeeding9m': (EXCLUSIVE, 'Breastfeeding*/'),
              'p4_breastFeeding18m': (EXCLUSIVE, 'Breastfeeding*')}

    def about(self):
        """formRourke2006intro.html"""
        tags = {'h2': 'h2', 'h3': 'h3', 'li': 'li'}
        items, listed = [], None
        for part in read(f'{self.layout.path}/{self.flow["introduction"]}')['paragraphs']:
            if part['kind'] == 'li':
                if listed is None:
                    listed = {'kind': 'element', 'tag': 'ul', 'items': []}
                    items.append(listed)
                listed['items'].append({'kind': 'element', 'tag': 'li', 'items': [part['text']]})
            else:
                listed = None
                items.append({'kind': 'element', 'tag': tags.get(part['kind'], 'p'), 'items': [part['text']]})
        return self.action('about', {'do': 'help', 'title': 'About Rourke', 'items': items}, readOnly=True)


@form('rourke-2009')
class Guide2009(Guide):
    """The four guides stand side by side. Print has always printed all of them (formrourke2009complete.jsp 255-264)."""
    REFRESHED = {**Guide.REFRESHED, 'c_fsa': 'Postal code (first 3 characters)'}
    WORDED = {'p2_breastFeeding6m': (EXCLUSIVE, ''), 'p3_breastFeeding9m': (EXCLUSIVE, 'Breastfeeding*/'), 'p4_breastFeeding18m': (EXCLUSIVE, 'Breastfeeding*'),
              'p3_shuffles': ('Crawls up a few stairs/steps', 'Crawls or \u2018bum\u2019 shuffles')}
    NAMED = {'p3_shuffles': 'Shuffles'}
    PRINTED, GROWTH_LINK = 'all', True

    def navigation(self, mode, geometry, pages):
        return {'style': 'none', 'show': 'spread', 'alignRows': True}


class Guide2017(Guide2009):
    """FormRourke2017, FormRourke2020: the row has the texts and the measurements. Each box that is ticked has a row in form_boolean_value, like the original's createBooleanValueMapFromFormProperties."""

    WORDED = {'p2_breastFeeding6m': (EXCLUSIVE, 'Breastfeeding* \u2013 introduction of solids*')}

    def navigation(self, mode, geometry, pages):
        return {'style': 'tabs', 'show': 'one', 'combined': 'All', 'alignRows': True}

    def rules(self, questions):
        super().rules(questions)
        # forms-timed-autosave.js: a new revision when nothing was changed for two ticks of 10 seconds. OSCAR 19 names the script but does not have it (RCOR-18).
        self.lifecycle['autosave'] = {'mode': 'revision', 'seconds': 20}
        self.measurement_command(sorted({field['measurement'] for field in self.fields.values() if field.get('measurement')}))

    def after_layout(self, out):
        super().after_layout(out)
        out['controls']['c_startOfGestation']['size'] = len(self.DATE_FORMAT)  # RCOR-19

    def storage_field(self, key, question):
        if question['type'] == 'boolean':
            return {'child': 'flags', 'key': [key], 'cleared': 'remove', 'unset': 'absent'}
        return {'column': 'start_of_gestation'} if key == 'c_startOfGestation' else None

    def storage(self, out):
        table = self.layout.storage['parent']['table']
        out['children'] = {'flags': {'kind': 'flags', 'owner': 'form_id', 'match': {'form_name': table}, 'key': ['field_name'], 'value': 'value'}}


@form('rourke-2017')
class GuideWithNotes(Guide2017):
    """Two texts of the pages have no column. CARLOS keeps them beside the record since V1.0.59.100, also when they come from the original pages."""
    NOTES = ('p3_immunization', 'p4_immunization')

    def storage_field(self, key, question):
        return {'child': 'notes', 'key': [key], 'codec': 'text', 'cleared': 'remove', 'unset': 'absent'} if key in self.NOTES else super().storage_field(key, question)

    def storage(self, out):
        super().storage(out)
        out['children']['notes'] = {'kind': 'cells', 'owner': 'form_id', 'patient': 'demographic_no', 'match': {'form_class': 'Rourke2017'}, 'key': ['note_key'], 'value': 'note_text',
                                    'author': 'lastUpdateUser', 'edited': 'lastUpdateDate', 'optional': True}


@form('rourke-2020')
class Guide2020(Guide2017):
    """formrourke2020complete.jsp has a unit of the age that fits the child, and other words for the conversions."""
    GROWTH_LINK = False

    def first_unit(self):
        months = {'age': [{'item': 'c_birthDate'}, TODAY, 'months']}
        return [({'or': [{'missing': months}, {'lt': [months, 1]}]}, 'days'), ({'and': [{'ge': [months, 1]}, {'lt': [months, 24]}]}, 'months'), ({'ge': [months, 24]}, 'years')]

    @classmethod
    def LENGTH(cls, value, feet, inches, metric):
        tried = 'You have attempted to convert the value in this field from imperial to metric.\n\n'
        return [({'missing': value}, tried + "There is no value though. Please enter a value in feet (e.g. 5'8\") and try again."),
                ({'not': {'and': [{'or': [{'eq': [value, {'concat': [feet, "'", *rest]}]} for rest in ([], [inches, '"'])]}, cls.plain(metric, feet, inches)]}}, tried + "The value is not in exactly this format though #'#\" (e.g. 5'8\"). Please try again.")], \
            ['You have triggered an tool that converts values from imperial to metric automatically.\n\nAre you sure you want to replace ', value, ' with ', metric, '?']

    @classmethod
    def WEIGHT(cls, value, feet, inches, metric):
        tried = 'You have attempted to convert the value in this field from pounds to kilograms.\n\n'
        return [({'missing': value}, tried + 'There is no value though. Please enter a value in pounds (e.g. 7.9) and try again.'),
                ({'not': cls.plain(metric, value)}, tried + 'The value does not appear to be numeric though. Please enter a value in pounds (e.g. 7.9) and try again.')], \
            ['You have triggered an tool that converts values from pounds to kilograms automatically.\n\nAre you sure you want to replace ', value, ' with ', metric, '?']

    def storage(self, out):
        super().storage(out)
        # The earlier program continued only a visit that was not archived (LegacyRourkeRevision).
        out['record']['readOnlyWhen'] = {'column': 'archived', 'not': ['0']}
