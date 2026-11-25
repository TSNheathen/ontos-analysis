#!/usr/bin/env node
import {readFileSync} from 'node:fs';
const path=new URL('../audit-specs/2026-11-privacy-tenant-controls/specification.json',import.meta.url);
const data=JSON.parse(readFileSync(path,'utf8'));
function assert(condition,message){if(!condition)throw new Error(message);}
const expected=['CTRL-01','ARCH-01',...Array.from({length:5},(_,i)=>'CORE-0'+(i+1)),...Array.from({length:6},(_,i)=>'PRIV-0'+(i+1)),...Array.from({length:6},(_,i)=>'INT-0'+(i+1)),'BUS-01',...Array.from({length:4},(_,i)=>'DOWN-0'+(i+1)),'CTRL-02'];
const by=new Map(data.features.map(f=>[f.key,f]));
assert(data.features.length===25&&by.size===25,'Expected 25 unique features');
assert(expected.every(k=>by.has(k)),'Unexpected feature keys');
assert(data.metadata.working_repository==='TechsioCZ/ontos-analysis','Wrong working repository');
assert(data.metadata.source_repository==='TechsioCZ/ontos','Wrong source repository');
assert(data.metadata.execution_status==='NOT_STARTED'&&data.metadata.actual_run_id===null,'Preparation must not claim execution');
const ids=new Set(),issues=new Set();
let tasks=0,cases=0;
for(const f of data.features){
 assert(Number.isSafeInteger(f.issue_number)&&Number.isSafeInteger(f.issue_id),'Missing real GitHub issue identity: '+f.key);
 assert(!issues.has(f.issue_number),'Duplicate GitHub issue');issues.add(f.issue_number);
 assert(f.issue_url==='https://github.com/TechsioCZ/ontos-analysis/issues/'+f.issue_number,'Incorrect issue URL');
 assert(f.body.includes('ontos-privacy-tenant-controls:2026-11:'+f.key),'Missing issue marker');
 assert(f.body.includes('TechsioCZ/ontos-analysis')&&f.body.includes('TechsioCZ/ontos'),'Missing repository routing');
 assert(f.body.includes('ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/'+f.key+'/'),'Wrong output root '+f.key);
 assert(f.body.includes('https://github.com/TechsioCZ/ontos-analysis/issues/12'),'Missing umbrella');
 assert(/microvertical/i.test(f.body),'Missing owner boundary');
 assert(f.leaf_tasks.length>=6&&f.cases.length>=6,'Insufficient leaf/case detail '+f.key);
 for(const [kind,items] of [['T',f.leaf_tasks],['C',f.cases]]){
  for(const item of items){
   assert(new RegExp('^'+f.key+'-'+kind+'[0-9]{2}$').test(item.id),'Bad ID '+item.id);
   assert(!ids.has(item.id),'Duplicate ID '+item.id);ids.add(item.id);
   assert(f.body.includes(item.id),'ID absent from full body '+item.id);
   assert(item.title&&((item.detail||item.body)||(item.given&&item.when&&item.then)),'Incomplete leaf/case '+item.id);
   if(kind==='C')assert(item.status==='NOT_RUN','Case claims unexpected execution '+item.id);
  }
 }
 for(const dep of f.depends_on_keys)assert(by.has(dep),'Missing dependency '+dep);
 tasks+=f.leaf_tasks.length;cases+=f.cases.length;
}
const visiting=new Set(),done=new Set();
function visit(key){assert(!visiting.has(key),'Dependency cycle at '+key);if(done.has(key))return;visiting.add(key);for(const dep of by.get(key).depends_on_keys)visit(dep);visiting.delete(key);done.add(key);}
expected.forEach(visit);
assert(by.get('CTRL-01').depends_on_keys.length===0,'Preflight has a prerequisite');
assert(by.get('CTRL-02').depends_on_keys.length===24,'Final consolidation must cover 24 upstream tasks');
const html=readFileSync(new URL('../audit-specs/2026-11-privacy-tenant-controls/report/show-me-privacy-tenant-controls.html',import.meta.url),'utf8');
assert((html.match(/<details class="feature"/g)||[]).length===25,'HTML feature count mismatch');
assert((html.match(/<script>/g)||[]).length===1,'Unexpected executable script');
assert(!/<script[^>]+src=|<link[^>]+stylesheet|<img[^>]+src=/i.test(html),'Unexpected network assets');
for(const key of expected)assert(html.includes('id="feature-'+key.toLowerCase()+'"'),'Missing HTML anchor '+key);
for(const id of ids)assert(html.includes(id),'Missing full detail in HTML '+id);
const summary={scope:'PREPARATION_SPEC_VALIDATION_ONLY',features:25,leaf_tasks:tasks,acceptance_cases:cases,unique_leaf_case_ids:ids.size,acyclic_dependencies:true,real_issue_identities:true,full_html_details:true,product_tests:'NOT_RUN'};
process.stdout.write(JSON.stringify(summary,null,2)+'\n');
