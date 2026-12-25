'use strict';
const fs=require('node:fs'), assert=require('node:assert/strict'), {parseHTML}=require('linkedom'), crypto=require('node:crypto');
const pub=JSON.parse(fs.readFileSync('publication.json','utf8')), e=JSON.parse(fs.readFileSync('data/round_2026_followup_20261224.json','utf8'));
const tr=JSON.parse(fs.readFileSync('data/translations.json','utf8'));
const hash=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
assert.equal(e.observedOn,'2026-12-24');
for(const src of Object.values(e.sources))assert.equal(hash(src.path),src.sha256);
assert.equal(hash(e.normalizedExport.path),e.normalizedExport.sha256);
assert.equal(hash(e.normalizedExport.previousPath),e.normalizedExport.previousSHA256);
assert.equal(e.normalizedExport.changedRecords,97);assert.equal(e.normalizedExport.changedFamilies,69);
assert.equal(e.root.count,1435);assert.deepEqual(e.root.removed,['xihuan']);
assert.equal(e.singularPlural.pairs.reduce((n,p)=>n+p.notificationIds.length,0),14);
const base=pub.deployment;
const href=(lang)=>base+'behind-the-round/'+lang+'/#current-aps-followup-20261224';
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
for(const l of ['en','it','de','fr']){
 const t=tr[l], body=(key)=>'<p data-i18n="'+key+'">'+esc(t[key])+'</p>', link='<a class="sourceChip" href="'+href(l)+'">'+esc(t.fieldDec24Review)+' ↗</a>';
 const csv='<a class="sourceChip" href="'+base+'data/applications_2026_aps_followup_20261224.csv" download>'+esc(t.fieldDec24CSV)+'</a>';
 const attach=(file,select,bodyHtml,id)=>{
  if(!fs.existsSync(file))throw Error('Missing rendered page '+file);
  const {document}=parseHTML(fs.readFileSync(file,'utf8'));
  const target=document.querySelector(select);assert.ok(target,'Missing rendered target '+file+' '+select);
  assert.ok(!document.getElementById(id),'Duplicate year-end note '+file);
  const n=document.createElement('aside');n.className='note';n.id=id;n.innerHTML=bodyHtml+'<div class="sourceCluster">'+link+'</div>';target.append(n);
  fs.writeFileSync(file,'<!DOCTYPE html>\n'+document.documentElement.outerHTML+'\n');
 };
 for(const f of [l+'/index.html',...(l==='en'?['index.html']:[])]){
  attach(f,'#lugano .luganoStatus',body('fieldDec24Lugano'),'lugano-20261224');
  attach(f,'#contention',body('fieldDec24Conflicts'),'contention-20261224');
  attach(f,'#explore',body('fieldDec24Limits')+'<div class="sourceCluster">'+csv+'</div>','atlas-fresh-export-20261224');
 }
 attach('applications/'+l+'/index.html','.roundStatus',body('fieldDec24Limits')+'<div class="sourceCluster">'+csv+'</div>','atlas-fresh-export-20261224');
}
console.log('YEAR_END_20261224_RENDERED_AND_EVIDENCE_VERIFIED');
