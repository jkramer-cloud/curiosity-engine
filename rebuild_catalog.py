from pathlib import Path
import json,re,hashlib,sys
root=Path(__file__).resolve().parent
files=sorted((root/'data/batches').glob('*.json'))
articles=[a for f in files for a in json.loads(f.read_text(encoding='utf-8'))]
assert 0<len(articles)<=1000, 'Article cap exceeded or empty'
assert len({a['id'] for a in articles})==len(articles), 'Duplicate ID'
assert len({re.sub(r"[^a-z0-9]+","",a['title'].casefold()) for a in articles})==len(articles), 'Duplicate title'
assert len({" ".join(" ".join(a['paragraphs']).casefold().split()) for a in articles})==len(articles), 'Duplicate body'
for a in articles:
 assert re.fullmatch(r'[A-Za-z0-9_-]+',a['id']), 'Invalid ID'
 assert len(a['paragraphs'])==2 and a['source_evidence'] and a['image']['alt'] and a['ad_teaser']
 assert all(x['url'].startswith('https://') for x in a['source_evidence']), 'Non-HTTPS source'
 for key in ('hero','thumbnail'):
  f=(root/a['image'][key]).resolve(); assert f.is_relative_to(root/'assets') and f.is_file() and f.read_bytes()[:4]==b'RIFF' and f.read_bytes()[8:12]==b'WEBP', 'Missing or invalid artwork'
 assert a['editorial_status'] in ('teacher_review_pending','draft_unapproved','approved')
founders=[a for a in articles if a.get('release_round',0)<=5]
assert len(founders)==60, 'Founders IDs/rounds must be retained'
(root/'data/catalog.json').write_text(json.dumps(articles,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
(root/'data/catalog.js').write_text('const CUR_DRAFTS = '+json.dumps(articles,ensure_ascii=False).replace('</','<\\/')+';\nconst CUR_ASSETS = null;\n',encoding='utf-8')
manifest={'article_cap':1000,'founders_count':60,'article_count':len(articles),'approved_count':sum(a['editorial_status']=='approved' for a in articles),'status':'editorial_review_build','batches':[str(f.relative_to(root)) for f in files],'asset_count':len(list((root/'assets').rglob('*.webp')))}
manifest['files']={str(f.relative_to(root)):hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(root.rglob('*')) if f.is_file() and f!=root/'data/manifest.json'}
(root/'data/manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
print(f'{len(articles)} records; {manifest["approved_count"]} editorially approved. No publishing performed.')
