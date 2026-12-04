/* Dated 4 December observations in the existing Lugano and Economics chapters.
   The source-backed Field Note is rendered separately and retains all history. */
'use strict';
const fs = require('node:fs');
const assert = require('node:assert/strict');
const path = require('node:path');
const {parseHTML} = require('linkedom');
process.chdir(path.resolve(__dirname, '..'));
const evidence = JSON.parse(fs.readFileSync('data/round_2026_followup_20261204.json', 'utf8'));
const translations = JSON.parse(fs.readFileSync('data/translations.json', 'utf8'));
assert.equal(evidence.observedOn, '2026-12-04');
assert.equal(evidence.luganoObservation.currentChangeRequestFlag, true);
assert.equal(evidence.luganoObservation.publishedRequestCount, 0);
assert.equal(evidence.luganoObservation.status, 'Active');
assert.equal(evidence.luganoObservation.processingStage, 'String Evaluation Processing');
const escape = value => String(value).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const text = (lang, key) => {
  assert.ok(typeof translations[lang]?.[key] === 'string' && translations[lang][key].trim(), 'Missing translated observation: ' + lang + '/' + key);
  return escape(translations[lang][key]);
};
const part = (lang, key, tag = 'p') => '<' + tag + ' data-i18n="' + key + '">' + text(lang, key) + '</' + tag + '>';
for (const lang of ['en', 'it', 'de', 'fr']) {
  for (const file of [lang + '/index.html', ...(lang === 'en' ? ['index.html'] : [])]) {
    const {document} = parseHTML(fs.readFileSync(file, 'utf8'));
    assert.ok(!document.getElementById('lugano-change-request-20261204'), 'Duplicate Lugano observation');
    const target = document.querySelector('#lugano .luganoStatus');
    assert.ok(target, 'Missing existing Lugano status panel');
    const note = document.createElement('div');
    note.id = 'lugano-change-request-20261204';
    note.className = 'note';
    note.setAttribute('data-news-review', evidence.observedOn);
    note.innerHTML = part(lang, 'luganoChangeTitle', 'h3') + part(lang, 'luganoChangeBody') +
      '<div class="sourceCluster"><a class="sourceChip" href="https://newgtldprogram-aps.icann.org/applications/CDL2651T-T31516/change-requests" target="_blank" rel="noopener noreferrer" data-i18n="luganoChangeSource">' + text(lang, 'luganoChangeSource') + '</a>' +
      '<a class="sourceChip" href="https://robertbregy.github.io/Connecting-the-Dots/behind-the-round/' + lang + '/#current-aps-followup-20261204" data-i18n="fieldDec04LatestLink">' + text(lang, 'fieldDec04LatestLink') + '</a></div>';
    target.append(note);

    const economics = document.getElementById('economics-chapter-round2026');
    assert.ok(economics, 'Missing existing Economics 2026 reading stage');
    assert.ok(!document.getElementById('round-december-update'), 'Duplicate December operational update');
    const article = document.createElement('article');
    article.id = 'round-december-update';
    article.className = 'panel newsUpdate';
    article.setAttribute('data-news-review', evidence.observedOn);
    article.setAttribute('aria-labelledby', 'round-december-update-title');
    article.innerHTML = '<h3 id="round-december-update-title" data-i18n="roundDecemberTitle">' + text(lang, 'roundDecemberTitle') + '</h3>' +
      part(lang, 'roundDecemberRefundBody') + part(lang, 'roundDecemberPauseBody') + part(lang, 'roundDecemberNextBody') +
      '<div class="sourceCluster"><a class="sourceChip" href="' + escape(evidence.programOperationsUpdate.source.url) + '" target="_blank" rel="noopener noreferrer" data-i18n="roundDecemberSource">' + text(lang, 'roundDecemberSource') + '</a></div>';
    economics.append(article);
    const contention = document.getElementById('contention');
    assert.ok(contention, 'Missing contention chapter');
    const singular = document.createElement('article');
    singular.id = 'singular-plural-december-update';
    singular.className = 'panel newsUpdate';
    singular.setAttribute('data-news-review', evidence.observedOn);
    singular.innerHTML = part(lang, 'singularDecemberTitle', 'h3') + part(lang, 'singularDecemberBody') +
      '<div class="sourceCluster"><a class="sourceChip" href="https://icann-community.atlassian.net/wiki/spaces/26R/pages/1360363550/Singular+Plural+Notifications" target="_blank" rel="noopener noreferrer" data-i18n="singularDecemberSource">' + text(lang, 'singularDecemberSource') + '</a></div>';
    contention.append(singular);
    fs.writeFileSync(file, '<!DOCTYPE html>\n' + document.documentElement.outerHTML + '\n');
  }
}
console.log('APS_FOLLOWUP_20261204_RENDERED', 'four-language Lugano status and Economics 2026 update');
