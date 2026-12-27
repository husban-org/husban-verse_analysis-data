/** Read-only dataset adapter. Serve files with HTTP or copy them into the host app's static assets. */
export function createTadabburClient(baseURL, {fetchImpl=globalThis.fetch, allowDrafts=false}={}) {
  const base=String(baseURL).replace(/\/$/,'');
  const cache=new Map();
  const load=path=>{if(!cache.has(path))cache.set(path,(async()=>{const r=await fetchImpl(`${base}/${path}`);if(!r.ok)throw Error(`Dataset ${path}: ${r.status}`);return r.json();})().catch(e=>{cache.delete(path);throw e;}));return cache.get(path);};
  const parse=ref=>{if(!/^[1-9]\d{0,2}:[1-9]\d{0,2}$/.test(ref))throw Error('Invalid canonical ayah ID');return ref.split(':').map(Number);};
  const allowed=r=>allowDrafts||r.status==='approved';
  return {
    manifest:()=>load('manifest.json'),
    async getAyah(ref){const [s]=parse(ref);const m=await load('manifest.json');const entry=m.surahs.find(x=>x.id===s);if(!entry)return null;const d=await load(entry.path);return d.ayahs.find(x=>x.id===ref&&allowed(x))||null;},
    async getResearch(id){if(!/^[a-z0-9-]+$/.test(id))throw Error('Invalid research ID');const i=await load('data/index/research.json');if(!Object.hasOwn(i,id))return null;const r=await load(i[id].path);return allowed(r)?r:null;},
    async related(ref){parse(ref);const i=await load('data/index/by-ayah.json');const x=i[ref]||{ayah_links:[],research_ids:[]};if(allowDrafts)return x;const result={ayah_links:[],research_ids:[]};for(const edge of x.ayah_links){if(await this.getAyah(edge.ayah))result.ayah_links.push(edge);}for(const id of x.research_ids){if(await this.getResearch(id))result.research_ids.push(id);}return result;},
    async researchSummaries(ref){const [x,i]=await Promise.all([this.related(ref),load('data/index/research.json')]);return x.research_ids.filter(id=>Object.hasOwn(i,id)).map(id=>({id,...i[id]}));},
    clearCache(){cache.clear();}
  };
}
/** Resolve the displayed Arabic in the host database by canonical verse ID + 1-based inclusive word positions. */
export function resolveEvidence(evidence, canonicalWords){const words=canonicalWords(evidence.ref);if(!Array.isArray(words)||evidence.word_start<1||evidence.word_end>words.length||evidence.word_end<evidence.word_start)throw Error('Invalid evidence span');return words.slice(evidence.word_start-1,evidence.word_end).join(' ');}

/** Plain-text inline references; no HTML interpretation of editorial content. */
export function appendAyahText(node,text,refs=[],{counts={},onNavigate=null,appendMissing=true,readerBase='https://husban.org/#/quran/'}={}){
 const ascii=s=>String(s).replace(/[০-৯]/g,d=>'০১২৩৪৫৬৭৮৯'.indexOf(d)).replace(/[٠-٩]/g,d=>'٠١٢٣٤٥٦٧٨٩'.indexOf(d));
 const bn=s=>String(s).replace(/[0-9]/g,d=>'০১২৩৪৫৬৭৮৯'[+d]);
 const valid=(s,a)=>Number.isInteger(s)&&Number.isInteger(a)&&s>=1&&s<=114&&a>=1&&a<=(counts[s]??286);
 const used=new Set();
 const anchor=(label,s,a,end=a)=>{const r=`${s}:${a}`,link=document.createElement('a');link.className='ayah-inline';link.textContent=label;link.href=readerBase+s+'/'+a;link.title=end!==a?`আয়াত ${bn(s+':'+a+'–'+end)} — প্রথম আয়াত খুলুন`:`আয়াত ${bn(r)} খুলুন`;if(onNavigate)link.addEventListener('click',e=>{if(e.button!==0||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;e.preventDefault();onNavigate(r);});return link;};
 const re=/(?<![0-9০-৯٠-٩:])([0-9০-৯٠-٩]{1,3}):([0-9০-৯٠-٩]{1,3})(?:[–—-]([0-9০-৯٠-٩]{1,3}))?(?![0-9০-৯٠-٩:])/gu;
 text=String(text??'');let last=0;
 for(const m of text.matchAll(re)){const s=+ascii(m[1]),a=+ascii(m[2]),end=m[3]?+ascii(m[3]):a;if(!valid(s,a)||!valid(s,end)||end<a)continue;node.append(document.createTextNode(text.slice(last,m.index)),anchor(m[0],s,a,end));for(let i=a;i<=end;i++)used.add(`${s}:${i}`);last=m.index+m[0].length;}
 node.append(document.createTextNode(text.slice(last)));
 if(appendMissing){const missing=[...new Set(refs)].filter(r=>!used.has(r)&&/^\d+:\d+$/.test(r)).map(r=>r.split(':').map(Number)).filter(([s,a])=>valid(s,a));if(missing.length){node.append(document.createTextNode(' ('));missing.forEach(([s,a],i)=>{if(i)node.append(document.createTextNode(', '));node.append(anchor(bn(`${s}:${a}`),s,a));});node.append(document.createTextNode(')'));}}
 return node;
}
