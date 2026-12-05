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
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>{title} | HAEC</title><link rel="stylesheet" href="site/style.css"></head><body><a class="skip" href="#main">Skip to content</a><header><div class="shell nav"><a class="brand" href="index.html" aria-label="HAEC home"><span class="mark" aria-hidden="true"><i></i><i></i><i></i></span>HAEC</a><nav aria-label="Primary"><a href="index.html#institute">Research agenda</a><a href="registry.html" {'aria-current="page"' if registry else ''}>Study index</a><a href="index.html#collaborate">Collaborate</a></nav></div></header><main id="main">{body}</main><footer><div class="shell"><strong>HAEC</strong><span>Health AI Evaluation and Causality Institute · Proposed nonprofit</span></div></footer></body></html>"""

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
body = """<section class="institute-hero"><div class="shell">
<p class="kicker">About HAEC Institute</p>
<h1>Advancing trustworthy AI in health through evaluation and causal reasoning</h1>
<p class="lead">HAEC Institute is an independent nonprofit research initiative dedicated to advancing the evaluation, reliability, and validity of artificial intelligence in healthcare and biomedical research.</p>
<p class="lead">We bring together researchers, healthcare professionals, and industry practitioners to develop rigorous evaluation methods, establish trustworthy evidence, and promote responsible AI through independent research, education, and collaboration.</p>
<div class="actions"><a class="button" href="#institute">Explore our research</a><a class="textlink" href="site/founding-brief.pdf">Founding brief (PDF)</a></div>
</div></section>
<section class="pathways"><div class="shell pathways-grid">
<a href="#institute"><strong>Research agenda</strong><span>Explore three kinds of reasoning through a public health question.</span></a>
<a href="#review"><strong>Independent review</strong><span>How domain experts would assess AI claims and the evidence behind them.</span></a>
<a href="#collaborate"><strong>Work with HAEC</strong><span>Bring a case, propose an evaluation, or contribute a paper.</span></a>
</div></section>
<section class="shell section" id="institute"><p class="kicker">Research agenda</p><h2>Evaluating AI reasoning in health</h2><p class="intro">Consider a rise in hospital admissions after a heat wave. Each type of claim an AI makes calls for a different evaluation.</p><div class="three">
<article><h3>Abductive reasoning</h3><p>What could explain the increase? An expert can check whether the AI considered competing explanations and identified evidence that would distinguish them.</p></article>
<article><h3>Inductive reasoning</h3><p>Would the pattern hold in another city or summer? Researchers can test how well the AI’s prediction travels across populations.</p></article>
<article><h3>Causal reasoning</h3><p>Would opening cooling centers reduce admissions? Researchers can examine the proposed comparison and the assumptions behind the AI’s answer.</p></article></div>
</section><section class="band" id="review"><div class="shell section split"><div><p class="kicker">Our approach</p><h2>Independent human review</h2></div><div><p>HAEC would invite clinicians, epidemiologists, biostatisticians, and other experts independent of the team being assessed to examine an AI’s conclusions. Reviewers would record where they agree, where they differ, and what evidence would help resolve the question.</p><p>Our aim is for researchers, clinicians, and public health practitioners to understand the uncertainty in an AI-assisted conclusion and decide when to rely on it.</p></div></div></section>
<section class="shell section" id="collaborate"><p class="kicker">Get involved</p><h2>Bring a question from your work</h2><p class="intro">What is one health decision where two plausible answers would lead to different actions? Suggest a case for independent review or share a paper for our living study index.</p><div class="actions"><a class="button" href="https://github.com/amirhabibdoust/ai-evaluation-in-epidemiology-and-biostatistics/issues/new">Suggest a contribution ↗</a><a class="textlink" href="registry.html">Explore the study index</a></div><p class="note">Submitting a suggestion requires access to the private repository.</p></section>"""
(root/'index.html').write_text(page('Health AI Evaluation',body),encoding='utf8')
cards=[]
for r in records:
    qhtml=''.join(f'<dt>{escape(q)}</dt><dd>{escape(a)}<small>{escape(loc)}</small></dd>' for q,a,loc in r['questions'])
    cards.append(f"""<details class="record" id="{r['id']}" data-stage="{escape(r['stage'])}" data-task="{escape(r['task'])}"><summary><span class="id">{r['id']}</span><span><strong>{escape(r['title'])}</strong><small>{escape(r['task'])} · {escape(r['stage'])}</small></span></summary><div class="detail"><p>{escape(r['basis'])}</p><a href="{escape(r['url'])}">Read the source paper ↗</a><h3>Completed questionnaire</h3><dl>{qhtml}</dl><a href="#{r['id']}">Link to this study</a></div></details>""")
def options(values):
    return ''.join(f'<option>{escape(s)}</option>' for s in values)
body=f"""<div class="shell section"><p class="kicker">Health AI Evaluation · Living review</p><h1>Study index</h1><p class="intro">Search the {n} studies in the December 4, 2026 interim synthesis. Open a record for its questionnaire, evidence locations, and original paper.</p><div class="downloads"><a href="{file_link('Manuscript - AI*.pdf')}">Manuscript (PDF)</a><a href="{file_link('Supplement - AI*.pdf')}">Appendices A–E (PDF)</a><a href="{file_link('*completed questionnaires.xlsx')}">Questionnaires (Excel)</a></div><form class="filters" id="filters" hidden><label>Search studies<input type="search" id="query" placeholder="Title, study ID, or keyword"></label><label>Evaluation stage<select id="stage"><option value="">All stages</option>{options(stages)}</select></label><label>Methodological decision<select id="task"><option value="">All decisions</option>{options(sorted(set(r['task'] for r in records)))}</select></label><button type="reset">Reset</button></form><p class="result" id="count" aria-live="polite">{n} studies</p>{''.join(cards)}</div><script src="site/registry.js"></script>"""
(root/'registry.html').write_text(page('Study index',body,True),encoding='utf8')
