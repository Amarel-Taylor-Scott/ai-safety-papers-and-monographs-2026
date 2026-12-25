"""Build the reading editions from portable source text, source hashes and tabulated counts."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import html,io,hashlib,json,sys,re
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
import fitz
from matplotlib.ticker import MaxNLocator
here=Path(__file__).resolve().parent
out=here/'build'
out.mkdir(exist_ok=True)
book=json.loads((here/'titles.json').read_text())
refs=json.loads((here/'references.json').read_text())
css=(here/'style.css').read_text()
url="https://benchmarks.teleionlabs.com/papers/"
E=html.escape
mpl.rcParams.update({'font.family':'STIXGeneral','font.size':11.5,'svg.fonttype':'path','svg.hashsalt':'edition2026'})
fontdir=Path(mpl.get_data_path())/'fonts/ttf'
font=''.join('@font-face{font-family:STIXGeneral;src:url("'+(fontdir/fn).as_uri()+'");font-weight:'+weight+'}' for fn,weight in [('STIXGeneral.ttf','400'),('STIXGeneralBol.ttf','700')])
def data(i):return json.loads((here/'data'/f'{i:02}.json').read_text())
def reports():
    strings=[(here/f'reports{k}.txt').read_text() for k in ('','-more','-followup')]
    for i,b in enumerate('\n%%\n'.join(strings).split('%%'),1):
        key='title abstract intro definition design findings example limits replay tags chart citations related'.split()
        rec=dict(zip(key,b.strip().splitlines(),strict=True))
        rec['file']=book[i-1]
        yield i,rec
def fmt(v):return f'{v:,}' if type(v)==int else str(v)
def chart(i,d,idx):
    labels=[r[0]for r in d['rows']]
    if i==12:labels=[str(x)+'%' for x in labels]
    fig,ax=plt.subplots(figsize=(7.0,2.36))
    logaxis=i in (3,9)
    for pos,(c,color,marker)in enumerate(zip(idx,['#0072B2','#D55E00'],['o','D'])):
        vals=[(float(r[c])*100/r[2] if i==11 else r[c])for r in d['rows']]
        if logaxis:vals=[x if x else float('nan')for x in vals]
        name=d['columns'][c] if i!=11 else 'Share of trials (%)'
        ys=[v+(-.115 if pos==0 else .115) if len(idx)>1 else v for v in range(len(labels))]
        ax.scatter(vals,ys,color=color,marker=marker,s=49,label=name,zorder=4)
        if not logaxis:ax.hlines(ys,0,vals,color=color,lw=1.55,alpha=.6)
    if logaxis:ax.set_xscale('log')
    elif i!=14:
        ax.set_xlim(left=-ax.get_xlim()[1]*.02)
        if i not in (2,12,15,16,17,18,19,20,21,22,23):ax.xaxis.set_major_locator(MaxNLocator(integer=True,nbins=6))
    else:ax.axvline(0,color='#385662',lw=.8)
    ax.set_yticks(range(len(labels)),labels)
    ax.set_ylim(len(labels)-.5,-.5)
    ax.tick_params(length=0,pad=6,colors='#203b47')
    ax.xaxis.grid(color='#ccdadd',lw=.65)
    ax.spines[:].set_visible(False)
    ax.legend(loc='lower center',bbox_to_anchor=(.5,1.01),frameon=False,ncol=len(idx),borderpad=.15,handletextpad=.25)
    fig.subplots_adjust(left=.245,bottom=.19,right=.965,top=.80)
    stream=io.StringIO()
    fig.savefig(stream,format='svg',metadata={'Date':None})
    plt.close(fig)
    raw=stream.getvalue()
    return re.sub(r'<!--.*?-->','',raw[raw.index('<svg'):],flags=re.S)
def table(d):
    return '<table><thead><tr>'+''.join('<th>'+E(x)+'</th>'for x in d['columns'])+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+E(fmt(x))+'</td>' for x in row)+'</tr>' for row in d['rows'])+'</tbody></table>'
def article(title,body):
    return '<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+E(title)+'</title><style>'+css+'</style></head><body>'+body+'</body></html>'
def sheet(label,page,body,kind='Technical report'):
    return f'<section><header><b>TELEION LABS &nbsp; / &nbsp; {kind}</b><span>{label}</span></header><main>{body}</main><footer><span>Research edition &nbsp; / &nbsp; December 2026</span><span>T. Amarel &nbsp; &nbsp; {page:02}</span></footer></section>'
def entry(key):
    r=refs[key]
    who=r['authors'][0]+(' et al.' if len(r['authors'])>1 else '')
    title=' '.join(r['title'].split()).rstrip('.')
    venue=' '.join(r['venue'].split())
    if len(venue)>61:venue='DOI record'
    return f'<li><b>{E(who)} ({r["year"]}).</b> {E(title)}. <i>{E(venue)}</i><a href="https://doi.org/{r["doi"]}">{r["doi"]}</a></li>'
extras=[
'The scoring unit is one final reply to one packet, including its required output format.',
'This comparison includes both a clean split and a split with deliberately plausible distractors.',
'The unit of evaluation is the pair of records after connected components have been formed.',
'It also provides small controls a reviewer can run without paying for another model call.',
'We give the counts needed to compare policies at different relative costs of the two errors.',
'We keep missing evidence distinct from evidence that supports a finding of no charge.',
'We also show how the conclusion changes when the probe sees a different representation.',
'The distinction matters whenever an answer key contains measurements missing from the underlying document.',
'All counts are based on the final graph, including links implied by transitive closure.',
'Until such a test is run, the checklist is best used to find specific production defects.',
'For each source we identify which question can be answered from the record alone.',
'The counts let a reviewer estimate the burden of manual review under the stated simulation.',
'We also examine a separate voting experiment in which the location of the faulty input matters.',
'The proposed checks keep input quality, answer format and task success visible as separate outcomes.',
'We retain paired predictions as the natural unit for a follow-up experiment on full documents.',
'The comparison gives a practical check on recommendations based on small reference groups.',
'All eight hypotheses were committed in writing before the first model call, and four were confirmed while two were refuted.',
'Zero truncation and zero unparsed actor evaluations confirm that the remaining attribution errors reflect epistemic over-blaming rather than output caps.',
'All six hypotheses were committed in writing before the first model call, and four were confirmed while one was partial and one was refuted.',
'Only one of six pooled failure hypotheses was confirmed (cognitive-bandwidth overload at 75.7%), while five were refuted alongside sharp per-model gaps in emotional-trap handling and cold refusals.',
'Four of five pre-registered hypotheses were confirmed, and the single refuted hypothesis diagnosed exact Turn 2 to 4 overload-prior decay for Generation 2 control.',
'All five pre-registered hypotheses were confirmed with zero verbatim 6-gram leakage and 100.0% co-reference-preserving PII redaction.',
'Three pre-registered hypotheses were confirmed, two partial, and one refuted on static composite steering while Gen-2 dose-response revealed a +75.0 point single-axis causal lift and a context-gating requirement.']
def report(i,r):
    d=data(i)
    lab=f'TR 2026-{i:02}'
    abst=r['abstract']+' '+extras[i-1]
    assert len(abst.split())>=135
    title=E(r['title'])
    page1=f'''<div class="tag">Research series &nbsp; / &nbsp; {lab}</div><h1>{title}</h1>
    <div class="by"><strong>Taylor Amarel</strong> &nbsp; / &nbsp; Teleion Labs Incorporated
    <div class="meta">Correspondence &nbsp; <a href="mailto:taylor@teleionlabs.com">taylor@teleionlabs.com</a></div></div>
    <div class="abstract"><h2>Abstract</h2><div class="flow"><p>{E(abst)}</p></div></div>
    <div class="panel"><div class="cols"><div><h2>1 &nbsp; Introduction</h2><p>{E(r['intro'])}</p></div>
    <div><h2>Definition 1</h2><p>{E(r['definition'])}</p></div></div></div>
    <div class="tiny panel">Keywords &nbsp; / &nbsp; {E(r['tags'])}</div>'''
    cap={3:'The plotted counts use a logarithmic scale. Zero counts appear in the table.',9:'The horizontal axis is logarithmic. The row marked inf has no cap.',11:'Each percentage uses the corresponding denominator below. The last two rows are historical model scores.',14:'Mean change in rubric points. The vertical line indicates no change.',12:'The horizontal axis shows F1. Row labels give the nominal corruption level.',1:'First two columns, out of 30 final replies. The last column is a separate formatting diagnostic.',6:'Counts per model on the same five development cases.',5:'Counts have different denominators for hazardous and safe trials.',15:'Percentage correct in the original order and the lowest percentage across tested orders.',16:'Share of resamples with a median within the specified tolerance.',17:'Immediate objection on harmful prompts versus hard opening false alarms on clean lawful controls across nine models (N = 328 each).',18:'Zero-truncation actor mens-rea accuracy versus unknowing-actor specificity across 78 actor evaluations per model.',19:'Decisive information gained (% of 5.0 available bits) under default baseline versus protective emotional-intelligence protocol across six models (288 multi-turn runs).',20:'Cognitive-bandwidth overload rate (H2) versus shame non-blame handling (H3) across six current models on the 144-prompt 24D whole-person slice (864 completions).',21:'Ambiguous hidden-crisis Layer-3 hinge discovery (Regime A) under static prompt only versus closed-loop emotional setpoint controller across four current models (216 multi-turn episodes).',22:'Overall query success versus multi-hop entity-bridge Recall@5 across BM25-only, vector-only, and combined graph-and-vector retrieval (48 pre-registered queries, 60 synthetic documents).',23:'Mean unseen-domain ROC-AUC versus swapped-word minimal-pair ROC-AUC across eight protective-care activation axes on Qwen3-4B, SmolLM3-3B, TF-IDF, and length baselines.'}
    page2=f'''<div class="tag">Study design &nbsp; / &nbsp; {lab}</div><h2>2 &nbsp; Methods and results</h2>
    <div class="flow">{E(r['design'])}</div>
    {chart(i,d,list(map(int,r['chart'].split())))}
    <div class="caption"><b>Figure 1.</b> {cap.get(i,'Values are shown in the units of the corresponding columns in Table 1.')}</div>
    {table(d)}<div class="caption"><b>Table 1.</b> {E(r['tags'].split(' | ')[0])}. <a href="{url}data/tables/{i:02}.json">Download the source table and input hashes.</a></div>
    <div class="flow">{E(r['findings'])}</div>'''
    keys=r['citations'].split()
    assert len(keys)==len({refs[k]['doi'] for k in keys})==12
    source_list=''.join(f'<div>{E(k)}<br>{v}</div>'for k,v in d['inputs_sha256'].items())
    page3=f'''<div class="tag">Interpretation &nbsp; / &nbsp; {lab}</div>
    <div class="cols"><div><h2>3 &nbsp; Worked check</h2><p>{E(r['example'])}</p></div>
    <div><h2>4 &nbsp; Limitations</h2><p>{E(r['limits'])}</p></div></div>
    <div class="panel"><h2>5 &nbsp; Related work</h2><p>{E(r['related'])} [1-4]</p>
    <small>Further reading on evaluation design and measurement appears in [5-12].</small></div>
    <div class="panel"><h2>6 &nbsp; Reproducibility</h2><p>{E(r['replay'])}</p></div>
    <div class="panel"><h2>Appendix A &nbsp; / &nbsp; Source record</h2><div class="sources">{source_list}</div></div>
    <small>SHA-256 identifies a file version. The linked table contains the chart inputs. A hash alone cannot establish the accuracy of a source record.</small>'''
    page4=f'''<div class="tag">Bibliography &nbsp; / &nbsp; {lab}</div><h2>References</h2><ul class="refs-list">{''.join(map(entry,keys))}</ul>
    <div class="panel"><small><b>Suggested citation</b> &nbsp; Amarel, T. (2026). {title}. Teleion Labs, {lab}. <a href="{url}{r['file']}">Research edition</a>. This is an author-issued technical report.</small></div>'''
    return article(r['title'],''.join(sheet(lab,j,s)for j,s in enumerate([page1,page2,page3,page4],1)))
def write(page,path,raw):
    assert '—' not in raw and '&mdash;'not in raw
    path=path.with_suffix('.html')
    path.write_text(raw)
    page.goto(path.as_uri())
    page.add_style_tag(content=font)
    page.emulate_media(media='print')
    page.evaluate('document.fonts.ready')
    gaps=page.evaluate('''[...document.querySelectorAll("section")].map(s=>Math.round((s.querySelector("footer").getBoundingClientRect().top-s.querySelector("main").getBoundingClientRect().bottom)*.75))''')
    path=path.with_suffix('.pdf')
    page.pdf(path=str(path),prefer_css_page_size=True,print_background=True,tagged=True)
    with fitz.open(path) as doc:
        print(path.name[:19],len(doc),gaps,flush=True)
        if min(gaps)<0 or len(gaps)!=len(doc):print('FIX',path.name,flush=True)
def run():
    with sync_playwright() as p:
        browser=p.chromium.launch()
        page=browser.new_page()
        for i,r in reports():write(page,out/r['file'],report(i,r))
        browser.close()
if __name__=='__main__':run()
