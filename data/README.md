# Connecting the Dots — data directory

## Latest dated observation · 24 December 2026

The new CSV and JSON compare every stable APS record with the 4 December analytical snapshot. The Atlas still uses that explicitly dated 4 December snapshot. New source evidence and IANA root list are packaged separately; historical sources and RR3 are unchanged.

## Current APS follow-up · acquired 4 December 2026

`applications_2026_aps_followup_20261204.csv` is the current normalized official APS public export. Provenance is in `applications_2026_aps_followup_20261204_provenance.json`, the complete comparison in `round_2026_followup_20261204.json`, and original response bytes and corroborating sources under `evidence/round-2026-followup-20261204/`. The CSV was acquired at 21:30:12.611556 UTC; its acquisition is not a publication or application-event timestamp.

The export retains 2,783 records, 1,614 base application families and 1,169 related -R records, with no added or removed IDs. It yields 1,522 Active and 92 Withdrawn families, including 31 further Active → Withdrawn changes compared with 27 November. Change Request flags turn TRUE in 172 records belonging to 99 families; Comments flags turn TRUE in five records from five families. Overall, 202 rows and 129 families change. These sets overlap and cannot be added together. The acquired request lists contain 93 occurrences across 93 families, sharing 15 distinct request IDs; six labelled families have empty public lists. Families, records and requests are distinct units.

APS Statistics published at 21:26:45.747 UTC and acquired at 21:30:00.424015 UTC separately reports 1,615 applications: 1,523 Active and 92 Withdrawn, with 481 applicants, 1,127 unique primary strings and nine variants. Both sources now show 92 withdrawals; Statistics still has one additional total and Active application. That difference is preserved without assigning an identity or cause. The .wdo public summary retains its last published administrative-check statement of 7 October; it does not reveal the current internal state.

For .lugano (`CDL2651T-T31516`), only the Change Request flag differs from the 27 November CSV. The string, Active status and String Evaluation Processing stage are unchanged. Its summary was last published on 30 November at 23:30:08.918 UTC; the acquired public Change Requests list is empty. The observation does not establish the request's content, submission date or outcome.

The current graph derives 213 identical-string groups with 615 active applications. Its 1,516 active new-primary applications cover 1,114 distinct strings; six existing-TLD variant-only applications are separate. The 152 selected replacements remain unchanged. The official contention CSV dated 17 November is byte-identical on recheck and retains 226 sets / 705 rows. Five singular/plural notifications are separately published in ICANN's register, with no determination in those rows; FALSE export flags do not establish absence of notifications. The append-only observation history contains 13,915 rows across five dated snapshots.

The current technical package follows `currentDataPackPath` in [publication.json](../publication.json). Previous observations and packages, original evidence and RR1/RR2/RR3 keep their bytes and dates. The [4 December source review](https://github.com/robertbregy/Connecting-the-Dots/blob/main/docs/aps-followup-2026-12-04.md) also documents ICANN's 3 December refund and operational-pause notice. The sections below are historical descriptions of their own snapshots.

## Previous APS follow-up · acquired 27 November 2026

`applications_2026_aps_followup_20261127.csv` is the current normalized public APS export. Its provenance is recorded in `applications_2026_aps_followup_20261127_provenance.json`; the source comparison is in `round_2026_followup_20261127.json`, with unchanged raw source bytes and supporting observations under `evidence/round-2026-followup-20261127/`. Acquisition time (14:08 UTC) is not a publication date: the CSV supplies no export publication timestamp.

Compared by Application ID with the separately preserved 22 November export, 42 rows change from Active to Withdrawn and 36 Change Request flags change from false to true. No IDs are added or removed. The same 2,783 rows represent 1,614 base application families and 1,169 replacement records. The current graph derives 1,553 active and 61 withdrawn families from the export; these are **calculations on official data**, not ICANN-declared aggregate totals. The 152 selected replacement records are unchanged in this comparison.

APS Statistics, published on 27 November at 13:39:14.999 UTC and acquired at 14:08:10.671025 UTC, independently declares 1,615 applications, 481 applicants, 1,543 Active and 72 Withdrawn. The statistics/export differences are preserved without causal reconciliation or attribution to unobserved application IDs. An unchanged .wdo page documents its last published administrative-check status, not a current internal status or an explanation of these differences.

The current graph derives 222 exact-primary-string overlap groups containing 650 active applications. These are project calculations, not updated official contention sets. The separately dated official String Confirmation file retains 226 sets / 705 application rows. Individual summary publication dates are not withdrawal event dates; approved change requests are not approvals of the applications themselves. APS updates are not real time.

The current technical package is selected by `currentDataPackPath` in [publication.json](../publication.json). The Reveal Day, String Confirmation, 22 November and scientific-release sources retain their original paths and bytes. Historical sections below describe their own observation dates.

## Historical official ICANN APS public application listing · acquired 11 October 2026

The file `applications_2026_aps_official_listing.csv` is obtained from the official ICANN Applications page at https://newgtldprogram-aps.icann.org/applications via its Download CSV function. The normalization discards only the introductory CSV notice and standardizes UTF-8/LF; all 34 original columns and public field values are preserved. Download URL, retrieval time, original/normalized SHA-256 hashes and the complete ICANN disclaimer are captured in `applications_2026_aps_official_provenance.json`.

**Different denominators must remain distinct.** The official listing has 2,783 rows, 1,614 distinct base application IDs and 1,169 -R replacement records. APS Statistics separately reports 1,615 applications, one of which, WDO2627T-T45217, is not in the public list pending administrative check. `applications_2026.csv` still holds one fully source-verified .lugano application record; this is NOT the official CSV listing. The separate nTLDData 980-string dataset is a secondary index of strings, not official application-level coverage. Public application-detail PDFs remain incomplete locally. The CSV warns that In Contention=false is not a negative determination before String Evaluation.

The current technical ZIP and version are selected by currentDataPackPath/currentDataPackVersion in [publication.json](../publication.json), with a matching .sha256 checksum. The previous `../downloads/connecting-the-dots-data-pack.zip` remains frozen as v0.7.58. Both are distinct from Zenodo RR1/RR2 scientific deposits. ICANN retains applicable third-party source rights; adding a record does not relicense it.


Publication state: **post-Reveal / Replacement Period snapshot**  
Research evidence cut-off: **10 October 2026** (technical release dates are separate; RR1 evidence remains anchored to 7 October)
ICANN Reveal Day application snapshot: **7 October 2026**  
IANA/root snapshot: **4 October 2026**  
Working paper version/date: see paperVersion/paperRevisedOn in [publication.json](../publication.json); distinct from the archived research releases.

The CSV files are research inputs and reusable publication data. `applications_2026.csv` now contains verified official 2026 records that are explicitly vendored locally, beginning with `.lugano`; this does **not** yet constitute a claim that the complete APS application corpus is locally archived. `round_2026.csv` contains official Reveal Day aggregate metrics and leaves APS fields blank where ICANN has not yet published a confirmed value.


## Current verification and historical notes

The current IANA archive contains **1,597 source files**. Version-labelled sections below describe historical stages. Their counts and commands are not current release gates: validate_corrective.js, validate_application_archaeology.js and validate_tld_life_histories.js retain historical assumptions.

After a complete build, use `python3 scripts/release_check.py`, `node scripts/verify_ia_b2_parity.cjs`, `node scripts/validate_multilingual.js` and `CTD_STATIC_ONLY=1 node scripts/validate_delivery.js` from the repository root. CI adds browser, accessibility and live-byte checks. The manifest verifies record count, byte length and hash for every current CSV; archived manifests remain unchanged.

## v0.7.32 application outcome model

`applications_2000.csv`, `applications_2004.csv` and `applications_2012.csv` keep **outcome** separate from **outcome_reason**. `outcome_source_url` identifies the evidence used for a populated reason. The 2012 corpus is complete for the frozen string/applicant graph, but not for final application-status metadata: only outcome reasons supported by the locally curated primary-source cases are populated. A blank field is therefore unknown in this corpus and must not be interpreted as delegated, rejected, withdrawn or otherwise resolved. Contention and governance controversy remain independent analytical dimensions.

The Explorer separates the current indexed view from researched history:

- `explorer_catalog.csv` is the **latest indexed record view** used for search/filtering.
- `explorer_events.csv` preserves **separate historical events** for strings that appear across multiple rounds or stages. An earlier application is therefore not overwritten by a later delegation.

At Reveal Day, `.lugano` is linked to the official ICANN APS record `CDL2651T-T31516` for `Città di Lugano`. Its previous applicant-disclosure provenance is historical and is no longer used as the current source.

`rounds_summary.csv` includes an **As of** field for live totals that can change over time.

`manifest.json` records file sizes, SHA-256 hashes and record counts for the current public data snapshot. Third-party source data remains subject to its original terms; see `CONTENT_LICENSE.md`.

`semantic_drift.csv` documents selected ccTLDs whose formal geographic designation is unchanged but whose global use has acquired a second cultural association. Formal status and secondary meaning are kept separate, and each case links to primary IANA and/or registry sources.

`dns_oddities.csv` documents institutional and geopolitical anomalies in the country-code layer: legacy-active codes, retired domains, never-delegated codes, historical exceptions, unusual territories and supranational / multi-script cases. Each row keeps FACT and READING keys separate and cites primary IANA or registry sources.

## v0.7.1 framework datasets

- `namespace_dimensions.csv` — the eight conceptual dimensions used by **What is a dot?**.
- `dns_capabilities.csv` — selected DNS functions beyond simple web naming, with protocol / source references.
- `domain_lifecycle.csv` — a simplified gTLD-oriented lifecycle that separates expiration from deletion and distinguishes redemptionPeriod, pendingDelete and re-availability; policy details can vary by registry, registrar and ccTLD.
- `tld_models.csv` — two deliberately separate axes: ICANN 2026 application designations and operational registration-access models. Historical/delegated TLDs are not used as if they were 2026 application examples.
- `control_levers.csv` — hosting, DNS provider, registrar, registry, browser/security and ICANN intervention layers, preventing the common mistake of treating them as one authority.
- `success_framework.csv` — seven analytical dimensions for comparing TLD outcomes without treating raw registration count as a universal definition of success.

The `.ai` economic case shown in the Geography chapter is sourced to the Government of Anguilla 2026 budget estimates and is labelled as a **2026 budget estimate (EC$253.6 million)** rather than realized revenue. Special-use names and alternative naming systems are kept conceptually separate from delegated TLDs in the ICANN root.

## v0.7.2 evidence hardening

The release date is 3 October 2026; the publication and manifest keep the existing 2 October pre-Reveal data snapshot. Source URLs are normalized to the verified official English ICANN pages and the Government of Anguilla `gov.ai` budget PDF. `round_2026.csv` names the Reveal metric as **preliminary identical-string contention sets**; the value remains blank until official publication.

## v0.7.3 static language pages

The publication is prerendered in EN, IT, DE and FR. Language metadata in `manifest.json` describes the publication routes; the publication research snapshot is 4 October 2026. All CSV observations, source corrections and pre-Reveal empty fields are preserved from v0.7.2.

## v0.7.4 current-state correction

Current IANA root status, formal type, registry legal organization, registry country, technical-contact organization, represented place and historical applications are distinct fields. The root evidence was retrieved on 4 October 2026; the publication-level pre-Reveal research snapshot is 4 October 2026; individual observations retain their own source dates. `iana_snapshot.json` records retrieval time, source URLs and SHA-256 hashes of the original source files. In v0.7.5, both release ZIPs include those files inside one compressed evidence archive, as described below. The IANA technical contact is not automatically the contractual RSP.

Current `.CS` is retired: its former Czechoslovak delegation and the non-delegation for Serbia and Montenegro are separate historical events. `.GB` remains explicitly reserved. `.lugano` now uses the official Reveal Day APS applicant identity and application ID. `contention_count` refers to 2012 where `contention_year` is 2012. Empty cells represent information not documented in this catalogue.

`current_root_status` is the authoritative current-root field. The compatibility `status` column retains the indexed lifecycle label for historical-only records; consult `explorer_events.csv` for its dated context. `formal_type` and `editorial_designation` must not be merged.


## v0.7.5 history and evidence format

`origin_round` is an explicit curated application-round classification, never a calculation from the IANA registration date. `historical_rounds` includes the documented applications of a string across multiple rounds. `origin_round_sources`, when populated, links directly to the application or delegation report used to resolve an ambiguous case. A date-only IANA registration event has empty entity, geography and type fields. A dated current-state event retains the current registry details. Registry transitions and transfer reports have distinct event statuses; a report date is not asserted to be the effective transfer date.

Events are ordered by their recorded year/date; a year-only event has no implied day or month. Undated historical context precedes dated milestones, and the dated current snapshot is last. Synthetic delegation events created from an application round, or operator histories based only on a current root record, are removed. The IANA state remains as of 4 October 2026; this is distinct from the other research snapshot dated 2 October.

`iana_snapshot.json` identifies `archive_path` (relative to the repository root), the archive SHA-256, and each original file's SHA-256. The gzip file contains UTF-8 JSON with `format: "ctd-evidence-v1"`, `encoding: "base64"` and a `files` object mapping original repository-relative paths to base64-encoded bytes. This preserves all 78 original files without requiring 78 separate GitHub uploads. The data ZIP places this archive under `evidence/`, alongside the normalized snapshot at its root. `node scripts/validate_corrective.js` verifies the archive and all original-file hashes without extracting the evidence.

Legal organization names remain in their source language. The interface localizes descriptive places and periods; CSV values remain stable source labels.


## v0.7.6 complete root index

`explorer_catalog.csv` contains the complete frozen Explorer view for this release. It combines the dated IANA/historical TLD universe with all locally vendored formal application strings from 2000, 2004 and 2012. `record_level` distinguishes IANA/historical TLD records from application-only records; `ascii_string` is the normalized DNS identity and `string` is the Unicode display label.

Basic records derive only name, root-list presence, formal type and registry organization from the preserved list and Root Zone Database. Their other fields are blank and they have no constructed history. The list includes `.gb`; its separate reserved state is preserved. Round, theme and city classifications are limited to the curated subset. Do not interpret those filters as comprehensive root-wide classifications.

The source model is now `research.json`, `explorer_curated.json`, `iana_snapshot.json`, the evidence archive, and `translations.json`, assembled by `scripts/assemble_data.js`. It replaces the previous version-patch chain. Changing the current registry does not change a sourced historical event. The complete CSV, visible runtime and downloadable pack are generated from this same model.

## v0.7.7 complete IANA profiles

Current coverage is generated and asserted by `manifest.json` and `scripts/release_check.py`; do not treat older prose counts as release invariants. The IANA root-list snapshot remains dated 4 October 2026.

`record_level` is now `iana` or `curated`; `iana_profile` explicitly indicates whether an individual IANA source was imported. Both levels can have the same complete official profile fields. Curated records additionally retain independently sourced history and editorial context. The old `basic` level is no longer generated.

The catalogue adds organization country codes, administrative-contact organization and country, record update and retrieval timestamps, registry URL, WHOIS, RDAP and counts of technical/report records. Country codes normalize IANA's country names for filtering and localized display; original country names remain available. Neither organizational country nor technical contact establishes the TLD's represented territory or contractual RSP.

- `explorer_nameservers.csv`: one row per TLD/name-server association, with `ip_addresses` separated by ` | `. These are the addresses reported on the preserved IANA profile, not a new DNS measurement.
- `explorer_iana_reports.csv`: one row per IANA-linked report, with original title, publication date and URL. The report itself is not downloaded, nor is its publication date converted into an effective transfer/delegation event.
- `iana_snapshot.json`, schema version 2: all normalized profiles, dates, source URLs, country codes, arrays of name servers and reports, and retrieval metadata for each raw source.

The compressed evidence archive now contains **1,597 source files**, replacing the earlier 78-file snapshot. `rootListRetrievedAt`, `retrievalStartedAt` and `retrievedAt` distinguish root-list capture, first source retrieval and last source retrieval; each `files` entry and each profile records its own time. `asOf` is the root-list retrieval day. An ordinary rebuild is offline and uses these exact bytes. To refresh, use `scripts/fetch_iana.py` followed by `scripts/normalize_iana.js`, inspect the extraction review, update the release metadata and history as documented in the main `README.md`, then build and package.

## v0.7.8 delivery and release history

The canonical research, normalized IANA snapshot and all CSV files are unchanged from v0.7.7. `data_bundle.js` remains the full assembled model used by validation and exports. The browser receives `site_bundle.js`, a compact index with the fields needed for search and filters; opening a record loads its complete data from one of eight `explorer_profiles_*.js` batches. These are generated views, not independent data sources.

`release_history.json` records each recent release date, a localized summary key, the IANA snapshot date and evidence SHA-256. It is included in the data pack. The manifest records its hash and the web-delivery assets' sizes and hashes. Updates require manual source review and a new dated entry; no automatic polling or scheduled source refresh is configured.

Unreported values remain blank in CSV. Contact organization extraction respects the source's optional organization slot; a missing slot is not filled from an address or personal contact name. Dedicated personal contact-name, address, email and telephone fields are omitted from the normalized publication, while the complete original public source bytes are preserved for verification.

## v0.7.30 Universal Application Archaeology

Application history is represented separately from TLD identity. The local historical layer now contains the complete formal ICANN application-string/applicant graph for the 2000, 2004 and 2012 rounds. The 2012 layer contains **1,930 applications across 1,409 distinct Reveal Day strings**, including never-delegated strings, and is merged at build time rather than fetched in the visitor browser.

- `applications_2000.csv` — 47 proof-of-concept submissions.
- `application_strings_2000.csv` — 223 formal Item E2 links plus two separately labelled SITA alternatives (`.aer`, `.aero`).
- `applications_2004.csv` — 10 sponsored-TLD submissions for 9 strings.
- `applications_2012.csv` — all 1,930 2012 applications at string/applicant level, normalized to ASCII identity where needed.
- `application_archaeology_local.json` — normalized local application links used by the build.
- `application_archaeology_manifest.json` — provenance, locked official totals, validation rules, privacy exclusions and scope limits.

The original 2012 transport exposed richer fields. The public research export deliberately does **not** republish personal `Primary Contact` or `Email` fields, and it does not claim complete preservation of every original 14-column metadata field. The completeness claim is specifically the formal applied-for-string/applicant graph.

Application-only strings are valid Explorer records but are **not TLD records**. This prevents an unsuccessful proposal from being counted as a delegated top-level domain. The 2026 individual application corpus remains intentionally incomplete locally after Reveal Day. Official aggregate statistics are local; the broader published 980-string inventory is a separate locally frozen string-level layer and must not be mistaken for a complete local APS application corpus.

## v0.7.11 Universal Explorer

The Explorer extends the exhaustive TLD/profile universe with never-delegated formal application strings from the complete local 2000, 2004 and 2012 application corpora.

`introduction_path` classifies how a record entered, or attempted to enter, the top-level namespace. `program_round` is separate and is left empty where an ICANN application round is not applicable, notably for ordinary ccTLD delegations. `introduction_basis` and `introduction_path_sources` state how the classification was established. This avoids treating a ccTLD registration date as an invented ICANN round.

- `tld_universe.csv` — exhaustive for the publication's dated TLD/profile definition above; 1,599 records.
- `application_only_strings.csv` — all application-only Explorer identities: the complete locally vendored 2000/2004/2012 formal historical set that lacks a TLD/profile record, plus verified 2026 records currently vendored locally and kept outside any claim of complete APS coverage.
- `explorer_catalog.csv` — the combined **1,849-record** search/filter catalogue, including the 1,599-record TLD/profile universe and 250 application-only records with their status and provenance fields.

The TLD-coverage claim excludes never-delegated ISO codes and other labels that were never TLDs in the public DNS root. Separately, the formal pre-2026 ICANN application-string archive is complete locally for 2000, 2004 and 2012; the 2026 layer is post-Reveal but not yet claimed as a complete local APS mirror.


## TLD life histories (v0.7.13)

`tld_life_histories.csv` is the locally preserved chronological evidence layer assembled from formal application records, IANA registration dates, IANA TLD-change reports, curated historical events and current root state. Browser-time external lifecycle enrichment is disabled in the frozen publication. ccTLDs remain governed by IANA delegation/redelegation evidence rather than the gTLD contract model. Missing historical phases are not inferred.

## Economics of the Dot (v0.7.15)

- `economic_cases.json` is the structured editorial/evidentiary source for the economics layer.
- `economic_cases.csv` exposes cases, strings, economic mechanism and sources.
- `economic_metrics.csv` keeps every value with its original currency, period, accounting basis and source.
- Revenue, operating income, public receipts, transaction value, auction price and evaluation fees are deliberately not normalized into one ranking.

## The Social Life of the Dot (v0.7.16)

- `social_cases.json` is the structured editorial/evidentiary source for the social layer.
- `social_cases.csv` exposes the nine selected cases, linked strings, analytical models and primary sources.
- Social cases cover language and cultural identity, civic belonging, identity and representation, community institutions, safety/norms and script inclusion.
- Documented registry charters, eligibility rules and community policies are FACT; broader interpretation is kept as READING.
- Registration volume is never used as a proxy for social value or cultural significance.


## Reproducible Reveal Day snapshot policy

The data pack is the frozen release corpus. The complete 2012 string/applicant graph is vendored locally and merged at build time; in v0.7.51 the 980-string 2026 Reveal Day browsing snapshot is also vendored locally. nTLDData remains an attributed provenance source, not a visitor-time dependency. The current ICANN gTLD lifecycle feed remains disabled at visitor runtime. This makes the user-visible research state deterministic across visits.

## Economic sector analysis (v0.7.53)

- `application_economic_map_2012_2026.csv`: application-level analytical map. The 2012 side contains the full 1,930-application corpus. The 2026 side contains 1,608 synthetic application rows expanded from the frozen primary-string snapshot; singleton applicants are retained, while applicant/economic-group fields for contested strings are explicitly unresolved because the frozen string-level source does not identify each underlying applicant.
- `sector_evolution_2012_2026.csv`: sector counts, shares of all represented rows, shares within the economically classified subset, and taxonomy coverage.
- `sector_strategy_mix_2012_2026.csv`: naming-strategy mix by sector and round. For contested 2026 strings, application-level strategy remains unresolved rather than inheriting a string-level flag.

These are **editorial research classifications, not ICANN industry categories**. They distinguish the sector represented by a string/application from the applicant's legal-entity name and from the string strategy (brand, generic, geographic, community, etc.).

## v0.7.65 · Behind the Round field notes

`behind_round_stories.json` is a **living editorial evidence register**, separate from the immutable RR1 data pack. Its first case follows two distinct discrepancies around the 2026 Reveal Day. ICANN's 22 September count is 1,616 paid applications, the 7 October official aggregate is 1,615, and the frozen secondary index reports 1,614 applications / 480 applicants (observed 8 October). ICANN's APS explicitly excludes application WDO2627T-T45217 (.wdo) from its public list while an administrative check continues, but the available official sources do **not** establish the specific cause of the earlier 1,616 → 1,615 change. Dates, epistemic status, review conditions and primary/secondary sources are preserved in the field-note record.

The case is published independently at `behind-the-round/{en,it,de,fr}/` and embedded in the matching in-site section, rendered from the same source and translation dictionary. Each substantive update must be evidence-backed, reviewed and committed; monitoring alerts do not automatically rewrite research claims.


## TLD reach and technical footprint — 19 October 2026

`tld_market_snapshot.json` contains two separate top-50 comparisons: W3Techs website-use shares (including ccTLDs) and nTLDData delegated-domain counts (gTLDs only), both dated 18 October. `rsp_tld_footprint.csv` counts gTLDs attributed to named technical platforms and unnamed infrastructure groups; the unattributed remainder is explicit in the JSON. All backend attribution is inferred, not verified contractual responsibility. Counts exclude ccTLDs and undelegated 2026 applications. Source evidence, dates, hashes and attribution are in `tld_market_provenance.json` and `evidence/tld-market-2026-10-19/`. The build uses these dated local aggregates without refreshing them. CSV files `tld_top50_zone_domains.csv` and `tld_top50_website_share.csv` retain their respective units; percentages cannot yield an absolute website census. Cohorts describe selected rounds rather than first proposals. See `docs/TLD_MARKET_2026-10-19.md`. This is current working research outside RR1/RR2.


## Audit corrections in technical release 0.7.87 (19 October 2026)

The current package includes `research_bibliographic_corrections.json` (Zenodo publication date versus creation/cutoff), `source_method_corrections_20261019.json` (W3Techs newline normalization), `financial_source_verification_20261019.json` (rendered ICANN 2012 p.183 and the 2001 preliminary budget), `audit_20261019_resolution.json`, and `cultural_classification_protocol.json`. The CSV validation sample and reader recording sheet are unreviewed templates, not participant results or new measured evidence. Independent classification and real reader studies have not been completed. The older research deposits and all previously versioned ZIPs remain unchanged. Website-share percentages, zone-domain counts and technical platform inferences retain their separate units and scopes.


## Cultural research v2 — technical release 0.7.88

`cultural_lexicon_v2.json` publishes 412 exact-label editorial proposals and explicit abstentions. The vocabulary was selected after examining unmatched names; language and meaning glosses are provisional, not native-speaker or independent validation. These rules apply equally to all comparison cohorts. `tld_cultural_corpus.csv` preserves baseline, lexical-only and combined category columns, rule IDs, proposed languages and glosses. It keeps every one of the 3,240 prior labels and the original cohort membership, application IDs, designations and root-history dates.

`cultural_sensitivity_v2.json` compares the v0.7.87 recognizer with the explicit vocabulary alone and their union, retaining the full denominator and disclosing IDN/ASCII coverage. Some apparent changes reverse direction under a different rule set; these are method-dependent readings, not measured social trends or tests of classification accuracy. IDN is an encoding property, including some accented Latin labels, not a language classification.

`cultural_classification_protocol_v2.json` adds operational inclusion/exclusion criteria and links to `cultural_lexicon_review_queue_v2.csv`, whose 366 rows have blank reviewer/adjudication fields. Hide the proposed labels and glosses for first independent coding. The original 88-row sample and v1 protocol remain available for examining non-matches. No human agreement scores or reader results have been collected.

`cultural_history_evidence_v2.json` records the scope and retrieval limitations of the new .bank and .blog sources. Eligibility rules do not establish user trust or absence of abuse; WordPress.com subdomains do not establish infrastructure independence. The new current layer does not alter frozen RR1/RR2 deposits. All twelve previous technical ZIPs, including v0.7.87, are protected.
