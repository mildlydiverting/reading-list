"""Apply a batch of checked book data to work files.

    python3 scripts/enrich-batch.py data/enrichment/<batch>.json

Each record: id, and any of title, creator, year, isbn, lccn, citation, url,
aliases (list), desc, why, note (#TODO line). Sets status to enriched and
builds the Bookshop.org, Amazon UK and Open Library links from the ISBN.
Run scripts/build.py afterwards.
"""
import sys,os,json,re
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')+'/'
sys.path.insert(0,R+'scripts'); import rl
batch=json.load(open(sys.argv[1]))
def put_section(body,head,text):
    pat=re.compile(r'(## '+re.escape(head)+r'\n)(.*?)(?=\n## |\Z)',re.S)
    m=pat.search(body)
    if not m: raise SystemExit(f'no section {head}')
    return body[:m.start()]+m.group(1)+'\n'+text.strip()+'\n'+body[m.end():]
for b in batch:
    p=R+'works/'+b['id']+'.md'
    t=open(p,encoding='utf-8').read(); fm,body=rl.parse_frontmatter(t)
    old=fm.get('title')
    for k in ('title','creator','year','isbn','lccn','citation','url'):
        if b.get(k) not in (None,''): fm[k]=b[k]
    al=list(fm.get('aliases') or [])
    for a in b.get('aliases',[])+([old] if old and old!=fm['title'] else []):
        if a and a not in al and a!=fm['title']: al.append(a)
    fm['aliases']=al
    i=fm.get('isbn')
    if i:
        fm['bookshop']=f"https://uk.bookshop.org/a/18816/{i}"
        fm['amazon']=f"https://www.amazon.co.uk/dp/{rl.isbn10(i)}?tag=mildlydiverti-21"
        fm['openlibrary']=f"https://openlibrary.org/isbn/{i}"
    fm['status']='enriched'
    body=put_section(body,'Description',b['desc']); body=put_section(body,'Why it matters',b['why'])
    if b.get('note'):
        nm=re.search(r'## Notes\n(.*?)(?=\n## )',body,re.S); cur=nm.group(1).strip()
        if b['note'] not in cur: body=put_section(body,'Notes',(cur+'\n\n' if cur else '')+b['note'])
    body=re.sub(r'^# .*$', '# '+fm['title'], body, count=1, flags=re.M)
    open(p,'w',encoding='utf-8').write(rl.dump_frontmatter(fm)+"\n"+body)
print('done',len(batch))
