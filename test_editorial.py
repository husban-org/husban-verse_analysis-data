#!/usr/bin/env python3
import json, pathlib, re
P=pathlib.Path(__file__).resolve().parent
read=lambda p: json.loads((P/p).read_text(encoding='utf-8'))
manifest=read('manifest.json')
surah=read('data/surahs/001.json')
research_index=read('data/index/research.json')
reverse=read('data/index/by-ayah.json')
counts=read('data/index/canonical-counts.json')
pattern=re.compile(r'(?<!\d)(\d{1,3})\s*[:：]\s*(\d{1,3})(?:\s*[–—-]\s*(\d{1,3}))?(?!\d)')
assert len(surah['ayahs'])==7
assert all(a['status']=='editorial_draft' and a['translation_id']=='if' for a in surah['ayahs'])
assert all(len(a['modules'])==8 for a in surah['ayahs'])
for a in surah['ayahs']:
    for module in a['modules']:
        for block in module['blocks']:
            found=set()
            for m in pattern.finditer(block['body_bn']):
                s,n=int(m.group(1)),int(m.group(2)); end=int(m.group(3) or n)
                assert str(s) in counts and 1<=n<=end<=counts[str(s)]
                found.update(f'{s}:{i}' for i in range(n,end+1))
            assert found <= set(block['refs']), (a['id'],module['id'],block['title_bn'],found-set(block['refs']))
assert len(research_index)==43
assert all(meta['path'] and meta['refs'] for meta in research_index.values())
for rid,meta in research_index.items():
    r=read(meta['path'])
    assert r['id']==rid and r['status']=='editorial_draft'
    assert r['source_policy']=='quran_only' and r['review_required'] is True
    prose=' '.join([r['question_bn']]+[s['body_bn'] for s in r['sections']])
    found=set()
    for m in pattern.finditer(prose):
        s,a=int(m.group(1)),int(m.group(2)); end=int(m.group(3) or a)
        assert str(s) in counts and 1<=a<=end<=counts[str(s)], (rid,m.group(0))
        found.update(f'{s}:{n}' for n in range(a,end+1))
    assert found <= set(r['refs']), (rid,found-set(r['refs']))
    assert all(s['refs'] for s in r['sections'])
assert 'fatihah-03-r04' in reverse['57:27']['research_ids']
assert 'رَأۡفَةٗ وَرَحۡمَةٗ' in read('data/research/001/fatihah-03-r04.json')['sections'][0]['body_bn']
assert 'مَنْصُوب' in surah['ayahs'][5]['modules'][1]['blocks'][1]['body_bn']
assert manifest['status']=='editorial_draft' and manifest['counts']['approved_ayahs']==0
print('PASS editorial audit: 7 draft ayahs, 56 modules, 43 Quran-only draft research records, all cited refs declared and in bounds, 57:27 contextual correction, no approved records.')
