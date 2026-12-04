# APS follow-up — 4 December 2026 source and publication review

**Technical publication:** v0.8.4, 4 December 2026.  
**Scope:** a separately dated APS observation; the current Application Atlas, graph and status history; a four-language Field Note; the public .lugano Change Request flag; Explorer chronology and .wdo wording; ICANN's 3 December programme notice.  
**Research boundary:** earlier observations, raw evidence, technical packages and RR1/RR2/RR3 preserve their original bytes and identifiers. This is not a new scientific release and does not extend the RR3 DOI.

## Sources and timestamps

The [dated provenance](../data/applications_2026_aps_followup_20261204_provenance.json) and [full comparison register](../data/round_2026_followup_20261204.json) retain source locations, acquisition times, request parameters and SHA-256 hashes. Acquisition, publication and application events are different clocks.

| Source | Publication or source date | Acquisition or verification |
|---|---|---|
| [APS official CSV export](https://newgtldprogram-aps.icann.org/aps/applications/export/csv), POST from [Applications](https://newgtldprogram-aps.icann.org/applications) | No publication timestamp supplied by the export | 4 December 2026, 21:30:12.611556 UTC |
| [APS Statistics JSON](https://newgtldprogram-aps.icann.org/aps/applications/stats) | `lastPublishedAt`: 4 December, 21:26:45.747 UTC; `generatedAt`: 21:26:44.190 UTC | 4 December, 21:30:00.424015 UTC |
| [.lugano summary](https://newgtldprogram-aps.icann.org/applications/CDL2651T-T31516/summary) | 30 November, 23:30:08.918 UTC | Public summary and JSON checked on 4 December |
| [.lugano Change Requests](https://newgtldprogram-aps.icann.org/applications/CDL2651T-T31516/change-requests) | The associated application retains the summary publication timestamp; no individual request is listed | Public page and JSON checked on 4 December |
| [.wdo summary](https://newgtldprogram-aps.icann.org/applications/WDO2627T-T45217/summary) | Last public statement dated 7 October 2026 | Rechecked on 4 December; the export still omits this ID |
| [Official String Confirmation contention CSV](https://newgtldprogram.icann.org/en/application-rounds/round2/string-confirmation-contention-sets.csv) | 17 November 2026 | Rechecked on 4 December; bytes match the archived official source |
| [ICANN Singular/Plural Notifications](https://icann-community.atlassian.net/wiki/spaces/26R/pages/1360363550/Singular+Plural+Notifications) | Page updated 1 December 2026 | Acquired on 4 December; five notifications, with determination columns empty |
| [ICANN programme notice](https://www.icann.org/en/announcements/details/icann-announces-volume-refunds-operational-pause-more-2026-round-news-03-12-2026-en) | 3 December 2026 | Original page archived on 4 December |

The raw export is retained at [its new dated evidence path](../data/evidence/round-2026-followup-20261204/applications-export.csv). Its SHA-256 is `6d4f0ee30724103e1529a93db050472ae8d074c75e7c992bd9544ac27abc5c10`. The acquired Statistics JSON has SHA-256 `8ffc7bda8da9a027b4abeaea4005762a723636b2b0cd958198d2bfb9d095c93c`. The prior [27 November normalized export](../data/applications_2026_aps_followup_20261127.csv), [provenance](../data/applications_2026_aps_followup_20261127_provenance.json) and original raw response remain unchanged.

## Verified comparison by Application ID

CSV Application ID identifies a record; removing a terminal `-R` gives its application-family identity. Related replacement records are not additional applications. The effective record supplies the currently selected string and application status; withdrawn families remain included in the Atlas and its downloadable graph.

| Measure | 27 November export | 4 December export | Difference |
|---|---:|---:|---:|
| CSV rows | 2,783 | 2,783 | 0 |
| Base application families | 1,614 | 1,614 | 0 |
| Related replacement records | 1,169 | 1,169 | 0 |
| Active families | 1,553 | 1,522 | −31 |
| Withdrawn families | 61 | 92 | +31 |
| Selected replacements | 152 | 152 | 0 |
| Active new-primary applications | 1,547 | 1,516 | −31 |
| Distinct active new-primary strings | 1,119 | 1,114 | −5 |
| Project-derived identical-string groups | 222 | 213 | −9 |
| Active applications in those groups | 650 | 615 | −35 |

No record IDs were added or removed. The complete comparison finds 202 changed records in 129 application families. Its changed fields are 31 Active → Withdrawn transitions, 172 FALSE → TRUE Change Request flags across 99 families, and five FALSE → TRUE Comments flags across five families. These sets overlap: summing field counts would not give the number of changed records or families. Labels do not establish motives, requested content, decisions or the reactivation of deactivated replacement records. Comments and formal objections are separate procedures.

Across the 99 labelled families, 93 acquired public request lists contain entries and six are empty. The 93 listed occurrences share 15 distinct request IDs. The register preserves both the family-level occurrences and their identifiers: 99 families do not mean 99 distinct requests. An empty public list establishes a publication limitation, not the absence of an internal request.

The [31 official summary corroborations](../data/evidence/round-2026-followup-20261204/withdrawals-31-official-summary-corroboration.json) retain each ID, string, applicant, status, source and publication timestamp. The dated table in the Field Note makes the records inspectable. The date on an APS summary is its publication date, not a certified withdrawal event date.

## Statistics and export remain different populations

| Source | Active | Withdrawn | Total |
|---|---:|---:|---:|
| APS Statistics published 27 November, 13:39 UTC | 1,543 | 72 | 1,615 |
| APS export acquired 27 November, 14:08 UTC | 1,553 | 61 | 1,614 |
| APS Statistics published 4 December, 21:26 UTC | 1,523 | 92 | 1,615 |
| APS export acquired 4 December, 21:30 UTC | 1,522 | 92 | 1,614 |

At the new observation, both sources show 92 withdrawals, so the earlier eleven-withdrawal difference no longer appears. Statistics still has one more total application and one more Active application than the export. It also declares 481 applicants, 1,127 unique primary strings and nine variants. These aggregate units are not interchangeable with CSV rows, exact applicant-name strings or the export's current active new-primary string count.

The project does not assign the remaining aggregate difference to an application without an official reconciliation. The separately published .wdo summary documents its last public administrative-check statement of 7 October. It does not reveal its current internal state. APS's [About page](https://newgtldprogram-aps.icann.org/about) states that publication is not real time; this general limitation does not prove the cause of a particular discrepancy.

## .lugano: exactly what changed, and what remains unknown

For Application ID `CDL2651T-T31516`, the only changed CSV field is `Label: Change Request`: `FALSE` → `TRUE`. The primary string is still `lugano`, the application status is still `Active` and the processing stage is still `String Evaluation Processing`. The acquired official summary carries `hasChangeRequests: true` and a publication timestamp of `2026-11-30T23:30:08.918Z`.

The acquired public Change Requests page has no request details, and the associated JSON contains `crs: []`. This documents an empty acquired public list alongside a present flag. It does not establish that no request exists internally, that the request has any particular subject, that a decision has been made, or that the application has been approved, rejected or changed its string. The new .lugano note and Atlas detail retain this distinction and link directly to the official page. The observation date of 4 December is not presented as the date the request was submitted.

## Current overlap calculation versus the official contention snapshot

The current 213 groups / 615 active applications are project calculations of exact effective new-primary-string matches in the 4 December export. They are distinct from ICANN's unchanged 17 November contention file, which still contains 226 sets / 705 application rows and was verified byte-for-byte on 4 December. Neither the disappearance of a derived group nor a remaining single active application certifies official contention resolution, a winner or an exclusive right.

The APS Statistics response contains zero contention totals. The Applications page explains that contention sets will not be published to APS until after String Evaluation. Those zero values therefore do not replace the separately published official contention file or establish that no contention exists.

## Separate singular/plural notifications

The official ICANN community register, linked from the programme site and updated on 1 December, lists five notifications: product/products and industry/industries received on 21 November; advisor/advisors and lab/labs on 23 November; glass/glasses on 1 December. The determination columns in the five published rows are empty. They document notifications, not new determinations assigning strings to the same contention set or objections decided against an applicant.

The current APS export's Singular/Plural flags remain FALSE. That does not override the separately published register or prove there have been no notifications. The Field Note and contention chapter distinguish source scope, notification date and the absence of a published determination in these records. Original register HTML and its provenance remain separately archived.

## ICANN notice of 3 December

ICANN expects volume refunds of approximately USD 24,000 for applications that paid the full USD 227,000 evaluation fee; Applicant Support beneficiaries receive proportionally lower amounts. Refund-process details remain pending. This is an expected refund, not evidence of payment or approval.

The operational pause runs from 19 December 2026, 01:00 UTC, to 4 January 2027, 16:00 UTC. The Application Comment Forum will be unavailable during that pause; other programme systems, including public APS consultation, remain available. The 16 March 2027 Community Input and Objections deadline already accounts for the pause, so the site does not extend it again. ICANN expects to share timing details for the Prioritization Draw and String Evaluation results in early 2027. This does not announce dates for the draw or for those results.

The refund announcement is not used to infer reasons for any withdrawal or change request.

## Editorial integration and reproducibility

The new Field Note is appended to the existing counts episode as `current-aps-followup-20261204`, with a separate revision record and source IDs. Previous notes and timeline events remain intact. The timeline adds the 3 December programme announcement and the 4 December observation; the latter's date is explicitly an observation date. The existing Community Input and Objections event remains open through 16 March 2027.

The current Atlas text, graph source and downloadable history advance together. Five dated snapshots, each with 2,783 record observations, yield 13,915 rows. Explorer corrections distinguish its frozen Reveal Day string inventory from the current application-level Atlas, describe String Confirmation in the past tense and separate .wdo's absence from the export from the existence of its public summary. The 980-string comparison is anchored to the archived 11 October export.

`scripts/prepare_aps_followup_v084.py` prepares these editorial sources idempotently; `scripts/prepare_explorer_corrections_v084.py` applies the bounded Explorer wording changes. The source import and current graph are reproducible from the archived official responses without a live visitor-time request. Normalization, calculated counts and current graph outputs retain their own provenance rather than modifying the raw evidence.

The generated Reveal Day JavaScript delivery stores column names once and reconstructs the same 980 row objects synchronously. The canonical CSV and snapshot metadata remain unchanged. The build executes the exact delivered script and compares its complete JSON representation with the canonical payload, including values, types, row order and property order. This removes 122,178 transport bytes while retaining the existing delivery budgets and every native Field Note.

Publication requires the new review to cover changed source and generated-file hashes, preservation of the preceding v0.8.3 package and all scientific releases, the repository's required checks, exact-tree deployment and live verification. This document records scope and evidence; it does not claim deployment or a successful check before the corresponding result exists.
