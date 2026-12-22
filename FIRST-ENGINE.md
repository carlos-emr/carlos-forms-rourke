# Rourke Baby Record editions for CARLOS

**Review packages only.** These directories are a migration inventory and a set of testable layouts. Clinical parity has yet to be established. Do not use this repository as a production installation or retire existing form code on the basis of a passing schema check.

This repository contains data for native CARLOS forms. It contains no eForms, executable templates, user records or deployment credentials.

## Rights and identity

Clinical material in each directory is subject to the applicable Rourke Baby Record agreement. Public access to the repository grants no additional rights to reproduce, distribute, modify or use an edition. Review the per-edition `LICENSE.md` and [the authors’ EMR guidance](https://www.rourkebabyrecord.ca/fair-use-authorization). The licence on the CARLOS renderer does not cover Rourke content.

The unnumbered chart entry remains **Rourke** and still resolves to `formRourke`. The directory suffix identifies the 2000 content for packaging. Preserve the numeric and p-prefixed historical page choices. Rourke 2009 has a separate OSCAR 19 historical page III background. OSCAR 19 build 5036 has no native Rourke 2020 route. No claim of OSCAR 2020 parity is made.

## CARLOS specification v1

Every current FHIR R4 Questionnaire, including each alternate layout, declares
`https://carlos-emr.github.io/native-forms/StructureDefinition/native-questionnaire|1.0.0`
as its sole `meta.profile` entry. The server supports this exact profile.
`Questionnaire.version` identifies the individual package release and matches
`manifest.json`. A package release of 2.x still uses specification v1.

This release changes metadata only. Preserve the previous complete package
and its trusted manifest digest for earlier visits. Never add a profile
to an archived resource in place. Retain each original ledger reference.

## Package contract

- `assets/questionnaire.json` is the draft FHIR R4 Questionnaire. Its items and mandatory CARLOS layout extension define the screen together. Separate `questionnaire-*.json` files preserve alternate layouts. An unsupported rendering-critical extension prevents data entry. These files contain no patient answers.
- `assets/geometry.json` in [rourke-2017](rourke-2017/assets/geometry.json) describes the four visit guides and the combined view. Its widgets and positions are embedded in the required Questionnaire layout. Each input key refers to one FHIR `linkId`. CARLOS supplies the components and clinical actions.
- `assets/capabilities.json` declares required features, review scenarios and known gaps. A candidate still needs independent CARLOS verification, installation policy and clinical review.
- `form.json` is the schema 2 compatibility projection of the Questionnaire. The new loader rebuilds it and checks for drift before rendering. Some layouts support review and exit only. A declared action describes the source behaviour. It cannot authorize a write.
- `assets/routes.json` records historical launch names, aliases, menu values and flags. These are lookup evidence. The CARLOS application resolves routes and enforces permissions.
- `assets/storage.json` inventories candidate column and relation mappings for five database profiles. A null variant indicates an absent table. An inventory cannot authorize SQL or prove import safety.
- `assets/workflow.json` records source-specific behaviours, dependencies or alternate presentations. `assets/qualification.json` lists outstanding evidence and the results of synthetic source GET requests. A successful GET only proves that the request returned a page. A zero count of named controls or an error requires review.
- `manifest.json` identifies the edition and release and binds all payload files by SHA-256. Verify the trusted repository revision independently. Stage only the selected package directories outside the web root. Keep a tested copy of every historical release.

## Rourke 2009 layout review

Version 2.0.1 retains the 2.0.0 layout and describes all four guides and their combined view. An isolated Ontario trial reopened every one of the 1,217 answers on each of four revisions. The continuation labels cover answers with no placement in the historical PDF. The stock form has 1,227 columns on a nontransactional table. The trial used separate transactional tables, an immutable archive, and a read projection. This release remains outside the deployment catalogue pending review of the historical print template, BC-specific answers, exports, recovery and installation compatibility.

## Installed candidates

The unnumbered Rourke, 2006, 2017 and 2020 packages are candidates for [synthetic CARLOS qualification](https://github.com/carlos-emr/carlos/tree/feature/native-forms-2026.08/docs/native-forms). The unnumbered form keeps separate layouts and questionnaire identifiers for the three regular screens and three historical numeric screens. Its entry point and chart label are unchanged. Verify the 400 and 419 bindings separately. The numeric layout restores unresolved labels and styles. Review historical references before clinical use.

The 2006 entry point resumes the last recorded guide. Check navigation across all four guides, the 39 unit conversions, the reference notes and the charts against historical measurements. A revision retains its recorded identity. The host shows any mismatch with the current patient record.

The screen, notes, symbols, graph choices, conversions, print coordinates and disclosure of answers with no printed slot belong to each edition. The host handles patient permissions and storage. Keep previous release bytes available for existing records. The public repository contains no patient data or signed agreement.

| Directory | Release | Screens | Bindings |
|---|---|---:|---:|
| [rourke-2000](rourke-2000/) | 2.0.2 | 3 + 3 | 400 / 419 |
| [rourke-2006](rourke-2006/) | 2.0.1 | 4 | 618 |
| [rourke-2017](rourke-2017/) | 2.2.2 | 4 | 1505 |
| [rourke-2020](rourke-2020/) | 2.0.2 | 4 | 1551 |

Release 2.0.1 of the unnumbered Rourke restores one word in the feeding prompt on the first numeric guide. The chart label, field names and storage mappings remain the same. Keep the 2.0.0 package available for records pinned to that release.

## Corrected 2017 and 2020 print layouts

Rourke 2017 release 2.2.1 and Rourke 2020 release 2.0.1 correct misplaced
answers on the paper guides. The 2020 layout also restores two missing
positions on Guide II and six physical examination captions on the note
sheets. In the 2017 layout, 54 previously unplaced notes now print on
continuation sheets for their selected guides. Blank answers add no pages.
Both editions retain the same screen fields, answer keys, storage
bindings and background images.

Keep earlier packages for records bound to those releases. Install the
corrected release alongside them for reprints. Previously generated PDFs
remain as issued. When reviewing one, compare the marks with the saved
answers in the chart. The original layout could put a check or cross on
a neighbouring question.

The 2020 candidate keeps Guide III and IV immunization notes on the original parent row. It preserves historical Guide V fields during edits and treats archived records as read-only. The four editable guides include 60 column actions. The printed report adds note sheets for selected guides with populated supplementary fields. Validate historical records, chart workflows and printed output against local requirements before deployment.

## Directory index

Counts refer to the primary configured layout. Multiple appearances, alternative historical layouts, hidden protocol fields and dynamically generated content can make the live control count different.

| Chart name | Directory | Pages | Layout bindings | Legacy table |
|---|---|---:|---:|---|
| Rourke | [rourke-2000](rourke-2000/) | 3 | 400 | `formRourke` |
| Rourke2006 | [rourke-2006](rourke-2006/) | 4 | 618 | `formRourke2006` |
| Rourke2009 | [rourke-2009](rourke-2009/) | 4 | 1217 | `formRourke2009` |
| Rourke2017 | [rourke-2017](rourke-2017/) | 4 | 1505 | `formRourke2017` |
| Rourke2020 | [rourke-2020](rourke-2020/) | 4 | 1551 | `formRourke2020` |
