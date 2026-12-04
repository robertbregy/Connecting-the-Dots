#!/usr/bin/env python3
"""Prepare the four-language 4 December 2026 editorial follow-up, without building.

Only mutable editorial sources and the new dated review document are written.
Earlier observations, source records, timeline events and research releases are
preserved. Run this script before generation and the v0.8.4 editorial sign-off.
Use --check to preview changed paths and verify idempotence without writing.
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATE = "2026-12-04"
UPDATE_ID = "current-aps-followup-20261204"
BASE = "https://robertbregy.github.io/Connecting-the-Dots/"
APS = "https://newgtldprogram-aps.icann.org/"
NEWS_URL = "https://www.icann.org/en/announcements/details/icann-announces-volume-refunds-operational-pause-more-2026-round-news-03-12-2026-en"
SINGULAR_URL = "https://icann-community.atlassian.net/wiki/spaces/26R/pages/1360363550/Singular+Plural+Notifications"
EVIDENCE = "data/evidence/round-2026-followup-20261204/"


TEXT = {
    "en": {
        "fieldDec04ReviewLabel": "Source review · 4 December 2026",
        "fieldDec04LiveTitle": "31 further withdrawals; .lugano now carries a Change Request flag",
        "fieldDec04LatestLink": "4 December · Updated APS comparison, .lugano and the December programme notice",
        "fieldDec04ExportBody": "The official CSV acquired on 4 December at 21:30 UTC records 31 further changes from Active to Withdrawn compared with the 27 November export: 1,522 active and 92 withdrawn application families. Its structure is unchanged at 2,783 rows, 1,614 base Application IDs and 1,169 related -R records; no IDs were added or removed. These are project calculations on official data. The export supplies no publication timestamp: acquisition time is not the time of an application event.",
        "fieldDec04SummaryBody": "The 31 individual APS summaries corroborate the application IDs, strings, applicants and Withdrawn status shown by the CSV comparison. Each application remains separately identifiable in the table and in the Atlas. The summaries' publication timestamps describe publication of the pages; they do not establish the effective dates or reasons for withdrawal.",
        "fieldDec04StatisticsBody": "APS Statistics published on 4 December at 21:26 UTC and acquired at 21:30 UTC report 1,615 applications: 1,523 Active and 92 Withdrawn, with 481 applicants, 1,127 unique primary strings and nine variants. Statistics and the export now both show 92 withdrawals; the 27 November difference of eleven no longer appears in these observations. A one-application difference remains in both the total and Active counts: Statistics has one more than the 1,614 exported families. No official reconciliation of that remaining difference is inferred.",
        "fieldDec04ChangeRequestsBody": "The Change Request flag changes from FALSE to TRUE in 172 records belonging to 99 application families; the Comments flag changes in five records belonging to five families. Across all fields, 202 rows and 129 families differ from 27 November. These sets overlap and must not be added together. A changed flag does not reveal a request's contents or outcome, approve an application, or reactivate a replacement record. A public comment is also distinct from a formal objection.",
        "fieldDec04LuganoBody": "For .lugano, Application ID CDL2651T-T31516, the only changed CSV field is Label: Change Request, from FALSE to TRUE. The string remains lugano, the application remains Active and the processing stage remains String Evaluation Processing. The summary was last published on 30 November at 23:30 UTC. The acquired public Change Requests page and its JSON contain no listed request details. The flag alone therefore establishes neither the subject nor the outcome of the request, and provides no evidence of a change in the application's status.",
        "fieldDec04OverlapBody": "The 4 December export yields 1,516 active new-primary applications over 1,114 distinct strings. The project's identical-string calculation now gives 213 groups involving 615 active applications, compared with 222 groups and 650 applications on 27 November. The 152 selected replacements are unchanged. The separate official contention CSV dated 17 November, rechecked on 4 December, is byte-identical and retains 226 sets and 705 rows. The newer calculation establishes neither official contention resolution nor winners; APS's zero contention totals are not treated as an absence of contention before String Evaluation.",
        "fieldDec04OpsBody": "ICANN's 3 December notice adds an expected volume refund of about USD 24,000 for each application paid at the full USD 227,000 evaluation fee, with proportionally smaller refunds for Applicant Support recipients. Programme operations pause from 19 December, 01:00 UTC, to 4 January 2027, 16:00 UTC; the Application Comment Forum will be unavailable. The 16 March 2027 input and objections deadline already accounts for that pause. Details on the timing of the draw and String Evaluation results are expected in early 2027.",
        "fieldDec04LimitsBody": "APS is not a real-time system. That limitation does not prove the cause of a particular difference. .wdo remains absent from the export, while its separate public summary retains the administrative-check statement published on 7 October 2026; this does not establish its current internal state or automatically identify the additional Active application in Statistics. No withdrawal motive, confidential change-request content or causal link to the refund announcement is inferred.",
        "fieldDec04Closing": "The current Atlas, downloadable graph and observation history follow the 4 December export. The register retains the full comparison and source hashes. Earlier snapshots, Field Notes, technical packages and RR1/RR2/RR3 keep their original evidence and dates; this update does not extend the RR3 DOI to December observations.",
        "fieldDec04WithdrawalsSummary": "View all 31 applications that changed from Active to Withdrawn",
        "fieldDec04WithdrawalsCaption": "CSV comparison, 27 November → 4 December 2026. The final column is the APS summary's publication date, not the effective date of withdrawal.",
        "fieldDec04PreviousRaw": "Original CSV · acquired 27 November, 14:08 UTC",
        "fieldDec04CurrentRaw": "Original CSV · acquired 4 December, 21:30 UTC",
        "fieldDec04CurrentCSV": "Normalized CSV · 4 December observation",
        "fieldDec04FullComparison": "Complete 4 December comparison by Application ID",
        "fieldDec04SummaryEvidence": "31 APS summaries · corroboration and publication dates",
        "fieldDec04Provenance": "4 December source provenance and SHA-256 hashes",
        "fieldDec04SourceExport": "APS · official export acquired on 4 December 2026",
        "fieldDec04SourceStats": "APS · Statistics published on 4 December, 21:26 UTC",
        "fieldDec04Register": "4 December register · sources, changes and limitations",
        "fieldDec04SourceLugano": "APS · .lugano application summary",
        "fieldDec04SourceLuganoChanges": "APS · .lugano Change Requests",
        "fieldDec04SourceProgram": "ICANN · refunds and operational pause, 3 December",
        "behindRevisionFollowup20261204": "4 December 2026 · compared the new export by ID, corroborated 31 further withdrawals, distinguished .lugano's Change Request flag from its unchanged status, and added the December programme notice.",
        "apsAtlasScope": "Snapshot acquired on 4 December 2026 at 21:30 UTC. The Atlas contains 1,614 base Application IDs and 1,169 related replacement records: 1,522 Active families and 92 Withdrawn. The 152 selected replacements supply the effective strings. The 1,516 active new-primary applications cover 1,114 distinct strings; six existing-TLD variant-only applications are counted separately. These are calculations on the official export, which supplies no publication timestamp.",
        "apsAtlasOverlapHint": "The export acquired on 4 December yields 213 identical-string groups involving 615 active applications, compared with 222 and 650 on 27 November. These are project calculations. The separate official contention CSV, published on 17 November and rechecked on 4 December, is unchanged: 226 sets and 705 rows. The current calculation is not a new ICANN contention determination.",
        "apsAtlasWdo": "APS Statistics published on 4 December at 21:26 UTC report 1,523 Active and 92 Withdrawn; the export acquired at 21:30 UTC contains 1,522 and 92. The one-application total/Active difference remains unreconciled. .wdo is absent from the export; its separate summary, last published on 7 October, states an administrative check. That last public status does not establish its current internal state or automatically explain the difference.",
        "apsAtlasCurrentCSV": "ICANN CSV · acquired 4 December 2026",
        "apsAtlasSnapshotTitle": "APS snapshot · acquired 4 December 2026",
        "apsAtlasSnapshotBody": "This page uses the APS export acquired on 4 December at 21:30 UTC. Statuses and flags belong to that source observation; acquisition does not establish an event date. The comparison with 27 November, the remaining Statistics difference and .lugano's new flag are documented in Field Notes.",
        "apsAtlasSnapshotLink": "Source comparison · 4 December",
        "apsAtlasDownloadHistorySub": "Derived CSV · 13,915 observations across five snapshots: 11 October, 17, 22 and 27 November, and 4 December 2026; ID, status, stage and source checksum",
        "apsAtlasChangeRequest": "Change request details",
        "apsAtlasChangeRequestPending": "Change Request flag present; no details appear in the public list acquired for this observation. This does not establish the content or outcome of the request.",
        "luganoChangeTitle": "4 December · Change Request flag; application status unchanged",
        "luganoChangeBody": "The new APS export changes only .lugano's Change Request flag from FALSE to TRUE. Application CDL2651T-T31516 remains Active, with string lugano and stage String Evaluation Processing. Its summary was last published on 30 November at 23:30 UTC. The public request list acquired on 4 December is empty: the subject and outcome of the request are not publicly established by this observation. The flag does not itself indicate an objection, rejection or change of string.",
        "luganoChangeSource": "Read the official .lugano Change Requests page",
        "roundDecemberTitle": "3 December update · expected refund and operational pause",
        "roundDecemberRefundBody": "ICANN expects a volume refund of approximately USD 24,000 for each application paid at the full USD 227,000 evaluation fee. Applicant Support recipients receive proportionally less. Refund procedures remain to be detailed; this is not confirmation of payment or application approval.",
        "roundDecemberPauseBody": "Operations pause from 19 December 2026 at 01:00 UTC to 4 January 2027 at 16:00 UTC. The Application Comment Forum closes during the pause; other programme systems, including public APS consultation, remain available. The deadline of 16 March 2027 already accounts for the pause.",
        "roundDecemberNextBody": "ICANN expects to provide details on the timing of the Prioritization Draw and String Evaluation results in early 2027. The notice does not announce dates for the draw or publication of those results.",
        "roundDecemberSource": "ICANN announcement · 3 December 2026",
        "insideDecemberProgramDate": "3 December 2026",
        "insideDecemberProgramTitle": "Expected volume refund and holiday operational pause",
        "insideDecemberProgramBody": "ICANN announces an expected refund of about USD 24,000 per full-fee application, a programme pause from 19 December, 01:00 UTC, to 4 January 2027, 16:00 UTC, and closure of the Application Comment Forum during that pause. The 16 March input and objections deadline already includes it. Timing details for the draw and String Evaluation results are expected in early 2027.",
        "insideDecemberAPSDate": "4 December 2026 · source observation",
        "insideDecemberAPSTitle": "31 further withdrawals; new .lugano flag without a status change",
        "insideDecemberAPSBody": "A new official export records 1,522 active and 92 withdrawn application families, including 31 further withdrawals compared with 27 November. Statistics separately report 1,523 Active and 92 Withdrawn. .lugano's only changed CSV field is the Change Request flag: the application remains Active in String Evaluation Processing and no request details appear in the acquired public list. This date is the observation date, not the date of every underlying event.",
        "release0804": "4 December APS follow-up: 31 further withdrawals, a dated .lugano Change Request flag with unchanged status, current Atlas and overlap calculations, corrected Explorer chronology, and ICANN's refund and operational-pause notice in four languages. Earlier snapshots and RR1/RR2/RR3 remain preserved.",
    },
    "it": {
        "fieldDec04ReviewLabel": "Verifica delle fonti · 4 dicembre 2026",
        "fieldDec04LiveTitle": "Altri 31 ritiri osservati; .lugano segnala una richiesta di modifica",
        "fieldDec04LatestLink": "4 dicembre · Nuovo confronto APS, .lugano e gli aggiornamenti del programma",
        "fieldDec04ExportBody": "Il CSV ufficiale acquisito il 4 dicembre alle 21:30 UTC registra altri 31 passaggi da Active a Withdrawn rispetto all’export del 27 novembre: 1.522 candidature attive e 92 ritirate. La struttura resta di 2.783 righe, con 1.614 Application ID di base e 1.169 record collegati -R; nessun ID è aggiunto o rimosso. Sono calcoli del progetto sui dati ufficiali. L’export non indica una propria data di pubblicazione: l’ora di acquisizione non è la data dell’evento relativo alla candidatura.",
        "fieldDec04SummaryBody": "Le 31 schede individuali APS confermano gli ID, le stringhe, i candidati e lo stato Withdrawn emersi dal confronto dei CSV. Ogni candidatura resta identificabile separatamente nella tabella e nell’Atlas. Le date di pubblicazione delle schede descrivono la pubblicazione delle pagine; non stabiliscono le date effettive o le ragioni dei ritiri.",
        "fieldDec04StatisticsBody": "Le statistiche APS pubblicate il 4 dicembre alle 21:26 UTC e acquisite alle 21:30 UTC riportano 1.615 candidature: 1.523 Active e 92 Withdrawn, con 481 candidati, 1.127 stringhe primarie distinte e nove varianti. Statistiche ed export indicano ora entrambi 92 ritiri; lo scarto di undici osservato il 27 novembre non compare più in queste rilevazioni. Resta una differenza di una candidatura sia nel totale sia tra le Active: le statistiche ne contano una in più rispetto alle 1.614 famiglie esportate. Non si presume una riconciliazione ufficiale dello scarto residuo.",
        "fieldDec04ChangeRequestsBody": "L’etichetta Change Request passa da FALSE a TRUE in 172 record relativi a 99 famiglie di candidature; l’etichetta Comments cambia in cinque record di cinque famiglie. Considerando tutti i campi, differiscono dal 27 novembre 202 righe e 129 famiglie. Questi insiemi si sovrappongono e non vanno sommati. Un’etichetta modificata non rivela il contenuto o l’esito della richiesta, non approva una candidatura e non riattiva una stringa sostitutiva. Un commento pubblico resta inoltre distinto da un’obiezione formale.",
        "fieldDec04LuganoBody": "Per .lugano, Application ID CDL2651T-T31516, l’unico campo modificato nel CSV è Label: Change Request, da FALSE a TRUE. La stringa rimane lugano, la candidatura rimane Active e la fase resta String Evaluation Processing. La scheda è stata pubblicata l’ultima volta il 30 novembre alle 23:30 UTC. La pagina pubblica Change Requests acquisita e il relativo JSON non riportano alcuna richiesta dettagliata. La sola etichetta non permette quindi di stabilire l’oggetto o l’esito della richiesta e non documenta un cambiamento dello stato della candidatura.",
        "fieldDec04OverlapBody": "L’export del 4 dicembre comprende 1.516 candidature attive per nuove stringhe primarie, distribuite su 1.114 stringhe distinte. Il calcolo del progetto sulle stringhe identiche individua ora 213 gruppi con 615 candidature attive, contro 222 gruppi e 650 candidature il 27 novembre. Le 152 stringhe sostitutive selezionate restano invariate. Il CSV ufficiale delle contese del 17 novembre, ricontrollato il 4 dicembre, è identico byte per byte e conserva 226 gruppi e 705 righe. Il nuovo calcolo non certifica contese ufficialmente risolte o vincitori; i contatori di contesa a zero in APS non sono interpretati come assenza di contese prima della String Evaluation.",
        "fieldDec04OpsBody": "Il comunicato ICANN del 3 dicembre annuncia un rimborso per volume atteso di circa USD 24.000 per ogni candidatura con tariffa di valutazione piena di USD 227.000, proporzionalmente inferiore per i beneficiari dell’Applicant Support. Le operazioni si fermano dal 19 dicembre alle 01:00 UTC al 4 gennaio 2027 alle 16:00 UTC; il forum dei commenti sarà indisponibile. La scadenza del 16 marzo 2027 tiene già conto della pausa. I dettagli sul calendario del sorteggio e dei risultati della String Evaluation sono attesi all’inizio del 2027.",
        "fieldDec04LimitsBody": "APS non è un sistema in tempo reale. Questo limite non dimostra la causa di uno specifico scarto. .wdo resta assente dall’export, mentre la sua scheda pubblica separata conserva l’indicazione di verifica amministrativa pubblicata il 7 ottobre 2026; ciò non stabilisce lo stato interno attuale né identifica automaticamente la candidatura Active aggiuntiva nelle statistiche. Non si inferiscono motivi dei ritiri, contenuti riservati delle richieste o nessi causali con l’annuncio dei rimborsi.",
        "fieldDec04Closing": "L’Atlas corrente, il grafo scaricabile e la cronologia delle osservazioni seguono l’export del 4 dicembre. Il registro conserva il confronto integrale e gli hash delle fonti. Snapshot precedenti, Note dal campo, pacchetti tecnici e RR1/RR2/RR3 mantengono evidenze e date originarie; questo aggiornamento non estende il DOI RR3 alle osservazioni di dicembre.",
        "fieldDec04WithdrawalsSummary": "Mostra tutte le 31 candidature passate da Active a Withdrawn",
        "fieldDec04WithdrawalsCaption": "Confronto CSV, 27 novembre → 4 dicembre 2026. L’ultima colonna indica la pubblicazione della scheda APS, non la data effettiva del ritiro.",
        "fieldDec04PreviousRaw": "CSV originale · acquisito il 27 novembre, 14:08 UTC",
        "fieldDec04CurrentRaw": "CSV originale · acquisito il 4 dicembre, 21:30 UTC",
        "fieldDec04CurrentCSV": "CSV normalizzato · osservazione del 4 dicembre",
        "fieldDec04FullComparison": "Confronto integrale del 4 dicembre per Application ID",
        "fieldDec04SummaryEvidence": "31 schede APS · riscontri e date di pubblicazione",
        "fieldDec04Provenance": "Provenienza delle fonti del 4 dicembre e hash SHA-256",
        "fieldDec04SourceExport": "APS · export ufficiale acquisito il 4 dicembre 2026",
        "fieldDec04SourceStats": "APS · statistiche pubblicate il 4 dicembre, 21:26 UTC",
        "fieldDec04Register": "Registro del 4 dicembre · fonti, variazioni e limiti",
        "fieldDec04SourceLugano": "APS · scheda della candidatura .lugano",
        "fieldDec04SourceLuganoChanges": "APS · richieste di modifica di .lugano",
        "fieldDec04SourceProgram": "ICANN · rimborsi e pausa operativa, 3 dicembre",
        "behindRevisionFollowup20261204": "4 dicembre 2026 · confrontato il nuovo export per ID, riscontrati 31 ulteriori ritiri, distinta l’etichetta Change Request di .lugano dal suo stato invariato e aggiunto il comunicato di dicembre sul programma.",
        "apsAtlasScope": "Snapshot acquisito il 4 dicembre 2026 alle 21:30 UTC. L’Atlas comprende 1.614 Application ID di base e 1.169 record collegati di sostituzione: 1.522 famiglie Active e 92 Withdrawn. Le 152 sostitutive selezionate forniscono le stringhe effettive. Le 1.516 candidature attive per nuove stringhe primarie coprono 1.114 stringhe distinte; sei candidature di sole varianti per TLD esistenti sono contate separatamente. Sono calcoli sull’export ufficiale, che non indica una propria data di pubblicazione.",
        "apsAtlasOverlapHint": "L’export acquisito il 4 dicembre produce 213 gruppi di stringhe identiche con 615 candidature attive, contro 222 e 650 il 27 novembre. Sono calcoli del progetto. Il CSV ufficiale separato delle contese, pubblicato il 17 novembre e ricontrollato il 4 dicembre, resta invariato: 226 gruppi e 705 righe. Il calcolo corrente non costituisce una nuova determinazione ICANN delle contese.",
        "apsAtlasWdo": "Le statistiche APS pubblicate il 4 dicembre alle 21:26 UTC riportano 1.523 Active e 92 Withdrawn; l’export acquisito alle 21:30 UTC ne contiene 1.522 e 92. Lo scarto di una candidatura nel totale e nelle Active resta senza riconciliazione ufficiale. .wdo è assente dall’export; la sua scheda separata, pubblicata l’ultima volta il 7 ottobre, riporta una verifica amministrativa. Questo ultimo stato pubblico non stabilisce lo stato interno attuale né spiega automaticamente lo scarto.",
        "apsAtlasCurrentCSV": "CSV ICANN · acquisito il 4 dicembre 2026",
        "apsAtlasSnapshotTitle": "Snapshot APS · acquisito il 4 dicembre 2026",
        "apsAtlasSnapshotBody": "Questa pagina usa l’export APS acquisito il 4 dicembre alle 21:30 UTC. Stati ed etichette appartengono a questa osservazione della fonte; l’acquisizione non stabilisce la data dell’evento. Il confronto con il 27 novembre, lo scarto residuo con le statistiche e la nuova etichetta di .lugano sono documentati nelle Note dal campo.",
        "apsAtlasSnapshotLink": "Confronto delle fonti · 4 dicembre",
        "apsAtlasDownloadHistorySub": "CSV derivato · 13.915 osservazioni in cinque snapshot: 11 ottobre, 17, 22 e 27 novembre, 4 dicembre 2026; ID, stato, fase e checksum della fonte",
        "apsAtlasChangeRequest": "Dettagli della richiesta di modifica",
        "apsAtlasChangeRequestPending": "Etichetta Change Request presente; l’elenco pubblico acquisito per questa osservazione non contiene dettagli. Non permette di stabilire il contenuto o l’esito della richiesta.",
        "luganoChangeTitle": "4 dicembre · Etichetta Change Request, stato invariato",
        "luganoChangeBody": "Nel nuovo export APS cambia soltanto l’etichetta Change Request di .lugano, da FALSE a TRUE. La candidatura CDL2651T-T31516 rimane Active, con stringa lugano e fase String Evaluation Processing. La scheda è stata pubblicata l’ultima volta il 30 novembre alle 23:30 UTC. L’elenco pubblico delle richieste acquisito il 4 dicembre è vuoto: questa osservazione non ne documenta pubblicamente l’oggetto o l’esito. L’etichetta non indica di per sé un’obiezione, un rigetto o un cambio di stringa.",
        "luganoChangeSource": "Consulta la pagina ufficiale delle richieste di modifica di .lugano",
        "roundDecemberTitle": "Aggiornamento del 3 dicembre · rimborso atteso e pausa operativa",
        "roundDecemberRefundBody": "ICANN prevede un rimborso per volume di circa USD 24.000 per ogni candidatura con tariffa di valutazione piena di USD 227.000. I beneficiari dell’Applicant Support ricevono un importo proporzionalmente inferiore. Le modalità devono ancora essere precisate; non è una conferma di pagamento o di approvazione della candidatura.",
        "roundDecemberPauseBody": "Le operazioni si fermano dal 19 dicembre 2026 alle 01:00 UTC al 4 gennaio 2027 alle 16:00 UTC. Il forum dei commenti chiude durante la pausa; gli altri sistemi del programma, compresa la consultazione pubblica APS, restano disponibili. La scadenza del 16 marzo 2027 tiene già conto della pausa.",
        "roundDecemberNextBody": "ICANN prevede di comunicare all’inizio del 2027 dettagli sul calendario del Prioritization Draw e dei risultati della String Evaluation. Il comunicato non annuncia le date del sorteggio o della pubblicazione di tali risultati.",
        "roundDecemberSource": "Comunicato ICANN · 3 dicembre 2026",
        "insideDecemberProgramDate": "3 dicembre 2026",
        "insideDecemberProgramTitle": "Rimborso per volume atteso e pausa operativa di fine anno",
        "insideDecemberProgramBody": "ICANN annuncia un rimborso atteso di circa USD 24.000 per ogni candidatura a tariffa piena, una pausa operativa dal 19 dicembre alle 01:00 UTC al 4 gennaio 2027 alle 16:00 UTC e la chiusura del forum dei commenti durante la pausa. La scadenza del 16 marzo per contributi e obiezioni ne tiene già conto. Dettagli sul calendario del sorteggio e dei risultati della String Evaluation sono attesi all’inizio del 2027.",
        "insideDecemberAPSDate": "4 dicembre 2026 · osservazione delle fonti",
        "insideDecemberAPSTitle": "Altri 31 ritiri; nuova etichetta di .lugano senza cambio di stato",
        "insideDecemberAPSBody": "Un nuovo export ufficiale registra 1.522 candidature attive e 92 ritirate, con 31 ulteriori ritiri rispetto al 27 novembre. Le statistiche riportano separatamente 1.523 Active e 92 Withdrawn. Per .lugano cambia solo l’etichetta Change Request: la candidatura resta Active in String Evaluation Processing e l’elenco pubblico acquisito non contiene dettagli della richiesta. Questa è la data dell’osservazione, non quella di tutti gli eventi sottostanti.",
        "release0804": "Aggiornamento APS del 4 dicembre: altri 31 ritiri, etichetta Change Request di .lugano con stato invariato, Atlas e calcoli delle sovrapposizioni aggiornati, cronologia dell’Explorer corretta e comunicato ICANN su rimborsi e pausa operativa nelle quattro lingue. Snapshot precedenti e RR1/RR2/RR3 restano conservati.",
    },
    "de": {
        "fieldDec04ReviewLabel": "Quellenprüfung · 4. Dezember 2026",
        "fieldDec04LiveTitle": "31 weitere Rückzüge; .lugano trägt nun eine Change-Request-Markierung",
        "fieldDec04LatestLink": "4. Dezember · Neuer APS-Abgleich, .lugano und die Programmmitteilung vom Dezember",
        "fieldDec04ExportBody": "Die am 4. Dezember um 21:30 UTC abgerufene offizielle CSV weist gegenüber dem Export vom 27. November 31 weitere Wechsel von Active zu Withdrawn aus: 1.522 aktive und 92 zurückgezogene Antragsfamilien. Die Struktur bleibt bei 2.783 Zeilen mit 1.614 Basis-Application-IDs und 1.169 zugehörigen -R-Datensätzen; keine ID wurde hinzugefügt oder entfernt. Dies sind Projektberechnungen anhand offizieller Daten. Der Export nennt keinen Veröffentlichungszeitpunkt: Die Abrufzeit ist nicht der Zeitpunkt eines Antragsereignisses.",
        "fieldDec04SummaryBody": "Die 31 einzelnen APS-Zusammenfassungen bestätigen die Antrags-IDs, Strings, Antragsteller und den Status Withdrawn aus dem CSV-Vergleich. Jeder Antrag bleibt in der Tabelle und im Atlas einzeln identifizierbar. Die Veröffentlichungszeitpunkte der Zusammenfassungen beziehen sich auf die Seitenpublikation; sie belegen weder den tatsächlichen Rückzugszeitpunkt noch den Rückzugsgrund.",
        "fieldDec04StatisticsBody": "Die am 4. Dezember um 21:26 UTC veröffentlichte und um 21:30 UTC abgerufene APS-Statistik nennt 1.615 Anträge: 1.523 Active und 92 Withdrawn, dazu 481 Antragsteller, 1.127 unterschiedliche primäre Strings und neun Varianten. Statistik und Export weisen nun beide 92 Rückzüge aus; die Differenz von elf vom 27. November erscheint in diesen Beobachtungen nicht mehr. Bei Gesamtzahl und Active verbleibt jeweils ein Antrag Unterschied: Die Statistik zählt einen mehr als die 1.614 exportierten Familien. Eine offizielle Klärung dieser verbleibenden Differenz wird nicht unterstellt.",
        "fieldDec04ChangeRequestsBody": "Die Markierung Change Request wechselt in 172 Datensätzen aus 99 Antragsfamilien von FALSE zu TRUE; die Markierung Comments ändert sich in fünf Datensätzen aus fünf Familien. Über alle Felder unterscheiden sich 202 Zeilen und 129 Familien vom 27. November. Diese Mengen überschneiden sich und dürfen nicht addiert werden. Eine geänderte Markierung offenbart weder Inhalt noch Ausgang eines Antrags auf Änderung, genehmigt keine Bewerbung und reaktiviert keinen Ersatzstring. Ein öffentlicher Kommentar ist zudem von einem formellen Einwand zu unterscheiden.",
        "fieldDec04LuganoBody": "Bei .lugano, Application ID CDL2651T-T31516, ändert sich in der CSV ausschliesslich Label: Change Request von FALSE zu TRUE. Der String bleibt lugano, der Antrag bleibt Active und die Bearbeitungsphase bleibt String Evaluation Processing. Die Zusammenfassung wurde zuletzt am 30. November um 23:30 UTC veröffentlicht. Die abgerufene öffentliche Change-Requests-Seite und ihre JSON-Daten enthalten keine aufgelisteten Änderungsdetails. Die Markierung allein belegt daher weder Gegenstand noch Ausgang der Anfrage und dokumentiert keinen Wechsel des Antragsstatus.",
        "fieldDec04OverlapBody": "Der Export vom 4. Dezember umfasst 1.516 aktive Anträge auf neue primäre Strings über 1.114 unterschiedliche Strings. Die Projektberechnung identischer Strings ergibt nun 213 Gruppen mit 615 aktiven Anträgen, gegenüber 222 Gruppen und 650 Anträgen am 27. November. Die 152 ausgewählten Ersatzstrings bleiben unverändert. Die separate offizielle Contention-CSV vom 17. November wurde am 4. Dezember erneut geprüft: Sie ist bytegleich und enthält weiterhin 226 Sets und 705 Zeilen. Die neue Berechnung belegt weder offiziell gelöste Contention noch Gewinner; die Nullwerte in APS gelten vor String Evaluation nicht als Nachweis fehlender Contention.",
        "fieldDec04OpsBody": "ICANNs Mitteilung vom 3. Dezember nennt eine erwartete mengenabhängige Erstattung von rund USD 24.000 je Antrag mit voller Prüfgebühr von USD 227.000; Applicant-Support-Empfänger erhalten proportional weniger. Der Betrieb pausiert vom 19. Dezember, 01:00 UTC, bis zum 4. Januar 2027, 16:00 UTC; das Application Comment Forum ist nicht verfügbar. Die Frist vom 16. März 2027 berücksichtigt diese Pause bereits. Einzelheiten zum Zeitplan von Auslosung und String-Evaluation-Ergebnissen werden Anfang 2027 erwartet.",
        "fieldDec04LimitsBody": "APS ist kein Echtzeitsystem. Diese Einschränkung beweist nicht die Ursache einer konkreten Differenz. .wdo fehlt weiterhin im Export; seine separate öffentliche Zusammenfassung enthält die am 7. Oktober 2026 veröffentlichte Angabe einer administrativen Prüfung. Sie belegt weder den aktuellen internen Bearbeitungsstand noch automatisch die Identität des zusätzlichen Active-Antrags in der Statistik. Rückzugsgründe, vertrauliche Änderungsinhalte oder ursächliche Zusammenhänge mit der Erstattungsmitteilung werden nicht abgeleitet.",
        "fieldDec04Closing": "Der aktuelle Atlas, der herunterladbare Graph und die Beobachtungshistorie folgen dem Export vom 4. Dezember. Das Register bewahrt den vollständigen Vergleich und die Quellen-Hashes. Frühere Snapshots, Beobachtungen, technische Pakete und RR1/RR2/RR3 behalten ihre ursprünglichen Belege und Daten; dieses Update erweitert den RR3-DOI nicht auf Dezember-Beobachtungen.",
        "fieldDec04WithdrawalsSummary": "Alle 31 von Active zu Withdrawn gewechselten Anträge anzeigen",
        "fieldDec04WithdrawalsCaption": "CSV-Vergleich, 27. November → 4. Dezember 2026. Die letzte Spalte zeigt den Veröffentlichungszeitpunkt der APS-Zusammenfassung, nicht den tatsächlichen Rückzugszeitpunkt.",
        "fieldDec04PreviousRaw": "Original-CSV · abgerufen am 27. November, 14:08 UTC",
        "fieldDec04CurrentRaw": "Original-CSV · abgerufen am 4. Dezember, 21:30 UTC",
        "fieldDec04CurrentCSV": "Normalisierte CSV · Beobachtung vom 4. Dezember",
        "fieldDec04FullComparison": "Vollständiger Vergleich vom 4. Dezember nach Application ID",
        "fieldDec04SummaryEvidence": "31 APS-Zusammenfassungen · Bestätigung und Veröffentlichungszeiten",
        "fieldDec04Provenance": "Quellenherkunft vom 4. Dezember und SHA-256-Hashes",
        "fieldDec04SourceExport": "APS · offizieller Export, abgerufen am 4. Dezember 2026",
        "fieldDec04SourceStats": "APS · Statistik veröffentlicht am 4. Dezember, 21:26 UTC",
        "fieldDec04Register": "Register vom 4. Dezember · Quellen, Änderungen und Grenzen",
        "fieldDec04SourceLugano": "APS · Zusammenfassung des .lugano-Antrags",
        "fieldDec04SourceLuganoChanges": "APS · Change Requests zu .lugano",
        "fieldDec04SourceProgram": "ICANN · Erstattungen und Betriebspause, 3. Dezember",
        "behindRevisionFollowup20261204": "4. Dezember 2026 · neuen Export nach ID verglichen, 31 weitere Rückzüge bestätigt, .luganos Change-Request-Markierung vom unveränderten Status getrennt und die Programmmitteilung vom Dezember ergänzt.",
        "apsAtlasScope": "Snapshot abgerufen am 4. Dezember 2026 um 21:30 UTC. Der Atlas enthält 1.614 Basis-Application-IDs und 1.169 zugehörige Ersatzdatensätze: 1.522 Active-Familien und 92 Withdrawn. Die 152 ausgewählten Ersatzstrings bilden die effektiven Strings. Die 1.516 aktiven Anträge auf neue primäre Strings umfassen 1.114 unterschiedliche Strings; sechs reine Variantenanträge für bestehende TLDs werden separat gezählt. Dies sind Berechnungen anhand des offiziellen Exports, der keinen Veröffentlichungszeitpunkt nennt.",
        "apsAtlasOverlapHint": "Der am 4. Dezember abgerufene Export ergibt 213 Gruppen identischer Strings mit 615 aktiven Anträgen, gegenüber 222 und 650 am 27. November. Dies sind Projektberechnungen. Die separate offizielle Contention-CSV, veröffentlicht am 17. November und erneut geprüft am 4. Dezember, ist unverändert: 226 Sets und 705 Zeilen. Die aktuelle Berechnung ist keine neue Contention-Feststellung von ICANN.",
        "apsAtlasWdo": "Die am 4. Dezember um 21:26 UTC veröffentlichte APS-Statistik nennt 1.523 Active und 92 Withdrawn; der um 21:30 UTC abgerufene Export enthält 1.522 und 92. Die Differenz von einem Antrag bei Gesamtzahl und Active bleibt offiziell ungeklärt. .wdo fehlt im Export; seine separate Zusammenfassung, zuletzt am 7. Oktober veröffentlicht, nennt eine administrative Prüfung. Dieser letzte öffentliche Stand belegt weder den aktuellen internen Status noch automatisch die Ursache der Differenz.",
        "apsAtlasCurrentCSV": "ICANN-CSV · abgerufen am 4. Dezember 2026",
        "apsAtlasSnapshotTitle": "APS-Snapshot · abgerufen am 4. Dezember 2026",
        "apsAtlasSnapshotBody": "Diese Seite verwendet den am 4. Dezember um 21:30 UTC abgerufenen APS-Export. Status und Markierungen gehören zu dieser Quellenbeobachtung; der Abruf legt keinen Ereigniszeitpunkt fest. Der Vergleich zum 27. November, die verbleibende Statistikdifferenz und .luganos neue Markierung sind in den Beobachtungen dokumentiert.",
        "apsAtlasSnapshotLink": "Quellenvergleich · 4. Dezember",
        "apsAtlasDownloadHistorySub": "Abgeleitete CSV · 13.915 Beobachtungen aus fünf Snapshots: 11. Oktober, 17., 22. und 27. November sowie 4. Dezember 2026; ID, Status, Phase und Quellen-Prüfsumme",
        "apsAtlasChangeRequest": "Details des Änderungsantrags",
        "apsAtlasChangeRequestPending": "Change-Request-Markierung vorhanden; die für diese Beobachtung abgerufene öffentliche Liste enthält keine Details. Inhalt und Ausgang des Änderungsantrags sind damit nicht belegt.",
        "luganoChangeTitle": "4. Dezember · Change-Request-Markierung, Status unverändert",
        "luganoChangeBody": "Im neuen APS-Export ändert sich bei .lugano nur die Markierung Change Request von FALSE zu TRUE. Antrag CDL2651T-T31516 bleibt Active, mit String lugano und Phase String Evaluation Processing. Die Zusammenfassung wurde zuletzt am 30. November um 23:30 UTC veröffentlicht. Die am 4. Dezember abgerufene öffentliche Antragsliste ist leer: Gegenstand und Ausgang des Änderungsantrags sind durch diese Beobachtung nicht öffentlich belegt. Die Markierung allein bedeutet weder einen Einwand noch eine Ablehnung oder einen Stringwechsel.",
        "luganoChangeSource": "Offizielle Change-Requests-Seite zu .lugano öffnen",
        "roundDecemberTitle": "Update vom 3. Dezember · erwartete Erstattung und Betriebspause",
        "roundDecemberRefundBody": "ICANN erwartet eine mengenabhängige Erstattung von rund USD 24.000 je Antrag mit voller Prüfgebühr von USD 227.000. Applicant-Support-Empfänger erhalten proportional weniger. Einzelheiten zum Verfahren stehen noch aus; dies bestätigt weder eine Auszahlung noch die Genehmigung eines Antrags.",
        "roundDecemberPauseBody": "Der Betrieb pausiert vom 19. Dezember 2026 um 01:00 UTC bis zum 4. Januar 2027 um 16:00 UTC. Das Application Comment Forum schliesst während der Pause; andere Programmsysteme, einschliesslich der öffentlichen APS-Einsicht, bleiben verfügbar. Die Frist vom 16. März 2027 berücksichtigt die Pause bereits.",
        "roundDecemberNextBody": "ICANN erwartet, Anfang 2027 Einzelheiten zum Zeitplan des Prioritization Draw und der String-Evaluation-Ergebnisse mitzuteilen. Die Mitteilung nennt keine Termine für die Auslosung oder die Veröffentlichung dieser Ergebnisse.",
        "roundDecemberSource": "ICANN-Mitteilung · 3. Dezember 2026",
        "insideDecemberProgramDate": "3. Dezember 2026",
        "insideDecemberProgramTitle": "Erwartete mengenabhängige Erstattung und Betriebspause zum Jahreswechsel",
        "insideDecemberProgramBody": "ICANN kündigt eine erwartete Erstattung von rund USD 24.000 je Antrag mit voller Gebühr, eine Betriebspause vom 19. Dezember, 01:00 UTC, bis zum 4. Januar 2027, 16:00 UTC, und die Schliessung des Application Comment Forum während der Pause an. Die Frist vom 16. März für Beiträge und Einwände berücksichtigt dies bereits. Zeitplandetails zu Auslosung und String-Evaluation-Ergebnissen werden Anfang 2027 erwartet.",
        "insideDecemberAPSDate": "4. Dezember 2026 · Quellenbeobachtung",
        "insideDecemberAPSTitle": "31 weitere Rückzüge; neue .lugano-Markierung ohne Statuswechsel",
        "insideDecemberAPSBody": "Ein neuer offizieller Export weist 1.522 aktive und 92 zurückgezogene Antragsfamilien aus, darunter 31 weitere Rückzüge gegenüber dem 27. November. Die Statistik meldet separat 1.523 Active und 92 Withdrawn. Bei .lugano ändert sich nur die Change-Request-Markierung: Der Antrag bleibt Active in String Evaluation Processing; die abgerufene öffentliche Liste enthält keine Antragsdetails. Dieses Datum bezeichnet die Beobachtung, nicht sämtliche zugrunde liegenden Ereignisse.",
        "release0804": "APS-Update vom 4. Dezember: 31 weitere Rückzüge, datierte Change-Request-Markierung für .lugano bei unverändertem Status, aktueller Atlas und Überschneidungsberechnungen, korrigierte Explorer-Chronologie sowie ICANNs Erstattungs- und Pausenmitteilung in vier Sprachen. Frühere Snapshots und RR1/RR2/RR3 bleiben bewahrt.",
    },
    "fr": {
        "fieldDec04ReviewLabel": "Vérification des sources · 4 décembre 2026",
        "fieldDec04LiveTitle": "31 retraits supplémentaires ; .lugano affiche une étiquette Change Request",
        "fieldDec04LatestLink": "4 décembre · Nouveau rapprochement APS, .lugano et les nouvelles du programme",
        "fieldDec04ExportBody": "Le CSV officiel acquis le 4 décembre à 21:30 UTC présente 31 passages supplémentaires d’Active à Withdrawn par rapport à l’export du 27 novembre : 1 522 familles de candidatures actives et 92 retirées. La structure reste de 2 783 lignes, avec 1 614 Application ID de base et 1 169 enregistrements associés -R ; aucun ID n’a été ajouté ou supprimé. Il s’agit de calculs du projet sur les données officielles. L’export ne fournit pas d’horodatage de publication : l’heure d’acquisition n’est pas celle d’un événement concernant une candidature.",
        "fieldDec04SummaryBody": "Les 31 fiches individuelles APS corroborent les identifiants, les chaînes, les candidats et le statut Withdrawn issus du rapprochement des CSV. Chaque candidature reste identifiable séparément dans le tableau et dans l’Atlas. Les horodatages des fiches indiquent leur publication ; ils n’établissent ni les dates effectives ni les motifs des retraits.",
        "fieldDec04StatisticsBody": "Les statistiques APS publiées le 4 décembre à 21:26 UTC et acquises à 21:30 UTC indiquent 1 615 candidatures : 1 523 Active et 92 Withdrawn, avec 481 candidats, 1 127 chaînes primaires distinctes et neuf variantes. Statistiques et export indiquent désormais tous deux 92 retraits ; l’écart de onze observé le 27 novembre n’apparaît plus dans ces relevés. Une différence d’une candidature subsiste dans le total et parmi les Active : les statistiques en comptent une de plus que les 1 614 familles exportées. Aucun rapprochement officiel de cet écart résiduel n’est présumé.",
        "fieldDec04ChangeRequestsBody": "L’étiquette Change Request passe de FALSE à TRUE dans 172 enregistrements correspondant à 99 familles de candidatures ; l’étiquette Comments change dans cinq enregistrements de cinq familles. Tous champs confondus, 202 lignes et 129 familles diffèrent du 27 novembre. Ces ensembles se recoupent et ne doivent pas être additionnés. Un changement d’étiquette ne révèle ni le contenu ni l’issue d’une demande, n’approuve pas une candidature et ne réactive pas un remplacement. Un commentaire public reste également distinct d’une objection formelle.",
        "fieldDec04LuganoBody": "Pour .lugano, Application ID CDL2651T-T31516, le seul champ modifié dans le CSV est Label: Change Request, de FALSE à TRUE. La chaîne reste lugano, la candidature reste Active et l’étape demeure String Evaluation Processing. La fiche a été publiée pour la dernière fois le 30 novembre à 23:30 UTC. La page publique Change Requests acquise et son JSON ne contiennent aucun détail de demande répertorié. L’étiquette seule n’établit donc ni l’objet ni l’issue de la demande et ne documente pas de changement du statut de la candidature.",
        "fieldDec04OverlapBody": "L’export du 4 décembre comprend 1 516 candidatures actives à de nouvelles chaînes primaires, réparties sur 1 114 chaînes distinctes. Le calcul du projet sur les chaînes identiques donne désormais 213 groupes réunissant 615 candidatures actives, contre 222 groupes et 650 candidatures le 27 novembre. Les 152 remplacements sélectionnés restent inchangés. Le CSV officiel distinct des contentions du 17 novembre, revérifié le 4 décembre, est identique octet par octet et conserve 226 groupes et 705 lignes. Le nouveau calcul n’atteste ni résolution officielle de contention ni gagnants ; les compteurs APS à zéro ne sont pas interprétés comme une absence de contention avant la String Evaluation.",
        "fieldDec04OpsBody": "Le communiqué ICANN du 3 décembre prévoit un remboursement lié au volume d’environ USD 24 000 par candidature ayant acquitté les frais d’évaluation pleins de USD 227 000, proportionnellement réduit pour les bénéficiaires de l’Applicant Support. Les opérations s’arrêtent du 19 décembre à 01:00 UTC au 4 janvier 2027 à 16:00 UTC ; le forum des commentaires sera indisponible. L’échéance du 16 mars 2027 tient déjà compte de cette pause. Des précisions sur le calendrier du tirage et des résultats de String Evaluation sont attendues début 2027.",
        "fieldDec04LimitsBody": "APS n’est pas un système en temps réel. Cette limite ne prouve pas la cause d’un écart particulier. .wdo reste absente de l’export, tandis que sa fiche publique distincte conserve la mention de contrôle administratif publiée le 7 octobre 2026 ; cela n’établit ni son état interne actuel ni automatiquement l’identité de la candidature Active supplémentaire dans les statistiques. Aucun motif de retrait, contenu confidentiel de demande ou lien causal avec l’annonce des remboursements n’est déduit.",
        "fieldDec04Closing": "L’Atlas actuel, le graphe téléchargeable et l’historique des observations suivent l’export du 4 décembre. Le registre conserve le rapprochement intégral et les empreintes des sources. Les instantanés antérieurs, le Carnet de terrain, les paquets techniques et RR1/RR2/RR3 gardent leurs preuves et dates d’origine ; cette mise à jour n’étend pas le DOI RR3 aux observations de décembre.",
        "fieldDec04WithdrawalsSummary": "Afficher les 31 candidatures passées d’Active à Withdrawn",
        "fieldDec04WithdrawalsCaption": "Rapprochement CSV, 27 novembre → 4 décembre 2026. La dernière colonne indique la publication de la fiche APS, pas la date effective du retrait.",
        "fieldDec04PreviousRaw": "CSV original · acquis le 27 novembre, 14:08 UTC",
        "fieldDec04CurrentRaw": "CSV original · acquis le 4 décembre, 21:30 UTC",
        "fieldDec04CurrentCSV": "CSV normalisé · observation du 4 décembre",
        "fieldDec04FullComparison": "Rapprochement intégral du 4 décembre par Application ID",
        "fieldDec04SummaryEvidence": "31 fiches APS · corroboration et dates de publication",
        "fieldDec04Provenance": "Provenance des sources du 4 décembre et empreintes SHA-256",
        "fieldDec04SourceExport": "APS · export officiel acquis le 4 décembre 2026",
        "fieldDec04SourceStats": "APS · statistiques publiées le 4 décembre, 21:26 UTC",
        "fieldDec04Register": "Registre du 4 décembre · sources, changements et limites",
        "fieldDec04SourceLugano": "APS · fiche de la candidature .lugano",
        "fieldDec04SourceLuganoChanges": "APS · demandes de modification de .lugano",
        "fieldDec04SourceProgram": "ICANN · remboursements et pause opérationnelle, 3 décembre",
        "behindRevisionFollowup20261204": "4 décembre 2026 · nouvel export rapproché par ID, 31 retraits supplémentaires corroborés, étiquette Change Request de .lugano distinguée de son statut inchangé et communiqué de décembre ajouté.",
        "apsAtlasScope": "Instantané acquis le 4 décembre 2026 à 21:30 UTC. L’Atlas comprend 1 614 Application ID de base et 1 169 enregistrements associés de remplacement : 1 522 familles Active et 92 Withdrawn. Les 152 remplacements sélectionnés fournissent les chaînes effectives. Les 1 516 candidatures actives à de nouvelles chaînes primaires couvrent 1 114 chaînes distinctes ; six candidatures portant uniquement sur des variantes de TLD existants sont comptées séparément. Il s’agit de calculs sur l’export officiel, qui ne fournit pas d’horodatage de publication.",
        "apsAtlasOverlapHint": "L’export acquis le 4 décembre produit 213 groupes de chaînes identiques réunissant 615 candidatures actives, contre 222 et 650 le 27 novembre. Il s’agit de calculs du projet. Le CSV officiel distinct des contentions, publié le 17 novembre et revérifié le 4 décembre, reste inchangé : 226 groupes et 705 lignes. Le calcul actuel ne constitue pas une nouvelle détermination ICANN des contentions.",
        "apsAtlasWdo": "Les statistiques APS publiées le 4 décembre à 21:26 UTC indiquent 1 523 Active et 92 Withdrawn ; l’export acquis à 21:30 UTC en contient 1 522 et 92. L’écart d’une candidature dans le total et les Active reste sans rapprochement officiel. .wdo est absente de l’export ; sa fiche distincte, publiée pour la dernière fois le 7 octobre, mentionne un contrôle administratif. Ce dernier état public n’établit ni son état interne actuel ni automatiquement la cause de l’écart.",
        "apsAtlasCurrentCSV": "CSV ICANN · acquis le 4 décembre 2026",
        "apsAtlasSnapshotTitle": "Instantané APS · acquis le 4 décembre 2026",
        "apsAtlasSnapshotBody": "Cette page utilise l’export APS acquis le 4 décembre à 21:30 UTC. Statuts et étiquettes appartiennent à cette observation de la source ; l’acquisition n’établit pas la date d’un événement. Le rapprochement avec le 27 novembre, l’écart résiduel avec les statistiques et la nouvelle étiquette de .lugano sont documentés dans le Carnet de terrain.",
        "apsAtlasSnapshotLink": "Rapprochement des sources · 4 décembre",
        "apsAtlasDownloadHistorySub": "CSV dérivé · 13 915 observations dans cinq instantanés : 11 octobre, 17, 22 et 27 novembre, 4 décembre 2026 ; ID, statut, étape et empreinte de la source",
        "apsAtlasChangeRequest": "Détails de la demande de modification",
        "apsAtlasChangeRequestPending": "Étiquette Change Request présente ; la liste publique acquise pour cette observation ne contient pas de détails. Elle n’établit ni le contenu ni l’issue de la demande.",
        "luganoChangeTitle": "4 décembre · Étiquette Change Request, statut inchangé",
        "luganoChangeBody": "Dans le nouvel export APS, seule l’étiquette Change Request de .lugano passe de FALSE à TRUE. La candidature CDL2651T-T31516 reste Active, avec la chaîne lugano et l’étape String Evaluation Processing. La fiche a été publiée pour la dernière fois le 30 novembre à 23:30 UTC. La liste publique des demandes acquise le 4 décembre est vide : cette observation ne documente publiquement ni l’objet ni l’issue de la demande. L’étiquette seule n’indique ni objection, ni rejet, ni changement de chaîne.",
        "luganoChangeSource": "Consulter la page officielle des demandes de modification de .lugano",
        "roundDecemberTitle": "Mise à jour du 3 décembre · remboursement attendu et pause opérationnelle",
        "roundDecemberRefundBody": "ICANN prévoit un remboursement lié au volume d’environ USD 24 000 par candidature ayant acquitté les frais d’évaluation pleins de USD 227 000. Les bénéficiaires de l’Applicant Support reçoivent proportionnellement moins. Les modalités restent à préciser ; il ne s’agit pas d’une confirmation de paiement ou d’approbation de la candidature.",
        "roundDecemberPauseBody": "Les opérations s’arrêtent du 19 décembre 2026 à 01:00 UTC au 4 janvier 2027 à 16:00 UTC. Le forum des commentaires ferme pendant la pause ; les autres systèmes du programme, dont la consultation publique APS, restent disponibles. L’échéance du 16 mars 2027 tient déjà compte de la pause.",
        "roundDecemberNextBody": "ICANN prévoit de communiquer début 2027 des précisions sur le calendrier du Prioritization Draw et des résultats de String Evaluation. Le communiqué n’annonce pas de dates pour le tirage ou la publication de ces résultats.",
        "roundDecemberSource": "Communiqué ICANN · 3 décembre 2026",
        "insideDecemberProgramDate": "3 décembre 2026",
        "insideDecemberProgramTitle": "Remboursement lié au volume attendu et pause de fin d’année",
        "insideDecemberProgramBody": "ICANN annonce un remboursement attendu d’environ USD 24 000 par candidature au plein tarif, une pause opérationnelle du 19 décembre à 01:00 UTC au 4 janvier 2027 à 16:00 UTC et la fermeture du forum des commentaires pendant la pause. L’échéance du 16 mars pour contributions et objections en tient déjà compte. Des précisions sur le calendrier du tirage et des résultats de String Evaluation sont attendues début 2027.",
        "insideDecemberAPSDate": "4 décembre 2026 · observation des sources",
        "insideDecemberAPSTitle": "31 retraits supplémentaires ; nouvelle étiquette .lugano sans changement de statut",
        "insideDecemberAPSBody": "Un nouvel export officiel indique 1 522 familles de candidatures actives et 92 retirées, dont 31 retraits supplémentaires par rapport au 27 novembre. Les statistiques indiquent séparément 1 523 Active et 92 Withdrawn. Pour .lugano, seule l’étiquette Change Request change : la candidature reste Active en String Evaluation Processing et la liste publique acquise ne contient aucun détail de demande. Cette date est celle de l’observation, pas celle de tous les événements sous-jacents.",
        "release0804": "Suivi APS du 4 décembre : 31 retraits supplémentaires, étiquette Change Request datée pour .lugano avec statut inchangé, Atlas et calculs de chevauchement actualisés, chronologie de l’Explorer corrigée et communiqué ICANN sur les remboursements et la pause dans les quatre langues. Les instantanés antérieurs et RR1/RR2/RR3 sont préservés.",
    },
}


SINGULAR_TEXT = {
    "en": {
        "fieldDec04SingularBody": "ICANN's Singular/Plural Notifications page, updated on 1 December and checked on 4 December, lists five notifications: product/products and industry/industries received on 21 November, advisor/advisors and lab/labs on 23 November, and glass/glasses on 1 December. The determination columns are empty for all five. These are reported notifications, not newly determined contention sets. The export's Singular/Plural flags remain FALSE; that does not establish an absence of notifications in the separate public register.",
        "fieldDec04SourceSingular": "ICANN · Singular/Plural Notifications, updated 1 December",
        "singularDecemberTitle": "Singular/plural notifications · public register checked 4 December",
        "singularDecemberBody": "The official register, updated on 1 December, lists product/products and industry/industries (21 November), advisor/advisors and lab/labs (23 November), and glass/glasses (1 December). No determination is published in the five rows. Notifications are distinct from a determination that strings belong in the same contention set; FALSE flags in the APS export do not erase these separately published notifications.",
        "singularDecemberSource": "Read ICANN's Singular/Plural Notifications register",
    },
    "it": {
        "fieldDec04SingularBody": "La pagina ICANN Singular/Plural Notifications, aggiornata il 1° dicembre e verificata il 4 dicembre, elenca cinque notifiche: product/products e industry/industries ricevute il 21 novembre, advisor/advisors e lab/labs il 23 novembre, glass/glasses il 1° dicembre. Le colonne degli esiti sono vuote per tutte e cinque. Sono segnalazioni pubblicate, non nuovi gruppi di contesa già determinati. Le etichette Singular/Plural nell’export restano FALSE; ciò non prova l’assenza di notifiche nel registro pubblico separato.",
        "fieldDec04SourceSingular": "ICANN · notifiche singolare/plurale, aggiornamento del 1° dicembre",
        "singularDecemberTitle": "Notifiche singolare/plurale · registro pubblico verificato il 4 dicembre",
        "singularDecemberBody": "Il registro ufficiale, aggiornato il 1° dicembre, elenca product/products e industry/industries (21 novembre), advisor/advisors e lab/labs (23 novembre), glass/glasses (1° dicembre). Nelle cinque righe non è pubblicata alcuna determinazione. La notifica resta distinta dalla decisione di inserire stringhe nello stesso gruppo di contesa; le etichette FALSE nell’export APS non cancellano queste segnalazioni pubblicate separatamente.",
        "singularDecemberSource": "Consulta il registro ICANN delle notifiche singolare/plurale",
    },
    "de": {
        "fieldDec04SingularBody": "ICANNs Seite Singular/Plural Notifications, aktualisiert am 1. Dezember und geprüft am 4. Dezember, führt fünf Meldungen auf: product/products und industry/industries vom 21. November, advisor/advisors und lab/labs vom 23. November sowie glass/glasses vom 1. Dezember. Die Entscheidungsspalten sind bei allen fünf Einträgen leer. Dies sind veröffentlichte Meldungen, keine neu festgestellten Contention Sets. Die Singular/Plural-Markierungen im Export bleiben FALSE; das belegt nicht das Fehlen von Meldungen im separaten öffentlichen Register.",
        "fieldDec04SourceSingular": "ICANN · Singular/Plural-Meldungen, aktualisiert am 1. Dezember",
        "singularDecemberTitle": "Singular/Plural-Meldungen · öffentliches Register geprüft am 4. Dezember",
        "singularDecemberBody": "Das am 1. Dezember aktualisierte offizielle Register nennt product/products und industry/industries (21. November), advisor/advisors und lab/labs (23. November) sowie glass/glasses (1. Dezember). In den fünf Zeilen ist keine Entscheidung veröffentlicht. Eine Meldung ist von der Entscheidung über die Zuordnung zum selben Contention Set zu unterscheiden; FALSE-Markierungen im APS-Export heben diese separat veröffentlichten Meldungen nicht auf.",
        "singularDecemberSource": "ICANN-Register der Singular/Plural-Meldungen öffnen",
    },
    "fr": {
        "fieldDec04SingularBody": "La page ICANN Singular/Plural Notifications, mise à jour le 1er décembre et vérifiée le 4 décembre, répertorie cinq notifications : product/products et industry/industries reçues le 21 novembre, advisor/advisors et lab/labs le 23 novembre, puis glass/glasses le 1er décembre. Les colonnes de décision sont vides pour les cinq entrées. Il s’agit de notifications publiées, pas de nouveaux groupes de contention déjà déterminés. Les étiquettes Singular/Plural de l’export restent FALSE ; cela ne prouve pas l’absence de notifications dans le registre public distinct.",
        "fieldDec04SourceSingular": "ICANN · notifications singulier/pluriel, mise à jour du 1er décembre",
        "singularDecemberTitle": "Notifications singulier/pluriel · registre public vérifié le 4 décembre",
        "singularDecemberBody": "Le registre officiel, mis à jour le 1er décembre, répertorie product/products et industry/industries (21 novembre), advisor/advisors et lab/labs (23 novembre), puis glass/glasses (1er décembre). Aucune décision n’est publiée dans les cinq lignes. Une notification se distingue de la décision de réunir des chaînes dans un même groupe de contention ; les étiquettes FALSE de l’export APS n’effacent pas ces notifications publiées séparément.",
        "singularDecemberSource": "Consulter le registre ICANN des notifications singulier/pluriel",
    },
}
for _language, _values in SINGULAR_TEXT.items():
    TEXT[_language].update(_values)

for _language, _detail in {
    "en": " Of the 99 families, 93 public lists contain entries and six are empty. The 93 listed occurrences share 15 distinct request IDs: family counts must not be presented as request counts.",
    "it": " Su 99 famiglie, 93 elenchi pubblici contengono voci e sei sono vuoti. Le 93 occorrenze pubblicate condividono 15 ID di richiesta distinti: il numero di famiglie non va presentato come numero di richieste.",
    "de": " Von den 99 Familien enthalten 93 öffentliche Listen Einträge; sechs sind leer. Die 93 aufgeführten Vorkommen teilen sich 15 unterschiedliche Anfrage-IDs: Die Zahl der Familien darf nicht als Zahl der Änderungsanträge dargestellt werden.",
    "fr": " Sur les 99 familles, 93 listes publiques contiennent des entrées et six sont vides. Les 93 occurrences publiées partagent 15 identifiants de demande distincts : le nombre de familles ne doit pas être présenté comme un nombre de demandes.",
}.items():
    TEXT[_language]["fieldDec04ChangeRequestsBody"] += _detail


# These two live navigation labels sit outside the dated Field Note. Retain the
# Reveal Day ranking and archived CSV, while dating their current cross-reference.
CURRENT_NAVIGATION_TEXT = {
    "en": {
        "contention2026Sub": "The ranking below retains the Reveal Day snapshot of public applications: it is a historical derived view dated 7 October 2026. The separate official ICANN CSV of 17 November contains 226 contention sets and 705 rows and was unchanged when checked on 4 December. In the Atlas, the calculation on the APS export acquired on 4 December identifies 213 identical-string groups and 615 active applications; it is not a new ICANN contention determination.",
        "downloadApsOfficialSub": "Historical official CSV · acquired 11 October 2026 · 2,783 rows: 1,614 base Application IDs and 1,169 related -R records; .wdo absent from the export. Not individual dossier PDFs.",
    },
    "it": {
        "contention2026Sub": "La classifica qui sotto conserva la fotografia delle candidature pubbliche al Reveal Day: è una vista derivata storica, riferita al 7 ottobre 2026. Il distinto CSV ufficiale ICANN del 17 novembre conta 226 contention set e 705 righe e risulta invariato al controllo del 4 dicembre. Nell’Atlante, il calcolo sull’export APS acquisito il 4 dicembre identifica invece 213 gruppi di stringhe identiche e 615 candidature attive: non è una nuova determinazione ICANN delle contese.",
        "downloadApsOfficialSub": "CSV ufficiale storico · acquisito l’11 ottobre 2026 · 2.783 righe: 1.614 Application ID di base e 1.169 record collegati -R; .wdo assente dall’export. Non sono i PDF dei dossier individuali.",
    },
    "de": {
        "contention2026Sub": "Die Rangliste unten bewahrt den Stand der öffentlichen Bewerbungen am Reveal Day: eine historische, abgeleitete Ansicht vom 7. Oktober 2026. Die separate offizielle ICANN-CSV vom 17. November umfasst 226 Contention Sets mit 705 Zeilen und war bei der Prüfung vom 4. Dezember unverändert. Die Berechnung im Atlas anhand des am 4. Dezember abgerufenen APS-Exports identifiziert dagegen 213 Gruppen identischer Strings und 615 aktive Bewerbungen; sie ist keine neue ICANN-Feststellung zu Contention.",
        "downloadApsOfficialSub": "Historische offizielle CSV · abgerufen am 11. Oktober 2026 · 2.783 Zeilen: 1.614 Basis-Application-IDs und 1.169 zugehörige -R-Datensätze; .wdo fehlt im Export. Keine einzelnen Antragsdossiers als PDF.",
    },
    "fr": {
        "contention2026Sub": "Le classement ci-dessous conserve l’instantané des candidatures publiques au Reveal Day : il s’agit d’une vue dérivée historique datée du 7 octobre 2026. Le CSV officiel ICANN distinct du 17 novembre compte 226 contention sets et 705 lignes ; il est resté identique lors de la vérification du 4 décembre. Dans l’Atlas, le calcul sur l’export APS acquis le 4 décembre identifie 213 groupes de chaînes identiques et 615 candidatures actives ; il ne constitue pas une nouvelle détermination des contentions par l’ICANN.",
        "downloadApsOfficialSub": "CSV officiel historique · acquis le 11 octobre 2026 · 2 783 lignes : 1 614 Application ID de base et 1 169 enregistrements associés -R ; .wdo absente de l’export. Pas les dossiers PDF individuels.",
    },
}
for _language, _values in CURRENT_NAVIGATION_TEXT.items():
    TEXT[_language].update(_values)


SOURCE_RECORDS = [
    {"id": "aps-followup-export-20261204", "kind": "primary", "labelKey": "fieldDec04SourceExport", "url": APS + "aps/applications/export/csv"},
    {"id": "aps-statistics-api-20261204", "kind": "primary", "labelKey": "fieldDec04SourceStats", "url": APS + "aps/applications/stats"},
    {"id": "project-round-followup-20261204", "kind": "derived", "labelKey": "fieldDec04Register", "url": "https://github.com/robertbregy/Connecting-the-Dots/blob/main/data/round_2026_followup_20261204.json"},
    {"id": "aps-lugano-summary-20261204", "kind": "primary", "labelKey": "fieldDec04SourceLugano", "url": APS + "applications/CDL2651T-T31516/summary"},
    {"id": "aps-lugano-change-requests-20261204", "kind": "primary", "labelKey": "fieldDec04SourceLuganoChanges", "url": APS + "applications/CDL2651T-T31516/change-requests"},
    {"id": "icann-program-update-20261203", "kind": "primary", "labelKey": "fieldDec04SourceProgram", "url": NEWS_URL},
    {"id": "icann-singular-plural-20261201", "kind": "primary", "labelKey": "fieldDec04SourceSingular", "url": SINGULAR_URL},
]
SOURCE_IDS = [record["id"] for record in SOURCE_RECORDS] + ["aps-about-20261018", "icann-scd-contention", "icann-aps-wdo"]
UPDATE = {
    "id": UPDATE_ID, "date": DATE, "reviewLabelKey": "fieldDec04ReviewLabel", "titleKey": "fieldDec04LiveTitle",
    "paragraphKeys": ["fieldDec04" + suffix for suffix in (
        "ExportBody", "SummaryBody", "StatisticsBody", "ChangeRequestsBody", "LuganoBody", "OverlapBody", "SingularBody", "OpsBody", "LimitsBody")],
    "closingKey": "fieldDec04Closing", "sourceIds": SOURCE_IDS,
    "withdrawalTable": {
        "file": EVIDENCE + "withdrawals-31-official-summary-corroboration.json",
        "summaryKey": "fieldDec04WithdrawalsSummary", "captionKey": "fieldDec04WithdrawalsCaption",
        "headerKeys": ["field27HeaderId", "field27HeaderString", "field27HeaderApplicant", "field27HeaderStatus", "field27HeaderPublished"],
    },
    "evidenceLinks": [
        {"labelKey": "fieldDec04PreviousRaw", "url": BASE + "data/evidence/round-2026-followup-20261127/recheck/export-raw.csv"},
        {"labelKey": "fieldDec04CurrentRaw", "url": BASE + EVIDENCE + "applications-export.csv"},
        {"labelKey": "fieldDec04CurrentCSV", "url": BASE + "data/applications_2026_aps_followup_20261204.csv"},
        {"labelKey": "fieldDec04FullComparison", "url": BASE + "data/round_2026_followup_20261204.json"},
        {"labelKey": "fieldDec04SummaryEvidence", "url": BASE + EVIDENCE + "withdrawals-31-official-summary-corroboration.json"},
        {"labelKey": "fieldDec04Provenance", "url": BASE + "data/applications_2026_aps_followup_20261204_provenance.json"},
    ],
}
REVISION = {"date": DATE, "changeKey": "behindRevisionFollowup20261204", "sourceIds": SOURCE_IDS}
EVENTS = [
    {
        "id": "program-update-20261203", "date": "2026-12-03", "state": "observed", "scope": "program",
        "dateKey": "insideDecemberProgramDate", "titleKey": "insideDecemberProgramTitle", "bodyKey": "insideDecemberProgramBody",
        "source": NEWS_URL, "sourceLabelKey": "fieldDec04SourceProgram",
    },
    {
        "id": "aps-followup-20261204", "date": DATE, "state": "observed", "scope": "program-and-case",
        "dateKey": "insideDecemberAPSDate", "titleKey": "insideDecemberAPSTitle", "bodyKey": "insideDecemberAPSBody",
        "source": APS + "applications", "sourceLabelKey": "fieldDec04SourceExport",
        "extraSources": [
            {"source": APS + "aps/applications/stats", "labelKey": "fieldDec04SourceStats"},
            {"source": APS + "applications/CDL2651T-T31516/summary", "labelKey": "fieldDec04SourceLugano"},
            {"source": APS + "applications/CDL2651T-T31516/change-requests", "labelKey": "fieldDec04SourceLuganoChanges"},
        ],
    },
]


README_LEAD = "**v0.8.4 · 4 December 2026.** A new APS observation, 31 further withdrawals, a carefully qualified .lugano Change Request flag, and ICANN's December programme notice."
README_RELEASE = """## Current release

**v0.8.4 - 4 December 2026**

The official APS CSV acquired on 4 December at 21:30 UTC contains 2,783 rows and 1,614 application families: 1,522 Active and 92 Withdrawn. Comparison by Application ID with 27 November identifies 31 further withdrawals, Change Request flags changing in 172 records from 99 families, and Comments flags changing in five records. Overall, 202 rows from 129 families differ; these overlapping field-level sets are not additive. APS Statistics published at 21:26 UTC reports 1,523 Active and 92 Withdrawn out of 1,615 applications. Withdrawal totals now agree; the one-application total/Active difference is explicitly retained without an inferred identity or cause.

For .lugano (CDL2651T-T31516), only the Change Request flag changes. The string, Active status and String Evaluation Processing stage are unchanged; the acquired public request list has no details. The current Atlas and graph use the new export. Derived identical-string groups are 213 / 615 active applications, distinct from the unchanged official 17 November contention file at 226 / 705. The observation history now has 13,915 rows across five dated snapshots. Explorer wording distinguishes the completed String Confirmation milestone, the frozen Reveal Day inventory and .wdo's last published administrative-check statement.

Four-language Field Notes and the timeline also cover ICANN's 3 December announcement: an expected volume refund of approximately USD 24,000 per full-fee application, the 19 December–4 January operational pause, and the already-adjusted 16 March 2027 input and objections deadline. The notice promises timing information in early 2027, not specific dates for the draw or evaluation results. Five separately published singular/plural notifications are documented with no determination in their public register; FALSE CSV flags are not treated as evidence that no notifications exist. See the [source comparison and publication review](docs/aps-followup-2026-12-04.md).

RR1/RR2/RR3, earlier observations, original evidence and previous technical packages remain unchanged. The December observation belongs to the v0.8.4 technical publication and does not extend the RR3 DOI.

## Previous verified APS follow-up

"""


DATA_README_CURRENT = """## Current APS follow-up · acquired 4 December 2026

`applications_2026_aps_followup_20261204.csv` is the current normalized official APS public export. Provenance is in `applications_2026_aps_followup_20261204_provenance.json`, the complete comparison in `round_2026_followup_20261204.json`, and original response bytes and corroborating sources under `evidence/round-2026-followup-20261204/`. The CSV was acquired at 21:30:12.611556 UTC; its acquisition is not a publication or application-event timestamp.

The export retains 2,783 records, 1,614 base application families and 1,169 related -R records, with no added or removed IDs. It yields 1,522 Active and 92 Withdrawn families, including 31 further Active → Withdrawn changes compared with 27 November. Change Request flags turn TRUE in 172 records belonging to 99 families; Comments flags turn TRUE in five records from five families. Overall, 202 rows and 129 families change. These sets overlap and cannot be added together. The acquired request lists contain 93 occurrences across 93 families, sharing 15 distinct request IDs; six labelled families have empty public lists. Families, records and requests are distinct units.

APS Statistics published at 21:26:45.747 UTC and acquired at 21:30:00.424015 UTC separately reports 1,615 applications: 1,523 Active and 92 Withdrawn, with 481 applicants, 1,127 unique primary strings and nine variants. Both sources now show 92 withdrawals; Statistics still has one additional total and Active application. That difference is preserved without assigning an identity or cause. The .wdo public summary retains its last published administrative-check statement of 7 October; it does not reveal the current internal state.

For .lugano (`CDL2651T-T31516`), only the Change Request flag differs from the 27 November CSV. The string, Active status and String Evaluation Processing stage are unchanged. Its summary was last published on 30 November at 23:30:08.918 UTC; the acquired public Change Requests list is empty. The observation does not establish the request's content, submission date or outcome.

The current graph derives 213 identical-string groups with 615 active applications. Its 1,516 active new-primary applications cover 1,114 distinct strings; six existing-TLD variant-only applications are separate. The 152 selected replacements remain unchanged. The official contention CSV dated 17 November is byte-identical on recheck and retains 226 sets / 705 rows. Five singular/plural notifications are separately published in ICANN's register, with no determination in those rows; FALSE export flags do not establish absence of notifications. The append-only observation history contains 13,915 rows across five dated snapshots.

The current technical package follows `currentDataPackPath` in [publication.json](../publication.json). Previous observations and packages, original evidence and RR1/RR2/RR3 keep their bytes and dates. The [4 December source review](https://github.com/robertbregy/Connecting-the-Dots/blob/main/docs/aps-followup-2026-12-04.md) also documents ICANN's 3 December refund and operational-pause notice. The sections below are historical descriptions of their own snapshots.

## Previous APS follow-up · acquired 27 November 2026
"""


DOCUMENT = """# APS follow-up — 4 December 2026 source and publication review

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
"""


def dump_json(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def add_once(items, value, key="id"):
    """Append a new record, accepting only an identical existing record."""
    matches = [item for item in items if item.get(key) == value[key]]
    if not matches:
        items.append(copy.deepcopy(value))
    elif len(matches) != 1 or matches[0] != value:
        raise ValueError(f"Existing editorial record differs: {key}={value[key]}")


def prepare(inputs):
    outputs = copy.deepcopy(inputs)
    translations = json.loads(inputs["data/translations.json"])
    if set(TEXT) != {"en", "it", "de", "fr"} or any(set(values) != set(TEXT["en"]) for values in TEXT.values()):
        raise ValueError("New editorial translations must have identical keys in all four languages")
    for language, values in TEXT.items():
        translations[language].update(values)
    outputs["data/translations.json"] = dump_json(translations)

    stories = json.loads(inputs["data/behind_round_stories.json"])
    episode = next(item for item in stories["episodes"] if item["id"] == "reveal-day-counts")
    for record in SOURCE_RECORDS:
        add_once(episode["sources"], record)
    if not set(SOURCE_IDS) <= {item["id"] for item in episode["sources"]}:
        raise ValueError("A source cited by the new Field Note is missing")
    add_once(episode["editorialUpdates"], UPDATE)
    add_once(episode["revisionHistory"], REVISION, "changeKey")
    episode["latestUpdate"] = {"id": UPDATE_ID, "labelKey": "fieldDec04LatestLink"}
    episode["revisedOn"] = DATE
    stories["lastReviewed"] = DATE
    outputs["data/behind_round_stories.json"] = dump_json(stories)

    timeline = json.loads(inputs["data/inside_the_round_events.json"])
    old_events = copy.deepcopy(timeline["events"])
    for event in EVENTS:
        matches = [item for item in timeline["events"] if item["id"] == event["id"]]
        if matches:
            if len(matches) != 1 or matches[0] != event:
                raise ValueError("Existing timeline event differs: " + event["id"])
        else:
            insertion = next((i for i, item in enumerate(timeline["events"]) if not item.get("date") or item["date"] > event["date"]), len(timeline["events"]))
            timeline["events"].insert(insertion, copy.deepcopy(event))
    new_event_ids = {event["id"] for event in EVENTS}
    if [event for event in timeline["events"] if event["id"] not in new_event_ids] != [event for event in old_events if event["id"] not in new_event_ids]:
        raise ValueError("Existing timeline events were rewritten or reordered")
    community = next(event for event in timeline["events"] if event["id"] == "community-input")
    if community.get("endDate") != "2027-03-16" or community.get("state") != "current":
        raise ValueError("The programme pause must not change the existing 16 March objection deadline")
    timeline["lastReviewed"] = DATE
    outputs["data/inside_the_round_events.json"] = dump_json(timeline)

    readme = inputs["README.md"]
    if readme.startswith("# Connecting the Dots — v0.8.3\n"):
        previous_lead = "**v0.8.3 · 27 November 2026.** A separately dated APS export, verified application changes and explicit differences between official statistics and public records."
        if readme.count(previous_lead) != 1 or readme.count("## Current release\n\n**v0.8.3 - 27 November 2026**") != 1:
            raise ValueError("README v0.8.3 structure changed unexpectedly")
        readme = readme.replace("# Connecting the Dots — v0.8.3\n", "# Connecting the Dots — v0.8.4\n", 1)
        readme = readme.replace(previous_lead, README_LEAD, 1)
        readme = readme.replace("## Current release\n\n", README_RELEASE, 1)
    elif not readme.startswith("# Connecting the Dots — v0.8.4\n") or README_LEAD not in readme or README_RELEASE not in readme:
        raise ValueError("README is neither the expected baseline nor this prepared v0.8.4")
    outputs["README.md"] = readme
    data_readme = inputs["data/README.md"]
    old_heading = "## Current APS follow-up · acquired 27 November 2026"
    if old_heading in data_readme:
        if data_readme.count(old_heading) != 1:
            raise ValueError("Data README has an ambiguous current APS section")
        data_readme = data_readme.replace(old_heading, DATA_README_CURRENT.rstrip(), 1)
    elif DATA_README_CURRENT.rstrip() not in data_readme:
        raise ValueError("Data README is neither the expected baseline nor this prepared follow-up")
    outputs["data/README.md"] = data_readme
    source = inputs["src/index.web.html"]
    for previous, current in (
        ('<strong data-number="1119">1,119</strong>', '<strong data-number="1114">1,114</strong>'),
        ('<strong data-number="222">222</strong>', '<strong data-number="213">213</strong>'),
    ):
        if source.count(previous) == 1 and current not in source:
            source = source.replace(previous, current, 1)
        elif source.count(current) != 1 or previous in source:
            raise ValueError("Native Atlas metric is neither the reviewed baseline nor the current value")
    outputs["src/index.web.html"] = source
    outputs["docs/aps-followup-2026-12-04.md"] = DOCUMENT
    return outputs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Validate the preparation without writing")
    args = parser.parse_args()
    paths = ("data/translations.json", "data/behind_round_stories.json", "data/inside_the_round_events.json", "README.md", "data/README.md", "src/index.web.html", "docs/aps-followup-2026-12-04.md")
    inputs = {name: (ROOT / name).read_text(encoding="utf-8") if (ROOT / name).exists() else "" for name in paths}
    outputs = prepare(inputs)
    if prepare(outputs) != outputs:
        raise ValueError("Editorial preparation is not idempotent")
    changed = [name for name in paths if inputs[name] != outputs[name]]
    if not args.check:
        for name in changed:
            (ROOT / name).write_text(outputs[name], encoding="utf-8")
    print(json.dumps({"mode": "check" if args.check else "apply", "changedFiles": changed, "translationKeysPerLanguage": len(TEXT["en"]), "idempotenceVerified": True}, ensure_ascii=False))


if __name__ == "__main__":
    main()
