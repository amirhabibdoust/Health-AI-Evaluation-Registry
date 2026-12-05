"""Build the private, self-contained site from the repository study records."""
from pathlib import Path
from html import escape
from urllib.parse import quote
from collections import Counter
import re

site = Path(__file__).resolve().parent
root = site.parent
def file_link(pattern):
    path, = root.glob(pattern)
    return quote(path.name)

def page(title, body, registry=False):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>{title} | HAEC</title><link rel="stylesheet" href="site/style.css"></head><body><a class="skip" href="#main">Skip to content</a><header><div class="shell nav"><a class="brand" href="index.html" aria-label="HAEC home"><span class="mark" aria-hidden="true"><i></i><i></i><i></i></span>HAEC</a><nav aria-label="Primary"><a href="index.html#institute">Institute</a><a href="registry.html" {'aria-current="page"' if registry else ''}>Study index</a><a href="index.html#collaborate">Collaborate</a></nav></div></header><main id="main">{body}</main><footer><div class="shell"><strong>HAEC</strong><span>Health AI Evaluation and Causality Institute · Proposed nonprofit</span></div></footer></body></html>"""

records = []
for path in sorted((root/'studies').glob('*.md')):
    md = path.read_text(encoding='utf8')
    def field(label):
        return re.search(r'^\*\*'+label+r'\*\* (.+)$', md, re.M)[1]
    questions = re.findall(r'^### (\d+\. .+?)\n\s*\n(.*?)\n\s*\nEvidence location — ([^\n]*)',md,re.M|re.S)
    assert len(questions)==14,path
    records.append(dict(id=path.stem,title=md.splitlines()[0][2:], stage=field('Evaluation stage'), task=field('Methodological decision'), basis=field('Basis for classification'), url=re.search(r'\[Read the source paper\]\((.+)\)',md)[1], questions=questions))

stages=['Choice alone','Choice and downstream outcome','Downstream outcome alone']
counts=Counter(r['stage'] for r in records)
n=len(records)
assert n and set(counts)==set(stages)
legend=''.join(f'<li><span class="sw s{i}"></span>{label}<b>{counts[label]}</b></li>' for i,label in enumerate(stages))
first=counts[stages[0]]*100/n
second=(counts[stages[0]]+counts[stages[1]])*100/n
hero=f"""<section class="hero"><div class="shell hero-grid"><div><p class="kicker">Proposed research institute</p><h1>Health AI Evaluation<br>and Causality Institute</h1><p class="lead">We study how AI reasons about health questions and how independent experts can judge the evidence behind its conclusions.</p><div class="actions"><a class="button" href="registry.html">Explore the study index <span>↗</span></a><a class="textlink" href="site/founding-brief.pdf">Founding brief (PDF)</a></div></div><aside class="evidence"><p class="kicker">Living review · Interim findings</p><h2>What did the studies evaluate?</h2><div class="ring" style="--a:{first}%;--b:{second}%" aria-hidden="true"><div><strong>{n}</strong><small>studies</small></div></div><ul class="legend">{legend}</ul><p class="asof">December 4, 2026 snapshot</p></aside></div></section>"""
body=hero+f"""<section class="shell section" id="institute"><p class="kicker">The institute</p><h2>Three forms of reasoning in health</h2><p class="intro">Suppose hospital admissions rise after a heat wave. The question we ask determines what would count as evidence.</p><div class="three"><article><h3>Abductive</h3><p>Which explanations best fit the rise in admissions? What evidence would distinguish heat exposure from other plausible causes?</p></article><article><h3>Inductive</h3><p>How consistently does this pattern appear across cities and summers? Would it generalize to another population?</p></article><article><h3>Causal</h3><p>Would opening cooling centers reduce admissions? Which comparisons and assumptions support that judgment?</p></article></div><div class="split"><h3>Our vision</h3><p>Researchers, clinicians, and public health practitioners should be able to see what supports an AI-assisted conclusion, understand the uncertainty, and decide when to rely on it.</p></div><div class="split"><h3>Independent human review</h3><p>HAEC would bring together clinicians, epidemiologists, biostatisticians, and other experts independent of the team being assessed. Reviewers would document their judgments, disagreements, and the evidence needed to resolve them.</p></div></section>
<section class="band"><div class="shell section"><p class="kicker">Current project</p><h2>Health AI Evaluation living review</h2><p class="intro">Each study record identifies the decision delegated to AI, how researchers judged it, and whether they measured its consequences. Eligible papers will be added as they are published.</p><p>At the December 4 cutoff, 62 of 583 eligibility decisions were complete. The interim synthesis includes {n} studies. Screening continues.</p><div class="downloads"><a href="registry.html">Browse the evidence ↗</a><a href="{file_link('Manuscript - AI*.pdf')}">Manuscript (PDF)</a><a href="{file_link('Supplement - AI*.pdf')}">Appendices A–E (PDF)</a><a href="{file_link('*completed questionnaires.xlsx')}">Questionnaires (Excel)</a></div></div></section>
<section class="shell section" id="collaborate"><p class="kicker">Collaborate</p><h2>Bring a case or a paper</h2><p class="intro">Bring a health question where two plausible answers would lead to different decisions, or suggest a paper evaluating AI reasoning in health. Include the decision, the study citation if available, and the evidence that would help experts judge it.</p><a class="textlink" href="https://github.com/amirhabibdoust/ai-evaluation-in-epidemiology-and-biostatistics/issues/new">Suggest a contribution on GitHub ↗</a><p class="note">Requires access to the private repository. HAEC is the institute’s tentative name.</p></section>"""
(root/'index.html').write_text(page('Health AI Evaluation',body),encoding='utf8')
cards=[]
for r in records:
    qhtml=''.join(f'<dt>{escape(q)}</dt><dd>{escape(a)}<small>{escape(loc)}</small></dd>' for q,a,loc in r['questions'])
    cards.append(f"""<details class="record" id="{r['id']}" data-stage="{escape(r['stage'])}" data-task="{escape(r['task'])}"><summary><span class="id">{r['id']}</span><span><strong>{escape(r['title'])}</strong><small>{escape(r['task'])} · {escape(r['stage'])}</small></span></summary><div class="detail"><p>{escape(r['basis'])}</p><a href="{escape(r['url'])}">Read the source paper ↗</a><h3>Completed questionnaire</h3><dl>{qhtml}</dl><a href="#{r['id']}">Link to this study</a></div></details>""")
def options(values):
    return ''.join(f'<option>{escape(s)}</option>' for s in values)
body=f"""<div class="shell section"><p class="kicker">Health AI Evaluation · Living review</p><h1>Study index</h1><p class="intro">Search the {n} studies in the December 4, 2026 interim synthesis. Open a record for its questionnaire, evidence locations, and original paper.</p><form class="filters" id="filters" hidden><label>Search studies<input type="search" id="query" placeholder="Title, study ID, or keyword"></label><label>Evaluation stage<select id="stage"><option value="">All stages</option>{options(stages)}</select></label><label>Methodological decision<select id="task"><option value="">All decisions</option>{options(sorted(set(r['task'] for r in records)))}</select></label><button type="reset">Reset</button></form><p class="result" id="count" aria-live="polite">{n} studies</p>{''.join(cards)}</div><script src="site/registry.js"></script>"""
(root/'registry.html').write_text(page('Study index',body,True),encoding='utf8')
