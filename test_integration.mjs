import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {createTadabburClient,resolveEvidence} from './integration.mjs';
const root=path.dirname(fileURLToPath(import.meta.url));
const fetchImpl=async url=>{try{return {ok:true,json:async()=>JSON.parse(await fs.readFile(path.join(root,url.replace(/^test:\/\/dataset\//,'')),'utf8'))}}catch{return {ok:false,status:404}}};
const draft=createTadabburClient('test://dataset',{fetchImpl,allowDrafts:true}); // test URL builder yields test://path
const prod=createTadabburClient('test://dataset',{fetchImpl});
assert.equal((await draft.manifest()).counts.research_records,43);
const a=await draft.getAyah('1:5');assert.equal(a.id,'1:5');assert.equal(a.modules.length,8);assert.equal(a.research_ids.length,6);
assert.equal(await prod.getAyah('1:5'),null);assert.equal(await prod.getResearch('fatihah-04-r01'),null);assert.deepEqual(await prod.related('4:69'),{ayah_links:[],research_ids:[]});
const study=await draft.getResearch('fatihah-04-r01');assert.ok(study.sections.length>8);assert.ok(study.refs.includes('2:282'));
const related=await draft.researchSummaries('4:69');assert.ok(related.some(x=>x.id==='fatihah-07-r02'));assert.ok(related.every(x=>x.question_bn));
assert.equal(await draft.getAyah('2:2'),null);assert.equal(await draft.getResearch('unknown'),null);
await assert.rejects(()=>draft.getResearch('../bad'));await assert.rejects(()=>draft.getAyah('1:x'));
assert.equal(resolveEvidence({ref:'1:5',word_start:1,word_end:2},()=>a.words.map(x=>x.arabic)),a.words.slice(0,2).map(x=>x.arabic).join(' '));
console.log('PASS: JS adapter reads verse, expanded research, reverse lookup, default draft gate, invalid IDs and canonical evidence resolution.');
