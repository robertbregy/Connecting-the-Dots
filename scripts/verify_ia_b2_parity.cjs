/* Source-content parity guard for IA B2. No rewrites, only validation.
   Reference: main@ec231cc12d35fa91ff5340ad057a483ce23a5ca4 (v0.7.78).
   Baseline segment strings were directly compared A vs B on 13 Oct 2026.
   64-bit FNV checks detect accidental drift; they are NOT a cryptographic archive.
   Legitimate editorial changes require review and a deliberate manifest refresh.
   14 October 2026: Explore now includes a native application-level 2026 Atlas panel,
   reusing the existing official graph and filtering engine. This reviewed addition
   deliberately updates only the Explore section digest.
   Economics intentionally extended 14 Oct 2026: source-linked ICANN contention, Intercap portfolio and brand/AI analysis.
   See docs/EDITORIAL_UPDATE_2026-10-14.md; other 20 section digests remain frozen. */
'use strict';
const fs=require('node:fs');
const assert=require('node:assert/strict');
const crypto=require('node:crypto');
const path=require('node:path');
const reviewPublication=JSON.parse(fs.readFileSync('publication.json','utf8'));
const REVIEW_PATH=reviewPublication.editorialReviewPath||'docs/editorial-review-'+reviewPublication.releasedOn+'.json';
assert.ok(/^docs\/editorial-review-\d{4}-\d{2}-\d{2}(?:-v\d+\.\d+\.\d+(?:-rr3)?)?\.json$/.test(REVIEW_PATH),'Invalid exact review path');
const REVIEW_BASE='65e0fbe2080c2ee841e8abc01e1ddec113a74b8e';
const INVARIANTS_SHA='0abaa5eb1c9c93ac506790a79768e8859079baa8800a79d1851e6590d4890844';
const IMMUTABLE_SHA='b3499c7678cba3eb0fea84eb9f0fc1b87fd06248997ecd60ab0573e88d97592c';
const IMMUTABLE_JSON_SHA='8d6b9d120ae8ecab73d39bf38ea3ad8b988e7f171a4129cefb04d0bf33fccdf5';
const BASELINE_SECTIONS_SHA='ec07da4e5f5de455af93f742d2d66362b1ddd305edc2e3d720585c228aa9cda7';
const BASELINE_SOURCE_SHA='b6a65c951dc6c990671ca558580dbfaec97f33d6bf0b1050e83d1b9399c028c2';
const baseline={
 overview:['a800715bf0b3f09f',9849],
 explore:['54b4920fd42ef0cc',10168],
 timeline:['2cb0d00b3b4d421f',1599],
 how:['d1d1e55939463c66',11713],
 beyond:['d5ce05ac3253ca8a',3136],
 cities:['1cdd26be34d79885',2070],
 geography:['5a19ad9c0070e2da',9613],
 economics:['025e46bdaede1f70',13112],
 social:['f1248df8c136df10',2801],
 contention:['6ac6dcf1629b1d8e',3028],
 refusals:['0102bee7eebcb306',1985],
 disputes:['d9f6604986c083ee',2694],
 strange:['dc9c8f1b713fe2c8',1845],
 reveal:['d562f751ea2340a1',2487],
 'inside-round':['1e99763f73e91218',2936],
 'behind-round':['b841f9ad3079193d',2167],
 lugano:['70b39984754f64e4',6378],
 research:['f524fb4d39e0f357',3729],
 paper:['138d1eab640df9a3',1236],
 resources:['00c8fd7ffb8f4cf1',8508],
 sources:['c1c89c7f18cf28fa',2716]
};
function fnv64(s){
 let h=14695981039346656037n;
 for(let i=0;i<s.length;i++){
   h^=BigInt(s.charCodeAt(i));
   h=(h*1099511628211n)&0xffffffffffffffffn;
 }
 return h.toString(16).padStart(16,'0');
}
function sourceSections(source){
const ids=Object.keys(baseline),start=source.indexOf('<div class="iaHomeEntry">');
const end=source.indexOf('<div class="eyebrow" data-i18n="homeGuideLabel">',start);
assert.ok(start>=0&&end>start&&end-start>950&&end-start<1350,'The new Home introduction must be a separate, inspectable addition');
const unwrappedRaw=source.slice(0,start)+source.slice(end);
// Approved 14 October editorial relocation: restore the moved cemetery panel
// *temporarily for the parity comparison*, and check that its standalone
// destination plus Economics teaser exist exactly once. All original 21
// section digests are still checked against their frozen pre-B2 baselines.
const cemeteryOpen='<section class="section" id="cemetery">';
const cemeteryStart=unwrappedRaw.indexOf(cemeteryOpen);
const socialBoundary='</section>\n<section class="section" id="social">';
const cemeteryEnd=unwrappedRaw.indexOf(socialBoundary,cemeteryStart);
const teaserStart=unwrappedRaw.indexOf('<div class="panel" id="economics-cemetery-link">');
assert.ok(cemeteryStart>0&&cemeteryEnd>cemeteryStart&&teaserStart>0&&teaserStart<cemeteryStart,'Cemetery must have one separate Stories chapter and one Economics crosslink');
assert.equal(unwrappedRaw.split(cemeteryOpen).length,2,'Cemetery chapter duplicated');
assert.equal(unwrappedRaw.split('id="economics-cemetery-link"').length,2,'Economics cemetery teaser duplicated');
const movedPanel=unwrappedRaw.slice(cemeteryStart+cemeteryOpen.length,cemeteryEnd);
assert.ok(movedPanel.startsWith('<div class="panel" id="gtld-cemetery">')&&movedPanel.includes('id="helsinki-termination"')&&movedPanel.endsWith('</div>'),'Original cemetery evidence or Helsinki case missing');
const parityRaw=unwrappedRaw.slice(0,teaserStart)+movedPanel+'</section>'+unwrappedRaw.slice(cemeteryEnd+('</section>\n').length);
// .helsinki was added as a reviewed, source-backed editorial supplement
// after the A->B freeze. Subtract ONLY these two exactly identified inserts
// before comparing the untouched 21 A sections against their frozen hashes.
// Assert they exist exactly once, so neither the legacy text nor Helsinki
// may silently disappear on subsequent builds.
const bridge=/<div class="panel cityHelsinkiBridge">[\s\S]*?<\/div>\n(?=<\/section>)/g;
const caseArticle=/\n<article class="helsinkiCase"[\s\S]*?<\/article>/g;
assert.equal((parityRaw.match(bridge)||[]).length,1,'Missing or repeated Helsinki city-context card');
assert.equal((parityRaw.match(caseArticle)||[]).length,1,'Missing or repeated Helsinki termination case');
// Reviewed cross-reference from application outcomes to the independently
// maintained gTLD cemetery: exclude only this exact added link from the
// historic A/B text digest while requiring the live source to retain it.
const outcomesCemeteryLink='<p class="small"><a class="sourceChip" href="#cemetery" data-open-section="cemetery" data-i18n="cemeteryOpenChapter"></a></p>';
assert.equal(parityRaw.split(outcomesCemeteryLink).length,2,'Application outcomes cemetery cross-reference missing or duplicated');
const unwrapped=parityRaw.replace(bridge,'').replace(caseArticle,'').replace(outcomesCemeteryLink,'');
const ranges=ids.map(id=>{
 const re=new RegExp('<section\\b[^>]*\\bid="'+id+'"[^>]*>');
 const found=re.exec(unwrapped);
 assert.ok(found,'Missing canonical editorial section '+id);
 return{id,start:found.index};
}).sort((a,b)=>a.start-b.start);
const sections={};
for(let i=0;i<ranges.length;i++){
 const {id,start}=ranges[i];
 const endPos=ranges[i+1]?.start??unwrapped.indexOf('</main>',start);
 assert.ok(endPos>start,'Missing canonical end boundary '+id);
 sections[id]=unwrapped.slice(start,endPos);
}
assert.equal(Object.keys(sections).length,21,'Lost a canonical A section');
assert.equal((source.match(/class="iaPrimaryLink"/g)||[]).length,6,'Six B2 routes missing');
assert.equal((source.match(/<!-- CTD_IA_B2_HUBS -->/g)||[]).length,1,'B2 hubs not integrated into the normal generator');
return {sections,purposeLedHomeAddedChars:end-start};
}

function sha256(value){return crypto.createHash('sha256').update(value).digest('hex');}
function canonical(value){
 if(Array.isArray(value))return value.map(canonical);
 if(value&&typeof value==='object')return Object.fromEntries(Object.keys(value).sort().map(k=>[k,canonical(value[k])]));
 return value;
}
function digestObject(value){return sha256(JSON.stringify(canonical(value)));}
function sectionDigests(source){
 return Object.fromEntries(Object.entries(sourceSections(source).sections).map(([id,segment])=>[id,{sha256:sha256(segment),characters:segment.length}]));
}
function relativeFile(filename){
 assert.ok(typeof filename==='string'&&filename.length>0&&!path.isAbsolute(filename)&&path.posix.normalize(filename)===filename&&!filename.split('/').includes('..')&&!/[?*\\]/.test(filename),'Review must name one exact local file: '+filename);
 if(fs.existsSync(filename))assert.ok(fs.realpathSync(filename).startsWith(fs.realpathSync('.')+path.sep),'Review file must remain in this checkout: '+filename);
 return filename;
}
function checkedI18nReplacements(review,source){
 const declared=review.i18nReplacements??[];
 assert.ok(Array.isArray(declared),'Reviewed translation replacements must be an array');
 if(declared.length===0)return [];
 const approved={elementId:'apsAtlasArchiveLink',from:'apsAtlasPublicDetail',to:'apsAtlasStandalone',
  href:'https://robertbregy.github.io/Connecting-the-Dots/applications/it/',rationaleIds:['A98']};
 assert.deepEqual(declared,[approved],'Only the reviewed local Atlas link label replacement is allowed');
 assert.ok(typeof review.rationales?.A98==='string'&&review.rationales.A98.trim(),'Atlas link label replacement needs its explicit review rationale');
 // This is one visible local link, not a global alias or a retained hidden token.
 const anchor='<a class="sourceChip apsAtlasArchive" id="'+approved.elementId+'" href="'+approved.href+'" data-i18n="'+approved.to+'"></a>';
 assert.equal(source.split(anchor).length,2,'Reviewed Atlas link must retain its exact local destination and label');
 assert.equal((source.match(/\bid="apsAtlasArchiveLink"/g)||[]).length,1,'Reviewed Atlas link must occur exactly once');
 assert.equal((source.match(/data-i18n="apsAtlasStandalone"/g)||[]).length,1,'Atlas label replacement must be limited to one source link');
 assert.equal((source.match(/data-i18n="apsAtlasPublicDetail"/g)||[]).length,0,'Do not retain a ghost APS label token in the source template');
 const translations=JSON.parse(fs.readFileSync('data/translations.json','utf8'));
 const originalLabels={en:'Official APS summary',it:'Scheda ufficiale APS',de:'Offizieller APS-Eintrag',fr:'Fiche APS officielle'};
 for(const [lang,label] of Object.entries(originalLabels)){
  assert.equal(translations[lang]?.apsAtlasPublicDetail,label,'Original official APS label changed: '+lang);
  assert.ok(typeof translations[lang]?.apsAtlasStandalone==='string'&&translations[lang].apsAtlasStandalone.trim(),'Missing localized standalone Atlas label: '+lang);
 }
 // Actual ICANN application links still use the original label and URL builder.
 const atlas=fs.readFileSync('assets/aps-atlas.js','utf8');
 const officialHref=[
  "function officialHref(id,section='summary'){",
  " if(!/^[A-Za-z0-9-]{8,80}$/.test(id))return 'https://newgtldprogram-aps.icann.org/applications';",
  " return 'https://newgtldprogram-aps.icann.org/applications/'+encodeURIComponent(id)+'/'+section;",
  '}'
 ].join('\n');
 assert.equal(atlas.split(officialHref).length,2,'Official APS application destination changed');
 assert.ok(atlas.includes('const direct=officialHref(a.id);'),'Primary application link must use its official APS destination');
 assert.equal((atlas.match(/t\('apsAtlasPublicDetail'\)/g)||[]).length,2,'Both official APS summary links must retain their original label');
 assert.ok(atlas.includes("href=\"'+escape(officialHref(replacement.id))+'\">'+escape(t('apsAtlasPublicDetail'))"),'Replacement application summary must retain its official APS link label');
 assert.ok(atlas.includes("'<a href=\"'+escape(direct)+'\" target=\"_blank\" rel=\"noopener\">'+escape(t('apsAtlasPublicDetail'))"),'Primary application summary must retain its official APS link label');
 return declared;
}
function checkedOperationalLinks(review,source){
 const declared=review.operationalLinkReplacements??[];
 assert.ok(Array.isArray(declared),'Operational source replacements must be an array');
 if(!declared.length)return [];
 const approved={from:'https://newgtldprogram-aps.icann.org/aps/applications/export/csv',
  to:'https://newgtldprogram-aps.icann.org/applications',rationaleIds:['UX99']};
 const zenodo={from:'https://help.zenodo.org/docs/github/',to:'https://help.zenodo.org/docs/vcs/',rationaleIds:['LINK085']};
 const expected=review.publicationVersion==='0.8.5'?[approved,zenodo]:[approved];
 assert.deepEqual(declared,expected,'Only the reviewed unavailable operational URLs may be replaced');
 if(review.publicationVersion==='0.8.5'){assert.ok(review.rationales.LINK085);assert.equal(source.split('href="'+zenodo.to+'"').length,2,'Exactly one updated Zenodo help link');assert.ok(!source.includes('href="'+zenodo.from+'"'),'Retired help link remains');}
 assert.ok(review.rationales?.UX99?.trim(),'Operational APS link needs an explicit review rationale');
  // A/B and Pages run this guard directly from a checkout, without npm packages.
  // Pin the exact reviewed native panel, including the source-link container,
  // so its scope, attributes and visible label cannot change with this exception.
  const panelOpen='<section class="panel apsNativePanel" id="aps-native" aria-labelledby="apsNativeHeading">';
  assert.equal(source.split(panelOpen).length,2,'The reviewed native Atlas panel must occur exactly once');
  assert.equal((source.match(/\bid\s*=\s*["']aps-native["']/gi)||[]).length,1,'Native Atlas panel ID duplicated');
  const panelStart=source.indexOf(panelOpen),panelEnd=source.indexOf('</section>',panelStart);
  assert.ok(panelEnd>panelStart,'The reviewed native Atlas panel must close');
  const panel=source.slice(panelStart,panelEnd+'</section>'.length);
  // The String Confirmation release intentionally advances exactly two visible
  // Atlas headline metrics. Normalize only those reviewed substitutions back
  // to the protected Reveal values, then require the original exact panel hash.
  const metricTransitions=[
   ['<strong data-number="1120">1,120</strong>','<strong data-number="980">980</strong>'],
   ['<strong data-number="226">226</strong>','<strong data-number="263">263</strong>'],
   ['<strong data-number="1119">1,119</strong>','<strong data-number="980">980</strong>'],
   ['<strong data-number="225">225</strong>','<strong data-number="263">263</strong>'],
   ['<strong data-number="222">222</strong>','<strong data-number="263">263</strong>'],
   ['<strong data-number="1114">1,114</strong>','<strong data-number="980">980</strong>'],
   ['<strong data-number="213">213</strong>','<strong data-number="263">263</strong>']
  ];
  if(review.publicationVersion==='0.8.0'){
   for(const [current] of metricTransitions.slice(0,2))assert.equal(panel.split(current).length,2,'String Confirmation Atlas metric missing or duplicated: '+current);
  }
  if(review.publicationVersion==='0.8.2'){
   for(const [current] of metricTransitions.slice(2,4))assert.equal(panel.split(current).length,2,'22 November Atlas metric missing or duplicated: '+current);
  }
  if(review.publicationVersion==='0.8.3'){
   for(const [current] of [metricTransitions[2],metricTransitions[4]])assert.equal(panel.split(current).length,2,'27 November Atlas metric missing or duplicated: '+current);
  }
  if(['0.8.4','0.8.5'].includes(review.publicationVersion)){
   for(const [current] of [metricTransitions[5],metricTransitions[6]])assert.equal(panel.split(current).length,2,'4 December Atlas metric missing or duplicated: '+current);
  }
  let protectedPanel=panel;
  for(const [current,reveal] of metricTransitions)protectedPanel=protectedPanel.replace(current,reveal);
  assert.equal(sha256(protectedPanel),'b62604a83105a1cd7bd185afb1efd8b14b81505cf11cebb62656dbc3cc09a7b9','Operational APS source changed beyond the two reviewed String Confirmation metrics and its reviewed destination');
  const anchor='<a href="'+approved.to+'" target="_blank" rel="noopener">ICANN · APS ↗</a>';
  assert.equal(panel.split(anchor).length,2,'The native Atlas must retain one exact official public listing link');
  const obsolete=approved.from.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
  assert.ok(!new RegExp('\\bhref\\s*=\\s*(?:"'+obsolete+'"|\''+obsolete+'\'|'+obsolete+'(?=[\\s>]))','i').test(source),'Unavailable APS export still used as an operational source link');
 // The source used to acquire the frozen data remains a historical fact.
 assert.equal(JSON.parse(fs.readFileSync('data/aps_2026_application_graph.json','utf8')).officialCSVURL,approved.from,'Historical APS acquisition URL changed');
 assert.equal(JSON.parse(fs.readFileSync('data/applications_2026_aps_official_provenance.json','utf8')).sourceExportURL,approved.from,'Historical APS provenance URL changed');
 return declared;
}
function checkProtection(review,source,publication){
 assert.equal(review.schemaVersion,1,'Unknown editorial-review schema');
 assert.equal(review.baselineCommit,REVIEW_BASE,'Pre-audit baseline must remain immutable');
 assert.equal(review.originalABBaseline,'safety/main-v0.7.78-before-b2-switch-20261013','Original A backup changed');
 assert.equal(review.originalSectionBaseline,'ec231cc12d35fa91ff5340ad057a483ce23a5ca4','Original section baseline changed');
 assert.equal(review.normalization,'ia-b2-v1','Unknown source normalization');
 assert.equal(digestObject(review.sourceInvariants),INVARIANTS_SHA,'Pre-audit IDs, sections, translation references or links were rewritten');
 assert.equal(digestObject(review.immutableFiles),IMMUTABLE_SHA,'Historical file inventory was rewritten');
 const research=JSON.parse(fs.readFileSync('research/research_release_manifest.json','utf8'));
 const current=research.currentResearchRelease;
 const releases=[current,...research.previousResearchReleases];
 assert.match(current.id,/^RR[1-9][0-9]*$/,'Invalid current scientific release ID');
 assert.equal(new Set(releases.map(release=>release.id)).size,releases.length,'Repeated scientific release ID');
 assert.equal(publication.researchRelease,current.id,'Current research release differs from publication metadata');
 assert.equal(publication.doi,current.doi,'Current DOI differs from publication metadata');
 const protectedRR3=releases.find(release=>release.id==='RR3');
 assert.equal(protectedRR3?.doi,'10.5281/zenodo.24325521','Archived RR3 DOI changed');
 assert.equal(protectedRR3?.githubFrozenCommit,'a088387c79795f05318f5b468b8e750c9dfe93c1','Archived RR3 evidence commit changed');
 for(const [filename,digest] of Object.entries(review.immutableFiles)){
  relativeFile(filename);
  assert.ok(fs.existsSync(filename),'Historical file missing: '+filename);
  if(filename==='CITATION.cff'){
   // Normalize only fields that identify the current verified dataset.
   const correction=JSON.parse(fs.readFileSync('data/research_bibliographic_corrections.json','utf8'));
   assert.equal(correction.doi,'10.5281/zenodo.23288603');
   assert.equal(correction.source,'https://zenodo.org/records/23288603');
   assert.equal(correction.zenodoDatePublished,'2026-10-11');
   const citation=fs.readFileSync(filename,'utf8');
   const verified=JSON.parse(fs.readFileSync('research/'+current.id.toLowerCase()+'_publication_verification.json','utf8'));
   assert.equal(verified.release,current.id);
   assert.equal(verified.verificationStatus,'GITHUB_ZENODO_VERSION_CHAIN_VERIFIED');
   assert.equal(verified.doi,publication.doi);
   assert.equal(verified.conceptDoi,publication.conceptDoi);
   assert.equal(verified.frozenCommit,current.githubFrozenCommit);
   assert.equal(verified.zenodoPublicationDate??current.publishedOn,current.publishedOn);
   assert.ok(typeof current.title==='string'&&current.title.trim(),'Missing current archived dataset title');
   const fields=[
     ['title: '+JSON.stringify(current.title),'title: "Connecting the Dots: A Living Research Atlas of Top-Level Domain Expansion"'],
     ['version: '+JSON.stringify(current.id),'version: "RR2"'],
     ['date-released: '+JSON.stringify(current.publishedOn),'date-released: "2026-10-10"'],
     ['    value: '+JSON.stringify(current.doi),'    value: "'+correction.doi+'"']
   ];
   const lines=citation.split('\n');
   for(const [field] of fields)assert.equal(lines.filter(line=>line===field).length,1,'Incorrect verified dataset citation: '+field);
   const previous=lines.map(line=>fields.find(([field])=>line===field)?.[1]??line).join('\n');
   assert.equal(sha256(previous),digest,'Unrelated citation metadata changed');
  }else assert.equal(sha256(fs.readFileSync(filename)),digest,'Historical file modified: '+filename);
 }
 assert.equal(digestObject(review.immutableJSON),IMMUTABLE_JSON_SHA,'Historical scientific metadata inventory was rewritten');
 for(const [filename,protection] of Object.entries(review.immutableJSON)){
  relativeFile(filename);
  const value=JSON.parse(fs.readFileSync(filename,'utf8'));
  // Only two current-site metadata properties are mutable. The complete file
  // still needs a reviewed fingerprint; every scientific snapshot property is
  // independently compared to its pre-audit canonical JSON fingerprint.
  if(filename==='research/research_release_manifest.json'){
   const previous=JSON.parse(fs.readFileSync('research/rr2_release_manifest.json','utf8'));
   const earlier=[previous.currentResearchRelease,...previous.previousResearchReleases];
   assert.deepEqual(value.previousResearchReleases.slice(-earlier.length),earlier,
    'Archived RR1 or RR2 manifest entry changed');
   value.currentResearchRelease=previous.currentResearchRelease;
   value.previousResearchReleases=previous.previousResearchReleases;
   value.nextPlannedResearchRelease=previous.nextPlannedResearchRelease;
  }
  for(const key of protection.excludedCurrentMetadata)delete value[key];
  assert.equal(digestObject(value),protection.sha256,'Historical scientific metadata modified: '+filename);
 }
 assert.deepEqual(review.immutableResearchIdentifiers,{RR1:'10.5281/zenodo.23262623',RR2:'10.5281/zenodo.23288603',concept:'10.5281/zenodo.23262622'},'Historical research identifiers changed');
 assert.equal(publication.conceptDoi,'10.5281/zenodo.23262622','Published DOI series changed');
 assert.equal(publication.asOf,'2026-10-10','Frozen research cutoff changed');
 const patterns={
  ids:/\bid="([^"]+)"/g,
  sections:/<section\b[^>]*\bclass="[^"]*\bsection\b[^"]*"[^>]*\bid="([^"]+)"/g,
  i18nReferences:/data-i18n="([^"]+)"/g,
  hrefs:/\bhref="([^"]+)"/g
 };
 const replacements=[
  {from:'downloads/connecting-the-dots-data-pack-v0.7.78.zip',to:'{{CURRENT_PACK_PATH}}',publishedPath:publication.currentDataPackPath,rationaleIds:['C01']},
  {from:'downloads/connecting-the-dots-data-pack-v0.7.78.sha256',to:'{{CURRENT_CHECKSUM_PATH}}',publishedPath:publication.currentDataPackPath.replace(/\.zip$/,'.sha256'),rationaleIds:['C01']}
 ];
 assert.deepEqual(review.linkReplacements,replacements,'Only the two reviewed current-pack link replacements are allowed');
 const i18nReplacements=checkedI18nReplacements(review,source);
 const operationalLinks=checkedOperationalLinks(review,source);
 for(const [kind,pattern] of Object.entries(patterns)){
  const actual=new Set([...source.matchAll(pattern)].map(m=>m[1]));
  const missing=review.sourceInvariants[kind].filter(value=>!actual.has(value));
  const unapproved=missing.filter(value=>{
   if(kind==='hrefs')return !replacements.some(r=>r.from===value&&actual.has(r.to)&&fs.existsSync(r.from))&&!operationalLinks.some(r=>r.from===value&&actual.has(r.to));
   if(kind==='i18nReferences')return !i18nReplacements.some(r=>r.from===value);
   return true;
  });
  assert.deepEqual(unapproved,[],'Original source '+kind+' missing: '+unapproved.join(', '));
 }
}
function validateReviewedFiles(review,publication){
 assert.equal(review.status,'reviewed','EDITORIAL_REVIEW_REQUIRED: final hashes have not been reviewed');
 assert.equal(review.reviewedOn,publication.releasedOn,'Review must cover the exact publication date');
 assert.equal(review.publicationVersion,publication.version,'This review does not cover another release');
 assert.equal(publication.releasedOn,review.reviewedOn,'Publication and review dates differ');
 assert.ok(review.files&&review.files['src/index.web.html']&&review.files['data/translations.json'],'Review must include the source and four-language dictionary');
 assert.equal(review.files['src/index.web.html'].baselineSHA256,BASELINE_SOURCE_SHA,'Original source fingerprint changed');
 for(const [filename,item] of Object.entries(review.files)){
  relativeFile(filename);
  assert.ok(/^[a-f0-9]{64}$/.test(item.sha256||''),'Unreviewed file fingerprint: '+filename);
  assert.ok(item.baselineSHA256===null||/^[a-f0-9]{64}$/.test(item.baselineSHA256||''),'Missing baseline fingerprint: '+filename);
  assert.ok(item.rationaleIds?.length&&item.rationaleIds.every(id=>review.rationales[id]),'Unexplained reviewed file: '+filename);
  assert.ok(fs.existsSync(filename),'Reviewed file missing: '+filename);
  assert.equal(sha256(fs.readFileSync(filename)),item.sha256,'File drift after editorial review: '+filename);
 }
 const oldSections=Object.fromEntries(Object.entries(review.sourceSections||{}).map(([id,item])=>[id,{sha256:item.baselineSHA256,characters:item.baselineCharacters}]));
 assert.equal(digestObject(oldSections),BASELINE_SECTIONS_SHA,'Pre-audit section fingerprints were rewritten');
 for(const [id,item] of Object.entries(review.sourceSections)){
  assert.ok(/^[a-f0-9]{64}$/.test(item.sha256||'')&&Number.isInteger(item.characters)&&item.characters>0,'Unreviewed source section: '+id);
  assert.ok(item.rationaleIds?.length&&item.rationaleIds.every(key=>review.rationales[key]),'Editorial section needs a review rationale: '+id);
 }
}
function main(){
 const sourceFile=process.argv.includes('--review-candidates')&&process.argv[3]?process.argv[3]:'src/index.web.html';
 const source=fs.readFileSync(sourceFile,'utf8');
 const {sections,purposeLedHomeAddedChars}=sourceSections(source);
 if(process.argv.includes('--review-candidates')){
  // Inspection only. This command never writes a manifest or declares a review passed.
  console.log(JSON.stringify({sourceSHA256:sha256(source),normalization:'ia-b2-v1',sourceSections:sectionDigests(source)},null,2));
  return;
 }
 const publication=JSON.parse(fs.readFileSync('publication.json','utf8'));
 const review=fs.existsSync(REVIEW_PATH)?JSON.parse(fs.readFileSync(REVIEW_PATH,'utf8')):null;
 assert.ok(review||['0.7.82','0.7.83'].includes(publication.version),'EDITORIAL_REVIEW_REQUIRED: no exact-file review manifest for this release');
 if(review){checkProtection(review,source,publication);validateReviewedFiles(review,publication);}
 const reviewedSections=[];
 for(const [id,segment] of Object.entries(sections)){
  if(review){
   assert.equal(sha256(segment),review.sourceSections[id].sha256,'Editorial section drift after reviewed changes: '+id);
   assert.equal(segment.length,review.sourceSections[id].characters,'Editorial section size changed after review: '+id);
  }
  const [digest,length]=baseline[id];
  if(segment.length===length&&fnv64(segment)===digest)continue;
  const approved=review?.sourceSections?.[id];
  assert.ok(approved&&/^[a-f0-9]{64}$/.test(approved.sha256||'')&&/^[a-f0-9]{64}$/.test(approved.baselineSHA256||''),'Editorial section requires a specific reviewed SHA-256: '+id);
  assert.ok(approved.rationaleIds?.length&&approved.rationaleIds.every(key=>review.rationales[key]),'Editorial section needs a review rationale: '+id);
  assert.equal(sha256(segment),approved.sha256,'Editorial section drift after reviewed changes: '+id);
  reviewedSections.push(id);
 }
 console.log('IA_B2_SOURCE_PARITY_VERIFIED '+JSON.stringify({baselineMain:'ec231cc12d35fa91ff5340ad057a483ce23a5ca4',reviewedAgainst:review?.baselineCommit||null,preservedSections:Object.keys(sections).length,reviewedSections,purposeLedHomeAddedChars,immutableFilesVerified:review?Object.keys(review.immutableFiles).length:0}));
}
module.exports={sourceSections,sectionDigests,sha256,canonical,checkProtection,validateReviewedFiles};
if(require.main===module){try{main();}catch(error){console.error(error.stack||String(error));process.exitCode=2;}}
