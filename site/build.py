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
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>{title} | HAEC</title><link rel="stylesheet" href="site/style.css"></head><body><a class="skip" href="#main">Skip to content</a><header><div class="shell nav"><a class="brand" href="index.html" aria-label="HAEC home"><span class="mark" aria-hidden="true"><i></i><i></i><i></i></span>HAEC</a><nav aria-label="Primary"><a href="index.html#institute">Research agenda</a><a href="registry.html" {'aria-current="page"' if registry else ''}>Study index</a><a href="index.html#collaborate">Get involved</a></nav></div></header><main id="main">{body}</main><footer><div class="shell"><strong>HAEC</strong><span>Health AI Evaluation and Causality Institute · Proposed nonprofit</span></div></footer></body></html>"""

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
body = """<section class="institute-hero" id="about"><div class="shell">
<p class="kicker">About HAEC Institute</p>
<h1>Advancing trustworthy AI in health through evaluation and causal reasoning</h1>
<p class="lead">HAEC Institute is being established as an independent nonprofit research initiative. Our primary mission is to advance AI evaluation in health. Our goal is trustworthy AI and reliable evidence for healthcare and biomedical research.</p>
<p class="lead">We aim to bring researchers, healthcare professionals, and industry practitioners together to develop rigorous evaluation methods and evidence that can guide decisions about AI. Independent research, education, and collaboration would support this work.</p>
<p class="lead"><strong>In health, predicting what will happen is often not enough. We must also understand why it happens and what would happen if we intervened.</strong></p>
<div class="actions"><a class="button" href="#institute">Explore our research</a><a class="textlink" href="site/founding-brief.pdf">Founding brief (PDF)</a></div>
</div></section>
<section class="shell section split" id="why-haec" aria-labelledby="why-title"><div><p class="kicker">Why HAEC</p><h2 id="why-title">Why health requires a different standard of AI evaluation</h2></div><div>
<p>AI-generated recommendations, analyses, and scientific conclusions can influence clinical decisions, public health policies, and human well-being. Evaluating a system in health means asking who will use its output, which decision it will inform, and who could be affected by an error.</p>
<p>Healthcare and biomedical research need evaluation methods that address scientific validity, reliability, uncertainty, and reproducibility. The choice of benchmark and metric should reflect both the intended task and the consequences of getting it wrong.</p></div></section>
<section class="band" id="causal-reasoning" aria-labelledby="causal-title"><div class="shell section split"><div><p class="kicker">Distinctive research focus</p><h2 id="causal-title">The central role of causal reasoning</h2></div><div>
<p>A public health team can evaluate a heat-wave forecast by comparing predicted hospital admissions with observed admissions. Deciding whether to open cooling centers raises a different question. How many admissions would occur in the same population if centers opened, compared with what would happen if they stayed closed?</p>
<p><strong>Predictive accuracy and causal validity answer different questions.</strong> The forecast can be accurate even when the effect of opening centers is unknown. Evaluating an AI recommendation therefore requires examining the comparison it proposes, the assumptions it makes, and the evidence supporting the expected effect.</p>
<p>Many health AI tasks can be evaluated directly against observations or expert references. When a system makes a claim about causes or interventions, HAEC aims to carry that question through benchmark design, uncertainty analysis, and independent assessment.</p></div></div></section>
<div class="pathways"><div class="shell pathways-grid">
<a href="#institute"><strong>Research agenda</strong><span>Explore six priorities for evaluating AI in healthcare and biomedical research.</span></a>
<a href="#review"><strong>AI evaluation and assessment</strong><span>See how statistical tests, experiments, and expert judgment can complement one another.</span></a>
<a href="#community"><strong>Research community</strong><span>Explore opportunities to collaborate, advise, partner, or support research.</span></a>
</div></div>
<section class="shell section" id="institute"><p class="kicker">Research agenda</p><h2>Advancing AI evaluation in health</h2><p class="intro">HAEC aims to develop rigorous approaches to evaluating the validity, reliability, reasoning, and performance of AI systems in healthcare and biomedical research.</p><div class="three">
<article><h3>Health AI Evaluation Methods</h3><p>Develop benchmarks, metrics, and scoring methods that measure how well an AI system performs the health task it was designed for.</p></article>
<article><h3>Causality and Causal Reasoning</h3><p>Evaluate how AI weighs competing explanations, generalizes from observations, and reasons about interventions. These tasks call for abductive, inductive, and causal reasoning.</p></article>
<article><h3>Reliability and Uncertainty</h3><p>Test whether findings reproduce across runs and settings, measure variability in outputs, and assess how accurately a system quantifies uncertainty.</p></article>
<article><h3>Agentic AI Evaluation</h3><p>Assess autonomous decisions within multistep workflows and trace how an error in one step affects later actions and the final result.</p></article>
<article><h3>Evaluation Standards</h3><p>Develop and test reporting guidelines, evaluation protocols, and best practices so that other teams can interpret and reproduce an assessment.</p></article>
<article><h3>Independent AI Assessment</h3><p>Design independent tests of claims about health and biomedical AI systems, using explicit criteria, relevant comparison data, and documented limitations.</p></article></div>
</section><section class="band" id="review"><div class="shell section split"><div><p class="kicker">Our approach</p><h2>Rigorous and independent evaluation</h2></div><div><p>HAEC aims to combine domain expertise, statistical methods, causal reasoning, computational experiments, and automated evaluation to assess AI systems. Independent human review can help determine whether an answer is clinically or scientifically defensible when several answers are plausible.</p><p>We want to understand how well systems perform, when their outputs can be trusted, how errors arise, and how uncertainty affects scientific and healthcare decisions.</p></div></div></section>
<section class="shell section" id="community"><p class="kicker">Research community</p><h2>Join our research community</h2><p class="intro">We welcome inquiries from researchers, clinicians, epidemiologists, biostatisticians, AI developers, and industry practitioners interested in advancing AI evaluation in health.</p><p>Prospective collaborators and scientific advisors can propose research projects, develop evaluation methods, contribute to guidelines, or suggest new directions.</p></section>
<section class="band" id="collaborate"><div class="shell section"><p class="kicker">Get involved</p><h2>Collaboration and partnership opportunities</h2><p>Institutions and prospective sponsors can propose partnerships, workshops, or support for independent research.</p><div class="actions"><a class="button" href="https://github.com/amirhabibdoust/ai-evaluation-in-epidemiology-and-biostatistics/issues/new?title=Research%20collaboration%20inquiry&amp;body=Research%20interest%20or%20question%3A%0A%0AProposed%20contribution%20or%20advisory%20role%3A">Become a collaborator</a><a class="textlink" href="https://github.com/amirhabibdoust/ai-evaluation-in-epidemiology-and-biostatistics/issues/new?title=Institutional%20partnership%20inquiry&amp;body=Organization%3A%0A%0APartnership%20or%20funding%20interest%3A">Partner with HAEC</a></div><p class="note">During this private preview, both inquiry links require repository access.</p></div></section>"""
(root/'index.html').write_text(page('Health AI Evaluation',body),encoding='utf8')
cards=[]
for r in records:
    qhtml=''.join(f'<dt>{escape(q)}</dt><dd>{escape(a)}<small>{escape(loc)}</small></dd>' for q,a,loc in r['questions'])
    cards.append(f"""<details class="record" id="{r['id']}" data-stage="{escape(r['stage'])}" data-task="{escape(r['task'])}"><summary><span class="id">{r['id']}</span><span><strong>{escape(r['title'])}</strong><small>{escape(r['task'])} · {escape(r['stage'])}</small></span></summary><div class="detail"><p>{escape(r['basis'])}</p><a href="{escape(r['url'])}">Read the source paper ↗</a><h3>Completed questionnaire</h3><dl>{qhtml}</dl><a href="#{r['id']}">Link to this study</a></div></details>""")
def options(values):
    return ''.join(f'<option>{escape(s)}</option>' for s in values)
body=f"""<div class="shell section"><p class="kicker">Health AI Evaluation · Living review</p><h1>Study index</h1><p class="intro">Search the {n} studies in the December 4, 2026 interim synthesis. Open a record for its questionnaire, evidence locations, and original paper.</p><div class="downloads"><a href="{file_link('Manuscript - AI*.pdf')}">Manuscript (PDF)</a><a href="{file_link('Supplement - AI*.pdf')}">Appendices A–E (PDF)</a><a href="{file_link('*completed questionnaires.xlsx')}">Questionnaires (Excel)</a></div><form class="filters" id="filters" hidden><label>Search studies<input type="search" id="query" placeholder="Title, study ID, or keyword"></label><label>Evaluation stage<select id="stage"><option value="">All stages</option>{options(stages)}</select></label><label>Methodological decision<select id="task"><option value="">All decisions</option>{options(sorted(set(r['task'] for r in records)))}</select></label><button type="reset">Reset</button></form><p class="result" id="count" aria-live="polite">{n} studies</p>{''.join(cards)}</div><script src="site/registry.js"></script>"""
(root/'registry.html').write_text(page('Study index',body,True),encoding='utf8')
