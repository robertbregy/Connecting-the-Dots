/* Explicit recorder for the inspected 4 December APS follow-up candidate.
   Run after source review and generation; this is never called by build.py. */
'use strict';
const fs = require('node:fs');
const crypto = require('node:crypto');
const assert = require('node:assert/strict');
const path = require('node:path');
const {execFileSync} = require('node:child_process');
process.chdir(path.resolve(__dirname, '..'));
assert.ok(process.argv.includes('--record-reviewed-candidate'), 'Explicit --record-reviewed-candidate required');
const currentPath = 'docs/editorial-review-2026-12-04-v0.8.4.json';
const previousPath = 'docs/editorial-review-2026-11-27-v0.8.3.json';
const technicalBaseline = '6cbfc5db131005a1f071f2a731201f7e7a2351fa';
const pub = JSON.parse(fs.readFileSync('publication.json', 'utf8'));
assert.equal(pub.version, '0.8.4');
assert.equal(pub.releasedOn, '2026-12-04');
assert.equal(pub.editorialReviewPath, currentPath);
assert.equal(pub.researchRelease, 'RR3');
assert.equal(pub.paperVersion, '1.4-draft');
assert.match(pub.sourceReviewCommit, /^[a-f0-9]{40}$/);
assert.equal(pub.buildProvenanceCommit, pub.sourceReviewCommit);
assert.notEqual(pub.sourceReviewCommit, technicalBaseline, 'The technical baseline is not the new source review');
execFileSync('git', ['cat-file', '-e', pub.sourceReviewCommit + '^{commit}']);
const digest = bytes => crypto.createHash('sha256').update(bytes).digest('hex');
const sha = file => digest(fs.readFileSync(file));
const gitFile = (commit, file) => execFileSync('git', ['show', commit + ':' + file], {maxBuffer: 32 * 1024 * 1024, stdio: ['pipe', 'pipe', 'pipe']});
const prior = JSON.parse(fs.readFileSync(previousPath, 'utf8'));
assert.equal(sha(previousPath), digest(gitFile(technicalBaseline, previousPath)), 'The previous editorial review must remain immutable');
const verify = require('./verify_ia_b2_parity.cjs');
const source = fs.readFileSync('src/index.web.html', 'utf8');
const sections = verify.sectionDigests(source);
for (const [id, value] of Object.entries(sections)) {
  if (id === 'explore') continue;
  assert.equal(value.sha256, prior.sourceSections[id]?.sha256, 'APS follow-up must not rewrite protected source chapter: ' + id);
  assert.equal(value.characters, prior.sourceSections[id]?.characters, 'Protected chapter size changed: ' + id);
}

// publication.json points to this source commit only after the source commit
// exists. Every actual source input below must match that committed review.
const reviewedInputs = [
  'build.py', 'src/index.web.html', 'data/translations.json', 'scripts/bundle_runtime.js',
  'assets/aps-atlas.js', 'scripts/render_aps_application_atlas.py', 'data/README.md',
  'data/behind_round_stories.json', 'data/inside_the_round_events.json',
  'data/frozen_technical_packages.json', 'data/release_history.json', 'README.md', 'CHANGELOG.md',
  'data/applications_2026_aps_followup_20261204.csv',
  'data/applications_2026_aps_followup_20261204_provenance.json',
  'data/round_2026_followup_20261204.json',
  'scripts/build_aps_followup_20261204.py',
  'scripts/build_aps_application_graph_current.py',
  'scripts/build_aps_current_analytics.py',
  'scripts/render_behind_round.py', 'scripts/render_aps_followup_20261204.cjs',
  'scripts/prepare_aps_followup_v084.py', 'scripts/prepare_explorer_corrections_v084.py',
  'scripts/audit_remediation_v07108.cjs', 'scripts/build_agent_catalog.py',
  'scripts/release_check.py', 'scripts/audit_aps_application_atlas.js',
  'scripts/verify_ia_b2_parity.cjs', 'scripts/validate_multilingual.js',
  'scripts/audit_v07108_qa.cjs', 'scripts/finalize_news_review_v084.cjs',
  'scripts/validate_economics_order.cjs',
  'docs/aps-followup-2026-12-04.md'
];
const evidenceDirectory = 'data/evidence/round-2026-followup-20261204';
function evidenceFiles(directory) {
  return fs.readdirSync(directory, {withFileTypes: true}).flatMap(entry => {
    const filename = directory + '/' + entry.name;
    return entry.isDirectory() ? evidenceFiles(filename) : [filename];
  });
}
reviewedInputs.push(...evidenceFiles(evidenceDirectory));
for (const file of reviewedInputs) {
  assert.equal(sha(file), digest(gitFile(pub.sourceReviewCommit, file)), 'Source-review commit does not contain the exact reviewed input: ' + file);
}

const graph = JSON.parse(fs.readFileSync('data/aps_2026_application_graph.json', 'utf8'));
assert.equal(graph.snapshotState, 'post-string-confirmation');
assert.equal(graph.sourceCSVFile, 'data/applications_2026_aps_followup_20261204.csv');
for (const [name, value] of Object.entries({
  officialPublishedApplications: 1614, officialListingRows: 2783,
  replacementRecords: 1169, selectedReplacementRecords: 152,
  visibleProceedingApplications: 1522, visibleWithdrawnApplications: 92,
  proceedingNewPrimaryApplications: 1516, newPrimaryStrings: 1114,
  apsStatisticsTotalApplications: 1615, apsStatisticsActiveApplications: 1523,
  apsStatisticsWithdrawnApplications: 92, derivedExactPrimaryMatchGroups: 213,
  applicationsInExactPrimaryMatches: 615, officialConfirmedContentionSets: 226,
  officialConfirmedContentionApplications: 705, unresolvedAnnouncementPublicationGap: 0,
  statusChangesSincePreviousObservation: 31,
  changeRequestLabelChangedRecordsSincePreviousObservation: 172,
  changeRequestLabelChangedFamiliesSincePreviousObservation: 99
})) assert.equal(graph.counts[name], value, 'Current and historical source scopes must remain distinct: ' + name);
const lugano = graph.apps.find(app => app.id === 'CDL2651T-T31516');
assert.equal(lugano.primary, 'lugano');
assert.equal(lugano.status, 'Active');
assert.equal(lugano.stage, 'String Evaluation Processing');
assert.ok(lugano.flags.includes('Change Request'));
assert.deepEqual(lugano.changeRequestEvidence.publishedRequestIds, []);
assert.equal(lugano.changeRequestEvidence.hasFlagButNoPublishedDetails, true);
const currentProvenance = JSON.parse(fs.readFileSync(graph.sourceProvenanceFile, 'utf8'));
assert.deepEqual(currentProvenance.comparisonSincePreviousObservation.changedFieldCounts,
  {'Application Status': 31, 'Label: Change Request': 172, 'Label: Comments': 5});
assert.equal(currentProvenance.comparisonSincePreviousObservation.changedRecordCount, 202);
assert.equal(currentProvenance.comparisonSincePreviousObservation.changedApplicationFamilyCount, 129);
assert.deepEqual(currentProvenance.comparisonSincePreviousObservation.addedRecordIds, []);
assert.deepEqual(currentProvenance.comparisonSincePreviousObservation.removedRecordIds, []);
assert.equal(sha('downloads/connecting-the-dots-data-pack-v0.8.3.zip'), 'c64c64a1f2b0179da426f2784f67d8eeea9256feb5e59323d38722c018589471');

// Preserve every prior published archive, raw acquisition and dated comparison.
const baselineFiles = execFileSync('git', ['ls-tree', '-r', '--name-only', technicalBaseline], {encoding: 'utf8'}).trim().split('\n');
const preserved = baselineFiles.filter(file =>
  /^downloads\/.*\.(zip|sha256)$/.test(file) ||
  file.startsWith('data/evidence/') || /^research\/rr[123]_/.test(file) ||
  /^data\/applications_2026_aps_/.test(file) || /^data\/round_2026_followup_/.test(file) ||
  /^data\/contention_/.test(file) || /^docs\/editorial-review-/.test(file) ||
  Object.hasOwn(prior.immutableFiles, file));
for (const file of preserved) {
  assert.ok(fs.existsSync(file), 'Historical file removed: ' + file);
  assert.equal(sha(file), digest(gitFile(technicalBaseline, file)), 'Historical file rewritten: ' + file);
}
const previousHistory = gitFile(technicalBaseline, 'data/aps_2026_record_observations.csv');
const currentHistory = fs.readFileSync('data/aps_2026_record_observations.csv');
assert.equal(previousHistory.length, 1977318);
assert.equal(digest(previousHistory), 'bcbf40fe091946c664e92fccf3237a063b2ddfdbef4ac014e16cb7c9df470d52');
assert.deepEqual(currentHistory.subarray(0, previousHistory.length), previousHistory, 'The full previous observation log must remain an exact prefix');
const oldResearch = JSON.parse(gitFile(technicalBaseline, 'research/research_release_manifest.json'));
const newResearch = JSON.parse(fs.readFileSync('research/research_release_manifest.json', 'utf8'));
assert.deepEqual(newResearch.currentResearchRelease, oldResearch.currentResearchRelease, 'Archived RR3 identity changed');
assert.deepEqual(newResearch.previousResearchReleases, oldResearch.previousResearchReleases, 'Archived RR1/RR2 identities changed');

const review = JSON.parse(JSON.stringify(prior));
review.reviewId = 'aps-followup-2026-12-04-v0.8.4';
review.status = 'reviewed';
review.reviewedOn = pub.releasedOn;
review.publicationVersion = pub.version;
review.parentReview = previousPath;
review.priorTechnicalBaseline = {version: '0.8.3', commit: technicalBaseline, reviewSHA256: sha(previousPath)};
review.reviewInstruction = 'Publish the verified 4 December APS follow-up in four languages, with dated .lugano Change Request evidence and the official 3 December operational update, preserving historical evidence and research releases.';
Object.assign(review.rationales, {
  APS084: 'Review the complete 4 December raw and normalized export against 27 November: 31 status changes, 172 Change Request flags across 99 families and five Comments flags, with stable IDs. Keep 1,522 visible active families separate from 1,523 in APS Statistics; both report 92 withdrawals. Preserve the historical 17 November official contention scope.',
  EDIT084: 'Append the translated dated follow-up, complete withdrawal identities and primary-source 3 December operational update. Explain the .lugano Change Request flag with Active/String Evaluation Processing unchanged and no published request details. Correct the three obsolete Explorer phrases while preserving historical wording in archived observations.',
  QA084: 'Advance the exact current-source count and date expectations, preserve all historical checks and strengthen the previous-history prefix check through 27 November. Verify unchanged .lugano status and absence of public request details separately from the flag. Retain the seven required PR contexts, source protection and accessibility thresholds.',
  V084: 'Publish a separate deterministic v0.8.4 technical package with synchronized current metadata. Preserve every previous ZIP and the RR1/RR2/RR3 identities and manuscript revision. The new observations are outside frozen RR3 evidence.'
});
review.linkReplacements = (review.linkReplacements || []).map(item => ({
  ...item, publishedPath: item.publishedPath.replace(/v0\.8\.3/g, 'v0.8.4')
}));
for (const [id, value] of Object.entries(sections)) {
  const old = prior.sourceSections[id];
  review.sourceSections[id] = {
    ...value, baselineSHA256: old.baselineSHA256, baselineCharacters: old.baselineCharacters,
    rationaleIds: old.sha256 === value.sha256 ? old.rationaleIds : [...new Set([...(old.rationaleIds || []), 'EDIT084'])]
  };
}
review.approvedCandidateSHA256 = verify.sha256(source);
const changed = execFileSync('git', ['diff', '--name-only', technicalBaseline], {encoding: 'utf8'}).trim().split('\n').filter(Boolean);
const untracked = execFileSync('git', ['ls-files', '--others', '--exclude-standard'], {encoding: 'utf8'}).trim().split('\n').filter(Boolean);
for (const file of [...new Set([...changed, ...untracked])]) {
  if (file === currentPath || file === 'content-continuity-audit.json') continue;
  assert.ok(fs.existsSync(file), 'No removal authorized in this APS follow-up: ' + file);
  let before = null;
  try { before = gitFile(technicalBaseline, file); } catch (_) {}
  const old = prior.files?.[file];
  const rationale = file.startsWith('downloads/connecting-the-dots-data-pack-v0.8.4') ? 'V084'
    : /^(scripts\/|assets\/|build\.py)/.test(file) ? 'QA084'
    : /aps_|round_2026_followup|round-2026-followup/.test(file) ? 'APS084' : 'EDIT084';
  review.files[file] = {
    ...old,
    baselineSHA256: old ? old.baselineSHA256 : (before === null ? null : digest(before)),
    sha256: sha(file), rationaleIds: [...new Set([...(old?.rationaleIds || []), rationale])]
  };
}
for (const [file, item] of Object.entries(review.files)) {
  assert.ok(fs.existsSync(file), 'Previously reviewed file missing: ' + file);
  const next = sha(file);
  if (item.sha256 !== next) item.rationaleIds = [...new Set([...(item.rationaleIds || []), 'EDIT084'])];
  item.sha256 = next;
}
review.auditSummary = {
  baseline: review.priorTechnicalBaseline, evidenceReview: 'docs/aps-followup-2026-12-04.md',
  remediations: [
    'Preserve all four prior APS snapshots and compare every record and field by stable Application ID.',
    'Record 31 additional withdrawals, 172 Change Request flag changes across 99 families and five Comments flags without inferring causes.',
    'Keep the 1,522/92 export status counts separate from the 1,523/92 APS Statistics and retain the one-family difference.',
    'Publish 213 groups / 615 applications as current derived overlaps, separately from 226 / 705 in the frozen official contention file.',
    'Explain .lugano: changed flag, unchanged active application and evaluation stage, empty public request list.',
    'Append 2,783 observations after the byte-identical 11,132-observation history and retain all dated notes.',
    'Correct Explorer timing and .wdo publication language; include the attributed 3 December operational announcement.'
  ],
  preservedHistoricalFiles: preserved.length,
  archivePolicy: 'All previous exports, raw evidence, RR1/RR2/RR3 and technical packages remain immutable; the new observation is not retroactively covered by RR3.'
};
review.verification = {
  status: 'source-and-generated-files-reviewed', reviewedOn: pub.releasedOn,
  sourceCommit: pub.sourceReviewCommit,
  reviewType: 'AI-assisted primary-source reconciliation, archival preservation and generated-output review',
  humanParticipants: 0, protectedSourceSections: Object.keys(sections).length,
  reviewedSourceSections: ['explore'], exactFiles: Object.keys(review.files).length,
  recorderChecks: ['exact source-review commit inputs and current raw evidence', 'all prior archives and dated evidence', 'complete 27 November observation-history prefix', 'RR1/RR2/RR3 identities', 'source section parity', 'reviewed file fingerprints', 'separate .lugano flag/status/request evidence'],
  qualityGates: 'All seven required PR checks must pass on the final candidate before the protected merge. An actual Pages deployment and verified public bytes for the promoted SHA are required afterwards; this recorder does not certify those executions.'
};
review.signoff = {reviewedOn: pub.releasedOn, reviewType: review.verification.reviewType, sourceCommit: pub.sourceReviewCommit, humanParticipants: 0, scope: review.reviewInstruction};
review.buildProvenancePolicy = {version: pub.version, sourceReviewCommit: pub.sourceReviewCommit, semantics: pub.buildProvenanceRole};
verify.checkProtection(review, source, pub);
verify.validateReviewedFiles(review, pub);
fs.writeFileSync(currentPath, JSON.stringify(review, null, 2) + '\n');
console.log('APS084_REVIEW_RECORDED', JSON.stringify({files: Object.keys(review.files).length, historicalFiles: preserved.length, protectedSections: Object.keys(sections).length, sourceReviewCommit: pub.sourceReviewCommit}));
