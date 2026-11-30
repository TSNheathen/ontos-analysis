import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
m=json.loads((ROOT/'report/report-model.json').read_text())
routing=json.loads((ROOT/'control/scope-routing.json').read_text())['routes']
expected={r['id'] for r in routing};rows=m['work_items'];got=[r['id'] for r in rows]
errors=[]
if len(got)!=173 or set(got)!=expected or len(set(got))!=173:errors.append('Leaf/case IDs incomplete or duplicated')
if sum(x.rsplit('-',1)[-1].startswith('T') for x in got)!=92 or sum(x.rsplit('-',1)[-1].startswith('C') for x in got)!=81:errors.append('Leaf/case counts mismatch')
questions=[q.get('question_id',q.get('id')) for q in m['questions']]
if set(questions)!={f'D20-Q{x:02}' for x in range(1,14)} or len(questions)!=13:errors.append('Questions incomplete or duplicated')
for r in rows:
 for field in ['result','level','origin','claim_type','disposition','source_sha','evidence']:
  if not r.get(field):errors.append(f'{r["id"]} missing {field}')
 if r.get('result') not in ['PASS','FAIL','BLOCKED','NOT_RUN','NOT_APPLICABLE']:errors.append(f'{r["id"]} invalid result')
 if r.get('origin')=='STATIC_OBSERVATION' and r.get('claim_type')=='EXECUTED_EVIDENCE':errors.append(f'{r["id"]} static promoted to runtime')
for v in m['product_verdicts']:
 if v['demo'].get('closure_blocker') or v['demo'].get('required_for_implementation_closure'):errors.append('Demo gate introduced')
 if v.get('close_recommended') and (v.get('mandatory_gaps') or not v.get('active_acceptance_satisfied')):errors.append(f'Unsupported close #{v["issue"]}')
if len(m['product_verdicts'])!=13:errors.append('13 active issue verdicts required')
for q in m['questions']:
 if q.get('disposition') in [None,'NOT_REVIEWED']:errors.append('Unreviewed question')
if len(m['tasks'])!=11 or any(t['status']!='SEALED' for t in m['tasks']):errors.append('Canonical task seal incomplete')
acids=[a['id'] for a in m['acceptance_matrix']]
if len(acids)!=203 or len(set(acids))!=203:errors.append('AC ID completeness mismatch')
if any(a.get('status')=='TO_MAP' for a in m['acceptance_matrix']):errors.append('Stale unmapped AC state')
if m['review']['publication_disposition']!='ALL_REQUIRED_CORRECTIONS_RESOLVED':errors.append('Unresolved critical review corrections')
if m['final_delta']['result']!='PASS':errors.append('Final source/authority delta unresolved')
text=(ROOT/'report/index.html').read_text()
if '<script src=' in text or 'fetch(' in text or 'cdn.' in text:errors.append('Remote resource/execution in offline report')
out={'result':'FAIL' if errors else 'PASS','errors':errors,'leaf_count':92,'case_count':81,'question_count':len(questions),'active_issue_count':len(m['product_verdicts']),'product_runtime_execution':False,'scope':'Audit artifact structural validation, not product test'}
(ROOT/'control/coverage-validation.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
