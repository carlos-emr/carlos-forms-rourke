# Rourke Baby Record editions for CARLOS

**Review packages only.** These directories are a migration inventory and a set of testable layouts. Clinical parity has yet to be established. Do not use this repository as a production installation or retire existing form code on the basis of a passing schema check.

This repository contains data for native CARLOS forms. It contains no eForms, executable templates, user records or deployment credentials.

## Rights and identity

Clinical material in each directory is subject to the applicable Rourke Baby Record agreement. Public access to the repository grants no additional rights to reproduce, distribute, modify or use an edition. Review the per-edition `LICENSE.md` and [the authors’ EMR guidance](https://www.rourkebabyrecord.ca/fair-use-authorization). The licence on the CARLOS renderer does not cover Rourke content.

The unnumbered chart entry remains **Rourke** and still resolves to `formRourke`. The directory suffix identifies the 2000 content for packaging. Preserve the numeric and p-prefixed historical page choices. Rourke 2009 has a separate OSCAR 19 historical page III background. OSCAR 19 build 5036 has no native Rourke 2020 route. No claim of OSCAR 2020 parity is made.

## Package contract

- `assets/questionnaire.json` is the draft FHIR R4 Questionnaire. Its items and mandatory CARLOS layout extension define the screen together. Separate `questionnaire-*.json` files preserve alternate layouts. An unsupported rendering-critical extension prevents data entry. These files contain no patient answers.
- `assets/geometry.json` in [rourke-2017](rourke-2017/assets/geometry.json) describes the four visit guides and the combined view. Its widgets and positions are embedded in the required Questionnaire layout. Each input key refers to one FHIR `linkId`. CARLOS supplies the components and clinical actions.
- `assets/capabilities.json` declares required features, review scenarios and known gaps. A candidate still needs independent CARLOS verification, installation policy and clinical review.
- `form.json` is the schema 2 compatibility projection of the Questionnaire. The new loader rebuilds it and checks for drift before rendering. Some layouts support review and exit only. A declared action describes the source behaviour. It cannot authorize a write.
- `assets/routes.json` records historical launch names, aliases, menu values and flags. These are lookup evidence. The CARLOS application resolves routes and enforces permissions.
- `assets/storage.json` inventories candidate column and relation mappings for five database profiles. A null variant indicates an absent table. An inventory cannot authorize SQL or prove import safety.
- `assets/workflow.json` records source-specific behaviours, dependencies or alternate presentations. `assets/qualification.json` lists outstanding evidence and the results of synthetic source GET requests. A successful GET only proves that the request returned a page. A zero count of named controls or an error requires review.
- `manifest.json` identifies the edition and release and binds all payload files by SHA-256. Verify the trusted repository revision independently. Stage only the selected package directories outside the web root. Keep a tested copy of every historical release.

## Installed candidate

The 2017 package is the first Rourke edition connected to the [configurable CARLOS host](https://github.com/carlos-emr/carlos/tree/feature/configurable-native-forms/docs/native-forms). The other four remain review definitions. The host preserves the original chart entries, subject to the applicable agreement. The project owner confirms historical and new 2017 records are covered. Installation uses reviewed local files without a licence prompt.

The screen, notes, symbols, graph choices, conversions, print coordinates and disclosure of answers with no printed slot belong to this edition. The host handles patient permissions and storage. Keep previous release bytes available for existing records. The public repository contains no patient data or signed agreement.

| Directory | Release | Screens | Bindings |
|---|---|---:|---:|
| [rourke-2017](rourke-2017/) | 2.2.0 | 4 | 1505 |

## Directory index

Counts refer to the primary configured layout. Multiple appearances, alternative historical layouts, hidden protocol fields and dynamically generated content can make the live control count different.

| Chart name | Directory | Pages | Layout bindings | Legacy table |
|---|---|---:|---:|---|
| Rourke | [rourke-2000](rourke-2000/) | 3 | 400 | `formRourke` |
| Rourke2006 | [rourke-2006](rourke-2006/) | 4 | 618 | `formRourke2006` |
| Rourke2009 | [rourke-2009](rourke-2009/) | 4 | 1217 | `formRourke2009` |
| Rourke2017 | [rourke-2017](rourke-2017/) | 4 | 1505 | `formRourke2017` |
| Rourke2020 | [rourke-2020](rourke-2020/) | 4 | 1551 | `formRourke2020` |
