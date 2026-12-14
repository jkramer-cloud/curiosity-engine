"""Maintenance utility for later catalog regeneration; NOT needed to install this update."""
from pathlib import Path
import json,re,hashlib
root=Path(__file__).resolve().parent
files=sorted((root/'data/batches').glob('*.json'),key=lambda f:(f.name.startswith('practical-'),f.name))
articles=[a for f in files for a in json.loads(f.read_text(encoding='utf-8'))]
assert 0<len(articles)<=1000,'Article cap exceeded or empty'
assert len({a['id'] for a in articles})==len(articles),'Duplicate ID'
assert len({re.sub(r'[^a-z0-9]+','',a['title'].casefold()) for a in articles})==len(articles),'Duplicate title'
assert len({' '.join(' '.join(a['paragraphs']).casefold().split()) for a in articles})==len(articles),'Duplicate body'
def valid_webp(path):
 f=(root/path).resolve()
 if not f.is_relative_to(root/'assets') or not f.is_file():return False
 with f.open('rb') as h:b=h.read(12)
 return b[:4]==b'RIFF' and b[8:12]==b'WEBP'
for a in articles:
 assert re.fullmatch(r'[A-Za-z0-9_-]+',a['id']),'Invalid ID'
 practical=a.get('collection')=='practical-knowledge'
 assert len(a['paragraphs']) in ((2,3) if practical else (2,)) and a['source_evidence'] and a['image']['alt'] and a['ad_teaser']
 assert all(x['url'].startswith('https://') for x in a['source_evidence']),'Non-HTTPS source'
 for key in ('hero','thumbnail'):
  assert valid_webp(a['image'][key]),'Missing or invalid required artwork/fallback: '+a['id']
 if practical:
  im=a['image']; planned=im['planned_path']; assert re.fullmatch(r'assets/article-art/practical-\d{3}-\d{3}/[a-z0-9-]+\.webp',planned)
  # Individual illustrations are optional; fallback images remain in the catalog JSON.
  # The standalone reader tries individual art at display time.
 assert a['editorial_status'] in ('teacher_review_pending','draft_unapproved','approved')
founders=[a for a in articles if a.get('release_round',0)<=5]
assert len(founders)==60,'Founders IDs/rounds must be retained'
raw=json.dumps(articles,ensure_ascii=False).replace('</','<\\/')
runtime=(root/'data/practical-artwork-runtime.js').read_text(encoding='utf-8')
(root/'data/catalog.json').write_text(json.dumps(articles,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
(root/'data/catalog.js').write_text('const CUR_DRAFTS = '+raw+';\nconst CUR_ASSETS = null;\nconst CUR_PK_ARTICLES=CUR_DRAFTS.filter(a=>a.collection==="practical-knowledge");\nconst CUR_PK_LOAD={articles:CUR_DRAFTS,baseCount:CUR_DRAFTS.length-CUR_PK_ARTICLES.length,added:CUR_PK_ARTICLES.length,conflicts:[]};\n'+runtime,encoding='utf-8')
manifest={'article_cap':1000,'founders_count':60,'article_count':len(articles),'approved_count':sum(a['editorial_status']=='approved' for a in articles),'status':'editorial_review_build','batches':[str(f.relative_to(root)) for f in files],'asset_count':len(list((root/'assets').rglob('*.webp'))),'practical_count':sum(a.get('collection')=='practical-knowledge' for a in articles)}
manifest['files']={str(f.relative_to(root)):hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(root.rglob('*')) if f.is_file() and f!=root/'data/manifest.json' and '.git' not in f.relative_to(root).parts}
(root/'data/manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
print(f'{len(articles)} records; {manifest["approved_count"]} editorially approved. No publishing performed.')
