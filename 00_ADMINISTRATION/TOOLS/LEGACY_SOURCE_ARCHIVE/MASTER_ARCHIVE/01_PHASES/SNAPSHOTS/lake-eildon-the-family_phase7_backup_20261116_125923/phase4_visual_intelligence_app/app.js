
const mods=[
 ['stats','Investigation statistics'],['timeline','Master timeline'],['criminal','Criminal accountability register'],
 ['explorer','Person & organisation explorer'],['testimony','Survivor testimony index'],['matrix','Allegation-to-evidence matrix'],
 ['police','Police investigation timeline'],['network','Institutional network graph'],['legal','Legal proceedings explorer'],
 ['map','Geographic map'],['provenance','Source provenance explorer'],['contradictions','Contradiction & uncertainty tracker'],
 ['queue','Outstanding records & research queue'],['phase5','Phase 5 audit & gaps']
];
const CATS={Convicted:'--convicted',Charged:'--charged',Investigated:'--investigated',Alleged:'--alleged',Witness:'--witness',Survivor:'--survivor',Organisation:'--org','Government institution':'--gov','Unverified lead':'--unverified'};
const S={m:'stats',d:{},idx:{}}; const $=id=>document.getElementById(id);
const cssVar=n=>getComputedStyle(document.documentElement).getPropertyValue(n).trim();
function parseCSV(t){const rows=[];let i=0,f='',r=[],q=false;const pf=()=>{r.push(f);f=''};const pr=()=>{if(r.length)rows.push(r);r=[]};
while(i<t.length){const c=t[i]; if(q){if(c=='"'&&t[i+1]=='"'){f+='"';i+=2;continue} if(c=='"'){q=false;i++;continue} f+=c;i++;continue}
if(c=='"'){q=true;i++;continue} if(c==','){pf();i++;continue} if(c=='\r'){i++;continue} if(c=='\n'){pf();pr();i++;continue} f+=c;i++} if(f.length||r.length){pf();pr()}
if(!rows.length) return []; const h=rows[0]; return rows.slice(1).filter(x=>x.some(v=>v&&String(v).trim())).map(x=>Object.fromEntries(h.map((k,j)=>[k,x[j]||''])));} 
async function load(){
 const files={
  entities:'master_entity_register.csv',rels:'master_relationship_register.csv',criminal:'master_criminal_proceedings.csv',
  evidence:'master_evidence_register.csv',timeline:'master_timeline.json',queue:'master_research_queue.json',
  claims:'master_claim_source_crossref.csv',alleg:'master_allegation_register.csv',testimony:'survivor_testimony_register.csv',
  corr:'allegation_corroboration_matrix.csv',inet:'institutional_network.json',validation:'final_validation.json',
  pdr:'primary_document_requests.csv',eg:'evidence_gaps.csv',leads:'lead_discovery_queue.json',sources:'source_registry.csv',
  contr:'contradictions.md',what:'WHAT_WE_KNOW_WHAT_WAS_PROSECUTED_WHAT_REMAINS_UNANSWERED.md',
  geo:'geographic_explorer.json',vilegal:'legal_accountability_explorer.json',vitl:'timeline_explorer.json',vigraph:'entity_relationship_explorer.json',viprov:'evidence_provenance_explorer.json'
 };
 for(const [k,f] of Object.entries(files)){
  const res=await fetch(f); if(!res.ok){S.d[k]=null; continue;}
  const txt=await res.text();
  S.d[k]=f.endsWith('.json')?JSON.parse(txt):(f.endsWith('.md')?txt:parseCSV(txt));
 }
 S.idx.entities=Object.fromEntries((S.d.entities||[]).map(e=>[e.entity_id,e]));
 S.idx.sources=Object.fromEntries((S.d.sources||[]).map(s=>[s.id,s]));
 S.idx.evidence=Object.fromEntries((S.d.evidence||[]).map(e=>[e.evidence_id,e]));
 S.idx.rels=S.d.rels||[];
}
const esc=s=>String(s??'').replace(/[&<>"']/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[m]));
function detail(title,obj){$('detail-body').innerHTML=`<h3>${esc(title)}</h3><pre>${esc(JSON.stringify(obj,null,2))}</pre>`}
function tabs(){ $('tabs').innerHTML=mods.map(([id,l])=>`<button class="${S.m===id?'active':''}" data-id="${id}">${l}</button>`).join(''); $('tabs').querySelectorAll('button').forEach(b=>b.onclick=()=>{S.m=b.dataset.id;tabs();render()}); }
function legend(){ $('legend').innerHTML=Object.entries(CATS).map(([k,v])=>`<span class="badge"><span class="dot" style="background:${cssVar(v)}"></span>${esc(k)}</span>`).join('') + `<span class="small" style="margin-left:8px">Categories are evidence/status labels, not findings of guilt.</span>`; }
function table(headers, rows){return `<table><thead><tr>${headers.map(h=>`<th>${esc(h)}</th>`).join('')}</tr></thead><tbody>${rows.join('')}</tbody></table>`}
function srcTags(ids){return String(ids||'').split(/[;,]\s*/).filter(Boolean).map(id=>`<span class="tag src" data-id="${esc(id)}">${esc(id)}</span>`).join('')}
function bindEvidenceClicks(root=document){ root.querySelectorAll('.src').forEach(el=>el.onclick=(e)=>{e.stopPropagation(); const id=el.dataset.id; detail(id, S.idx.sources[id]||S.idx.evidence[id]||{id,note:'Not found in loaded registers'});}); }

function classifyEntity(e){
 const id=e.entity_id, txt=((e.public_role_or_context||'')+' '+(e.notes||'')+' '+(e.status_basis||'')).toLowerCase();
 const lp=(S.d.criminal||[]).filter(r=>String(r.subject_id||'').includes(id));
 const cats=new Set();
 if(['organisation','site','institution','event_operation','place'].includes(e.entity_type)) cats.add('Organisation');
 if(/police|court|prosecut|parliament|government|department|agency|regulator|inquest|operation forest|victoria police/.test(txt) || id==='E011') cats.add('Government institution');
 for(const r of lp){ const et=(r.event_type||'').toLowerCase(), out=(r.verdict_or_outcome||'').toLowerCase(), ver=(r.verification_status||'').toLowerCase();
   if(/convict|guilty|fine|sentence/.test(out) && !/reported/.test(ver) && !/unverified/.test(ver)) cats.add('Convicted');
   if(/charged|charge|prosecut|extradition|plea|convict|guilty/.test(et+' '+(r.charges_or_claims||'')+' '+out)) cats.add('Charged');
   if(/investig|reported/.test(et+' '+ver) || /reported/.test(ver)) cats.add('Investigated');
 }
 if(/alleg|lead|civil claim|unverified/.test(txt)) cats.add('Alleged');
 if(/witness|testimony/.test(txt)) cats.add('Witness');
 if(/surviv|former member|claimant/.test(txt) && id!=='E005') cats.add('Survivor');
 if(/lead|unverified|uncertain|to verify/.test(txt)) cats.add('Unverified lead');
 if(!cats.size) cats.add('Unverified lead');
 return [...cats];
}

function stats(){ const d=S.d, ev=(d.timeline&&d.timeline.events)||[], v=d.validation||{};
 const cards=[['Entities', (d.entities||[]).length],['Relationships', (d.rels||[]).length],['Master timeline events', ev.length],['Criminal/accountability records', (d.criminal||[]).length],['Legal/accountability stages (explorer)', ((d.vilegal&&d.vilegal.lanes)||{}).criminal_case?((d.vilegal.lanes.criminal_case||[]).length):'n/a'],['Allegations (register)', (d.alleg||[]).length],['Survivor testimony entries', (d.testimony||[]).length],['Sources', (d.sources||[]).length],['Claims/provenance items', (d.claims||[]).length],['PDRs', (d.pdr||[]).length],['Evidence gaps', (d.eg||[]).length],['Lead queue', (d.leads||[]).length],['QA status', v.overall_status||'n/a']];
 $('view').innerHTML=`<div class="grid">${cards.map(([k,v])=>`<div class="card"><div class="small">${esc(k)}</div><div style="font-size:22px;font-weight:700">${esc(v)}</div></div>`).join('')}</div>
 <div class="card note"><h3>Key caveat</h3><div class="small">This dashboard links displayed items to workspace evidence registers. Retrieved primary records exist for specific matters (e.g. S009 capture, S014 Creese docs, S016 VSC 148), while major AU outcomes and institutional records remain reported or missing. Absence of a record is not proof of non-existence.</div></div>
 <div class="card"><h3>WHAT WE KNOW / PROSECUTED / UNANSWERED</h3><pre>${esc(d.what||'Report not loaded.')}</pre></div>`;
}

function timelineView(){ const ev=((S.d.timeline&&S.d.timeline.events)||[]).slice().sort((a,b)=>String(a.date).localeCompare(String(b.date)));
 $('view').innerHTML=`<div class="card"><div class="row"><input id="q" placeholder="Filter master timeline" style="min-width:320px"/><select id="k"><option value="">All types</option></select></div><div class="small">Every event links to source IDs and status basis; reported vs established distinctions preserved.</div></div><table><thead><tr><th>Date</th><th>Precision</th><th>Type</th><th>Title</th><th>Status basis</th><th>Sources</th></tr></thead><tbody id="tb"></tbody></table>`;
 const sel=$('k'); [...new Set(ev.map(e=>e.event_type).filter(Boolean))].sort().forEach(t=>sel.add(new Option(t,t)));
 const draw=()=>{const q=($('q').value||'').toLowerCase(), k=sel.value; const rows=ev.filter(e=>(!k||e.event_type===k)&&JSON.stringify(e).toLowerCase().includes(q));
  $('tb').innerHTML=rows.map(e=>`<tr data-id="${esc(e.event_id)}"><td>${esc(e.date)}</td><td>${esc(e.date_precision)}</td><td>${esc(e.event_type)}</td><td>${esc(e.title)}</td><td>${esc(e.status_basis)}</td><td>${srcTags(e.source_ids)}</td></tr>`).join('');
  $('tb').querySelectorAll('tr[data-id]').forEach(tr=>tr.onclick=()=>detail(tr.dataset.id, ev.find(x=>x.event_id===tr.dataset.id))); bindEvidenceClicks($('tb')); };
 $('q').oninput=draw; sel.onchange=draw; draw();
}

function criminalView(){ const rows=(S.d.criminal||[]).slice();
 $('view').innerHTML=`<div class="card"><div class="row"><input id="q" placeholder="Filter criminal/accountability records" style="min-width:320px"/><select id="t"><option value="">All</option><option value="yes">Criminal/extradition/investigation</option><option value="no">Civil/other</option></select></div><div class="small">Arrest, charge, plea, verdict, sentence, appeal, discontinuance recorded separately where known. Reported outcomes marked unverified.</div></div><table><thead><tr><th>ID</th><th>Subject</th><th>Event</th><th>Date</th><th>Outcome</th><th>Verification</th><th>Sources</th></tr></thead><tbody id="tb"></tbody></table>`;
 const draw=()=>{const q=($('q').value||'').toLowerCase(), t=$('t').value; const f=rows.filter(r=>(!t||r.is_criminal===t)&&JSON.stringify(r).toLowerCase().includes(q));
  $('tb').innerHTML=f.map(r=>`<tr data-id="${esc(r.record_id)}"><td>${esc(r.record_id)}</td><td>${esc(r.subject)}</td><td>${esc(r.event_type)}</td><td>${esc(r.date)}</td><td>${esc(r.verdict_or_outcome||r.sentence_or_penalty)}</td><td><span class="tag">${esc(r.evidence_classification)}</span> <span class="tag">${esc(r.verification_status)}</span></td><td>${srcTags(r.source_ids)}</td></tr>`).join('');
  $('tb').querySelectorAll('tr').forEach(tr=>tr.onclick=()=>detail(tr.dataset.id, rows.find(x=>x.record_id===tr.dataset.id))); bindEvidenceClicks($('tb')); };
 $('q').oninput=draw; $('t').onchange=draw; draw();
}

function explorerView(){ const ents=S.d.entities||[], rels=S.d.rels||[];
 $('view').innerHTML=`<div class="card"><div class="row"><input id="q" placeholder="Search people/organisations/entities" style="min-width:320px"/><select id="cat"><option value="">All categories</option>${Object.keys(CATS).map(c=>`<option>${esc(c)}</option>`).join('')}</select></div><div class="small">Connections shown with evidence/source fields. Labels reflect recorded status, not automatic guilt.</div></div><div id="list" class="grid"></div>`;
 const draw=()=>{const q=($('q').value||'').toLowerCase(), cat=$('cat').value; const rows=ents.map(e=>({...e,_cats:classifyEntity(e)})).filter(e=>(!cat||e._cats.includes(cat))&&JSON.stringify(e).toLowerCase().includes(q));
  $('list').innerHTML=rows.map(e=>`<div class="card ent" data-id="${esc(e.entity_id)}"><h3>${esc(e.entity_id)} — ${esc(e.name)}</h3><div>${e._cats.map(c=>`<span class="badge"><span class="dot" style="background:${cssVar(CATS[c])}"></span>${esc(c)}</span>`).join(' ')}</div><div class="small">${esc(e.entity_type)} | ${esc(e.public_role_or_context||'')}</div><div class="small">Sources: ${srcTags(e.source_ids)}</div></div>`).join('');
  $('list').querySelectorAll('.ent').forEach(c=>c.onclick=()=>{const e=ents.find(x=>x.entity_id===c.dataset.id); const linked=rels.filter(r=>r.from_entity_id===e.entity_id||r.to_entity_id===e.entity_id); detail(e.entity_id+' '+e.name,{entity:e,categories:classifyEntity(e),relationships:linked});}); bindEvidenceClicks($('list')); };
 $('q').oninput=draw; $('cat').onchange=draw; draw();
}

function testimonyView(){ const t=S.d.testimony||[];
 $('view').innerHTML=`<div class="card"><div class="row"><input id="q" placeholder="Filter testimony index" style="min-width:320px"/></div><div class="small">Respectful, non-graphic summaries from public sources only. No private survivor details added.</div></div><div id="list"></div>`;
 const draw=()=>{const q=($('q').value||'').toLowerCase(); const rows=t.filter(x=>JSON.stringify(x).toLowerCase().includes(q));
  $('list').innerHTML=rows.map(x=>`<div class="card item" data-id="${esc(x.testimony_id)}"><h3>${esc(x.testimony_id)} — ${esc(x.public_identifier)}</h3><div class="small">${esc(x.source_type)} | ${esc(x.date_or_period)} | ${esc(x.location_context)}</div><div>${esc(x.allegations_or_experiences_summary)}</div><div class="small">Topics: ${esc(x.topics_non_graphic)}</div><div class="small">Sources: ${srcTags(x.source_id)} | Court/official relevance: ${esc(x.court_or_official_findings_relevance)}</div></div>`).join('');
  $('list').querySelectorAll('.item').forEach(c=>c.onclick=()=>detail(c.dataset.id, rows.find(x=>x.testimony_id===c.dataset.id)||t.find(x=>x.testimony_id===c.dataset.id))); bindEvidenceClicks($('list')); };
 $('q').oninput=draw; draw();
}

function matrixView(){ const a=S.d.alleg||[], m=S.d.corr||[];
 $('view').innerHTML=`<div class="card"><div class="small">Allegations are recorded as allegations/pleadings/testimony unless corroborated or adjudicated. Corroboration does not equal judicial finding.</div></div>
 <h3>Allegation register</h3><table><thead><tr><th>ID</th><th>Subjects</th><th>Category</th><th>Period</th><th>Classification</th><th>Sources</th></tr></thead><tbody id="a"></tbody></table>
 <h3>Corroboration matrix</h3><table><thead><tr><th>Matrix</th><th>Allegation</th><th>Element</th><th>Primary</th><th>Corroborating</th><th>Assessment</th></tr></thead><tbody id="m"></tbody></table>`;
 $('a').innerHTML=a.map(x=>`<tr data-id="${esc(x.allegation_id)}"><td>${esc(x.allegation_id)}</td><td>${esc(x.subject_names)}</td><td>${esc(x.alleged_conduct_category)}</td><td>${esc(x.approx_date_or_period)}</td><td><span class="tag">${esc(x.evidence_classification)}</span></td><td>${srcTags(x.source_ids)}</td></tr>`).join('');
 $('m').innerHTML=m.map(x=>`<tr data-id="${esc(x.matrix_id)}"><td>${esc(x.matrix_id)}</td><td>${esc(x.allegation_id)}</td><td>${esc(x.claim_element)}</td><td>${srcTags(x.primary_source_id)}</td><td>${srcTags(x.corroborating_source_ids)}</td><td>${esc(x.assessment)} <span class="tag">${esc(x.confidence)}</span></td></tr>`).join('');
 $('a').querySelectorAll('tr').forEach(tr=>tr.onclick=()=>detail(tr.dataset.id,a.find(x=>x.allegation_id===tr.dataset.id)));
 $('m').querySelectorAll('tr').forEach(tr=>tr.onclick=()=>detail(tr.dataset.id,m.find(x=>x.matrix_id===tr.dataset.id))); bindEvidenceClicks($('view'));
}

function policeView(){ const ev=((S.d.timeline&&S.d.timeline.events)||[]).filter(e=>/police|raid|operation|forest|investig|arrest|extradition|warrant|search|child/.test((e.title+' '+e.description+' '+e.event_type).toLowerCase())).sort((a,b)=>String(a.date).localeCompare(String(b.date)));
 $('view').innerHTML=`<div class="card"><h3>Police investigation timeline (Operation Forest & related actions)</h3><div class="small">Derived from master timeline entries linked to investigation/raid/arrest/extradition. Operational records and decision reasons often missing (see PDR006/011).</div></div><table><thead><tr><th>Date</th><th>Event</th><th>Type</th><th>Status</th><th>Sources</th></tr></thead><tbody id="tb"></tbody></table>`;
 $('tb').innerHTML=ev.map(e=>`<tr data-id="${esc(e.event_id)}"><td>${esc(e.date)}</td><td>${esc(e.title)}</td><td>${esc(e.event_type)}</td><td>${esc(e.status_basis)}</td><td>${srcTags(e.source_ids)}</td></tr>`).join('')||'<tr><td colspan="5">No matching events found.</td></tr>';
 $('tb').querySelectorAll('tr[data-id]').forEach(tr=>tr.onclick=()=>detail(tr.dataset.id, ev.find(x=>x.event_id===tr.dataset.id))); bindEvidenceClicks($('tb'));
}

function networkView(){ const g=S.d.vigraph, nodes=(g&&g.nodes)||[], edges=(g&&g.edges)||[];
 if(!nodes.length){ $('view').innerHTML='<div class="card">Network data not loaded.</div>'; return; }
 const W=1100,H=560,cx=W/2,cy=H/2,r=230,pos={}; nodes.forEach((n,i)=>{const a=(i/nodes.length)*Math.PI*2; pos[n.entity_id]={x:cx+r*Math.cos(a),y:cy+r*Math.sin(a)};});
 const color=n=>n.visual_category==='individual'?cssVar('--witness'):n.visual_category==='organisation'?cssVar('--org'):cssVar('--unverified');
 $('view').innerHTML=`<div class="card"><h3>Institutional/network graph</h3><div class="small">Edges represent recorded relationships from workspace registers; click node/edge for evidence fields. Not an assertion of misconduct.</div></div>
 <svg viewBox="0 0 ${W} ${H}">${edges.map(e=>{const a=pos[e.source],b=pos[e.target];return a&&b?`<line x1="${a.x}" y1="${a.y}" x2="${b.x}" y2="${b.y}" stroke="#334155"><title>${esc(e.edge_id+' '+e.relationship_type+' | '+(e.source_ids||[]).join(','))}</title></line>`:''}).join('')}${nodes.map(n=>{const p=pos[n.entity_id];return `<g class="node" data-id="${n.entity_id}"><circle cx="${p.x}" cy="${p.y}" r="8" fill="${color(n)}"></circle><text x="${p.x+10}" y="${p.y+4}" font-size="10" fill="#cbd5e1">${esc(n.entity_id)}</text><title>${esc(n.entity_id+' '+n.name)}</title></g>`}).join('')}</svg>
 <div class="card"><h3>Relationships (evidence-linked)</h3><table><thead><tr><th>ID</th><th>From</th><th>To</th><th>Type</th><th>Status</th><th>Sources</th></tr></thead><tbody id="rt"></tbody></table></div>`;
 $('rt').innerHTML=edges.map(e=>`<tr data-id="${esc(e.edge_id)}"><td>${esc(e.edge_id)}</td><td>${esc(e.source)}</td><td>${esc(e.target)}</td><td>${esc(e.relationship_type)}</td><td>${esc(e.status_basis||'')}</td><td>${srcTags((e.source_ids||[]).join(';'))}</td></tr>`).join('');
 $('view').querySelectorAll('.node').forEach(g=>g.onclick=()=>{const n=nodes.find(x=>x.entity_id===g.dataset.id); detail(n.entity_id+' '+n.name,{node:n,relationships:edges.filter(e=>e.source===n.entity_id||e.target===n.entity_id)});});
 $('rt').querySelectorAll('tr').forEach(tr=>tr.onclick=()=>detail(tr.dataset.id, edges.find(e=>e.edge_id===tr.dataset.id))); bindEvidenceClicks($('view'));
}

function legalView(){ const lp=S.d.criminal||[], stages=((S.d.vitl&&S.d.vitl.events)||[]).filter(e=>e.kind==='legal_stage'||e.event_type==='prosecution_stage'||String(e.event_id||'').startsWith('LP'));
 $('view').innerHTML=`<div class="card"><h3>Legal proceedings explorer</h3><div class="small">Shows proceedings register and decomposed stages (where available). Missing stages/documents explicitly indicated in records.</div></div>
 <h3>Proceedings register</h3><table><thead><tr><th>ID</th><th>Subject</th><th>Type</th><th>Date</th><th>Verification</th><th>Sources</th></tr></thead><tbody id="p"></tbody></table>
 <h3>Stages (visual/timeline records)</h3><table><thead><tr><th>Stage/Event</th><th>LP</th><th>Stage</th><th>Date</th><th>Verification</th></tr></thead><tbody id="s"></tbody></table>`;
 $('p').innerHTML=lp.map(r=>`<tr data-id="${esc(r.record_id)}"><td>${esc(r.record_id)}</td><td>${esc(r.subject)}</td><td>${esc(r.event_type)}</td><td>${esc(r.date)}</td><td><span class="tag">${esc(r.verification_status)}</span></td><td>${srcTags(r.source_ids)}</td></tr>`).join('');
 $('s').innerHTML=stages.map(r=>`<tr data-id="${esc(r.event_id)}"><td>${esc(r.event_id)} ${esc(r.title||'')}</td><td>${esc(r.legal_proceeding_id||'')}</td><td>${esc(r.stage||r.event_type||'')}</td><td>${esc(r.date)}</td><td><span class="tag">${esc(r.verification_status||r.status_basis||'')}</span></td></tr>`).join('')||'<tr><td colspan="5">No stage records loaded.</td></tr>';
 $('p').querySelectorAll('tr').forEach(tr=>tr.onclick=()=>detail(tr.dataset.id, lp.find(x=>x.record_id===tr.dataset.id)));
 $('s').querySelectorAll('tr').forEach(tr=>tr.onclick=()=>detail(tr.dataset.id, stages.find(x=>x.event_id===tr.dataset.id))); bindEvidenceClicks($('view'));
}

function mapView(){ const geo=(S.d.geo&&S.d.geo.locations)||[]; // fallback: locations csv not in master copy? try parse if loaded
 $('view').innerHTML=`<div class="card"><h3>Geographic map of relevant historical locations</h3><div class="small">Evidence-linked locations with verification class/status. No speculative private property markers or invented coordinates.</div></div><div class="grid" id="g"></div>`;
 $('g').innerHTML=geo.length?geo.map(l=>`<div class="card loc" data-id="${esc(l.location_id)}"><h3>${esc(l.location_id)} — ${esc(l.name)}</h3><div><span class="tag">${esc(l.location_class||'')}</span> <span class="tag">${esc(l.location_type||'')}</span></div><div class="small">${esc(l.address_or_area||'')}</div><div class="small">Verification: ${esc(l.precision_note||l.verification_status||'')}</div><div class="small">Sources: ${srcTags(l.source_ids||'')}</div></div>`).join(''):'<div class="card">No geographic data loaded.</div>';
 $('g').querySelectorAll('.loc').forEach(c=>c.onclick=()=>detail(c.dataset.id, geo.find(x=>x.location_id===c.dataset.id))); bindEvidenceClicks($('g'));
}

function provenanceView(){ const items=(S.d.viprov&&S.d.viprov.items)|| (S.d.claims||[]).map(c=>({...c, trace:`Claim→Evidence→Source→${c.page_or_section||'page/ref'}→Entities/Events`} ));
 $('view').innerHTML=`<div class="card"><div class="row"><input id="q" placeholder="Search provenance/claims" style="min-width:320px"/></div><div class="small">Chain: claim → evidence/document → source → page/section → linked entities/events (where recorded).</div></div><div id="list"></div>`;
 const draw=()=>{const q=($('q').value||'').toLowerCase(); const rows=items.filter(x=>JSON.stringify(x).toLowerCase().includes(q));
  $('list').innerHTML=rows.map(x=>`<div class="card item" data-id="${esc(x.claim_id||x.evidence_id)}"><h3>${esc(x.claim_id||'Item')} — ${esc(x.source_id||'')}</h3><div>${esc(x.claim||x.title_or_claim||'')}</div><div class="small">Page/section: ${esc(x.page_or_section||'')} | Class: ${esc(x.claim_classification||x.evidence_classification||'')} | Confidence: ${esc(x.confidence||'')}</div><div class="small">${esc(x.supporting_passage||'')}</div><div class="small">Trace: ${esc(x.trace||'')}</div><div class="small">Sources: ${srcTags(x.source_id||x.source_or_doc_ids)}</div></div>`).join('');
  $('list').querySelectorAll('.item').forEach(c=>c.onclick=()=>detail(c.dataset.id, rows.find(x=>(x.claim_id||x.evidence_id)===c.dataset.id))); bindEvidenceClicks($('list')); };
 $('q').oninput=draw; draw();
}

function contradictionsView(){ const md=S.d.contr||''; const rows=md.split('\n').filter(l=>l.startsWith('| C')).map(l=>{const p=l.split('|').map(x=>x.trim()).filter((x,i,a)=>!(i===0||i===a.length-1)); return {id:p[0],topic:p[1],a:p[2],b:p[3],sources:p[4],assessment:p[5],status:p[6]};}).filter(x=>x.id&&x.id.startsWith('C'));
 $('view').innerHTML=`<div class="card"><h3>Contradiction & uncertainty tracker</h3><div class="small">Contradictions are preserved, not resolved without evidence. Status may be open or partially addressed.</div></div>
 <table><thead><tr><th>ID</th><th>Topic</th><th>Status</th><th>Sources</th></tr></thead><tbody id="tb"></tbody></table><div class="card"><h3>Full log</h3><pre>${esc(md)}</pre></div>`;
 $('tb').innerHTML=rows.map(r=>`<tr data-id="${esc(r.id)}"><td>${esc(r.id)}</td><td>${esc(r.topic)}</td><td><span class="tag">${esc(r.status)}</span></td><td>${srcTags(r.sources)}</td></tr>`).join('');
 $('tb').querySelectorAll('tr').forEach(tr=>tr.onclick=()=>detail(tr.dataset.id, rows.find(x=>x.id===tr.dataset.id))); bindEvidenceClicks($('view'));
}

function queueView(){ const q=S.d.queue||{items:[]}, leads=S.d.leads||[], pdr=S.d.pdr||[], eg=S.d.eg||[];
 const items=q.items||[];
 $('view').innerHTML=`<div class="card"><h3>Outstanding records & research queue</h3><div class="small">Includes PDRs, evidence gaps, and lead queue (human-review gate; no inferred relationship promoted without evidence).</div></div>
 <h3>Master research queue (${items.length})</h3><table><thead><tr><th>ID</th><th>Type</th><th>Priority</th><th>Subject</th><th>Status</th><th>Next/search</th></tr></thead><tbody id="rq"></tbody></table>
 <h3>PDRs (${pdr.length})</h3><table><thead><tr><th>PDR</th><th>Subject</th><th>Record</th><th>Status</th><th>Why</th></tr></thead><tbody id="p"></tbody></table>
 <h3>Lead discovery queue (${leads.length})</h3><table><thead><tr><th>Lead</th><th>Type</th><th>Candidate</th><th>Priority</th><th>Review</th></tr></thead><tbody id="l"></tbody></table>`;
 $('rq').innerHTML=items.map(x=>`<tr data-k="rq" data-id="${esc(x.queue_id)}"><td>${esc(x.queue_id)}</td><td>${esc(x.type)}</td><td>${esc(x.priority)}</td><td>${esc(x.subject)}</td><td>${esc(x.status)}</td><td>${esc(x.recommended_search_strategy||'')}</td></tr>`).join('');
 $('p').innerHTML=pdr.map(x=>`<tr data-k="pdr" data-id="${esc(x.request_id)}"><td>${esc(x.request_id)}</td><td>${esc(x.subject)}</td><td>${esc(x.record_type_needed)}</td><td>${esc(x.status)}</td><td>${esc(x.why_it_matters)}</td></tr>`).join('');
 $('l').innerHTML=leads.map(x=>`<tr data-k="lead" data-id="${esc(x.lead_id)}"><td>${esc(x.lead_id)}</td><td>${esc(x.candidate_type)}</td><td>${esc(x.candidate_name)}</td><td>${esc(x.priority)}</td><td>${esc(x.review_status)}</td></tr>`).join('');
 $('rq').querySelectorAll('tr').forEach(tr=>tr.onclick=()=>detail(tr.dataset.id, items.find(x=>x.queue_id===tr.dataset.id)));
 $('p').querySelectorAll('tr').forEach(tr=>tr.onclick=()=>detail(tr.dataset.id, pdr.find(x=>x.request_id===tr.dataset.id)));
 $('l').querySelectorAll('tr').forEach(tr=>tr.onclick=()=>detail(tr.dataset.id, leads.find(x=>x.lead_id===tr.dataset.id)));
}

function phase5View(){ const files=[['phase5_source_integrity.csv','Source integrity'],['phase5_criminal_proceedings.csv','Criminal proceedings (Phase 5)'],['phase5_legal_outcome_crossref.csv','Legal outcome crossref'],['phase5_survivor_testimony_index.csv','Survivor testimony index'],['phase5_institutional_interactions.csv','Institutional interactions'],['phase5_institutional_decision_timeline.csv','Institutional decision timeline'],['phase5_property_records.csv','Property records'],['phase5_financial_relationships.csv','Financial relationships'],['phase5_estate_analysis.csv','Estate analysis (S017)'],['phase5_network_claims.csv','Network claims'],['phase5_archival_search_log.csv','Archival search log'],['phase5_reconciled_timeline.json','Reconciled timeline'],['phase5_entity_reconciliation.csv','Entity reconciliation'],['phase5_relationship_reconciliation.csv','Relationship reconciliation'],['phase5_research_gap_rankings.csv','Research gap rankings'],['phase5_source_dependencies.json','Source dependencies'],['phase5_network_graph.json','Network graph']]; 
 const rows=files.map(([f,l])=>`<tr><td>${esc(l)}</td><td><code>${esc(f)}</code></td><td>${S.d['p5_'+f.replace(/[^a-z0-9]/gi,'_')]?'loaded':(f.endsWith('.csv')||f.endsWith('.json')?'see reports/datasets':'n/a')}</td></tr>`).join('');
 $('view').innerHTML=`<div class="card"><h3>Phase 5 — Independent verification, accountability & reconstruction</h3><div class="small">Additive Phase 5 datasets/reports produced 2026-11-15 (desk audit; no new primary records). Key: source integrity/dependency audit, criminal/prosecutorial reconstruction, survivor/institutional/financial/estate analysis (S017 pending visual verification), network claims audit, Operation Forest/archival logs, reconciled timeline, entity/relationship reconciliation, ranked gaps, QA, and journalist package. See root PHASE5_* reports and journalist_package/.</div></div><div class="card warn"><b>Limits:</b> S017 transcribed fields pending visual scan verification; AU primary criminal/welfare/disciplinary/Operation Forest records not obtained; reported outcomes ≠ established convictions; no inference of corruption/concealment without evidence.</div><table><thead><tr><th>Dataset/report artifact</th><th>File</th><th>Note</th></tr></thead><tbody>${rows}</tbody></table><div class="card"><h3>Key Phase 5 outputs</h3><ul class="small"><li>PHASE5_BASELINE_AUDIT.md, PHASE5_SOURCE_INTEGRITY_AUDIT.md, PHASE5_CRIMINAL_ACCOUNTABILITY_RECONSTRUCTION.md</li><li>PHASE5_SURVIVOR_EVIDENCE_ANALYSIS.md, PHASE5_INSTITUTIONAL_ACCOUNTABILITY.md, PHASE5_FINANCIAL_AND_PROPERTY_RECONSTRUCTION.md</li><li>PHASE5_NETWORK_CONNECTIONS_AUDIT.md, PHASE5_OPERATION_FOREST_RECONSTRUCTION.md, PHASE5_ARCHIVAL_DISCOVERY_REPORT.md</li><li>PHASE5_MASTER_HISTORICAL_CHRONOLOGY.md, PHASE5_PRIORITY_RESEARCH_GAPS.md, PHASE5_QA_REPORT.md, PHASE5_COMPLETION_REPORT.md</li><li>journalist_package/ (executive briefing, evidence index, chronology, legal summary, unresolved questions, source limitations, privacy)</li></ul></div>`; }

function render(){
 const mapFn={stats,timeline:timelineView,criminal:criminalView,explorer:explorerView,testimony:testimonyView,matrix:matrixView,police:policeView,network:networkView,legal:legalView,map:mapView,provenance:provenanceView,contradictions:contradictionsView,queue:queueView,phase5:phase5View}[S.m]||stats;
 mapFn();
}
(async()=>{ try{ await load(); legend(); tabs(); render(); } catch(e){ $('view').innerHTML=`<div class="card">Failed to load data. Serve this folder over HTTP (e.g. <code>python -m http.server 8000</code>).<pre>${esc(e.stack||e)}</pre></div>`; } })();
