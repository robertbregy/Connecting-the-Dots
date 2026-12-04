#!/usr/bin/env python3
"""Apply the v0.8.4 Explorer chronology and public-listing copy corrections.

Only the mutable translation source is changed. Frozen datasets, evidence,
research releases and historical publication packages are not modified.
Run before build.py and the new publication-review hash generation.

The corrections distinguish the Explorer's frozen Reveal Day string inventory
from the separately dated current Application Atlas. The .wdo statement is
anchored to its public summary's 7 October 2026 publication, not an inferred
current internal state. The archived source is recorded at:
data/evidence/round-2026-followup-20261127/source-observations.json.

--check validates all replacement preconditions without writing any file.
"""
from __future__ import annotations

import argparse
import copy
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

# Exact sentence replacements keep unrelated historical evidence and prose intact.
# Each source sentence must occur exactly once, or its exact replacement must
# already occur exactly once. Unexpected upstream edits fail before any write.
REPLACEMENTS = {
    "en": {
        "guard3": [(
            "Strings and contention sets may still change during the Replacement Period before String Confirmation Day.",
            "The Replacement Period ended on 21 October 2026 and String Confirmation Day took place on 17 November 2026. Later application-level observations are shown in the separately dated Application Atlas; they do not rewrite the Explorer's frozen Reveal Day inventory.",
        )],
        "exploreCoverageBody": [(
            "The separate official APS public listing now contains 2,783 rows representing 1,614 published applications with 1,169 replacement records; the single pending .wdo is outside that listing.",
            "The archived official APS public exports contain 2,783 rows: 1,614 base application IDs and 1,169 related replacement records. .wdo is absent from those exports; a separate public APS summary is available.",
        )],
        "exploreCorpusNoteBody": [(
            "For 2026, the public ICANN APS Applications CSV is locally archived with 2,783 rows for 1,614 published application IDs (including 1,169 replacement-string records), against 1,615 official applications; .wdo awaits administrative publication.",
            "For 2026, the public ICANN APS Applications CSV is locally archived with 2,783 rows: 1,614 base application IDs and 1,169 related replacement-string records, against 1,615 applications in APS Statistics. .wdo is absent from the export but has a separate public APS summary. That summary, last published on 7 October 2026, records an administrative check; it does not establish the application's current internal state.",
        ), (
            "The frozen 980-string secondary inventory used by the Explorer matches exactly the primary-string set derived from the APS listing after excluding the six applications for variants of existing TLDs.",
            "The frozen 980-string secondary inventory used by the Explorer matches exactly the initial primary-string set derived from the APS export archived on 11 October 2026, after excluding the six applications for variants of existing TLDs.",
        ), (
            "Selection of replacement strings remains pending String Confirmation, while contention labels are not authoritative until String Evaluation.",
            "String Confirmation Day took place on 17 November 2026. Selected replacements and subsequent application changes appear in the separately dated Application Atlas. The Explorer retains the frozen Reveal Day string inventory; APS contention labels are not authoritative before String Evaluation.",
        )],
        "applicationCorpusReady": [(
            "Separately, the new official ICANN APS CSV lists 2,783 rows for 1,614 public applications plus 1,169 replacement records. One of ICANN's 1,615 total (.wdo) lacks a public listing.",
            "Separately, the archived official ICANN APS CSV contains 2,783 rows: 1,614 base application IDs and 1,169 related replacement records, against 1,615 applications in APS Statistics. .wdo is absent from that export; a separate public APS summary is available.",
        )],
    },
    "it": {
        "guard3": [(
            "Stringhe e contention set possono ancora cambiare durante il Replacement Period prima dello String Confirmation Day.",
            "Il Replacement Period si è concluso il 21 ottobre 2026 e lo String Confirmation Day si è svolto il 17 novembre 2026. Le osservazioni successive sulle singole candidature sono presentate nell’Application Atlas con date distinte; non riscrivono l’inventario del Reveal Day congelato nell’Explorer.",
        )],
        "exploreCoverageBody": [(
            "L'elenco pubblico ufficiale APS contiene ora 2.783 righe per 1.614 candidature pubblicate e 1.169 record di sostituzione; l'unica .wdo ancora in verifica non vi compare.",
            "Gli export pubblici ufficiali APS archiviati contengono 2.783 righe: 1.614 Application ID di base e 1.169 record collegati di stringhe sostitutive. .wdo non compare in questi export; dispone di una scheda di sintesi pubblica separata su APS.",
        )],
        "exploreCorpusNoteBody": [(
            "Per il 2026 è archiviato localmente il CSV pubblico ufficiale ICANN APS: 2.783 righe per 1.614 candidature pubblicate, comprese 1.169 righe relative a stringhe sostitutive, a fronte di 1.615 candidature ufficiali; .wdo attende la conclusione della verifica amministrativa.",
            "Per il 2026 è archiviato localmente il CSV pubblico ufficiale ICANN APS: 2.783 righe, ossia 1.614 Application ID di base e 1.169 record collegati di stringhe sostitutive, a fronte di 1.615 candidature nelle statistiche APS. .wdo non compare nell’export, ma dispone di una scheda di sintesi pubblica separata su APS. La scheda, pubblicata l’ultima volta il 7 ottobre 2026, riporta una verifica amministrativa; non documenta lo stato interno attuale della candidatura.",
        ), (
            "L’inventario secondario congelato delle 980 stringhe dell’Explorer coincide esattamente con l’insieme delle stringhe primarie ricavato dall’APS escludendo le sei domande di varianti per TLD esistenti.",
            "L’inventario secondario congelato delle 980 stringhe dell’Explorer coincide esattamente con l’insieme iniziale delle stringhe primarie ricavato dall’export APS archiviato l’11 ottobre 2026, escludendo le sei domande di varianti per TLD esistenti.",
        ), (
            "La scelta delle stringhe sostitutive sarà confermata allo String Confirmation Day; le etichette di contesa non sono definitive prima della String Evaluation.",
            "Lo String Confirmation Day si è svolto il 17 novembre 2026. Le stringhe sostitutive selezionate e le successive variazioni delle candidature sono presentate nell’Application Atlas con date distinte. L’Explorer conserva l’inventario delle stringhe del Reveal Day; le etichette di contesa APS non sono definitive prima della String Evaluation.",
        )],
        "applicationCorpusReady": [(
            "Separatamente, il nuovo CSV ufficiale ICANN APS include 2.783 righe per 1.614 candidature pubbliche, di cui 1.169 record di sostituzione -R. Una delle 1.615 candidature ufficiali (.wdo) non è ancora pubblicata.",
            "Separatamente, il CSV ufficiale ICANN APS archiviato contiene 2.783 righe: 1.614 Application ID di base e 1.169 record collegati di sostituzione -R, a fronte di 1.615 candidature nelle statistiche APS. .wdo non compare in questo export; dispone di una scheda di sintesi pubblica separata su APS.",
        )],
    },
    "de": {
        "guard3": [(
            "Strings und Contention Sets können sich während der Replacement Period bis zum String Confirmation Day noch ändern.",
            "Die Replacement Period endete am 21. Oktober 2026; der String Confirmation Day fand am 17. November 2026 statt. Spätere Beobachtungen zu einzelnen Anträgen werden im separat datierten Application Atlas dargestellt; sie verändern das eingefrorene Reveal-Day-Inventar des Explorers nicht.",
        )],
        "exploreCoverageBody": [(
            "Die separate offizielle APS-Liste umfasst 2.783 Zeilen für 1.614 veröffentlichte Bewerbungen und 1.169 Ersatzdatensätze; die noch geprüfte .wdo fehlt.",
            "Die archivierten offiziellen öffentlichen APS-Exporte enthalten 2.783 Zeilen: 1.614 Basis-Application-IDs und 1.169 zugehörige Ersatzstring-Datensätze. .wdo fehlt in diesen Exporten; eine separate öffentliche APS-Zusammenfassung ist verfügbar.",
        )],
        "exploreCorpusNoteBody": [(
            "Für 2026 ist die öffentliche offizielle ICANN-APS-Liste mit 2.783 Zeilen lokal archiviert: 1.614 veröffentlichte Bewerbungs-IDs und 1.169 Ersatzstring-Datensätze, gegenüber 1.615 offiziellen Bewerbungen; .wdo wartet auf die administrative Prüfung.",
            "Für 2026 ist die öffentliche offizielle ICANN-APS-CSV lokal archiviert: 2.783 Zeilen mit 1.614 Basis-Application-IDs und 1.169 zugehörigen Ersatzstring-Datensätzen, gegenüber 1.615 Anträgen in der APS-Statistik. .wdo fehlt im Export, verfügt aber über eine separate öffentliche APS-Zusammenfassung. Diese wurde zuletzt am 7. Oktober 2026 veröffentlicht und nennt eine administrative Prüfung; sie belegt nicht den aktuellen internen Bearbeitungsstand des Antrags.",
        ), (
            "Das eingefrorene sekundäre Inventar der 980 Explorer-Strings stimmt exakt mit der Menge der primären Strings aus der APS-Liste überein, wenn die sechs Bewerbungen für Varianten bestehender TLDs ausgeschlossen werden.",
            "Das eingefrorene sekundäre Inventar der 980 Explorer-Strings stimmt exakt mit der ursprünglichen Menge der primären Strings aus dem am 11. Oktober 2026 archivierten APS-Export überein, wenn die sechs Bewerbungen für Varianten bestehender TLDs ausgeschlossen werden.",
        ), (
            "Die Wahl der Ersatzstrings bleibt bis zum String Confirmation Day offen; Contention-Marker sind vor der String Evaluation nicht verlässlich.",
            "Der String Confirmation Day fand am 17. November 2026 statt. Ausgewählte Ersatzstrings und spätere Antragsänderungen werden im separat datierten Application Atlas dargestellt. Der Explorer bewahrt das eingefrorene Reveal-Day-Stringinventar; APS-Contention-Marker sind vor der String Evaluation nicht maßgeblich.",
        )],
        "applicationCorpusReady": [(
            "Zusätzlich enthält die offizielle ICANN-APS-CSV 2.783 Zeilen zu 1.614 veröffentlichten Bewerbungen, darunter 1.169 -R-Ersatzdatensätze. Eine der offiziell 1.615 Bewerbungen (.wdo) fehlt noch in der öffentlichen Liste.",
            "Die archivierte offizielle ICANN-APS-CSV enthält separat 2.783 Zeilen: 1.614 Basis-Application-IDs und 1.169 zugehörige -R-Ersatzdatensätze, gegenüber 1.615 Anträgen in der APS-Statistik. .wdo fehlt in diesem Export; eine separate öffentliche APS-Zusammenfassung ist verfügbar.",
        )],
    },
    "fr": {
        "guard3": [(
            "Les chaînes et contention sets peuvent encore évoluer pendant la Replacement Period avant le String Confirmation Day.",
            "La Replacement Period s’est achevée le 21 octobre 2026 et le String Confirmation Day a eu lieu le 17 novembre 2026. Les observations ultérieures sur les candidatures figurent dans l’Application Atlas avec des dates distinctes ; elles ne réécrivent pas l’inventaire du Reveal Day figé dans l’Explorer.",
        )],
        "exploreCoverageBody": [(
            "La liste publique officielle APS compte désormais 2 783 lignes pour 1 614 candidatures publiées et 1 169 enregistrements de remplacement ; .wdo, encore en contrôle, en est absente.",
            "Les exports publics officiels APS archivés contiennent 2 783 lignes : 1 614 Application ID de base et 1 169 enregistrements associés de remplacement. .wdo ne figure pas dans ces exports ; une fiche de synthèse publique distincte est disponible sur APS.",
        )],
        "exploreCorpusNoteBody": [(
            "Pour 2026, le CSV public officiel d'ICANN APS est archivé localement : 2 783 lignes correspondant à 1 614 identifiants de candidature publiés et 1 169 lignes de remplacement, contre 1 615 candidatures officielles ; .wdo est encore en contrôle administratif.",
            "Pour 2026, le CSV public officiel d’ICANN APS est archivé localement : 2 783 lignes, soit 1 614 Application ID de base et 1 169 enregistrements associés de remplacement, contre 1 615 candidatures dans les statistiques APS. .wdo ne figure pas dans l’export, mais dispose d’une fiche de synthèse publique distincte sur APS. Cette fiche, publiée pour la dernière fois le 7 octobre 2026, mentionne un contrôle administratif ; elle n’établit pas l’état interne actuel de la candidature.",
        ), (
            "L’inventaire secondaire figé des 980 chaînes de l’Explorer coïncide exactement avec l’ensemble des chaînes primaires dérivé de la liste APS après exclusion des six candidatures à des variantes de TLD existants.",
            "L’inventaire secondaire figé des 980 chaînes de l’Explorer coïncide exactement avec l’ensemble initial des chaînes primaires dérivé de l’export APS archivé le 11 octobre 2026, après exclusion des six candidatures à des variantes de TLD existants.",
        ), (
            "Les choix de chaînes de remplacement attendent le String Confirmation Day ; les indicateurs de contention ne font pas autorité avant la String Evaluation.",
            "Le String Confirmation Day a eu lieu le 17 novembre 2026. Les remplacements sélectionnés et les changements ultérieurs des candidatures figurent dans l’Application Atlas avec des dates distinctes. L’Explorer conserve l’inventaire des chaînes du Reveal Day ; les indicateurs de contention APS ne font pas autorité avant la String Evaluation.",
        )],
        "applicationCorpusReady": [(
            "Le nouveau CSV officiel ICANN APS contient séparément 2 783 lignes pour 1 614 candidatures publiques, dont 1 169 enregistrements de substitution -R. Une candidature sur les 1 615 officielles (.wdo) n'est pas encore publiée.",
            "Le CSV officiel ICANN APS archivé contient séparément 2 783 lignes : 1 614 Application ID de base et 1 169 enregistrements associés de remplacement -R, contre 1 615 candidatures dans les statistiques APS. .wdo ne figure pas dans cet export ; une fiche de synthèse publique distincte est disponible sur APS.",
        )],
    },
}


def apply_changes(translations):
    """Return corrected translations and changed keys without mutating the input."""
    corrected = copy.deepcopy(translations)
    changed = []
    for language, entries in REPLACEMENTS.items():
        for key, changes in entries.items():
            before = corrected.get(language, {}).get(key)
            if not isinstance(before, str):
                raise ValueError(f"Missing translation: {language}/{key}")
            after = before
            for old, new in changes:
                if after.count(old) == 1 and new not in after:
                    after = after.replace(old, new, 1)
                elif old not in after and after.count(new) == 1:
                    continue
                else:
                    raise ValueError(f"Unexpected source text for {language}/{key}: {old}")
            if sorted(re.findall(r"\{[A-Za-z0-9]+\}", before)) != sorted(re.findall(r"\{[A-Za-z0-9]+\}", after)):
                raise ValueError(f"Translation placeholders changed: {language}/{key}")
            if before != after:
                corrected[language][key] = after
                changed.append(f"{language}/{key}")
    if "non più presenti" not in corrected["it"]["exploreCoverageBody"]:
        raise ValueError("Italian historical IANA coverage wording was lost")
    for language, marker in {
        "en": "all 1,930 applications",
        "it": "tutte le 1.930 candidature",
        "de": "alle 1.930 Bewerbungen",
        "fr": "les 1 930 candidatures",
    }.items():
        if marker not in corrected[language]["exploreCorpusNoteBody"]:
            raise ValueError(f"Historical 2012 corpus wording was lost: {language}")
    return corrected, changed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Validate exact replacements without writing")
    args = parser.parse_args()
    path = ROOT / "data/translations.json"
    original = json.loads(path.read_text(encoding="utf-8"))
    corrected, changed = apply_changes(original)
    second, repeated_changes = apply_changes(corrected)
    if repeated_changes or second != corrected:
        raise ValueError("Explorer correction is not idempotent")
    if changed and not args.check:
        path.write_text(json.dumps(corrected, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"mode": "check" if args.check else "apply", "changedKeys": changed, "idempotenceVerified": True}, ensure_ascii=False))


if __name__ == "__main__":
    main()
