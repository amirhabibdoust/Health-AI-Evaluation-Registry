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

from institute import page, build_institute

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
build_institute(root)
cards=[]
for r in records:
    qhtml=''.join(f'<dt>{escape(q)}</dt><dd>{escape(a)}<small>{escape(loc)}</small></dd>' for q,a,loc in r['questions'])
    cards.append(f"""<details class="record" id="{r['id']}" data-stage="{escape(r['stage'])}" data-task="{escape(r['task'])}"><summary><span class="id">{r['id']}</span><span><strong>{escape(r['title'])}</strong><small>{escape(r['task'])} · {escape(r['stage'])}</small></span></summary><div class="detail"><p>{escape(r['basis'])}</p><a href="{escape(r['url'])}">Read the source paper ↗</a><h3>Completed questionnaire</h3><dl>{qhtml}</dl><a href="#{r['id']}">Link to this study</a></div></details>""")
def options(values):
    return ''.join(f'<option>{escape(s)}</option>' for s in values)
body=f"""<div class="shell section"><p class="kicker">Health AI Evaluation · Living review</p><h1>Study index</h1><p class="intro">Search the {n} studies in the December 4, 2026 interim synthesis. Open a record for its questionnaire, evidence locations, and original paper.</p><div class="downloads"><a href="{file_link('Manuscript - AI*.pdf')}">Manuscript (PDF)</a><a href="{file_link('Supplement - AI*.pdf')}">Appendices A–E (PDF)</a><a href="{file_link('*completed questionnaires.xlsx')}">Questionnaires (Excel)</a></div><form class="filters" id="filters" hidden><label>Search studies<input type="search" id="query" placeholder="Title, study ID, or keyword"></label><label>Evaluation stage<select id="stage"><option value="">All stages</option>{options(stages)}</select></label><label>Methodological decision<select id="task"><option value="">All decisions</option>{options(sorted(set(r['task'] for r in records)))}</select></label><button type="reset">Reset</button></form><p class="result" id="count" aria-live="polite">{n} studies</p>{''.join(cards)}</div><script src="site/registry.js"></script>"""
(root/'registry.html').write_text(page('Study index',body,'Resources'),encoding='utf8')
