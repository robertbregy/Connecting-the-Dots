#!/usr/bin/env python3
"""Reproduce the 4 December observation from separately archived official bytes.

This importer never accesses the network or overwrites earlier observations.
It compares complete record IDs, preserving selected -R records and the
distinction between source publication, acquisition and effective event dates.
"""
from __future__ import annotations

import csv
import io
import json
from collections import Counter
from pathlib import Path

from build_aps_followup_20261127 import (
    compare, effective_rows, metrics, normalize_csv, norm, read_csv,
    read_json, relative, sha, source_info, status_changes, write_json,
)

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
EVIDENCE = DATA / "evidence/round-2026-followup-20261204"
PREVIOUS = DATA / "applications_2026_aps_followup_20261127.csv"
PREVIOUS_PROV = DATA / "applications_2026_aps_followup_20261127_provenance.json"
FROZEN = DATA / "applications_2026_aps_string_confirmation_20261117.csv"
SOURCE = DATA / "applications_2026_aps_followup_20261204.csv"
PROVENANCE = DATA / "applications_2026_aps_followup_20261204_provenance.json"
FOLLOWUP = DATA / "round_2026_followup_20261204.json"
RAW_SHA = "6d4f0ee30724103e1529a93db050472ae8d074c75e7c992bd9544ac27abc5c10"
PREVIOUS_SHA = "15acec6ca2cfc3e742c01227bb26c99e112e9dad220bbafcd2f0bfeeef1f3c98"
STATS_SHA = "8ffc7bda8da9a027b4abeaea4005762a723636b2b0cd958198d2bfb9d095c93c"
PUBLIC_BASE = "https://newgtldprogram-aps.icann.org/applications/"
ANALYSIS = "Project analysis of official ICANN APS data; calculated counts are not totals declared by ICANN."
BOUNDARY = "All earlier observations, RR1/RR2/RR3, DOI-bearing evidence and prior technical archives remain immutable. This is a separate current observation dated 4 December 2026, outside the frozen RR3 evidence."


def check_contention():
    sources, comparisons = [], []
    for name, expected in (("reveal-day-contention-sets.csv", (891, 263)),
                           ("string-confirmation-contention-sets.csv", (705, 226))):
        path = EVIDENCE / name
        baseline = DATA / "evidence/string-confirmation-2026-11-17/live" / name
        raw, previous = path.read_bytes(), baseline.read_bytes()
        if raw != previous:
            raise ValueError("Official contention export changed and needs separate reconciliation: " + name)
        rows = list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline="")))
        if (len(rows), len({row["#"] for row in rows})) != expected:
            raise ValueError("Official contention census changed: " + name)
        src = source_info(path)
        src.update({"publicationEventDate": "2026-10-07" if name.startswith("reveal") else "2026-11-17",
                    "previousSource": {"rawFile": relative(baseline), "rawSHA256": sha(previous)},
                    "sameBytesAsPreviousObservation": True, "newSubstantiveExport": False})
        sources.append(src)
        comparisons.append({"source": name, "equal_bytes": True, "sha256": sha(raw),
                            "baseline_sha256": sha(previous), "rows": len(rows),
                            "distinct_application_ids": len({r["Application ID"] for r in rows}),
                            "set_ids": expected[1], "added_ids": [], "removed_ids": [], "changed_fields_by_id": {}})
    comparison_file = EVIDENCE / "contention-byte-and-id-comparison.json"
    register_file = EVIDENCE / "contention-provenance-validated.json"
    write_json(comparison_file, comparisons)
    write_json(register_file, {"observedOn": "2026-12-04", "sources": sources, "comparisons": comparisons})
    return {"classification": "Verification of unchanged official exports; not a new contention determination",
            "provenanceFile": relative(register_file), "comparisonFile": relative(comparison_file),
            "sources": sources, "comparisons": comparisons}


def build():
    raw_path, stats_path = EVIDENCE / "applications-export.csv", EVIDENCE / "applications-stats.json"
    raw = raw_path.read_bytes()
    if sha(raw) != RAW_SHA or sha(PREVIOUS.read_bytes()) != PREVIOUS_SHA or sha(stats_path.read_bytes()) != STATS_SHA:
        raise ValueError("Pinned 27 November / 4 December source checksum changed")
    columns, rows, preamble = read_csv(raw_path)
    previous_columns, previous_rows, _ = read_csv(PREVIOUS)
    frozen_columns, frozen_rows, _ = read_csv(FROZEN)
    if columns != previous_columns or columns != frozen_columns or len(columns) != 34:
        raise ValueError("Incomparable official export schemas")
    normalized = normalize_csv(columns, rows)
    SOURCE.write_bytes(normalized)
    previous_provenance = read_json(PREVIOUS_PROV)
    previous_followup = read_json(DATA / "round_2026_followup_20261127.json")
    stats = read_json(stats_path)
    current_stats = {r["status"]: r["count"] for r in stats["applications"]["byStatus"]}
    csv_source = source_info(raw_path, "https://newgtldprogram-aps.icann.org/applications")
    stats_source = source_info(stats_path, "https://newgtldprogram-aps.icann.org/statistics")
    before, after = metrics(previous_rows), metrics(rows)
    comparison = compare(previous_rows, rows, columns)
    frozen_comparison = compare(frozen_rows, rows, columns)
    changes, frozen_changes = status_changes(comparison), status_changes(frozen_comparison)
    if (comparison["addedRecordIds"] or comparison["removedRecordIds"] or
            comparison["changedFieldCounts"] != {"Application Status": 31, "Label: Change Request": 172, "Label: Comments": 5} or
            comparison["changedRecordCount"] != 202 or comparison["changedApplicationFamilyCount"] != 129):
        raise ValueError("4 December record-level census differs from reviewed source")
    if after["statusCounts"] != {"Active": 1522, "Deactivated": 1169, "Withdrawn": 92} or len(frozen_changes) != 83:
        raise ValueError("Current/frozen withdrawal count changed")
    expected_metrics = (2783, 1614, 1169, 1516, 1114, 213, 615)
    if tuple(after[k] for k in ("rowCount", "applicationFamilies", "replacementRecords", "activeNewPrimaryApplications", "activeNewPrimaryStrings", "exactPrimaryOverlapGroups", "applicationsInExactPrimaryOverlaps")) != expected_metrics:
        raise ValueError("Current export metrics differ from verified evidence")
    if before["selectedReplacementApplicationIds"] != after["selectedReplacementApplicationIds"] or after["selectedReplacementRecords"] != 152:
        raise ValueError("Selected replacements changed and require new review")
    if (stats["applications"]["totalNumOfApplications"], current_stats["Active"], current_stats["Withdrawn"]) != (1615, 1523, 92):
        raise ValueError("Official statistics differ from reviewed observation")

    contention = check_contention()
    about_path = EVIDENCE / "aps-about.html"
    about_source = source_info(about_path)
    about_text = about_path.read_text(encoding="utf-8")
    if "not updated in real time" not in about_text:
        raise ValueError("APS update policy changed")
    policy = {"source": about_source,
              "beforeStringConfirmation": "APS stated that public information was not updated between Reveal Day and String Confirmation Day.",
              "afterStringConfirmation": "After String Confirmation Day, APS updates regularly but not in real time; TAMS remains the applicant source for the latest information.",
              "reconciliationOfCurrentStatisticsAndCSVProvided": False}
    wdo_path = EVIDENCE / "wdo-summary.html"
    wdo_source = source_info(wdo_path)
    wdo_text = wdo_path.read_text(encoding="utf-8")
    if "Last published on: 7 October 2026 at 18:00 UTC" not in wdo_text or "Undergoing administrative check" not in wdo_text:
        raise ValueError("The separately published .wdo notice requires new review")
    wdo_source.update({"publicationOrUpdateAtUTC": "2026-10-07T18:00:00Z",
                       "publicationDateBasis": "Visible Last published on label in archived official HTML",
                       "publicationDateNote": "A public publication date does not establish the current internal status."})
    wdo = {"applicationId": "WDO2627T-T45217", "source": wdo_source,
           "lastPublishedStatus": "Undergoing administrative check", "lastPublishedAtUTC": "2026-10-07T18:00:00Z",
           "currentInternalStatusEstablished": False, "attributionToCurrentCountDiscrepanciesDocumented": False}
    previous_source = {"url": previous_provenance["sourceExportURL"], "publicURL": previous_provenance["sourcePage"],
                       "publicationOrUpdateAtUTC": None, "retrievedAtUTC": previous_provenance["retrievedAtUTC"],
                       "rawFile": previous_provenance["rawFile"], "rawSHA256": previous_provenance["originalCSVSHA256"],
                       "normalizedFile": relative(PREVIOUS), "normalizedSHA256": previous_provenance["normalizedCSVSHA256"],
                       "publicationDateNote": "Acquisition date only; no independent export publication timestamp."}
    previous_stats_source = previous_followup["crossSourceDiscrepancies"]["statisticsSource"]
    comparison.update({"classification": ANALYSIS, "previousSource": previous_source,
                       "currentSource": csv_source, "before": before, "after": after,
                       "causalExplanation": None, "effectiveEventDates": None, "statusChanges": changes})
    write_json(EVIDENCE / "comparison-by-application-id.json", comparison)

    summary_path = EVIDENCE / "withdrawals-31-official-summary-corroboration.json"
    summaries = read_json(summary_path)
    summary_ids = {r["application_id"] for r in summaries["records"]}
    if summary_ids != {r["applicationId"] for r in changes}:
        raise ValueError("New withdrawal summary coverage is incomplete")
    sources = [csv_source, stats_source, about_source, wdo_source, *contention["sources"]]
    current_by_id = {r["Application ID"]: r for r in rows}
    for item in summaries["records"]:
        aid = item["application_id"]
        path = EVIDENCE / "application-summaries" / (aid + ".json")
        content = read_json(path)
        details = content["applicationDetails"]
        if (content["applicationHumanReadableId"] != aid or details["applicationStatus"] != "Withdrawn" or
                norm(details["primaryString"]["aLabel"]) != norm(current_by_id[aid]["Primary String"]) or
                content["applicantDetails"]["organizationName"] != current_by_id[aid]["Applicant Name"] or
                details["lastPublishedAt"] != item["last_published_at_utc"] or sha(path.read_bytes()) != item["raw_sha256"]):
            raise ValueError("Official summary does not corroborate withdrawal: " + aid)
        sources.append(source_info(path, item["public_summary_url"]))

    cr_path = EVIDENCE / "change-requests-analysis.json"
    cr = read_json(cr_path)
    label_rows = [r for r in comparison["changedRecords"] if "Label: Change Request" in r["changes"]]
    label_families = {r["applicationFamilyId"] for r in label_rows}
    if len(label_families) != 99 or label_families != {r["application_id"] for r in cr["applications"]}:
        raise ValueError("New change-request family coverage is incomplete")
    request_ids, approved_ids, published_families, approved_families, empty = set(), set(), set(), set(), []
    for item in cr["applications"]:
        aid = item["application_id"]
        path = EVIDENCE / "change-requests" / (aid + ".json")
        content = read_json(path)
        if content["applicationHumanReadableId"] != aid or sha(path.read_bytes()) != item["source_sha256"]:
            raise ValueError("Change-request source identity/hash mismatch: " + aid)
        requests = content["changeRequests"]["crs"]
        if {v["id"] for v in requests} != {v["change_request_id"] for v in item["change_requests"]}:
            raise ValueError("Change-request identifiers differ: " + aid)
        if not requests:
            empty.append(aid)
        else:
            published_families.add(aid)
        for request in requests:
            request_ids.add(request["id"])
            if request.get("approvalDate") and "ICANN approving" in request.get("publicSummary", ""):
                approved_ids.add(request["id"])
                approved_families.add(aid)
        sources.append(source_info(path, item["public_page_url"]))

    lugano_id = "CDL2651T-T31516"
    lugano_row = current_by_id[lugano_id]
    lugano_delta = next(r for r in comparison["changedRecords"] if r["recordId"] == lugano_id)
    lugano_cr = read_json(EVIDENCE / "change-requests" / (lugano_id + ".json"))
    if (lugano_delta["changes"] != {"Label: Change Request": ["FALSE", "TRUE"]} or
            lugano_row["Application Status"] != "Active" or lugano_row["Application Processing Stage"] != "String Evaluation Processing" or
            lugano_cr["changeRequests"]["crs"]):
        raise ValueError(".lugano flag/status/public-detail observation changed")
    lugano_sources = [source_info(EVIDENCE / "lugano-summary.html"), source_info(EVIDENCE / "lugano-change-requests.html")]
    sources.extend(lugano_sources)
    lugano = {"applicationId": lugano_id, "string": "lugano", "applicant": "Città di Lugano",
              "status": "Active", "processingStage": "String Evaluation Processing",
              "previousChangeRequestFlag": False, "currentChangeRequestFlag": True,
              "observedChangedFields": lugano_delta["changes"], "publishedRequestCount": 0,
              "lastPublishedAtUTC": lugano_cr["applicationDetails"]["lastPublishedAt"],
              "publicDetailsAvailable": False, "requestContentEstablished": False,
              "requestApprovalEstablished": False, "requestReasonEstablished": False,
              "sameStringContentionObserved": False, "sources": lugano_sources,
              "note": "The export flag changed; the request list contains no published entries. The flag does not establish request content, approval, an objection, a rejection or a problem with the application."}

    gaps = {"classification": "Observed cross-source differences; no official causal reconciliation located",
            "statisticsSource": stats_source, "exportSource": csv_source,
            "officialStatisticsTotalApplications": 1615, "publicApplicationFamilies": 1614, "statisticsMinusPublicFamilies": 1,
            "officialStatisticsActiveApplications": 1523, "visibleProceedingApplications": 1522, "statisticsMinusPublicActiveApplications": 1,
            "officialStatisticsWithdrawnApplications": 92, "visibleWithdrawnApplications": 92, "statisticsMinusPublicWithdrawnApplications": 0,
            "causalExplanation": None, "additionalWithdrawnApplicationIds": [],
            "knownSeparatelyPublishedApplicationId": "WDO2627T-T45217", "attributionToKnownApplicationDocumented": False,
            "note": "The withdrawn aggregates now match at 92. The one-application total/active difference remains unassigned; the separate .wdo notice does not establish its current internal status."}
    news_source = source_info(EVIDENCE / "icann-announcement-20261203.html")
    news_source.update({"publicationEventDate": "2026-12-03", "publicationDateBasis": "Dated official ICANN announcement"})
    sources.append(news_source)
    singular = read_json(EVIDENCE / "singular-plural-notifications-summary.json")
    singular_source = source_info(EVIDENCE / "singular-plural-notifications.html")
    singular_program = source_info(EVIDENCE / "singular-plural-program.html")
    if (singular_source["rawSHA256"] != singular["source_sha256"] or
            singular_program["rawSHA256"] != singular["program_source_sha256"] or
            len(singular["notifications"]) != 5 or
            any(r["Label: Singular/Plural"] != "FALSE" for r in rows)):
        raise ValueError("Singular/plural source or independent APS flag observation changed")
    parsed_rows = read_json(EVIDENCE / "singular-plural-wiki-parsed-rows.json")
    wiki_text = (EVIDENCE / "singular-plural-notifications.html").read_text(encoding="utf-8")
    expected_notifications = {"SP20261121": ("product", "products"), "SP20261121-1": ("industry", "industries"),
                              "SP20261123": ("advisor", "advisors"), "SP20261123-1": ("lab", "labs"),
                              "SP20261201": ("glass", "glasses")}
    if {r["submission_id"] for r in singular["notifications"]} != set(expected_notifications):
        raise ValueError("Singular/plural submission IDs changed")
    for item in singular["notifications"]:
        if (tuple(item["strings"]) != expected_notifications[item["submission_id"]] or
                item["determination_published"] or item["determination_date"] is not None or
                [item["submission_id"], item["received_date_source_text"], "", "-", "-"] not in parsed_rows or
                item["submission_id"] not in wiki_text or any(aid not in wiki_text for aid in item["application_ids"])):
            raise ValueError("Singular/plural row does not match the dated public evidence")
    singular_source.update({"publicationEventDate": "2026-12-01", "publicationDateBasis": "Wiki displays Updated Dec 01; notification receipt dates are separate"})
    sources.extend([singular_source, singular_program])
    operations = {"source": news_source, "fullFeeUSD": 227000, "estimatedVolumeRefundUSD": 24000,
                  "refundAmountIsApproximate": True, "refundProcessDetailTiming": "in the coming weeks after the 3 December announcement",
                  "applicantSupportRefund": "Proportionally lower amount for applicants qualifying for the Applicant Support Program",
                  "pauseStartsAtUTC": "2026-12-19T01:00:00Z", "pauseEndsAtUTC": "2027-01-04T16:00:00Z",
                  "applicationCommentForumAvailableDuringPause": False,
                  "pauseAlreadyAccountedForInCommentEndDate": True,
                  "commentPeriodEndOn": "2027-03-16",
                  "early2027AnnouncementScope": "Further details about the prioritization draw and publication schedule for evaluation results; not a promised draw or results date."}
    register = {"schemaVersion": 1, "observedOn": "2026-12-04", "sources": sources,
                "previousSources": [previous_source, previous_stats_source], "APSUpdatePolicy": policy,
                "officialContentionRecheck": contention, "separatelyPublishedApplicationObservation": wdo,
                "luganoObservation": lugano, "programOperationsUpdate": operations, "singularPluralNotifications": singular,
                "policy": "Keep raw bytes, hashes and acquisition times separate from published dates and event dates; do not overwrite older evidence."}
    write_json(EVIDENCE / "source-observations.json", register)
    provenance = dict(previous_provenance)
    provenance.update({
        "schemaVersion": 4, "title": "ICANN APS public applications follow-up captured 4 December 2026",
        "observedOn": "2026-12-04", "retrievedAtUTC": csv_source["retrievedAtUTC"],
        "sourceExportPublicationAtUTC": None, "sourceExportRequest": csv_source["requestJSON"],
        "sourceStatisticsLastPublished": stats["lastPublishedAt"], "sourceStatisticsRetrievedAtUTC": stats_source["retrievedAtUTC"],
        "rawFile": relative(raw_path), "officialRowsFile": SOURCE.name, "firstAcquisition": csv_source, "latestAcquisitionEvidence": csv_source,
        "originalCSVBytes": len(raw), "originalCSVSHA256": sha(raw), "normalizedCSVBytes": len(normalized), "normalizedCSVSHA256": sha(normalized),
        "csvColumns": columns, "csvPreambleNotice": preamble, "officialStatisticsTotalApplications": 1615,
        "officialStatisticsApplicants": stats["applicants"]["totalNumOfApplicants"], "officialStatisticsActiveApplications": 1523,
        "officialStatisticsWithdrawnApplications": 92, "officialStatisticsUniqueStrings": stats["applications"]["totalNumOfUniquePrimaryStrings"],
        "visibleProceedingApplicationFamilies": 1522, "visibleWithdrawnApplicationFamilies": 92,
        "visibleProceedingNewPrimaryApplications": 1516, "visibleProceedingNewPrimaryStrings": 1114, "effectiveNewPrimaryStrings": 1114,
        "derivedCurrentContentionSets": 213, "derivedCurrentContentionApplications": 615,
        "derivedExactPrimaryMatchGroups": 213, "applicationsInExactPrimaryMatches": 615, "statusCounts": after["statusCounts"],
        "changedStatusRecords": frozen_changes, "changedStatusRecordsBasis": "Compared with immutable 17 November snapshot; latest changes compare 27 November with 4 December.",
        "statusChangesSincePreviousObservation": changes, "changedFieldCounts": comparison["changedFieldCounts"],
        "changedFieldCountsBasis": "27 November to 4 December, matched by complete Application ID",
        "changeRequestLabelChangedRecords": 172, "changeRequestLabelChangedFamilies": 99,
        "previousObservation": previous_source, "comparisonSincePreviousObservation": comparison, "crossSourceDiscrepancies": gaps,
        "APSUpdatePolicy": policy, "officialContentionRecheck": contention, "separatelyPublishedApplicationObservation": wdo,
        "withdrawalSummaryCorroboration": relative(summary_path), "changeRequestEvidence": relative(cr_path),
        "evidenceRegister": relative(EVIDENCE / "source-observations.json"), "luganoObservation": lugano,
        "reconciliation": {**previous_provenance["reconciliation"], "statusChangesSinceFrozen17": frozen_changes}, "researchBoundary": BOUNDARY,
    })
    write_json(PROVENANCE, provenance)
    _, _, _, effective = effective_rows(rows)
    single_groups = [{"string": label, "previousApplicationIds": ids,
                      "currentActiveApplicationIds": [aid for aid in ids if effective[aid]["Application Status"] == "Active"],
                      "officialResolutionInferred": False} for label, ids in before["exactPrimaryOverlapMembers"].items()
                     if sum(effective[aid]["Application Status"] == "Active" for aid in ids) == 1]
    followup = {"schemaVersion": 3, "classification": "Source-backed current observation separate from frozen research releases",
                "observedOn": "2026-12-04", "sourceCaptureUTC": csv_source["retrievedAtUTC"],
                "evidenceRegister": relative(EVIDENCE / "source-observations.json"), "currentExport": relative(SOURCE),
                "currentExportProvenance": relative(PROVENANCE), "researchBoundary": BOUNDARY,
                "previousCSV": previous_source, "currentCSV": csv_source, "previousStatistics": previous_stats_source,
                "currentStatistics": {"source": stats_source["publicURL"], "sourceAPI": stats_source["url"],
                                      "lastPublishedAt": stats["lastPublishedAt"], "retrievedAtUTC": stats_source["retrievedAtUTC"],
                                      "totalApplications": 1615, "applicants": 481, "activeApplications": 1523, "withdrawnApplications": 92,
                                      "publicVisibleActive": 1522, "publicVisibleWithdrawn": 92, "publicApplicationFamilies": 1614},
                "statisticsComparison": {"before": previous_followup["statisticsComparison"]["after"], "after": current_stats,
                                         "withdrawnDelta": 20, "activeDelta": -20, "causalExplanation": None},
                "crossSourceDiscrepancies": gaps, "APSUpdatePolicy": policy, "officialContentionRecheck": contention,
                "separatelyPublishedApplicationObservation": wdo, "comparison": relative(EVIDENCE / "comparison-by-application-id.json"),
                "addedRecordIds": [], "removedRecordIds": [], "changedRecordCount": 202, "changedApplicationFamilyCount": 129,
                "changedFieldCounts": comparison["changedFieldCounts"], "allChangedFieldsSincePreviousObservation": comparison["changedRecords"],
                "statusChangesSincePreviousObservation": changes, "statusChangesSinceFrozen17": frozen_changes,
                "withdrawalSummaryEvidence": relative(summary_path), "withdrawalSummaryPublicationDateCounts": summaries["publication_counts_by_date_utc"],
                "withdrawalEffectiveDates": None,
                "currentExactStringOverlap": {"classification": ANALYSIS, "basis": provenance["contentionBasis"],
                                              "newPrimaryApplications": 1516, "newPrimaryStrings": 1114, "groups": 213, "applicationsInGroups": 615,
                                              "isNewOfficialContentionDetermination": False,
                                              "official17NovemberReference": {"sets": 226, "applicationRows": 705, "source": previous_provenance["reconciliation"]["officialContention17File"], "sha256": previous_provenance["reconciliation"]["officialContention17SHA256"]},
                                              "groupsNowWithOneActiveVisibleApplication": single_groups},
                "selectedReplacements": {"previous": 152, "current": 152, "addedApplicationIds": [], "removedApplicationIds": []},
                "changeRequestLabelFollowup": {"changedRecordCount": 172, "applicationFamilyCount": 99, "records": label_rows,
                                               "publishedRequestFamilyCount": len(published_families), "publishedRequestCount": len(request_ids),
                                               "publishedApprovedRequestFamilyCount": len(approved_families), "publishedApprovedRequestCount": len(approved_ids),
                                               "publishedApprovedRequestIds": sorted(approved_ids), "flaggedFamiliesWithEmptyPublicRequestList": sorted(empty),
                                               "evidenceFile": relative(cr_path)},
                "commentLabelChanges": [r for r in comparison["changedRecords"] if "Label: Comments" in r["changes"]],
                "luganoObservation": lugano, "programOperationsUpdate": operations, "singularPluralNotifications": singular,
                "limitations": ["Publication timestamps do not establish effective withdrawal/request dates.",
                                "Change Request flags are not request details, approvals or adverse outcomes.",
                                "Matching withdrawn totals do not reconcile every source difference.",
                                "Derived exact-string groups are not official contention resolutions.", BOUNDARY]}
    write_json(FOLLOWUP, followup)
    print("APS_FOLLOWUP_20261204_VERIFIED", json.dumps({"families": 1614, "active": 1522, "withdrawn": 92, "newWithdrawals": 31,
                                                     "changeRequestRecordChanges": 172, "changeRequestFamilies": 99,
                                                     "overlapGroups": 213, "overlapApplications": 615}, sort_keys=True))


if __name__ == "__main__":
    build()
