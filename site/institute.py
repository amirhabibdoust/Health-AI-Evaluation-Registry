"""Institutional pages for the private AESSI preview."""
import json
from html import escape
from urllib.parse import urlencode

NAME = 'AI Evaluation, Safety and Security Institute'
MENU = dict(Home='index', About='about', Research='research', People='people', Programs='programs',
            Events='events', Resources='resources', **{'Get Involved':'get-involved'})
BRANCHES = ['AI Evaluation','AI Safety','AI Security','AI Governance']
SUMMARIES = [
    'Methods, benchmarks, reliability, causal reasoning, and scientific validity.',
    'Alignment, interpretability, human oversight, and prevention of unintended harm.',
    'Protection of models, data, infrastructure, and autonomous agents.',
    'Standards, evidence-informed policy, accountability, and institutional oversight.']
PRIORITIES = [
    'Evaluation is the flagship program. The initial focus is health and biomedical research, with an emphasis on causal reasoning, statistical inference, uncertainty, and scientific validity.',
    'The first priority is to recruit safety specialists and define testable questions about oversight and control.',
    'The first priority is to recruit a technical research lead and collaborators with experience securing AI systems.',
    'Initial work would focus on standards and reporting guidelines developed with researchers, practitioners, and policy specialists.']
MISSION = 'Advance the evaluation, safety, security, and governance of AI through rigorous research, methodological innovation, and interdisciplinary collaboration.'
VISION = 'A future in which advances in AI are matched by the ability to evaluate, safeguard, understand, and govern these systems for public benefit.'

def slug(name):
    return name.lower().replace(' ','-')

def link(url,text,style='textlink'):
    return f'<a class="{style}" href="{escape(url, quote=True)}">{escape(text)}</a>'

def page(title, body, active):
    nav=''.join(f'<a href="{stem}.html"'+(' aria-current="page"' if active==name and title in (name,"AESSI") else '')+f'>{name}</a>' for name,stem in MENU.items())
    footerlinks=' '.join(link(slug(n)+'.html',n) for n in BRANCHES)
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>{escape(title)} | AESSI</title><link rel="stylesheet" href="site/style.css"></head><body><a class="skip" href="#main">Skip to content</a><header><div class="shell nav"><a class="brand" href="index.html" aria-label="AESSI home"><span class="mark" aria-hidden="true"><i></i><i></i><i></i></span>AESSI</a><nav aria-label="Primary">{nav}</nav></div></header><main id="main">{body}</main><footer><div class="shell foot"><div><strong>{NAME}</strong><br>Proposed independent research initiative · Tentative name</div><div>{footerlinks} {link('get-involved.html#contact','Contact')}</div></div></footer></body></html>"""

def hero(label,title,intro,actions=''):
    return f'<section class="institute-hero"><div class="shell"><p class="kicker">{label}</p><h1>{title}</h1><p class="lead">{intro}</p>{actions}</div></section>'

def actions(*links):
    return '<div class="actions">'+''.join(links)+'</div>'

def section(label,title,content,band=False):
    cls=' class="band"' if band else ''
    return f'<section{cls}><div class="shell section split"><div><p class="kicker">{label}</p><h2>{title}</h2></div><div>{content}</div></div></section>'

def grid(title,items):
    return '<section class="shell section"><h2>'+title+'</h2><div class="three">'+''.join(f'<article><h3>{escape(h)}</h3><p>{escape(p)}</p></article>' for h,p in items)+'</div></section>'

def inquiry(topic,body):
    return 'https://github.com/amirhabibdoust/ai-evaluation-in-epidemiology-and-biostatistics/issues/new?'+urlencode(dict(title=topic,body=body))

def build_institute(root):
    programs=json.loads((root/'site/research.json').read_text(encoding='utf8'))
    assert [p['name'] for p in programs]==BRANCHES
    panels='<div class="pathways"><div class="shell pathways-grid">'+''.join(f'<a href="{slug(n)}.html"><strong>{n}</strong><span>{s}</span></a>' for n,s in zip(BRANCHES,SUMMARIES))+'</div></div>'
    def save(stem,title,body,active):
        (root/(stem+'.html')).write_text(page(title,body,active),encoding='utf8')
    home=hero('About AESSI','Advancing the evaluation, safety, security, and governance of AI',
              f'The {NAME} (AESSI) is being established as an independent research initiative dedicated to reliable, safe, secure, and responsible artificial intelligence.',
              '<p class="lead">We aim to bring researchers and practitioners together across four research programs. Healthcare, biomedical research, and public health are our initial areas of specialization.</p>'+actions(link('research.html','Explore our research','button'),link('get-involved.html','Join our community')))
    home+=panels+section('Why our work matters','As AI capabilities advance, so must our ability to evaluate, safeguard, and govern them.',
        '<p>A system can perform well on a benchmark while producing an unsupported scientific conclusion, taking an unsafe action, or exposing sensitive data. Each problem calls for different evidence and expertise. AESSI aims to study these questions independently and develop methods that researchers and institutions can use in practice.</p>')
    home+=section('Health as a priority','Health demands a different standard of AI evaluation.',
        '<p>AI-generated analyses and recommendations can influence clinical care, public health policy, and scientific research. Evaluations should reflect the population and decision at hand, clinical relevance, uncertainty, reproducibility, and the consequences of an error.</p>',True)
    home+=section('Causality and AI reasoning','Understanding causes and consequences',
        '<p>A forecast of hospital admissions can be checked against observed admissions. Deciding whether opening cooling centers would prevent admissions requires evidence about what would happen under each alternative. Predictive accuracy alone cannot establish that intervention effect.</p><p>Causal reasoning is a distinctive focus within AI Evaluation. We aim to test how systems handle interventions, counterfactuals, and the assumptions underlying a scientific claim.</p>'+link('ai-evaluation.html','Explore AI Evaluation'))
    home+=section('Our approach','Independent research and interdisciplinary collaboration',
        '<p>AESSI aims to combine theory, empirical experiments, independent assessment, and methodological development. Computer scientists and security specialists can examine system behavior alongside experts in statistics, causal inference, medicine, public health, and policy.</p>',True)
    home+=section('Get involved','Help shape the research agenda',
        '<p>We welcome inquiries from researchers, clinicians, cybersecurity professionals, policymakers, and industry practitioners. Propose a study, help design a method, or discuss an institutional collaboration.</p>'+actions(link('get-involved.html#collaborate','Become a collaborator','button'),link('get-involved.html#partner','Partner with us'),link('get-involved.html#contact','Contact us')))
    save('index','AESSI',home,'Home')
    principles=[('Scientific rigor','Design clear comparisons and report methods, uncertainty, and reproducibility.'),('Independence','Document evaluation criteria, funding relationships, and potential conflicts of interest.'),('Interdisciplinary collaboration','Bring technical, clinical, scientific, and policy expertise to shared questions.'),('Responsible innovation','Examine foreseeable harms, limitations, and safeguards alongside potential benefits.'),('Public benefit','Prioritize work that helps people and institutions make informed decisions about AI.')]
    save('about','About',hero('About AESSI',NAME,'A proposed independent research initiative for scientific, technical, and institutional questions about AI.')+section('Mission','Our mission','<p>'+MISSION+'</p>')+section('Vision','Our vision','<p>'+VISION+'</p>',True)+grid('Our principles',principles)+section('Organization','Leadership and founding proposal',actions(link('people.html','Proposed leadership structure'),link('site/founding-brief.pdf','Founding brief (PDF)'))),'About')
    save('research','Research',hero('Research','Four complementary research programs','Each program has its own questions and methods. Healthcare, biomedical research, and public health provide initial applications across the four programs.')+panels+grid('Initial research priorities',list(zip(BRANCHES,PRIORITIES)))+section('Future directions','Interdisciplinary research','<p>Biosecurity is a possible future interdisciplinary area. The initial agenda centers on the four programs above.</p>'),'Research')
    for i,p in enumerate(programs):
        name=p['name']
        body=hero('Research program',name,escape(p['subtitle']))+section('Scope','Research questions',''.join('<p>'+escape(t)+'</p>' for t in p['intro']))+grid('Research areas',p['areas'])
        if i==0:
            body+=section('Reasoning in health','How the question changes the evaluation','<p>After a heat wave, abductive reasoning considers competing explanations for a rise in admissions. Inductive reasoning asks whether the pattern generalizes to another city. Causal reasoning asks how admissions would change under a specific intervention. Each claim requires a different reference or comparison.</p>'+link('registry.html','Browse the health research study index'),True)
        body+=section('Initial priority','Developing the program','<p>'+PRIORITIES[i]+'</p>'+link('get-involved.html','Discuss a collaboration'))
        save(slug(name),name,body,'Research')
    roles=[('Board of Directors','Organizational governance and financial oversight.'),('Founder & Executive Director','Organizational leadership and coordination of the founding work.'),('Advisory Board','Scientific, industry, and strategic guidance.'),('Research leadership','Coordination of the evaluation, safety, security, and governance agendas as program leads are recruited.'),('Research team and community','Researchers, collaborators, working groups, mentors, and volunteers contributing to individual projects.')]
    save('people','People',hero('People','Proposed leadership and research community','This structure describes responsibilities during formation. Appointments and affiliations can be listed as they are confirmed.')+grid('Organizational structure',roles)+section('Participate','Scientific and technical leadership',link('get-involved.html','Express interest in an advisory or research role')),'People')
    activities=[('Collaborative research','Design methodological and empirical studies across institutions.'),('Independent AI assessment','Develop protocols for independent evaluations with transparent criteria and conflict-of-interest safeguards.'),('Research working groups','Bring specialists together around defined research questions.'),('Benchmarks and open resources','Develop documented datasets, evaluation tools, and methods.'),('Standards and guidelines','Develop evidence-informed evaluation and reporting frameworks.'),('Research mentorship','Support early-career researchers through supervised projects.'),('Workshops and symposiums','Convene scientific exchange and invite critical review of methods.'),('Research briefs','Communicate emerging findings, uncertainties, and priorities.')]
    save('programs','Programs',hero('Programs','Planned research activities','These activities are proposed for development as people and resources become available.')+grid('Programs in development',activities)+section('Collaborate','Propose a program',link('get-involved.html#collaborate','Suggest a project or working group')),'Programs')
    save('events','Events',hero('Events','Workshops, seminars, and symposiums','AESSI aims to convene researchers across its four programs. Dates and participation details will appear here when events are confirmed.')+section('Event proposals','Suggest a scientific gathering','<p>Suggest a topic, intended audience, and format. Proposals may include a methods workshop, research seminar, or interdisciplinary symposium.</p>'+link('get-involved.html#contact','Share an event proposal')),'Events')
    save('resources','Resources',hero('Resources','Research publications and materials','Explore the existing health AI evaluation review and materials for the proposed institute.')+section('Publication and study index','AI evaluation in epidemiology and biostatistics','<p>The interim scoping review examines how investigators assess AI-generated methodological decisions in observational health research. Its study index connects each paper to a questionnaire and evidence locations.</p>'+actions(link('registry.html','Explore the study index','button'),link(file_url(root,'Manuscript - AI*.pdf'),'Read the manuscript'),link(file_url(root,'Supplement - AI*.pdf'),'Open the appendices')))+section('Institute','Founding proposal',link('site/founding-brief.pdf','Download the one-page brief (PDF)'),True)+section('Planned resources','Benchmarks, guidelines, and research briefs','<p>Future releases may include benchmark datasets, open-source evaluation tools, reporting guidance, and research briefs. Materials will be listed as they become available.</p>'),'Resources')
    routes=[('collaborate','Collaborate','Propose a project, working group, technical leadership role, or advisory contribution.','Research collaboration inquiry'),('partner','Partner','Discuss an institutional partnership, joint workshop, or methodological collaboration.','Institutional partnership inquiry'),('support','Support','Discuss research funding, sponsorship, or resources for future activities.','Research support inquiry'),('contact','Contact','Ask a question or suggest a topic for a seminar or research brief.','General inquiry')]
    body=hero('Get involved','Collaborate with AESSI','Researchers, practitioners, clinicians, security specialists, policymakers, and institutions are invited to discuss the proposed programs. Inquiry links in this preview require access to the private GitHub repository.')
    for anchor,h,t,subject in routes:
        body+=f'<section class="shell section split" id="{anchor}"><h2>{h}</h2><div><p>{t}</p>'+link(inquiry(subject,'Research interest or question:\n\nProposed contribution:\n'),'Start an inquiry')+'</div></section>'
    save('get-involved','Get Involved',body,'Get Involved')

def file_url(root,pattern):
    from urllib.parse import quote
    path,=root.glob(pattern)
    return quote(path.name)
