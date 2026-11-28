#!/usr/bin/env python3
"""Local editor tools; never auto-push. Review source rights and definitions first."""
import argparse,csv,html,io,json,re,sqlite3,tempfile,unicodedata,uuid,zipfile
from pathlib import Path

def norm(s): return ' '.join(unicodedata.normalize('NFKC',str(s)).strip().lower().split())
def clean(s):return html.unescape(re.sub('<[^>]*>','',re.sub(r'<br\s*/?\s*>','\n',s,flags=re.I)))
def convert_anki(src,out):
 with zipfile.ZipFile(src) as z:
  names=z.namelist();name=next((n for n in ('collection.anki21','collection.anki2') if n in names),None)
  if not name:raise ValueError('Format Anki ini tidak didukung. Ekspor Notes in Plain Text (.txt).')
  if z.getinfo(name).file_size>100*1024*1024:raise ValueError('Collection terlalu besar.')
  with tempfile.TemporaryDirectory() as tmp:
   path=Path(tmp)/'collection.sqlite';path.write_bytes(z.read(name))
   if not path.read_bytes()[:16]==b'SQLite format 3\0':raise ValueError('Collection terkompresi/format baru: gunakan ekspor TXT.')
   with sqlite3.connect(path.as_uri()+'?mode=ro',uri=True) as db:notes=db.execute('SELECT flds FROM notes').fetchall()
 rows=[]
 for (flds,) in notes:
  parts=flds.split('\x1f')
  if len(parts)<2:continue
  back=clean(parts[1]).split('\n');word=clean(parts[0]).strip();meaning=back[0].strip()
  if word and meaning:rows.append({'word':word,'meaning_id':meaning,'definition_en':back[1] if len(back)>1 else '', 'example_en':back[2] if len(back)>2 else '', 'source':clean(parts[2]) if len(parts)>2 else ''})
 out.write_text(json.dumps(rows,ensure_ascii=False,indent=2));print(f'{len(rows)} kandidat, periksa pemetaan front/back dan hak publikasi: {out}')

def master(index,candidate,apply):
 raw=index.read_text();m=re.search(r'<script[^>]*id=["\']seed["\'][^>]*>([\s\S]*?)</script>',raw);seed=json.loads(m[1]);cand=json.loads(candidate.read_text());assert isinstance(cand,list),'Gunakan kandidat JSON array hasil aplikasi';assert len(cand)<=10000
 ver=int(re.search(r'const MASTER_VERSION=(\d+);',raw)[1])+1
 known={norm(w['word']) for w in seed};added=[];dup=bad=0
 for r in cand:
  if not isinstance(r,dict):bad+=1;continue
  word=str(r.get('word','')).strip();meaning=str(r.get('meaning_id','')).strip();level=str(r.get('cefr','')).upper()
  if not word or not meaning or len(word)>150 or len(meaning)>300 or level and level not in ['A1','A2','B1','B2','C1','C2']:bad+=1;continue
  if norm(word) in known:dup+=1;continue
  known.add(norm(word));w={k:str(r.get(k,'') or '')[:1000] for k in ['word','meaning_id','part_of_speech','category_id','category_en','category_idn','usage_en','definition_en','example_en','example_id','ipa','synonyms','antonyms','source']};w.update(word=word,meaning_id=meaning,id='VN-M-'+uuid.uuid4().hex,part_of_speech=w['part_of_speech'] or 'other',category_id=w['category_id'] or 'general',category_en=w['category_en'] or 'General English',category_idn=w['category_idn'] or 'Bahasa Inggris umum',source=w['source'] or 'Editorial candidate',source_status='provided_unverified',spelling_variants=[str(x)[:150] for x in r.get('spelling_variants',[])][:30] if isinstance(r.get('spelling_variants'),list) else [],cefr=level,introduced_version=ver);added.append(w)
 print(json.dumps({'existing':len(seed),'new':len(added),'duplicates':dup,'invalid':bad,'total':len(seed)+len(added),'applied':bool(apply and added)},indent=2))
 if not apply or not added:return
 # Update seed and revision; original IDs are never rewritten. Update cache version in same checkout.
 new=json.dumps(seed+added,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c');raw=raw[:m.start(1)]+new+raw[m.end(1):];raw=re.sub(r'const MASTER_VERSION=\d+;',f'const MASTER_VERSION={ver};',raw,count=1);index.write_text(raw)
 sw=index.parent/'sw.js'
 if sw.exists():sw.write_text(re.sub(r"const CACHE='[^']+';",f"const CACHE='vocabnesia-master-{ver}';",sw.read_text(),count=1))
 # Store new release snapshot separately; do not overwrite the original provenance archive.
 output=index.parent/'data'/'master-releases';output.mkdir(parents=True,exist_ok=True);(output/f'vocabulary-r{ver}.json').write_text(json.dumps(seed+added,ensure_ascii=False,indent=2));print('Review git diff, run QA and commit/push manually. No upload performed.')
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='cmd',required=True);a=sub.add_parser('anki');a.add_argument('input',type=Path);a.add_argument('output',type=Path);m=sub.add_parser('master');m.add_argument('index',type=Path);m.add_argument('candidate',type=Path);m.add_argument('--apply',action='store_true');args=p.parse_args();convert_anki(args.input,args.output) if args.cmd=='anki' else master(args.index,args.candidate,args.apply)
