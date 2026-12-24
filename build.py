from __future__ import annotations

from pathlib import Path
import csv
import hashlib
import json
import os
import re
import shutil
import subprocess
import zipfile
from scripts.package_release import write_deterministic_zip
from scripts.build_aps_application_graph_current import build as build_aps_application_graph
from scripts.render_aps_application_atlas import render as render_aps_application_atlas
from scripts.render_inside_round import render_timeline, build_inside_round_pages
from scripts.render_behind_round import render_stories, build_behind_round_pages
from scripts.render_sanctions_explainer import build_sanctions_pages
from scripts.render_internet_access import build_access_pages
from scripts.render_field_investigations import build_investigations
from scripts.city_namespace_editorial import render as render_city_namespace
from scripts.render_tld_cultural_trajectory import render as render_tld_cultural_trajectory
from scripts.render_tld_market import render as render_tld_market
from scripts.apply_ia_b2_crossnav import apply as apply_ia_b2_crossnav, validate as validate_ia_b2_crossnav

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src" / "index.web.html"
INDEX = ROOT / "index.html"
DATA = ROOT / "data"
PUBLICATION = json.loads((ROOT / "publication.json").read_text(encoding="utf-8"))
VERSION = PUBLICATION["version"]
RELEASED_ON = PUBLICATION["releasedOn"]
AS_OF = PUBLICATION["asOf"]


def csv_records(path: Path) -> int:
    with path.open("r", encoding="utf-8-sig", newline="") as fh:
        return max(sum(1 for row in csv.reader(fh) if row) - 1, 0)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def bundle_runtime() -> None:
    script = ROOT / "scripts" / "bundle_runtime.js"
    try:
        subprocess.run(["node", str(script)], check=True, capture_output=True, text=True)
    except FileNotFoundError:
        for bundle in [DATA / "data_bundle.js", DATA / "i18n_bundle.js"]:
            if not bundle.exists():
                raise SystemExit("Node.js is unavailable and a required runtime bundle is missing")
        print("Node.js unavailable: using committed runtime bundles")
    except subprocess.CalledProcessError as exc:
        raise SystemExit(exc.stderr or exc.stdout)


def build_manifest() -> None:
    shutil.copyfile(ROOT / "CONTENT_LICENSE.md", DATA / "CONTENT_LICENSE.md")
    files = []
    for path in sorted(DATA.glob("*.csv")):
        files.append({
            "path": path.name,
            "bytes": path.stat().st_size,
            "records": csv_records(path),
            "sha256": sha256(path),
        })
    runtime = json.loads((DATA / "data_bundle.js").read_text().split("window.DOT_DATA=", 1)[1].rsplit(";", 1)[0])
    official_listing = json.loads((DATA / "applications_2026_aps_official_provenance.json").read_text(encoding="utf-8"))
    aps_graph = json.loads((DATA / "aps_2026_application_graph_manifest.json").read_text(encoding="utf-8"))
    current_aps = json.loads((DATA / "aps_2026_application_graph.json").read_text(encoding="utf-8"))
    if (official_listing.get("totalOfficialListingRows") != 2783 or
        official_listing.get("uniquePublishedApplicationRecords") != 1614 or
        official_listing.get("replacementStringRecords") != 1169):
        raise SystemExit("Official APS listing did not reconcile with published CSV baseline")
    manifest = {
        "project": "Connecting the Dots",
        "version": VERSION,
        "release_date": RELEASED_ON,
        "publication_state": PUBLICATION["state"],
        "rendering": "static-prerendered",
        "language_routes": {lang: f"{lang}/" for lang in ("en", "it", "de", "fr")},
        "as_of": AS_OF,
        "technical_as_of": PUBLICATION.get("technicalAsOf", RELEASED_ON),
        "temporal_coverage": "1984/2026",
        "reveal_day": PUBLICATION["revealAt"],
        "string_confirmation_day": PUBLICATION["stringConfirmation"],
        "notes": [
            "Record counts exclude CSV headers.",
            "applications_2026.csv contains locally vendored official 2026 APS records; v0.7.46 keeps the independently verified .lugano APS record local, labels the application CSV explicitly as partial, documents the official 7 October statistics snapshot and the 980-string secondary inventory separately, and does not claim full local APS application coverage during the Replacement Period.",
            "explorer_catalog.csv is the latest indexed record view; explorer_events.csv keeps separate historical events for multi-era strings.",
            ".lugano is linked to the official ICANN APS Reveal Day record CDL2651T-T31516 published on 7 October 2026.",
            "dns_oddities.csv distinguishes active legacy, retired, reserved and never-delegated country-code cases.",
            "Blank 2026 aggregate values are scaffolding, not observations.",
            "Every preserved IANA database entry has a normalized profile; root-list membership is separate from database presence.",
            "Application Archaeology separates submissions, applied-for strings and delegated TLD identity; never-delegated applications do not increase the TLD universe.",
            "Application outcome is modeled independently from contention and governance controversy. outcome_reason is populated only where this frozen corpus carries source-backed evidence; blank outcome fields are unknown here, not inferred successes or failures.",
            "The complete 2012 Reveal-Day string/applicant graph is vendored locally: 1,930 applications across 1,409 distinct strings. Primary Contact and Email from the historic richer transport are not stored, exposed or exported; the browser performs no external research fetch.",
            "TLD Life Histories remain deterministic and local. The frozen 2026 Reveal Day string inventory is vendored with the publication; application-level APS facts are included locally only where explicitly vendored. Undocumented phases are never inferred.",
            "Disputed Dots adds nine editorially selected governance cases as a structured layer linked to Explorer strings; FACT and READING remain separate, and case sources are primary ICANN/IANA records.",
            "Economics of the Dot adds eight source-backed economic mechanisms; public revenue, company results, transaction values, auction prices and application fees retain their original accounting basis and are not normalized into one ranking.",
            "The Social Life of the Dot adds nine source-backed social cases and six analytical models covering language, community, identity, protection, locality and script inclusion; registration volume is never used as a proxy for social significance.",
            "explorer_nameservers.csv and explorer_iana_reports.csv preserve technical records and report references by ASCII TLD identity.",
            "tld_universe.csv is the exhaustive TLD/profile universe for this snapshot: the IANA database plus historically delegated TLDs absent from the current IANA database. The Explorer extends that universe with all locally vendored formal application strings from 2000, 2004 and 2012.",
            "application_only_strings.csv is the build-time application-only view. The 2012 historical applicant-string graph is locally integrated. The ICANN 2026 APS public Applications CSV is now independently vendored with 2,783 published records: 1,614 unique base application IDs and 1,169 -R replacement records. The frozen Reveal Day statistics report 1,615 applications. WDO2627T-T45217 is absent from that listing; its last published individual summary states Undergoing administrative check. Current statistics/listing differences are recorded separately without assigning a common cause. Individual application PDF dossiers remain outside local full coverage.",
        ],
        "current_root_snapshot": json.loads((DATA / "iana_snapshot.json").read_text())["asOf"],
        "iana_evidence": "iana_snapshot.json",
        "iana_root_membership_review": "iana_root_revalidation_20261118.json",
        "explorer_coverage": {**runtime["explorerMeta"],
            "application2026OfficialListingRows": official_listing["totalOfficialListingRows"],
            "application2026PublishedOfficialApplicationIDs": official_listing["uniquePublishedApplicationRecords"],
            "application2026OfficialReplacementRecords": official_listing["replacementStringRecords"],
            "application2026OfficialListingPendingWDO": True},
        "aps_2026_application_graph": {"source": Path(current_aps["sourceCSVFile"]).name, "provenance": Path(current_aps["sourceProvenanceFile"]).name, "observedOn": current_aps["retrievedAtUTC"][:10], "manifest": "aps_2026_application_graph_manifest.json", "graph": "aps_2026_application_graph.json", "edges": "aps_2026_application_edges.csv", "observations": "aps_2026_record_observations.csv", **aps_graph["counts"], "individualPDFsVendored": False},
        "aps_2026_official_listing": {
            "source": official_listing["sourceExportURL"],
            "download": official_listing["officialRowsFile"],
            "provenance": "applications_2026_aps_official_provenance.json",
            "retrievedAt": official_listing["retrievedAtUTC"],
            "rows": official_listing["totalOfficialListingRows"],
            "publishedApplications": official_listing["uniquePublishedApplicationRecords"],
            "replacementRecords": official_listing["replacementStringRecords"],
            "statisticsApplications": official_listing["officialStatisticsTotalApplications"],
            "pendingAdministrativeCheckID": official_listing["pendingAdministrativeCheckApplicationID"],
            "fullIndividualApplicationDossiersLocallyArchived": False},
        "iana_evidence_archive": json.loads((DATA / "iana_snapshot.json").read_text())["archive_path"].removeprefix("data/"),
        "latest_dated_observation": {"path": "round_2026_followup_20261224.json", "observedOn": "2026-12-24", "sha256": sha256(DATA / "round_2026_followup_20261224.json"), "analyticalAtlasObservedOn": "2026-12-04"},
        "release_history": {"path": "release_history.json", "sha256": sha256(DATA / "release_history.json")},
        "freeze": {
            "status": "reveal-day-snapshot",
            "frozen_on": "2026-10-07",
            "runtime_external_enrichment": False,
            "browser_time_external_data_fetches": "none",
            "policy": "Core research datasets and the frozen 2026 Reveal Day string inventory are packaged locally for deterministic browsing; no visitor-time requests to external 2026 data services are performed."
        },
        "web_delivery": {
            "profile_loading": "on-demand",
            "detail_batches": 8,
            "assets": [{"repository_path": str(path.relative_to(ROOT)), "bytes": path.stat().st_size, "sha256": sha256(path)}
                       for path in [DATA / "site_bundle.js", *[DATA / f"i18n_{lang}.js" for lang in ("en", "it", "de", "fr")], DATA / "applications_2026_strings_reveal.js", ROOT / "assets/app.js", ROOT / "assets/style.css", ROOT / "assets/audience.css", ROOT / "assets/aps-lazy.js", ROOT / "assets/worldmap-lazy.js", ROOT / "assets/tld-market.js", ROOT / "assets/tld-cultural.js", ROOT / "assets/aps-atlas.js", DATA / "aps_2026_application_graph.js", DATA / "worldmap.js", *sorted(DATA.glob("explorer_profiles_*.js"))]],
        },
        "files": files,
    }
    manifest["city_namespace_editorial"] = {"path":"city_namespace_editorial.json", "sha256":sha256(DATA / "city_namespace_editorial.json"), "reviewedOn":"2026-10-17", "classification":"source-backed-analysis-and-proposals"}
    (DATA / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def data_pack_files() -> list[Path]:
    snapshot = json.loads((DATA / "iana_snapshot.json").read_text())
    return [*sorted(DATA.glob("*.csv")), DATA / "manifest.json", DATA / "README.md", DATA / "iana_snapshot.json", DATA / "iana_root_revalidation_20261118.json", DATA / "release_history.json", DATA / "CONTENT_LICENSE.md", DATA / "application_archaeology_manifest.json", DATA / "application_archaeology_local.json", DATA / "application_2026_snapshot.json", DATA / "application_2026_string_confirmation_snapshot.json", DATA / "applications_2026_aps_official_provenance.json", DATA / "applications_2026_aps_string_confirmation_20261117_provenance.json", DATA / "applications_2026_aps_followup_20261122_provenance.json", DATA / "round_2026_followup_20261122.json", DATA / "applications_2026_aps_followup_20261127_provenance.json", DATA / "round_2026_followup_20261127.json", *sorted(p for p in (DATA / "evidence" / "round-2026-followup-20261127").rglob("*") if p.is_file()), DATA / "applications_2026_aps_followup_20261204_provenance.json", DATA / "round_2026_followup_20261204.json", DATA / "round_2026_followup_20261224.json", *sorted((DATA / "evidence" / "round-2026-followup-20261224").glob("*")), *sorted(p for p in (DATA / "evidence" / "round-2026-followup-20261204").rglob("*") if p.is_file()), DATA / "editorial_news_20261122.json", DATA / "helsinki_followup_20261122.json", *sorted((DATA / "evidence" / "round-2026-followup-20261122").glob("*.json")), *sorted((DATA / "evidence" / "round-2026-followup-20261122").glob("*.csv")), DATA / "aps_2026_application_graph.json", DATA / "aps_2026_application_graph_manifest.json", DATA / "tld_life_history_manifest.json", DATA / "governance_cases.json", DATA / "legal_layer.json", DATA / "economic_cases.json", DATA / "social_cases.json", DATA / "city_namespace_editorial.json", DATA / "audit_20261018_editorial.json", DATA / "audit_20261019_editorial.json", DATA / "audit_20261019_resolution.json", DATA / "audience_editorial.json", DATA / "home_editorial.json", DATA / "economics_hub.json", DATA / "economics_reading_order.json", DATA / "independent_review_materials.json", DATA / "cultural_classification_protocol.json", DATA / "cultural_lexicon_v2.json", DATA / "cultural_sensitivity_v2.json", DATA / "cultural_classification_protocol_v2.json", DATA / "cultural_history_evidence_v2.json", DATA / "financial_source_verification_20261019.json", DATA / "frozen_technical_packages.json", DATA / "research_bibliographic_corrections.json", DATA / "source_method_corrections_20261019.json", DATA / "aps_2026_current_analytics.json", DATA / "aps_2026_current_analytics_manifest.json", DATA / "aps_2026_applicant_sector_evidence.json", DATA / "round_application_fees.json", DATA / "tld_cultural_editorial.json", DATA / "tld_cultural_patterns.json", DATA / "tld_market_snapshot.json", DATA / "tld_market_provenance.json", *sorted((DATA / "evidence" / "tld-market-2026-10-19").glob("*.json")), ROOT / snapshot["archive_path"]]


def build_data_pack() -> None:
    legacy = ROOT / "downloads" / "connecting-the-dots-data-pack.zip"
    if not legacy.exists():
        raise SystemExit("Historical data pack v0.7.58 is missing")
    if os.environ.get("CTD_REBUILD_DATA_PACK") == "1":
        raise SystemExit("Never rewrite historical data pack: publish a new versioned ZIP")
    print(f"Preserving historical data pack v{PUBLICATION['dataPackageVersion']}")

    # Semantic-drift data should stay grounded in formal ccTLD status plus documented global reinterpretation.
    with (DATA / "semantic_drift.csv").open(encoding="utf-8-sig", newline="") as fh:
        drift_rows = list(csv.DictReader(fh))
    if len(drift_rows) < 6 or {r["string"] for r in drift_rows} != {".io", ".ai", ".tv", ".me", ".co", ".fm"}:
        raise SystemExit("Semantic-drift dataset is incomplete")
    if any(r["formal_type"] != "country-code" for r in drift_rows):
        raise SystemExit("Semantic-drift cases must remain formally identified as ccTLDs")

    with (DATA / "dns_oddities.csv").open(encoding="utf-8-sig", newline="") as fh:
        odd_rows = list(csv.DictReader(fh))
    odd_strings = {r["string"] for r in odd_rows}
    required_oddities = {".su", ".yu", ".an", ".tp", ".cs", ".gb / .uk", ".aq", ".bv", ".sj", ".eu", ".ею / .ευ"}
    if not required_oddities.issubset(odd_strings):
        raise SystemExit("Institutional DNS oddities dataset is incomplete")

    pub = (DATA / "publication.js").read_text(encoding="utf-8")
    if f"version:'{VERSION}'" not in pub:
        raise SystemExit("Publication version does not match build VERSION")

    if PUBLICATION.get("currentDataPackVersion") != VERSION:
        raise SystemExit("Current data-pack version must match the technical site version")
    expected = f"downloads/connecting-the-dots-data-pack-v{VERSION}.zip"
    if PUBLICATION.get("currentDataPackPath") != expected:
        raise SystemExit("Current data-pack path diverges from versioned publication")
    frozen = json.loads((DATA / 'frozen_technical_packages.json').read_text())['files']
    for path, expected_digest in frozen.items():
        if not (ROOT/path).exists() or sha256(ROOT/path) != expected_digest:
            raise SystemExit('Previously published package changed: '+path)
    pack = ROOT / expected
    pinned = expected in frozen
    if not pinned:
        pack.parent.mkdir(parents=True, exist_ok=True)
        write_deterministic_zip(pack, [(item, item.relative_to(DATA).as_posix()) for item in data_pack_files()])
        pack.with_suffix(".sha256").write_text(f"{sha256(pack)}  {pack.name}\n", encoding="utf-8")
    verify_data_pack_content(pack, bibliography_sync=pinned)


def verify_data_pack_content(pack: Path, *, bibliography_sync: bool) -> None:
    members = {item.relative_to(DATA).as_posix(): item for item in data_pack_files()}
    with zipfile.ZipFile(pack) as archive:
        if archive.testzip() or set(archive.namelist()) != set(members):
            raise SystemExit("Invalid members in current versioned data ZIP")
        for name, item in members.items():
            archived = archive.read(name)
            live = item.read_bytes()
            if bibliography_sync and name == "manifest.json":
                # The scientific and technical archive manifest stays frozen.
                # Only the live multilingual interface bundles have new hashes.
                archived, live = json.loads(archived), json.loads(live)
                for manifest in (archived, live):
                    for asset in manifest["web_delivery"]["assets"]:
                        if asset["repository_path"] in {f"data/i18n_{lang}.js" for lang in ("en", "it", "de", "fr")}:
                            del asset["bytes"]
                            del asset["sha256"]
            if bibliography_sync and name == "frozen_technical_packages.json":
                # The current archive is pinned after its own registry was packed.
                archived, live = json.loads(archived), json.loads(live)
                live["files"].pop(pack.relative_to(ROOT).as_posix(), None)
            if archived != live:
                raise SystemExit(f"Stale entry in versioned data ZIP: {name}")


def build_index() -> None:
    html = SRC.read_text(encoding="utf-8")
    timeline = json.loads((DATA / "inside_the_round_events.json").read_text(encoding="utf-8"))
    replacements = {"CURRENT_PACK_PATH": PUBLICATION["currentDataPackPath"], "CURRENT_PACK_FILENAME": Path(PUBLICATION["currentDataPackPath"]).name, "CURRENT_CHECKSUM_PATH": PUBLICATION["currentDataPackPath"].replace(".zip", ".sha256"), "CURRENT_CHECKSUM_FILENAME": Path(PUBLICATION["currentDataPackPath"]).with_suffix(".sha256").name, "INSIDE_REVIEWED": timeline["lastReviewed"]}
    for key, value in replacements.items():
        html = html.replace("{{" + key + "}}", value)
    # IA B2 is an alternate interface over the SAME 21 canonical editorial sections,
    # generated Explorer, Application Atlas and archival research assets.
    ia_marker = "<!-- CTD_IA_B2_HUBS -->"
    if html.count(ia_marker) != 1:
        raise SystemExit("IA B2 hub injection marker missing or duplicated")
    ia_fragment = (ROOT / "src" / "ia-b2-hubs.html").read_text(encoding="utf-8")
    if len(ia_fragment) < 3000 or ia_fragment.count('class="section iaHub"') != 6:
        raise SystemExit("IA B2 six hub families incomplete")
    html = html.replace(ia_marker, ia_fragment)
    marker = "<!-- CTD_INSIDE_ROUND_EVENTS -->"
    if html.count(marker) != 1:
        raise SystemExit("Inside the Round event placeholder missing or duplicated")
    html = html.replace(marker, render_timeline(ROOT))
    story_marker = "<!-- CTD_BEHIND_ROUND_STORIES -->"
    if html.count(story_marker) != 1:
        raise SystemExit("Behind the Round field-note placeholder missing or duplicated")
    html = html.replace(story_marker, render_stories(ROOT))
    # Sourced, native cemetery comparison; the original 21 source sections stay intact.
    nissay_close = '</article></div><div class="note" data-i18n="cemeteryCaveat">'
    if html.count(nissay_close) != 1 or 'id="nissay-termination"' in html:
        raise SystemExit('Missing or duplicate cemetery insertion anchor')
    nissay_markup = (
        '<article class="helsinkiCase nissayCase" id="nissay-termination" aria-label=".nissay">'
        '<div class="panelTop"><span class="ep factBadge" data-i18n="fact"></span>'
        '<span class="ep readingBadge" data-i18n="reading"></span>'
        '<span class="stateBadge" data-i18n="nissayCaseState"></span></div>'
        '<h3>.nissay</h3><p data-i18n="nissayCaseFact"></p>'
        '<div class="note"><b data-i18n="nissayCaseState"></b>'
        '<p data-i18n="nissayCaseStatus"></p></div>'
        '<p class="small" data-i18n="nissayCaseReading"></p>'
        '<div class="srcs">'
        '<a href="https://www.icann.org/en/contracted-parties/registry-operators/services/registry-agreement-termination-service" target="_blank" rel="noopener noreferrer">'
        '<span data-i18n="nissaySourceIcann"></span> ↗</a>'
        '<a href="https://www.iana.org/domains/root/db/nissay.html" target="_blank" rel="noopener noreferrer">'
        '<span data-i18n="nissaySourceIana"></span> ↗</a>'
        '</div></article>'
    )
    html = html.replace(nissay_close, '</article>' + nissay_markup + '</div><div class="note" data-i18n="cemeteryCaveat">', 1)
    # The original 21 editorial source sections remain frozen for A/B parity.
    # Append the new dated investigation to the generated document only,
    # keeping the canonical legacy editorial text byte-for-byte intact.
    fifth_start = '<section class="fieldInvestigationTeaser" data-field-investigation-teaser="replacement-strings">'
    if html.count(fifth_start) != 1 or html.count('data-field-investigation-teaser="background-screening"'):
        raise SystemExit("Unexpected 2026 field-note teaser template state")
    old_end = html.index("</section>", html.index(fifth_start)) + len("</section>")
    fifth_card = (
        '\n    <section class="fieldInvestigationTeaser" data-field-investigation-teaser="background-screening">'
        '\n      <p class="eyebrow" data-i18n="field05Number"></p>'
        '\n      <h4 data-i18n="field05Title"></h4>'
        '\n      <p data-i18n="field05Lead"></p>'
        '\n      <a class="sourceChip" data-field-investigation-slug="background-screening" href="'
        'https://robertbregy.github.io/Connecting-the-Dots/behind-the-round/en/background-screening/">'
        '<span data-i18n="fieldReadInvestigation"></span> ↗</a>'
        '\n    </section>'
    )
    html = html[:old_end] + fifth_card + html[old_end:]
    # The prerenderer loads runtime from disk; never inject huge inline bundles.
    html = html.replace('<link href="assets/style.css" rel="stylesheet"/>', '<link id="ctd-runtime-style" href="assets/style.css" rel="stylesheet"/>')
    for ref in ['data/data_bundle.js', 'data/i18n_bundle.js', 'data/worldmap.js']:
        html = html.replace(f'<script src="{ref}"></script>', '')
    html = html.replace('<script src="data/applications_2026_strings_reveal.js"></script>', '<script id="ctd-2026-string-snapshot" src="data/applications_2026_strings_reveal.js"></script>')
    html = html.replace('<script src="data/publication.js"></script><script src="assets/app.js"></script>', '')

    routing_js = (ROOT / "assets" / "legacy-routing.js").read_text(encoding="utf-8")
    html = html.replace('<meta charset="utf-8"/>', '<meta charset="utf-8"/>\n<script id="ctd-legacy-routing">\n' + routing_js + '\n</script>', 1)
    head_runtime = '\n'.join([
        '<script id="ctd-data-bundle"></script>',
        '<script id="ctd-i18n-bundle"></script>',
        '<script id="ctd-worldmap"></script>',
    ])
    html = html.replace('<script id="articleStructuredData"', head_runtime + '\n<script id="articleStructuredData"', 1)
    footer_runtime = '\n'.join([
        '<script id="ctd-publication"></script>',
        '<script id="ctd-app"></script>',
    ])
    html = html.replace('</body></html>', footer_runtime + '\n</body></html>')
    html = html.replace('<title>Connecting the Dots</title>', f'<title>Connecting the Dots</title>\n<meta content="{VERSION}" name="ctd-version"/>', 1)
    html = html.replace('<body>', f'<body data-build="{VERSION}">', 1)
    INDEX.write_text(html, encoding="utf-8")
    try:
        result = subprocess.run(["node", str(ROOT / "scripts" / "render_static.js")], check=False, capture_output=True, text=True)
        if result.returncode != 0:
            missing_linkedom = "Cannot find module 'linkedom'" in (result.stderr or "")
            if not missing_linkedom:
                raise SystemExit(result.stderr or result.stdout or "Static language rendering failed")
            subprocess.run(["python3", str(ROOT / "scripts" / "render_static_fallback.py")], check=True)
            print("linkedom unavailable: used Chromium fallback renderer")
    except FileNotFoundError:
        subprocess.run(["python3", str(ROOT / "scripts" / "render_static_fallback.py")], check=True)
        print("Node.js unavailable: used Chromium fallback renderer")


def validate_index() -> None:
    html = INDEX.read_text(encoding="utf-8")
    required = [
        'id="ctd-runtime-style"', 'id="ctd-data-bundle"', 'id="ctd-i18n-bundle"',
        'id="ctd-worldmap"', 'id="ctd-publication"', 'id="ctd-app"',
    ]
    missing_embeds = [x for x in required if x not in html]
    if missing_embeds:
        raise SystemExit("Missing embedded runtime blocks: " + ", ".join(missing_embeds))
    if 'src="data/data_bundle.js' in html or 'window.DOT_DATA=' in html:
        raise SystemExit("Full data must not be embedded in generated language pages")
    if 'role="menu"' in html or 'role="menuitem"' in html:
        raise SystemExit("Disclosure navigation must not claim the ARIA menu pattern")

    refs = set(re.findall(r'(?:src|href)="([^"]+)"', html))
    missing = []
    for ref in refs:
        if ref.startswith(("http://", "https://", "#", "mailto:", "tel:")) or "${" in ref:
            continue
        ref = ref.split("?", 1)[0].split("#", 1)[0]
        if ref and not (ROOT / ref).exists():
            missing.append(ref)
    if missing:
        raise SystemExit("Missing local assets: " + ", ".join(sorted(missing)))

    if csv_records(DATA / "applications_2026.csv") < 1:
        raise SystemExit("Reveal Day build must contain at least one verified 2026 application record")

    for js in [ROOT / "assets" / "app.js", DATA / "data_bundle.js", DATA / "site_bundle.js", *sorted(DATA.glob("explorer_profiles_*.js")), DATA / "i18n_bundle.js", DATA / "publication.js", ROOT / "assets" / "legacy-routing.js", *sorted((ROOT / "scripts").glob("*.js"))]:
        try:
            subprocess.run(["node", "--check", str(js)], check=True, capture_output=True, text=True)
        except FileNotFoundError:
            break
        except subprocess.CalledProcessError as exc:
            raise SystemExit(exc.stderr or exc.stdout)

    # Data-model invariants introduced in v0.6.8.
    with (DATA / "explorer_catalog.csv").open(encoding="utf-8-sig", newline="") as fh:
        cat = {r["string"]: r for r in csv.DictReader(fh)}
    for s in [".cat", ".post"]:
        if cat[s]["round"] != "2004" or cat[s]["origin_round"] != "2004" or cat[s]["type"] != "sponsored":
            raise SystemExit(f"Explorer origin regression for {s}")
    if "icannRevealRecord" not in cat[".lugano"].get("provenance", ""):
        raise SystemExit(".lugano must be linked to the official ICANN Reveal Day record")
    with (DATA / "explorer_events.csv").open(encoding="utf-8-sig", newline="") as fh:
        events = list(csv.DictReader(fh))
    nyc_periods = {r["period"] for r in events if r["string"] == ".nyc"}
    if not {"2000", "2012", "2014"}.issubset(nyc_periods):
        raise SystemExit(".nyc event history is incomplete")

    # Semantic-drift data should stay grounded in formal ccTLD status plus documented global reinterpretation.
    with (DATA / "semantic_drift.csv").open(encoding="utf-8-sig", newline="") as fh:
        drift_rows = list(csv.DictReader(fh))
    if len(drift_rows) < 6 or {r["string"] for r in drift_rows} != {".io", ".ai", ".tv", ".me", ".co", ".fm"}:
        raise SystemExit("Semantic-drift dataset is incomplete")
    if any(r["formal_type"] != "country-code" for r in drift_rows):
        raise SystemExit("Semantic-drift cases must remain formally identified as ccTLDs")

    expected_v071 = {
        "namespace_dimensions.csv": 8,
        "dns_capabilities.csv": 6,
        "domain_lifecycle.csv": 7,
        "tld_models.csv": 11,
        "success_framework.csv": 7,
        "control_levers.csv": 6,
    }
    for name, minimum in expected_v071.items():
        path = DATA / name
        if not path.exists() or csv_records(path) < minimum:
            raise SystemExit(f"v0.7.1 dataset missing or incomplete: {name}")
    with (DATA / "tld_models.csv").open(encoding="utf-8-sig", newline="") as fh:
        models = list(csv.DictReader(fh))
    app_ids = {r["id"] for r in models if r["axis"] == "application"}
    required_apps = {"general","geographic","reserved","community","brand","idn","variant","government","support"}
    if not required_apps.issubset(app_ids):
        raise SystemExit("2026 application-type model is incomplete")
    forbidden_examples = {".cat", ".中国 / .السعودية", ".berlin / .lugano", ".google"}
    if any(r["example"] in forbidden_examples for r in models if r["axis"] == "application"):
        raise SystemExit("Historical/delegated TLDs must not be presented as 2026 application examples")
    with (DATA / "domain_lifecycle.csv").open(encoding="utf-8-sig", newline="") as fh:
        lifecycle = {r["id"] for r in csv.DictReader(fh)}
    if not {"redemption","pendingDelete","availableAgain"}.issubset(lifecycle):
        raise SystemExit("Lifecycle must distinguish redemptionPeriod, pendingDelete and availability")

    pack = ROOT / "downloads" / "connecting-the-dots-data-pack.zip"
    if not pack.exists():
        raise SystemExit("Data pack is missing")
    with zipfile.ZipFile(pack) as zf:
        if zf.testzip():
            raise SystemExit("Data pack ZIP is corrupt")
        try:
            packed_manifest = json.loads(zf.read("manifest.json"))
        except KeyError:
            raise SystemExit("Data pack is missing manifest.json")
        expected_pack_version = PUBLICATION.get("dataPackageVersion") or VERSION
        if packed_manifest.get("version") != expected_pack_version:
            raise SystemExit(
                f"Frozen data pack version {packed_manifest.get('version')} does not match publication dataPackageVersion {expected_pack_version}"
            )
        if os.environ.get("CTD_REBUILD_DATA_PACK") == "1":
            for path in data_pack_files():
                try:
                    packed = zf.read(str(path.relative_to(DATA)))
                except KeyError:
                    raise SystemExit(f"Data pack is missing {path.name}")
                if packed != path.read_bytes():
                    raise SystemExit(f"Rebuilt data pack is stale: {path.name} differs from data/{path.name}")


def main() -> None:
    subprocess.run(["python3", str(ROOT / "scripts" / "sync_publication.py")], check=True)
    # Approved editorial amendments must already be in the reviewed dictionary.
    # Never silently rewrite protected source files inside a build.
    translations = json.loads((DATA / "translations.json").read_text(encoding="utf-8"))
    approved_translations = {}
    for amendment in (
            "helsinki_editorial_20261025.json",
            "editorial_io_appointments_20261023.json",
            "helsinki_revocation_20261118.json",
            "helsinki_followup_20261122.json"):
        reviewed = json.loads((DATA / amendment).read_text(encoding="utf-8"))
        for lang, keys in reviewed["translations"].items():
            approved_translations.setdefault(lang, {}).update(keys)
    for lang, keys in approved_translations.items():
        for key, value in keys.items():
            if translations.get(lang, {}).get(key) != value:
                raise SystemExit(f"Uncommitted reviewed translation: {lang}.{key}")

    subprocess.run(["python3", str(ROOT / "scripts" / "verify_iana_root_review.py")], check=True)

    evidence = json.loads((DATA / 'editorial_20261030_quality_and_termination.json').read_text(encoding='utf-8'))
    if evidence.get('reviewedOn') != '2026-10-30' or evidence.get('targetVersion') != '0.7.94' or PUBLICATION['releasedOn'] < evidence['reviewedOn']:
        raise SystemExit('Unreviewed or mismatched 2026-10-30 editorial evidence')
    required = ('insideReplaceCompletedBody', 'insideQualityDate', 'insideQualityTitle',
                'insideQualityBody', 'insideQualitySource', 'nissayCaseState',
                'nissayCaseFact', 'nissayCaseStatus', 'nissayCaseReading',
                'nissaySourceIcann', 'nissaySourceIana', 'release0794')
    if any(not translations.get(lang, {}).get(key) for lang in ('en','it','de','fr') for key in required):
        raise SystemExit('Incomplete four-language 30 October editorial update')

    archaeology_source = DATA / "applications_2012_pairs_source.txt"
    archaeology_outputs = [
        DATA / "applications_2000.csv",
        DATA / "applications_2004.csv",
        DATA / "applications_2012.csv",
        DATA / "application_archaeology_local.json",
        DATA / "application_archaeology_manifest.json",
    ]
    if archaeology_source.exists():
        subprocess.run(["python3", str(ROOT / "scripts" / "build_application_archaeology.py")], check=True)
    elif all(path.exists() for path in archaeology_outputs):
        print("2012 ingest source is not in the public repository; using the committed frozen application-archaeology outputs")
    else:
        missing = [str(path.relative_to(ROOT)) for path in archaeology_outputs if not path.exists()]
        raise SystemExit("Application archaeology cannot be rebuilt and required frozen outputs are missing: " + ", ".join(missing))

    subprocess.run(["python3", str(ROOT / "scripts" / "build_aps_followup_20261127.py")], check=True)
    subprocess.run(["python3", str(ROOT / "scripts" / "build_aps_followup_20261204.py")], check=True)
    build_aps_application_graph()
    subprocess.run(["python3", str(ROOT / "scripts" / "build_aps_current_analytics.py")], check=True)
    bundle_runtime()
    subprocess.run(["python3", str(ROOT / "scripts" / "build_tld_cultural_trajectory.py")], check=True)
    subprocess.run(["python3", str(ROOT / "scripts" / "build_tld_market.py")], check=True)
    subprocess.run(["python3", str(ROOT / "scripts" / "test_cultural_research_v2.py")], check=True)
    build_manifest()
    build_data_pack()
    build_index()
    build_inside_round_pages(ROOT, PUBLICATION)
    build_behind_round_pages(ROOT, PUBLICATION)
    build_sanctions_pages(ROOT)
    build_access_pages(ROOT)
    build_investigations(ROOT)
    render_city_namespace(ROOT)
    render_tld_cultural_trajectory(ROOT)
    render_tld_market(ROOT)
    subprocess.run(["node", str(ROOT / "scripts" / "reconcile_editorial.cjs")], check=True)
    subprocess.run(["node", str(ROOT / "scripts" / "render_research.cjs")], check=True)
    render_aps_application_atlas(ROOT)
    from scripts.integrate_governance_native import integrate, redirect_legacy
    native_count = integrate(ROOT)
    if native_count != 5:
        raise SystemExit("Native governance chapters missing in a language")
    print("NATIVE_GOVERNANCE_VERIFIED", native_count)
    apply_ia_b2_crossnav(ROOT)
    cross_nav_count = validate_ia_b2_crossnav(ROOT)
    if cross_nav_count != 42:
        raise SystemExit('IA B2 cross-site navigation coverage incomplete')
    print(f'IA B2 integrated navigation: {cross_nav_count} independent pages')
    if redirect_legacy(ROOT) != 8:
        raise SystemExit("Legacy governance redirects incomplete")
    subprocess.run(["node", str(ROOT / "scripts" / "reconcile_audit_20261019.cjs")], check=True)
    subprocess.run(["node", str(ROOT / "scripts" / "reconcile_audience.cjs")], check=True)
    subprocess.run(["node", str(ROOT / "scripts" / "reorder_economics.cjs")], check=True)
    # Source-attributed 4 November perspectives belong in existing Field Notes and contention chapter.
    subprocess.run(["node", str(ROOT / "scripts" / "render_round_debate_v0797.cjs")], check=True)
    subprocess.run(["python3", str(ROOT / "scripts" / "render_legal_layer.py")], check=True)
    # New evidence belongs to the relevant existing chapter before discovery
    # copies those chapters into their standalone reading paths.
    subprocess.run(["node", str(ROOT / "scripts" / "render_news_review_20261122.cjs")], check=True)
    subprocess.run(["node", str(ROOT / "scripts" / "render_aps_followup_20261204.cjs")], check=True)
    subprocess.run(["node", str(ROOT / "scripts" / "reader_first.cjs")], check=True)
    # HOME106: one explanatory homepage; preserve every original chapter and tutorial.
    subprocess.run(["node", str(ROOT / "scripts" / "render_home_editorial.cjs")], check=True)
    subprocess.run(["python3", str(ROOT / "scripts" / "render_reader_study.py")], check=True)
    subprocess.run(["node", str(ROOT / "scripts" / "render_discovery.cjs")], check=True)
    # ECON107: discovery copies complete source blocks before native Economics
    # becomes an introduction. This pass verifies every published destination.
    subprocess.run(["node", str(ROOT / "scripts" / "render_economics_hub.cjs")], check=True)
    subprocess.run(["python3", str(ROOT / "scripts" / "integrate_discovery.py")], check=True)
    # v0.7.108: normalize the full published surface only after every renderer
    # has completed, then build the machine-readable catalog from final pages.
    subprocess.run(["node", str(ROOT / "scripts" / "audit_remediation_v07108.cjs")], check=True)
    subprocess.run(["node", str(ROOT / "scripts" / "render_year_end_20261224.cjs")], check=True)
    subprocess.run(["python3", str(ROOT / "scripts" / "build_agent_catalog.py")], check=True)
    subprocess.run(["node", str(ROOT / "scripts" / "validate_discovery.cjs")], check=True)
    subprocess.run(["node", str(ROOT / "scripts" / "validate_quick_guide.cjs")], check=True)
    subprocess.run(["node", str(ROOT / "scripts" / "validate_economics_order.cjs")], check=True)
    validate_index()
    # Release-level validation is intentionally self-contained so the browser-upload
    # bundle can verify itself even though the larger development QA suite is omitted.
    subprocess.run(["python3", str(ROOT / "scripts" / "release_check.py")], check=True)
    subprocess.run(["node", str(ROOT / "scripts" / "validate_audit_20261018.cjs")], check=True)
    subprocess.run(["node", str(ROOT / "scripts" / "validate_tld_cultural.cjs")], check=True)
    subprocess.run(["node", str(ROOT / "scripts" / "validate_tld_market.cjs")], check=True)
    print(f"Built static {INDEX.name} with shared assets and deferred Explorer profiles from {SRC.relative_to(ROOT)}")
    print("Validated runtime, event history, provenance, local assets, Reveal Day state and data-pack sync")
    print(f"Refreshed manifest and data pack for v{VERSION}")


if __name__ == "__main__":
    main()
