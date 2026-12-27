#!/usr/bin/env python3
"""Structural integrity checks; optional full local Husban source verification."""
import json, pathlib, sys, re
P=pathlib.Path(__file__).resolve().parent
read=lambda p: json.loads((P/p).read_text(encoding='utf-8'))
m=read('manifest.json'); counts=read('data/index/canonical-counts.json'); idx=read('data/index/research.json'); reverse=read('data/index/by-ayah.json'); spans=read('data/evidence/selected-spans.json');
assert len(counts)==114 and sum(counts.values())==6236
valid=lambda r: bool(re.fullmatch(r'[1-9][0-9]{0,2}:[1-9][0-9]{0,2}',r)) and r.split(':')[0] in counts and int(r.split(':')[1])<=counts[r.split(':')[0]]
records={}
for s in m['surahs']:
 d=read(s['path']); assert len(d['ayahs'])==s['ayah_count']
 for a in d['ayahs']:
  assert valid(a['id']) and a['id']==f"{a['surah']}:{a['ayah']}" and a['id'] not in records
  assert a['arabic']==' '.join(w['arabic'] for w in a['words'])
  assert [w['index'] for w in a['words']]==list(range(1,len(a['words'])+1))
  assert [x['id'] for x in a['modules']]==[f'M{i:02}' for i in range(1,9)]
  assert a['status']=='editorial_draft' and a['translation_id']=='if'
  assert a['research_ids']==a['modules'][7]['research_ids']
  records[a['id']]=a
  for module in a['modules']:
   for b in module['blocks']:
    assert b['body_bn'] and all(valid(r) for r in b['refs'])
    for r in b['refs']:assert any(x['ayah']==a['id'] and x['module']==module['id'] for x in reverse[r]['ayah_links'])
    for e in b['evidence_refs']:assert e['ref'] in b['refs'] and e['arabic']==spans[e['ref']]['arabic'] and e['word_start']==spans[e['ref']]['word_start'] and e['word_end']==spans[e['ref']]['word_end']
assert set(records)=={f'1:{i}' for i in range(1,8)}
assert len(idx)==sum(len(a['research_ids']) for a in records.values())
for id,meta in idx.items():
 r=read(meta['path']); assert r['id']==id and r['status']=='editorial_draft' and r['display']['collapsed_by_default']
 assert id in records[r['anchor_ayah']]['research_ids'];assert r['question_bn']==meta['question_bn'];assert r['refs']==meta['refs']
 assert len(r['sections'])>=3 and all(s['body_bn'].strip() for s in r['sections'])
 assert all(valid(c) for c in r['related_ayahs'])
 for c in r['related_ayahs']:assert id in reverse[c]['research_ids']
 for s in r['sections']: assert set(s['refs'])<=set(r['refs'])
 for e in r['evidence_refs']:assert e['ref'] in r['related_ayahs'] and e['arabic']==spans[e['ref']]['arabic'] and e['word_start']==spans[e['ref']]['word_start'] and e['word_end']==spans[e['ref']]['word_end']
for ref,entry in reverse.items():
 assert valid(ref) and len(set(entry['research_ids']))==len(entry['research_ids'])
 for edge in entry['ayah_links']:assert edge['ayah'] in records and edge['module'] in [x['id'] for x in records[edge['ayah']]['modules']]
 for id in entry['research_ids']:assert ref in read(idx[id]['path'])['related_ayahs']
for ref,e in spans.items(): assert valid(ref) and len(e['arabic'].split())==e['word_end']-e['word_start']+1
assert m['counts']['ayahs']==len(records) and m['counts']['research_records']==len(idx) and m['counts']['reverse_index_ayahs']==len(reverse)
print(f'PASS: {len(records)} ayahs, 56 module slots, {len(idx)} complete research records, {len(reverse)} reverse-index keys, {len(spans)} evidence spans; 6236 canonical reference bounds.')
if len(sys.argv)>1:
 base=pathlib.Path(sys.argv[1])/m['source']['base_path']; cache={}
 def source(s):
  if s not in cache:cache[s]=json.loads((base/f'{s}.json').read_text())
  return cache[s]
 for ref,a in records.items():
  s,n=map(int,ref.split(':')); raw=source(s)['w'][n-1]; assert raw[::2]==[w['arabic'] for w in a['words']];assert raw[1::2]==[w['gloss_bn'] for w in a['words']];assert json.loads((base/f'if{s}.json').read_text())[n-1]==a['translation_bn']
 for ref,e in spans.items():
  s,n=map(int,ref.split(':')); w=source(s)['w'][n-1][::2];assert ' '.join(w[e['word_start']-1:e['word_end']])==e['arabic'],ref
 for ref in reverse:
  s,n=map(int,ref.split(':'));assert n<=len(source(s)['w'])
 print('PASS: local Husban primary text, translations, selected spans and all reverse-index references.')
else:print('NOTE: full local repository source comparison not run. Structural validation only; editorial review still required.')
