// Standalone reader's actual image path is tried first; on a missing or corrupt image,
// the existing category illustration is used. Data catalog paths remain safe fallbacks.
(() => {
  const artwork = new Map(), failed = new Set();
  const categories = [...new Set(CUR_PK_ARTICLES.map(a=>a.family))];
  const url = p=>new URL(p,document.baseURI).href;
  for(const a of CUR_DRAFTS) {
    if (a.collection !== 'practical-knowledge' || !a.image?.planned_path) continue;
    const im=a.image;
    const primary=im.planned_path;
    if(!/^assets\/article-art\/practical-\d{3}-\d{3}\/[a-z0-9-]+\.webp$/.test(primary))continue;
    const fallback=im.hero;
    if(!fallback || fallback===primary) continue;
    artwork.set(url(primary), {hero:im.hero,thumbnail:im.thumbnail,alt:im.fallback_alt||'Temporary category illustration'});
    // Clone so the embedded source and any original record are not modified.
    a.image={...im,hero:primary,thumbnail:primary};
  }
  const applyFallback = (img,key) => {
    const f=artwork.get(key); if(!f)return;
    img.alt=f.alt+' (temporary category illustration)';
    img.src=img.classList.contains('cur-thumb')?f.thumbnail:f.hero;
  };
  document.addEventListener('error', e=>{
    const im=e.target;
    if(!(im instanceof HTMLImageElement))return;
    const key=im.src;
    if(!artwork.has(key))return;
    failed.add(key); applyFallback(im,key);
  },true);
  document.addEventListener('DOMContentLoaded',()=>{
    // Extend the existing page's controls after its classic script initializes.
    // No index.html replacement; all other features stay in the existing app.
    try {
      if(typeof CUR_TOPICS!=='undefined' && typeof curFamilyTopic!=='undefined') {
        if(!CUR_TOPICS.some(t=>t[0]==='Practical Knowledge'))CUR_TOPICS.push(['Practical Knowledge',categories]);
        for(const family of categories)curFamilyTopic.set(family,'Practical Knowledge');
      }
      if(typeof curImage==='function') {
        const original=curImage;
        curImage=function(a,large=false){const img=original(a,large);const key=img.src;if(failed.has(key))applyFallback(img,key);return img;};
      }
      if(typeof curPanel==='function') {
        const original=curPanel;
        curPanel=function(rows){original(rows);const note=rows.querySelector('.cur-wrap > .cur-note');if(note){note.textContent=`EDITORIAL REVIEW BUILD • ${CUR_DRAFTS.length} article drafts · Practical Knowledge uses temporary illustrations when needed · Not approved for student publication.`;if(CUR_PK_LOAD.conflicts.length)note.textContent+=' Some new titles or IDs conflicted with the existing catalog and were not added.';}};
      }
      const markReview = a=>{
        if(a?.collection!=='practical-knowledge'||typeof curDialog==='undefined')return;
        const note=curDialog.querySelector('.cur-note'); if(note)note.textContent='EDITORIAL REVIEW DRAFT • Source leads and targeted checks only; independent factual and teacher approval pending.';
      };
      if(typeof curRead==='function') {
        const original=curRead;
        curRead=function(a,fromTrail=false){const r=original(a,fromTrail);markReview(a);return r;};
      }
      if(typeof renderPanel==='function')renderPanel();
      const wanted=new URLSearchParams(location.search).get('article');
      if(wanted)markReview(CUR_DRAFTS.find(a=>a.id===wanted));
    } catch(e) {console.warn('Practical Knowledge navigation enhancement could not initialize',e);}
  },{once:true});
})();
