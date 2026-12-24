#!/usr/bin/env python3
"""Build public, source-backed editorial field notes distinct from the frozen RR1.

A story can be revised as ICANN publishes better evidence. Every published
revision is tracked in Git. Never infer procedural reasons from count changes.
"""
from __future__ import annotations

from datetime import date
from html import escape as h
from pathlib import Path
import csv
import hashlib
import io
import json
from collections import Counter
from scripts.render_inside_round import BASE, LANGS, CSS

ROOT = Path(__file__).resolve().parents[1]
PRIMARY = (
    "https://data.iana.org/TLD/tlds-alpha-by-domain.txt",
    "https://newgtlds.icann.org/en/program-status/sunrise-claims-periods",
    "https://icann-community.atlassian.net/wiki/spaces/26R/",
    "https://www.icann.org/",
    "https://newgtldprogram-aps.icann.org/",
    "https://newgtldprogram.icann.org/",
    "https://english.casad.cas.cn/",
    "https://wdo.org/",
    "https://ised-isde.canada.ca/",
    "https://ofac.treasury.gov/",
)
SECONDARY = ("https://www.ntlddata.com/", "https://www.bortzmeyer.org/", "https://circleid.com/", "https://www.nic.ad.jp/")
RESEARCH = ("https://github.com/robertbregy/Connecting-the-Dots/", BASE)


def reader_source_url(url):
    """Keep historical provenance; send readers to the available APS listing."""
    if url == "https://newgtldprogram-aps.icann.org/aps/applications/export/csv":
        return "https://newgtldprogram-aps.icann.org/applications"
    return url

BEHIND_CSS = """
.behindStory{padding:26px;margin:20px 0}
.behindStory .eyebrow{margin:0 0 8px}
.behindStory h2{font-size:clamp(1.4rem,3vw,2.05rem);line-height:1.2;margin:8px 0 14px;letter-spacing:-.022em}
.behindCaseLead{font-size:1.04rem;line-height:1.68;max-width:78ch;color:var(--muted)}
.behindStatus{display:inline-block;margin:5px 0 16px;border:1px solid #a5bdd5;background:#eaf3fb;color:#164f7b;padding:6px 12px;border-radius:99px;font-size:.79rem;font-weight:760}
.behindFigures{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:25px 0 10px}
.behindFigure{background:var(--surface2);border:1px solid var(--border);border-radius:14px;padding:20px 16px;display:flex;flex-direction:column;gap:8px}
.behindFigure strong{font-variant-numeric:tabular-nums;font-size:clamp(2rem,4vw,3.1rem);font-weight:820;line-height:1.1;letter-spacing:-.05em}
.behindFigure .factLabel{font-size:.88rem;color:var(--muted);line-height:1.42}
.behindCaveat{font-size:.84rem;color:var(--muted);max-width:83ch}
.behindFindings{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:13px;margin:23px 0}
.behindFinding{border:1px solid var(--border);border-radius:14px;padding:22px;background:var(--surface)}
.behindFinding[data-status="documented"]{border-color:#7fb4a5;background:color-mix(in srgb,#e0f5ee 48%,var(--surface))}
.behindFinding[data-status="unresolved"]{border-color:#c3b1d9;background:color-mix(in srgb,#f4eefc 44%,var(--surface))}
.behindFinding .findingPill{font-weight:790;font-size:.73rem;letter-spacing:.01em}
.behindFinding .findingNumbers{font-variant-numeric:tabular-nums;font-weight:780;font-size:1.1rem;margin:7px 0 3px}
.behindFinding h3{font-size:1.16rem;line-height:1.3;margin:10px 0}
.behindFinding p{color:var(--muted);line-height:1.65;font-size:.94rem;margin:0}
.behindReading{border-top:1px solid var(--border);margin-top:18px;padding-top:20px}
.behindReading h3,.behindSourcesBlock h3{font-size:1.18rem;line-height:1.3;margin:0 0 11px}
.behindReading p,.behindSourcesBlock p{line-height:1.65;color:var(--muted);max-width:88ch}
.behindSources{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px 13px;list-style:none;margin:12px 0 0;padding:0}
.behindSources a{display:block;padding:11px 13px;border:1px solid var(--border);border-radius:10px;text-decoration:none;color:var(--accent-text);overflow-wrap:anywhere;line-height:1.42;font-size:.87rem}
.behindSources a:hover,.behindSources a:focus-visible{text-decoration:underline;background:var(--surface2)}
.behindSources [data-source-kind="secondary"] a,.behindSources [data-source-kind="derived"] a{border-style:dashed}
.behindTableWrap{max-width:100%;min-width:0;overflow-x:auto;overflow-y:hidden;overscroll-behavior-inline:contain;-webkit-overflow-scrolling:touch}
.behindTableWrap:focus-visible{outline:3px solid var(--accent);outline-offset:3px}
.behindComparisonTable{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums;margin:12px 0 8px;overflow-wrap:anywhere}
.behindComparisonTable th,.behindComparisonTable td{padding:9px 12px;border-bottom:1px solid var(--border);text-align:right}
.behindComparisonTable th:first-child,.behindComparisonTable td:first-child{text-align:left}
.behindComparisonTable thead{background:var(--surface2)}
.behindComparisonTable [data-gap="1"]{font-weight:800}
.behindStringTable{width:100%;border-collapse:collapse;margin:12px 0;overflow-wrap:anywhere}
.behindStringTable caption{text-align:left;font-weight:720;line-height:1.5;margin-bottom:10px}
.behindStringTable th,.behindStringTable td{padding:10px 8px;border-bottom:1px solid var(--border);text-align:left;vertical-align:top}
.behindStringTable thead{background:var(--surface2)}
.behindStringTable code{white-space:normal;overflow-wrap:anywhere}
.behindWithdrawalDetails{margin:18px 0}.behindWithdrawalDetails summary{cursor:pointer;font-weight:750;color:var(--accent-text);padding:10px 0}
.behindWithdrawalDetails .behindStringTable{min-width:790px;font-size:.88rem}.behindWithdrawalDetails time{font-variant-numeric:tabular-nums}
.behindIdentityList{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:12px 0 18px}
.behindIdentityCard{border:1px solid var(--border);border-radius:12px;padding:17px;background:var(--surface2)}
.behindIdentityCard strong{font-size:1.12rem;display:block;margin-bottom:8px}
.behindStoryLink{display:inline-flex;align-items:center;margin-top:12px;padding:10px 13px;border-radius:10px;background:var(--accent);color:#fff!important;font-weight:760;text-decoration:none;line-height:1.3}
.behindStoryLink:hover,.behindStoryLink:focus-visible{text-decoration:underline}
.governanceCrosslink{background:var(--surface2);border:1px solid var(--border);border-radius:12px;padding:14px 17px;margin-top:21px}
.governanceCrosslink a{color:var(--accent-text);text-decoration:underline;text-underline-offset:3px;font-weight:730;line-height:1.5}
.behindCaseFooter{display:flex;flex-wrap:wrap;gap:10px;align-items:center;border-top:1px solid var(--border);margin-top:21px;padding-top:18px;color:var(--muted);font-size:.83rem}
.behindCaseFooter time{font-variant-numeric:tabular-nums}
.behindRevisionHistory{margin:0;padding:0 0 0 20px;color:var(--muted);font-size:.87rem;line-height:1.55}.behindRevisionHistory time{font-weight:740;color:var(--text);font-variant-numeric:tabular-nums;margin-right:7px}
@media(max-width:720px){.behindFigures{grid-template-columns:1fr}.behindFigure{padding:16px}.behindFigure strong{font-size:2.25rem}.behindFindings{grid-template-columns:1fr}.behindSources{grid-template-columns:1fr}.behindStory{padding:16px}.behindIdentityList{grid-template-columns:1fr}.behindComparisonTable th,.behindComparisonTable td{padding:8px 6px;font-size:.79rem}}
"""

CONTENT_KEYS = (
    "behindCaseNumber","behindCaseTitle","behindCaseLead","behindStatusPartial",
    "behindCountPaid","behindCountOfficial","behindCountSecondary",
    "behindCountSecondaryCaveat","behindExplorerBridge","behindDifference1","behindDifference2",
    "behindExplainedBadge","behindOpenBadge","behindExplainedTitle",
    "behindExplainedBody","behindOpenTitle","behindOpenBody",
    "behindWhyTitle","behindWhyBody","behindMethodTitle",
    "behindMethodBody","behindSourcesTitle","behindReviewDateLabel",
    "behindUpdateTitle","behindUpdateBody","behindIndependenceTitle",
    "behindIndependenceBody","behindSourcesPreface",
    "behindRegionalTitle","behindRegionalLead","behindRegionalConclusion",
    "behindRegionHeader","behindRegionOfficial","behindRegionVisible","behindRegionDelta","behindRegionTotal",
    "behindRegionNA","behindRegionEUR","behindRegionAP","behindRegionAF","behindRegionLAC",
    "behindIndependentTitle","behindIndependentBody","behindCoverageTitle","behindCoverageBody"
)

def validate_round_followup(root=ROOT):
    """Reproduce the current follow-up without changing the frozen 17 November evidence."""
    follow = json.loads((root / "data/round_2026_followup_20261122.json").read_text(encoding="utf-8"))
    prov = json.loads((root / follow["currentExportProvenance"]).read_text(encoding="utf-8"))
    evidence = json.loads((root / follow["evidenceRegister"]).read_text(encoding="utf-8"))
    if follow.get("observedOn") != "2026-11-22" or follow.get("classification") != "source-backed-current-observation-separate-from-frozen-research":
        raise ValueError("Unclassified or undated November follow-up")
    for rel, expected in follow["preservedSourceHashes"].items():
        if hashlib.sha256((root / rel).read_bytes()).hexdigest() != expected:
            raise ValueError("The follow-up changed a frozen source: " + rel)
    translations = json.loads((root / "data/translations.json").read_text(encoding="utf-8"))
    for language, expected in follow["preservedHistoricalTranslationSHA256"].items():
        historical = {key: translations[language][key] for key in follow["preservedHistoricalTranslationKeys"]}
        text_hash = hashlib.sha256(json.dumps(historical, ensure_ascii=False, sort_keys=True,
                                             separators=(",", ":")).encode()).hexdigest()
        if text_hash != expected:
            raise ValueError("The dated 17 November editorial observation was rewritten: " + language)
    raw = (root / prov["rawFile"]).read_bytes()
    normalized = (root / follow["currentExport"]).read_bytes()
    if (hashlib.sha256(raw).hexdigest() != prov["originalCSVSHA256"] or
            hashlib.sha256(normalized).hexdigest() != prov["normalizedCSVSHA256"]):
        raise ValueError("Current APS source checksum differs from acquisition evidence")
    lines = raw.decode("utf-8-sig").splitlines()
    header = next(i for i, line in enumerate(lines) if "Application ID" in line and "Primary String" in line)
    original_rows = list(csv.DictReader(io.StringIO("\n".join(lines[header:]))))
    current_rows = list(csv.DictReader(io.StringIO(normalized.decode("utf-8"))))
    if current_rows != original_rows or len(current_rows) != 2783 or len(current_rows[0]) != 34:
        raise ValueError("Current APS normalization lost, changed or reordered official fields")
    if Counter(r["Application Status"] for r in current_rows) != {"Active": 1595, "Withdrawn": 19, "Deactivated": 1169}:
        raise ValueError("Current APS status counts differ from captured evidence")
    old_path = root / "data/applications_2026_aps_string_confirmation_20261117.csv"
    old = {r["Application ID"]: r for r in csv.DictReader(io.StringIO(old_path.read_text(encoding="utf-8")))}
    if set(old) != {r["Application ID"] for r in current_rows}:
        raise ValueError("The follow-up must reconcile every record against the frozen source")
    changes = [{"applicationId": r["Application ID"], "string": r["Primary String"],
                "applicant": r["Applicant Name"], "previousStatus": old[r["Application ID"]]["Application Status"],
                "currentStatus": r["Application Status"]} for r in current_rows
               if r["Application Status"] != old[r["Application ID"]]["Application Status"]]
    if (changes != follow["statusChangesSinceFrozen17"] or changes != prov["changedStatusRecords"] or
            len(changes) != 10 or any((r["previousStatus"], r["currentStatus"]) != ("Active", "Withdrawn") for r in changes)):
        raise ValueError("The ten further withdrawals are not reproduced by the two source files")
    all_changes = []
    changed_fields = Counter()
    for row in current_rows:
        fields = {key: [old[row["Application ID"]][key], value] for key, value in row.items()
                  if old[row["Application ID"]][key] != value}
        changed_fields.update(fields.keys())
        if fields:
            all_changes.append({"recordId": row["Application ID"],
                                "applicationFamilyId": row["Application ID"].removesuffix("-R"),
                                "string": row["Primary String"], "changes": fields})
    if (all_changes != follow["allChangedFieldsSinceFrozen17"] or len(all_changes) != 20 or
            changed_fields != {"Application Status": 10, "Label: Change Request": 10} or
            follow["changeRequestLabelFollowup"]["applicationFamilyCount"] != 7):
        raise ValueError("The complete APS field comparison or Change Request scope is not reproduced")
    groups = Counter(r["Primary String"] for r in current_rows if r["Application Status"] == "Active"
                     and r["Application Type"] != "Existing gTLD with Variants")
    derived = follow["currentExactStringOverlap"]
    if ((sum(groups.values()), len(groups), sum(n > 1 for n in groups.values()), sum(n for n in groups.values() if n > 1)) !=
            (1589, 1119, 225, 695) or derived.get("isNewOfficialContentionDetermination") is not False or
            derived.get("official17NovemberReference") != {"sets": 226, "applicationRows": 705}):
        raise ValueError("Current calculated overlaps must remain distinct from official 17 November contention")
    correction = follow["announcementCorrection"]
    if (correction["originalToUpdated"]["proceedingApplications"] != [1610, 1606] or
            correction["originalToUpdated"]["contentionApplicationsAfter"] != [709, 705] or
            correction["originalToUpdated"]["eligibleReplacements"] != [287, 442] or
            correction["historicalFourUnitDifferenceStatus"] != "superseded-by-official-correction" or
            correction["actualCorrectionPublicationDate"] is not None or
            correction["residualInconsistency"] != {"correctedBefore": 263, "after": 226, "arithmeticReduction": 37, "retainedFewerSetsBullet": 36}):
        raise ValueError("The official correction must retain its dating and residual arithmetic limits")
    sources = {s["id"]: s for s in evidence["sources"]}
    stats_raw = root / "data/evidence/round-2026-followup-20261122/aps-statistics-raw.json"
    if hashlib.sha256(stats_raw.read_bytes()).hexdigest() != sources["statistics-api"]["rawSHA256"]:
        raise ValueError("Current statistics were not preserved with their source checksum")
    stats = json.loads(stats_raw.read_text(encoding="utf-8"))
    statuses = {x["status"]: x["count"] for x in stats["applications"]["byStatus"]}
    if (stats["lastPublishedAt"] != follow["currentStatistics"]["lastPublishedAt"] or
            stats["applications"]["totalNumOfApplications"] != 1615 or statuses["Active"] != 1596 or statuses["Withdrawn"] != 19):
        raise ValueError("Current aggregate figures differ from the dated API evidence")
    if (sources["applications-csv"]["rawSHA256"] != prov["originalCSVSHA256"] or
            sources["applications-csv"]["retrievedAtUTC"] != prov["retrievedAtUTC"] or
            not sources["announcement-updated"]["url"].endswith("-updated-17-11-2026-en")):
        raise ValueError("The follow-up lacks attributable export/correction sources")
    return follow


def validate_editorial_updates(case, translations, root=ROOT):
    """Validate new dated evidence separately from the preserved first observation."""
    updates=case.get("editorialUpdates",[])
    if not updates:
        return
    expected={
        "reveal-day-counts":["aps-count-reconciliation","aps-publication-calendar","string-confirmation-reconciliation","official-correction-20261122","current-aps-followup-20261122","current-aps-followup-20261127","current-aps-followup-20261204","current-aps-followup-20261224"],
        "replacement-strings":["aps-string-reconciliation","string-confirmation-replacement-outcome","replacement-eligibility-correction-20261122"],
    }
    if [item.get("id") for item in updates]!=expected.get(case["id"]):
        raise ValueError("Unreviewed field-note update identity: "+case["id"])
    latest = case.get("latestUpdate")
    if latest:
        if latest["id"] != updates[-1]["id"] or any(not translations[lang].get(latest["labelKey"]) for lang in LANGS):
            raise ValueError("The current field-note link must identify the latest translated update")
    sources={source["id"] for source in case["sources"]}
    for item in updates:
        if date.fromisoformat(item["date"]) > date.fromisoformat(case["revisedOn"]):
            raise ValueError("Updated evidence cannot post-date the case revision")
        if not item.get("sourceIds") or any(s not in sources for s in item["sourceIds"]):
            raise ValueError("Updated field-note evidence lacks sources")
        keys=[item.get("reviewLabelKey","field18ReviewLabel"),item["titleKey"],*item["paragraphKeys"]]
        if item.get("supersededBy"):
            target = next((u for u in updates if u["id"] == item["supersededBy"]), None)
            if not target or target["date"] <= item["date"] or not item.get("historicalNoticeKey"):
                raise ValueError("Superseded evidence requires a later dated update and a reader notice")
            keys.append(item["historicalNoticeKey"])
        if item.get("closingKey"):
            keys.append(item["closingKey"])
        if item.get("evidenceLinks"):
            for link in item["evidenceLinks"]:
                if not link["url"].startswith((*PRIMARY, *RESEARCH)):
                    raise ValueError("Unattributed follow-up evidence link")
                keys.append(link["labelKey"])
        if item.get("withdrawalTable"):
            table = item["withdrawalTable"]
            verified_tables = {
                "current-aps-followup-20261127": ("data/evidence/round-2026-followup-20261127/withdrawals-42-official-summary-corroboration.json", 42, ("2026-11-23", "2026-11-25", "2026-11-26")),
                "current-aps-followup-20261204": ("data/evidence/round-2026-followup-20261204/withdrawals-31-official-summary-corroboration.json", 31, ("2026-11-27", "2026-12-02")),
            }
            expected_file, expected_count, publication_dates = verified_tables[item["id"]]
            if table["file"] != expected_file:
                raise ValueError("Unexpected withdrawal corroboration source")
            records = json.loads((root / table["file"]).read_text(encoding="utf-8"))["records"]
            if len(records) != expected_count or len({r["application_id"] for r in records}) != expected_count:
                raise ValueError("The dated follow-up must identify every reviewed status change")
            if any(r["csv_before_status"] != "Active" or r["csv_after_status"] != "Withdrawn"
                   or not r["matches_csv_identity_and_status"]
                   or not r["last_published_at_utc"].startswith(publication_dates)
                   for r in records):
                raise ValueError("Withdrawal table differs from the official summaries")
            keys.extend([table["summaryKey"], table["captionKey"], *table["headerKeys"]])
        if item.get("link"):
            if item["link"]["path"]!="replacement-strings/#aps-string-reconciliation":
                raise ValueError("Unexpected reconciliation destination")
            keys.append(item["link"]["labelKey"])
        evidence=item.get("reconciliation")
        if evidence:
            if (evidence["officialFile"]!="data/applications_2026_aps_official_listing.csv" or
                    evidence["secondaryFile"]!="data/applications_2026_strings_reveal.csv" or
                    evidence["officialArchivedOn"]!="2026-10-11" or
                    evidence["secondarySnapshot"]!="2026-10-07"):
                raise ValueError("Reconciliation must identify the two dated archived inputs")
            official_path=root/evidence["officialFile"]
            secondary_path=root/evidence["secondaryFile"]
            with official_path.open(encoding="utf-8-sig",newline="") as stream:
                rows=list(csv.DictReader(stream))
            base=[r for r in rows if not r["Application ID"].endswith("-R")]
            if len({r["Application ID"] for r in base})!=len(base):
                raise ValueError("APS base application IDs are not unique")
            excluded=[r for r in base if r["Application Type"]=="Existing gTLD with Variants"]
            kept=[r for r in base if r["Application Type"]!="Existing gTLD with Variants"]
            official={r["Primary String"].strip().lower() for r in kept}
            with secondary_path.open(encoding="utf-8-sig",newline="") as stream:
                secondary={r["string"].strip().lower() for r in csv.DictReader(stream)}
            result={"publicRows":len(rows),"replacementRows":len(rows)-len(base),
                    "baseApplications":len(base),"existingVariantApplications":len(excluded),
                    "remainingApplications":len(kept),
                    "allPrimaryStrings":len({r["Primary String"].strip().lower() for r in base}),
                    "filteredPrimaryStrings":len(official),"secondaryPrimaryStrings":len(secondary),
                    "exactSetEquality":official==secondary,
                    "missingFromSecondary":sorted(official-secondary),
                    "missingFromOfficial":sorted(secondary-official)}
            excluded_records=[{"applicationId":r["Application ID"],"primaryString":r["Primary String"],
                               "applicant":r["Applicant Name"]}
                              for r in sorted(excluded,key=lambda r:r["Application ID"])]
            hashes={"official":hashlib.sha256(official_path.read_bytes()).hexdigest(),
                    "secondary":hashlib.sha256(secondary_path.read_bytes()).hexdigest()}
            set_hash=hashlib.sha256(("\n".join(sorted(official))+"\n").encode()).hexdigest()
            if (result!=evidence["result"] or excluded_records!=evidence["excludedApplications"] or
                    hashes!=evidence["sourceSHA256"] or set_hash!=evidence["setSHA256"] or
                    not result["exactSetEquality"] or result["filteredPrimaryStrings"]!=980 or
                    len(excluded_records)!=6):
                raise ValueError("Dated 980/986 evidence no longer matches the archived records")
            keys.extend([evidence["tableCaptionKey"],*evidence["tableHeaderKeys"]])
        for lang in LANGS:
            if any(not isinstance(translations[lang].get(key),str) or not translations[lang][key].strip() for key in keys):
                raise ValueError("Untranslated dated field-note update: "+lang)


def editorial_updates_markup(case, dictionary, lang, dynamic=False, heading="h3"):
    """The same sourced update appears in the native page and standalone article."""
    def copy(key,tag="p",extra=""):
        attr=(' data-i18n="'+h(key,quote=True)+'"') if dynamic else ""
        return '<'+tag+extra+attr+'>'+h(dictionary[key])+'</'+tag+'>'
    parts=[]
    for update in case.get("editorialUpdates",[]):
        identity=h(update["id"],quote=True)
        parts.append('<section class="behindReading behindEditorialUpdate" id="'+identity+'" data-field-update="'+identity+'" data-update-date="'+update["date"]+'" data-referenced-sources="'+h(",".join(update["sourceIds"]),quote=True)+'">')
        parts.append(copy(update.get("reviewLabelKey","field18ReviewLabel"),"time",' class="eyebrow" datetime="'+update["date"]+'"'))
        parts.append(copy(update["titleKey"],heading))
        if update.get("historicalNoticeKey"):
            parts.append(copy(update["historicalNoticeKey"], extra=' class="note" data-superseded-by="'+h(update["supersededBy"],quote=True)+'"'))
        parts.extend(copy(key) for key in update["paragraphKeys"])
        if update.get("withdrawalTable"):
            table = update["withdrawalTable"]
            records = json.loads((ROOT / table["file"]).read_text(encoding="utf-8"))["records"]
            caption_id = identity + "-withdrawals-caption"
            parts.append('<details class="behindWithdrawalDetails">' + copy(table["summaryKey"], "summary"))
            parts.append('<div class="behindTableWrap" role="region" tabindex="0" aria-labelledby="' + caption_id + '"><table class="behindStringTable">')
            parts.append(copy(table["captionKey"], "caption", ' id="' + caption_id + '"'))
            parts.append('<thead><tr>' + ''.join(copy(key, "th", ' scope="col"') for key in table["headerKeys"]) + '</tr></thead><tbody>')
            for row in sorted(records, key=lambda r: (r["expected_string"], r["application_id"])):
                aid = h(row["application_id"], quote=True)
                published = h(row["last_published_at_utc"], quote=True)
                display_date = h(row["last_published_at_utc"].replace("T", " ").removesuffix("Z") + " UTC")
                parts.append('<tr data-withdrawn-application="' + aid + '"><td><a href="' + h(row["public_summary_url"], quote=True) + '" target="_blank" rel="noopener noreferrer">' + aid + '</a></td><td><code>.' + h(row["expected_string"]) + '</code></td><td>' + h(row["expected_applicant"]) + '</td><td>Active → Withdrawn</td><td><time datetime="' + published + '">' + display_date + '</time></td></tr>')
            parts.append('</tbody></table></div></details>')
        evidence=update.get("reconciliation")
        if evidence:
            caption_id=identity+'-caption'
            parts.append('<div class="behindTableWrap" role="region" tabindex="0" aria-labelledby="'+caption_id+'"><table class="behindStringTable">')
            parts.append(copy(evidence["tableCaptionKey"],"caption",' id="'+caption_id+'"'))
            parts.append('<thead><tr>'+''.join(copy(key,"th",' scope="col"') for key in evidence["tableHeaderKeys"])+'</tr></thead><tbody>')
            for row in evidence["excludedApplications"]:
                aid=h(row["applicationId"],quote=True)
                parts.append('<tr data-excluded-application="'+aid+'"><td><a href="https://newgtldprogram-aps.icann.org/applications/'+aid+'/summary" target="_blank" rel="noopener noreferrer">'+aid+'</a></td><td><code>.'+h(row["primaryString"])+ '</code></td><td>'+h(row["applicant"])+ '</td></tr>')
            parts.append('</tbody></table></div>')
        if update.get("closingKey"):
            parts.append(copy(update["closingKey"]))
        if update.get("evidenceLinks"):
            parts.append('<ul class="behindSources behindFollowupEvidence">')
            for link in update["evidenceLinks"]:
                parts.append('<li><a href="' + h(link["url"], quote=True) + '">' + copy(link["labelKey"], "span") + '</a></li>')
            parts.append('</ul>')
        if update.get("link"):
            link=update["link"]
            parts.append('<p><a data-field-reconciliation-link href="'+BASE+'behind-the-round/'+lang+'/'+h(link["path"],quote=True)+'">'+copy(link["labelKey"],"span")+'</a></p>')
        parts.append('</section>')
    return "\n".join(parts)


def load():
    stories = json.loads((ROOT / "data/behind_round_stories.json").read_text(encoding="utf-8"))
    translations = json.loads((ROOT / "data/translations.json").read_text(encoding="utf-8"))
    validate_round_followup(ROOT)
    if stories.get("schemaVersion") != 1 or stories.get("editorialLayer") != "2026-round-field-notes-not-part-of-frozen-RR1":
        raise ValueError("Unsupported Behind the Round field-note register")
    editorial_date = date.fromisoformat(stories["lastReviewed"])
    ids = set()
    if not stories.get("episodes"):
        raise ValueError("At least one field note is required")
    frozen = json.loads((ROOT / "data/application_2026_snapshot.json").read_text(encoding="utf-8"))
    for case in stories["episodes"]:
        if case["id"] in ids or not case["id"].isascii() or not case["slug"].isascii():
            raise ValueError("Duplicate/non-ASCII field note identity")
        ids.add(case["id"])
        if (case.get("kind"),case.get("state")) not in (("counts","partly-explained"),("identity","documented-with-open-questions")):
            raise ValueError("Unknown type/evidentiary state " + case["id"])
        published = date.fromisoformat(case["publishedOn"])
        revised = date.fromisoformat(case["revisedOn"])
        if not (published <= revised <= editorial_date):
            raise ValueError("Field note chronology invalid")
        sources = {s["id"]:s for s in case["sources"]}
        if len(sources) != len(case["sources"]):
            raise ValueError("Duplicate source IDs")
        for source in sources.values():
            prefix = {"primary":PRIMARY,"secondary":SECONDARY,"derived":RESEARCH}.get(source["kind"])
            if not prefix or not source["url"].startswith(prefix):
                raise ValueError("Unreliable/unattributed source URL " + source["id"])
            for language in LANGS:
                if not translations[language].get(source["labelKey"]):
                    raise ValueError("Untranslated evidence " + source["id"] + " " + language)
        if case["kind"] == "identity":
            if case["id"] != "wdo-identity" or case.get("slug") != "wdo-identity" or case.get("number") != 2:
                raise ValueError("Unsupported identity case")
            section_ids = [item.get("titleKey") for item in case.get("sections",[])]
            if len(section_ids) != 7 or len(section_ids) != len(set(section_ids)):
                raise ValueError("Incomplete/duplicated WDO case sections")
            for section in case["sections"]:
                if not section.get("sourceIds") or any(sid not in sources for sid in section["sourceIds"]):
                    raise ValueError("Unsourced WDO analysis section")
            if len(case["sources"]) < 7 or not any("ofac.treasury.gov" in x["url"] for x in case["sources"]):
                raise ValueError("WDO case missing primary compliance source")
            for lang in LANGS:
                keys = ("wdoCaseNumber","wdoCaseTitle","wdoCaseLead","wdoCaseStatus","wdoArticleCta",
                        "wdoArticleReturn","wdoMetaTitle","wdoMetaDescription","wdoSourcePreface","wdoIdentityDataLabel","wdoIdentityDesignLabel",
                        "behindSourcesTitle","behindRevisionsTitle","behindIndependenceTitle","behindIndependenceBody",
                        "behindReviewDateLabel","wdoRevisionInitial")
                keys += tuple(k for section in case["sections"] for k in (section["titleKey"],section["bodyKey"]))
                if any(not translations[lang].get(k) for k in keys):
                    raise ValueError("Untranslated WDO case in " + lang)
            revisions=case.get("revisionHistory",[])
            if not revisions or revisions[-1].get("changeKey")!="wdoRevisionInitial":
                raise ValueError("Missing WDO original dated source audit")
            if any(date.fromisoformat(x["date"])>editorial_date or any(i not in sources for i in x.get("sourceIds",[])) for x in revisions):
                raise ValueError("WDO revision lacks checked sources")
            continue
        regions = case.get("regionalComparison",[])
        if {row["code"] for row in regions} != {"NA","EUR","AP","AF","LAC"}:
            raise ValueError("Missing five-region consistency crosscheck")
        totals = {key:sum(row[key] for row in regions) for key in ("officialApplications","visibleApplications","officialApplicants","visibleApplicants")}
        if totals != {"officialApplications":1615,"visibleApplications":1614,"officialApplicants":481,"visibleApplicants":480}:
            raise ValueError("Invalid 2026 regional reconciliation: "+str(totals))
        if any(row["officialApplications"]!=row["visibleApplications"] or row["officialApplicants"]!=row["visibleApplicants"] for row in regions if row["code"]!="AP"):
            raise ValueError("Regional discrepancy incorrectly extends beyond Asia-Pacific")
        revisions=case.get("revisionHistory",[])
        if (len(revisions)!=8 or revisions[0]["changeKey"]!="behindRevisionInitial" or
                revisions[1]["changeKey"]!="behindRevisionReconciled" or
                any(r["date"]!="2026-10-10" for r in revisions[:2]) or
                revisions[2]["changeKey"]!="field18Revision" or
                revisions[3]["changeKey"]!="behindRevisionStringConfirmation" or
                revisions[4]["changeKey"]!="behindRevisionCorrection20261122" or
                revisions[4]["date"]!="2026-11-22" or
                revisions[5]["changeKey"]!="behindRevisionFollowup20261127" or
                revisions[5]["date"]!="2026-11-27" or
                revisions[6]["changeKey"]!="behindRevisionFollowup20261204" or
                revisions[6]["date"]!="2026-12-04" or revisions[7]["changeKey"]!="release0805" or revisions[7]["date"]!="2026-12-24"):
            raise ValueError("The researched 2026 revision must be date and source tracked")
        validate_editorial_updates(case,translations)
        facts = {f["id"]:f for f in case["quantities"]}
        if set(facts) != {"paid","official","secondary"}:
            raise ValueError("Missing count observations")
        if tuple(facts[key]["value"] for key in ("paid","official","secondary")) != (1616,1615,1614):
            raise ValueError("Observed count history needs a new reviewed narrative before update")
        if facts["official"]["value"] != frozen["official"]["activeApplications"] or facts["secondary"]["value"] != frozen["stringInventory"]["secondaryApplicationsObserved"]:
            raise ValueError("Field note differs from frozen provenance snapshot")
        if case["trackedApplication"]["id"] != "WDO2627T-T45217":
            raise ValueError("Documented APS administrative-check application changed")
        if case["trackedApplication"]["string"] != ".wdo":
            raise ValueError("Tracked string identity changed")
        if {(q["id"],q["status"]) for q in case["discrepancies"]} != {("paid-to-reveal","unresolved"),("aggregate-to-visible","documented-exclusion")}:
            raise ValueError("The two distinct counting questions must not be conflated")
        if len(case["updateTriggers"]) < 3:
            raise ValueError("Missing review conditions")
        revisions = case.get("revisionHistory", [])
        if not revisions or date.fromisoformat(revisions[-1]["date"]) != revised:
            raise ValueError("Incomplete field-note change history")
        if any(date.fromisoformat(x["date"]) > editorial_date or not x.get("sourceIds") or not x.get("changeKey") for x in revisions):
            raise ValueError("Editorial changes require dated evidence")
        if any(revisions[i]['date'] > revisions[i+1]['date'] for i in range(len(revisions)-1)):
            raise ValueError('Editorial revision history must remain chronological')
        # Sources are revisable, historical observation dates are not.
        if any(any(sid not in sources for sid in x["sourceIds"]) for x in revisions):
            raise ValueError("Editorial change has unknown source")
        for fact in facts.values():
            if fact["sourceId"] not in sources:
                raise ValueError("Untraceable count: " + fact["id"])
        for language in LANGS:
            for key in (*CONTENT_KEYS,"behindNav","behindTitle","behindIntro","behindStandaloneCta","behindChronicleCta","behindMetaTitle","behindMetaDescription","behindRevisionsTitle",*[x["changeKey"] for x in revisions]):
                if not translations[language].get(key):
                    raise ValueError("Untranslated narrative " + language + "/" + key)
    return stories, translations

def localized_count(value, lang):
    separators = {"en": ",", "it": ".", "de": ".", "fr": " "}
    return format(value, ",").replace(",", separators[lang])


def episode_markup(data, translations, lang, dynamic=False, standalone=False):
    t = translations[lang]
    def txt(key, tag="span", css=None):
        attrs = (' class="' + css + '"' if css else "")
        if dynamic: attrs += ' data-i18n="' + h(key,quote=True) + '"'
        return "<" + tag + attrs + ">" + h(t[key]) + "</" + tag + ">"
    parts = []
    labels = {"paid":"behindCountPaid","official":"behindCountOfficial","secondary":"behindCountSecondary"}
    value_keys = {"paid":"behindCountPaidValue","official":"behindCountOfficialValue","secondary":"behindCountSecondaryValue"}
    def number_markup(value, key, tag="strong"):
        attr = ' data-i18n="' + key + '"' if dynamic else ""
        return "<" + tag + attr + ">" + h(localized_count(value,lang)) + "</" + tag + ">"
    for case in data["episodes"]:
        if case["kind"] == "identity":
            parts.extend([
                '<article class="panel behindStory" data-behind-story="' + h(case["id"],quote=True) + '" id="behind-case-' + h(case["slug"],quote=True) + '">',
                txt("wdoCaseNumber",tag="p",css="eyebrow"),
                txt("wdoCaseTitle",tag="h2"),
                txt("wdoCaseLead",tag="p",css="behindCaseLead"),
                txt("wdoCaseStatus",css="behindStatus"),
                '<div class="behindIdentityList">',
                '<div class="behindIdentityCard"><strong>World Data Organization</strong>' + txt("wdoIdentityDataLabel") + '</div>',
                '<div class="behindIdentityCard"><strong>World Design Organization</strong>' + txt("wdoIdentityDesignLabel") + '</div>',
                '</div>'
            ])
            for section in case["sections"]:
                parts.append('<section class="behindReading" data-referenced-sources="' + h(",".join(section["sourceIds"]),quote=True) + '">' +
                             txt(section["titleKey"],tag="h3") + txt(section["bodyKey"],tag="p") + '</section>')
            parts.extend([
                ('<a class="behindStoryLink" href="' + BASE + 'behind-the-round/' + lang + '/wdo-identity/">' +
                 txt("wdoArticleCta") + ' ↗</a>') if not standalone else '',
                '<section class="behindReading behindSourcesBlock">',
                txt("behindSourcesTitle",tag="h3"),txt("wdoSourcePreface",tag="p"),
                '<ul class="behindSources">'
            ])
            for source in case["sources"]:
                source_url=reader_source_url(source["url"])
                label=source["labelKey"]
                parts.append('<li data-source-id="' + h(source["id"],quote=True) + '" data-source-kind="' + h(source["kind"],quote=True) + '"><a href="' + h(source_url,quote=True) + '" target="_blank" rel="noopener noreferrer">' + txt(label) + ' ↗</a></li>')
            parts.extend(['</ul></section>','<section class="behindReading behindRevisions">',
                          txt("behindRevisionsTitle",tag="h3"),'<ol class="behindRevisionHistory">'])
            for revision in case["revisionHistory"]:
                parts.append('<li data-editorial-revision="' + h(revision["date"],quote=True) + '"><time datetime="' + h(revision["date"],quote=True) + '">' + h(revision["date"]) + '</time> ' + txt(revision["changeKey"]) + '</li>')
            parts.extend(['</ol></section>','<section class="behindReading">',
                          txt("behindIndependenceTitle",tag="h3"),txt("behindIndependenceBody",tag="p"),
                          '</section>','<div class="behindCaseFooter">',
                          txt("behindReviewDateLabel"),'<time datetime="' + h(case["revisedOn"],quote=True) + '">' + h(case["revisedOn"]) + '</time>',
                          '</div></article>'])
            continue
        parts.extend([
            '<article class="panel behindStory" data-behind-story="' + h(case["id"],quote=True) + '" id="behind-case-' + h(case["slug"],quote=True) + '">',
            txt("behindCaseNumber",tag="p",css="eyebrow"),
            txt("behindCaseTitle",tag="h2"),
            txt("behindCaseLead",tag="p",css="behindCaseLead"),
            ('<p class="behindCaveat"><a data-latest-field-update href="#' + h(case["latestUpdate"]["id"], quote=True) + '">' + txt(case["latestUpdate"]["labelKey"]) + '</a></p>') if case.get("latestUpdate") else '',
            txt("behindStatusPartial",css="behindStatus"),
            '<div class="behindFigures">'
        ])
        for fact in case["quantities"]:
            parts.append('<div class="behindFigure" data-count-type="' + h(fact["id"],quote=True) + '">' + number_markup(fact["value"], value_keys[fact["id"]]) + txt(labels[fact["id"]],css="factLabel") + '</div>')
        parts.extend([
            '</div>',
            txt("behindCountSecondaryCaveat",tag="p",css="behindCaveat"),
            txt("behindExplorerBridge",tag="p",css="behindCaveat"),
            '<div class="behindFindings">',
            '<section class="behindFinding" data-status="documented">',
            txt("behindExplainedBadge",css="findingPill"),
            txt("behindDifference2",css="findingNumbers"),
            txt("behindExplainedTitle",tag="h3"),
            txt("behindExplainedBody",tag="p"),
            '</section>',
            '<section class="behindFinding" data-status="unresolved">',
            txt("behindOpenBadge",css="findingPill"),
            txt("behindDifference1",css="findingNumbers"),
            txt("behindOpenTitle",tag="h3"),
            txt("behindOpenBody",tag="p"),
            '</section></div>'
        ])
        parts.extend(['<section class="behindReading behindRegional">',
                      '<h3 id="behindRegionalHeading"' + (' data-i18n="behindRegionalTitle"' if dynamic else '') + '>' + h(t["behindRegionalTitle"]) + '</h3>',txt("behindRegionalLead",tag="p"),
                      '<div class="behindTableWrap" role="region" aria-labelledby="behindRegionalHeading" tabindex="0"><table class="behindComparisonTable"><thead><tr>',
                      '<th scope="col">' + txt("behindRegionHeader") + '</th>',
                      '<th scope="col">' + txt("behindRegionOfficial") + '</th>',
                      '<th scope="col">' + txt("behindRegionVisible") + '</th>',
                      '<th scope="col">' + txt("behindRegionDelta") + '</th>',
                      '</tr></thead><tbody>'])
        labels_region = {"NA":"behindRegionNA","EUR":"behindRegionEUR","AP":"behindRegionAP","AF":"behindRegionAF","LAC":"behindRegionLAC"}
        for region in case["regionalComparison"]:
            diff = region["officialApplications"]-region["visibleApplications"]
            parts.append('<tr data-region="' + h(region["code"],quote=True) + '" data-gap="' + str(diff) + '"><td>' +
                         txt(labels_region[region["code"]]) + '</td><td>' + localized_count(region["officialApplications"], lang) +
                         '</td><td>' + localized_count(region["visibleApplications"], lang) + '</td><td>' + ("+"+str(diff) if diff else "—") + '</td></tr>')
        parts.extend(['<tr><th scope="row">' + txt("behindRegionTotal") + '</th><td>' + number_markup(1615, value_keys["official"], tag="span") + '</td><td>' + number_markup(1614, value_keys["secondary"], tag="span") + '</td><td>+1</td></tr></tbody></table></div>',
                      txt("behindRegionalConclusion",tag="p"),'</section>',
                      '<section class="behindReading">' + txt("behindIndependentTitle",tag="h3") + txt("behindIndependentBody",tag="p") + '</section>',
                      '<section class="behindReading">' + txt("behindCoverageTitle",tag="h3") + txt("behindCoverageBody",tag="p") + '</section>'])
        for title,body in (("behindWhyTitle","behindWhyBody"),("behindMethodTitle","behindMethodBody"),("behindUpdateTitle","behindUpdateBody")):
            parts.append('<section class="behindReading">' + txt(title,tag="h3") + txt(body,tag="p") + '</section>')
        parts.append(editorial_updates_markup(case,t,lang,dynamic=dynamic))
        parts.extend([
            '<section class="behindReading behindSourcesBlock">',
            txt("behindSourcesTitle",tag="h3"),
            txt("behindSourcesPreface",tag="p"),
            '<ul class="behindSources">'
        ])
        for source in case["sources"]:
            source_url=reader_source_url(source["url"])
            label=source["labelKey"]
            parts.append('<li data-source-id="' + h(source["id"],quote=True) + '" data-source-kind="' + h(source["kind"],quote=True) + '"><a href="' + h(source_url,quote=True) + '" target="_blank" rel="noopener noreferrer">' + txt(label) + ' ↗</a></li>')
        parts.extend([
            '</ul></section>',
            '<section class="behindReading behindRevisions">',
            txt("behindRevisionsTitle",tag="h3"),
            '<ol class="behindRevisionHistory">'
        ])
        for revision in case["revisionHistory"]:
            parts.append('<li data-editorial-revision="' + h(revision["date"],quote=True) + '"><time datetime="' + h(revision["date"],quote=True) + '">' + h(revision["date"]) + '</time> ' + txt(revision["changeKey"]) + '</li>')
        parts.extend([
            '</ol></section>',
            '<section class="behindReading">',
            txt("behindIndependenceTitle",tag="h3"),
            txt("behindIndependenceBody",tag="p"),
            '</section>',
            '<div class="behindCaseFooter">',
            txt("behindReviewDateLabel"),
            '<time datetime="' + h(case["revisedOn"],quote=True) + '">' + h(case["revisedOn"]) + '</time>',
            '</div></article>'
        ])
    # A governance explainer is background reading, not a third field observation.
    # Keep distinct editorial categories; link from both dated field notes.
    related = ('<aside class="governanceCrosslink"><a data-governance-explainer-link '
               'href="' + BASE + 'behind-the-round/' + lang + '/sanctions-and-dns/">'
               '<span data-i18n="sanctionsContextCta">' + h(t['sanctionsContextCta']) +
               '</span> ↗</a></aside>')
    return "\n".join(parts).replace("</article>", related + "</article>")

def render_stories(root=None):
    stories, translations=load()
    return episode_markup(stories,translations,"en",dynamic=True)

def render_page(data,tr,lang,pub,detail=False):
    t=tr[lang]
    suffix="wdo-identity/" if detail else ""
    url=BASE+"behind-the-round/"+lang+"/"+suffix
    lang_nav=" ".join('<a lang="'+l+'" hreflang="'+l+'" href="'+BASE+'behind-the-round/'+l+'/'+suffix+'"'+(' aria-current="page"' if l==lang else "")+'>'+{"en":"English","it":"Italiano","de":"Deutsch","fr":"Français"}[l]+"</a>" for l in LANGS)
    hreflang="\n".join('<link rel="alternate" hreflang="'+l+'" href="'+BASE+'behind-the-round/'+l+'/'+suffix+'">' for l in LANGS)
    hreflang+='\n<link rel="alternate" hreflang="x-default" href="'+BASE+'behind-the-round/en/'+suffix+'">'
    case=data["episodes"][1] if detail else data["episodes"][0]
    meta_title=t["wdoMetaTitle"] if detail else t["behindMetaTitle"]
    meta_description=t["wdoMetaDescription"] if detail else t["behindMetaDescription"]
    all_sources=case["sources"] if detail else [source for episode in data["episodes"] for source in episode["sources"]]
    structured={
      "@context":"https://schema.org","@type":"Article" if detail else "CollectionPage",
      "headline":t["wdoCaseTitle"] if detail else t["behindTitle"],
      "description":meta_description,
      "image":BASE+"assets/og-preview.png",
      "inLanguage":lang,"datePublished":case["publishedOn"],"dateModified":case["revisedOn"],
      "mainEntityOfPage":url,"isAccessibleForFree":True,
      "author":{"@type":"Person","name":"Robert Bregy"},
      "isPartOf":{"@type":"WebSite","name":"Connecting the Dots","url":BASE},
      "citation":[source["url"] for source in all_sources],
      "about":[{"@type":"Thing","name":"ICANN New gTLD Program 2026, .wdo and Reveal Day"}]
    }
    cases={"episodes":[case]} if detail else data
    content=episode_markup(cases,tr,lang,standalone=detail)
    chronology=BASE+"inside-the-round/"+lang+"/"
    back=BASE+"behind-the-round/"+lang+"/"
    second_action=(back if detail else BASE+lang+"/?tab=behind-round#behind-round")
    second_label=t["wdoArticleReturn"] if detail else t["behindNav"]
    return f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="index,follow,max-image-preview:large">
<title>{h(meta_title)}</title>
<meta name="description" content="{h(meta_description,quote=True)}">
<link rel="canonical" href="{url}">
{hreflang}
<link rel="icon" href="{BASE}assets/logo-mark.png" type="image/png">
<meta property="og:type" content="article"><meta property="og:site_name" content="Connecting the Dots">
<meta property="og:title" content="{h(meta_title,quote=True)}">
<meta property="og:description" content="{h(meta_description,quote=True)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}assets/og-preview.png">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(structured,ensure_ascii=False,separators=(",",":"))}</script>
<style>{CSS}\n{BEHIND_CSS}</style></head><body>
<header><nav aria-label="Languages"><a class="brand" href="{BASE}{lang}/">Connecting the Dots</a><div class="lang-links">{lang_nav}</div></nav></header>
<main id="behind-round">
<div class="eyebrow">{h(t["behindEyebrow"])}</div>
<h1>{h(t["wdoCaseTitle"] if detail else t["behindTitle"])}</h1>
<p class="lead">{h(t["wdoMetaDescription"] if detail else t["behindIntro"])}</p>
<div class="actions"><a class="action" href="{chronology}">{h(t["behindChronicleCta"])}</a><a class="action secondary" href="{second_action}">{h(second_label)}</a></div>
{content}
</main>
<footer>Connecting the Dots · <a href="{BASE}{lang}/">ICANN 2026</a> ·
<a href="https://doi.org/10.5281/zenodo.24325521">RR3 · latest archived research</a> · <a href="https://doi.org/10.5281/zenodo.23262623">RR1 · original Reveal Day snapshot</a></footer></body></html>
'''

def build_behind_round_pages(root=None,publication=None):
    root=Path(root or ROOT)
    data,tr=load()
    pub=publication or json.loads((root/"publication.json").read_text(encoding="utf-8"))
    for lang in LANGS:
        for suffix,detail in (("",False),("wdo-identity/",True)):
            out=root/"behind-the-round"/lang/suffix/"index.html"
            out.parent.mkdir(parents=True,exist_ok=True)
            out.write_text(render_page(data,tr,lang,pub,detail=detail),encoding="utf-8")
    sitemap=root/"sitemap.xml"
    xml=sitemap.read_text(encoding="utf-8")
    if xml.count("<url>")!=11 or "</urlset>" not in xml:
        raise ValueError("Expected 11 existing URLs before Field Notes extensions")
    items=[]
    for suffix in ("","wdo-identity/"):
        for lang in LANGS:
            relative="behind-the-round/"+lang+"/"+suffix
            item=f'  <url>\n    <loc>{BASE}{relative}</loc>\n    <lastmod>{pub["releasedOn"]}</lastmod>\n'
            for l in (*LANGS,"x-default"):
                target="en" if l=="x-default" else l
                item+=f'    <xhtml:link rel="alternate" hreflang="{l}" href="{BASE}behind-the-round/{target}/{suffix}"/>\n'
            items.append(item+"  </url>")
    xml=xml.replace("</urlset>","\n".join(items)+"\n</urlset>")
    sitemap.write_text(xml,encoding="utf-8")
    print(f"Generated Field Notes: {len(LANGS)} languages, {len(data['episodes'])} cases, {xml.count('<url>')} sitemap URLs")

if __name__=="__main__":
    build_behind_round_pages()
