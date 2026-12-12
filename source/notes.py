"""Editorial readings with a pointer to each source. Preserve submitted originals."""
from render import *

def notes():
    text=(here/'notes.txt').read_text().split('%%')
    sources=json.loads((here/'note-sources.json').read_text())
    for rec,src in zip(text,sources,strict=True):
        title,opening,worked,critique,proposal,nextpaper=rec.strip().splitlines()
        yield {**src,'title':title,'opening':opening,'worked':worked,'critique':critique,'proposal':proposal,'next':nextpaper}

def build():
    with sync_playwright()as pw:
        b=pw.chromium.launch()
        page=b.new_page()
        for obj in notes():
            title=E(obj['title'])
            kind='Kaggle reading edition' if obj['id'].startswith('K') else 'Monograph reading edition'
            src=obj['url']
            i=int(obj['next'])-1
            nxt=list(reports())[i][1]['title']
            body=f'''<div class="review"><div class="tag">Taylor Amarel &nbsp; / &nbsp; Teleion Labs Incorporated</div>
            <h1>{title}</h1>
            <p>{E(obj['opening'])}</p>
            <div class="cols"><div><h2>A closer look</h2><p>{E(obj['worked'])}</p></div><div><h2>What remains open</h2><p>{E(obj['critique'])}</p></div></div>
            <div class="panel"><h2>A test worth running</h2><p>{E(obj['proposal'])}</p></div>
            <div class="panel"><h3>Reading trail</h3>
            <p><a href="{E(src)}">Open the original {obj['type']}</a></p>
            <p>Related research &nbsp; / &nbsp; <a href="{url+book[i]}">{E(nxt)}</a></p></div>
            <small>This reading edition revisits the original argument. The proposed test is a design for further work. The linked original preserves the published record.</small></div>'''
            write(page,out/(obj['id']+'.pdf'),article(obj['title'],sheet(obj['id'],1,body,kind)))
        b.close()
if __name__=='__main__':build()
