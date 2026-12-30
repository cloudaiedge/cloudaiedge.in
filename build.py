"""Builds the site into ./public (upload that) and ./preview.  Run: python3 build.py"""
import re, json, shutil, datetime, pathlib
from html import escape as e
from content import *

ROOT = pathlib.Path(__file__).parent
TODAY = datetime.date.today().isoformat()
YEAR = TODAY[:4]
S = {s["slug"]: s for s in SERVICES}
PAGES = []
u = lambda slug: slug + ".html"
url = lambda slug: DOMAIN + "/" + ("" if slug == "index" else u(slug))

def panel():
    """Hero picture: a patch panel whose ports are links to the main pages."""
    ports = [("Azure","azure-cloud-services","#2f62b8"),("AWS","aws-cloud-services","#fff"),("Google Cloud","google-cloud-services","#7db1ff"),("Windows","windows-server-support","#2f62b8"),
             ("Linux","linux-server-support","#fff"),("Firewall","firewall-network-security","#7db1ff"),("DevOps","devops-services","#2f62b8"),("Training","it-training","#7db1ff")]
    cab, mod = "", ""
    ends = [-70, 150, 330, 640, 40, 170, 520, 760]
    for i, (n, slug, c) in enumerate(ports):
        r, k = divmod(i, 4)
        x = 112 + k * 146
        if r == 0: y, tip, d = 272, 236, f"M{x} 236C{x} 130 {ends[i]} 150 {ends[i]} -160"
        else: y, tip, d = 408, 484, f"M{x} 484C{x} 590 {ends[i]} 560 {ends[i]} 880"
        cab += f'<g fill="none"><path d="{d}" stroke="#0d0f10" stroke-width="25" transform="translate(9 9)" opacity=".16"/><path d="{d}" stroke="#0d0f10" stroke-width="23"/><path d="{d}" stroke="{c}" stroke-width="18"/><path d="{d}" stroke="{"#b9c2c8" if c=="#fff" else "#fff"}" stroke-width="3" opacity=".55" transform="translate(-4 0)"/></g>'
        ly = 306 if r == 0 else 374
        plug = (f'<path d="M{x-14} 232h28l4 20h-36z" fill="{c}" stroke="#0d0f10" stroke-width="3"/><rect x="{x-20}" y="250" width="40" height="36" rx="3" fill="#eef1f3" stroke="#0d0f10" stroke-width="3"/><path d="M{x-11} 258v20M{x-4} 258v20M{x+4} 258v20M{x+11} 258v20" stroke="#c39a3a" stroke-width="3"/>' if r == 0 else
                f'<path d="M{x-14} 488h28l4 -20h-36z" fill="{c}" stroke="#0d0f10" stroke-width="3"/><rect x="{x-20}" y="434" width="40" height="36" rx="3" fill="#eef1f3" stroke="#0d0f10" stroke-width="3"/><path d="M{x-11} 442v20M{x-4} 442v20M{x+4} 442v20M{x+11} 442v20" stroke="#c39a3a" stroke-width="3"/>')
        sock = f'<rect x="{x-31}" y="{y-34 if r==0 else y+8}" width="62" height="58" rx="4" fill="#000" stroke="#59636a" stroke-width="3"/>'
        mod += f'<a href="{u(slug)}" aria-label="{n}">{sock}{plug}<rect class="lab" x="{x-66}" y="{ly}" width="132" height="34" rx="2" fill="#fff"/><text class="lt" x="{x}" y="{ly+24}" text-anchor="middle" font-size="19" font-weight="700" fill="#0d0f10">{n}</text></a>'
    screws = "".join(f'<g transform="translate({x} {y})"><circle r="9" fill="#8d979e"/><path d="M-6 -3L6 3" stroke="#0d0f10" stroke-width="3"/></g>' for x in (18, 646) for y in (222, 498))
    return f'''<svg viewBox="0 0 664 720" preserveAspectRatio="xMidYMid slice" role="group" aria-label="Patch panel with a labelled port for each service" font-family="Archivo,Arial,sans-serif">
<defs><linearGradient id="m" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a3848"/><stop offset="1" stop-color="#151f2b"/></linearGradient></defs>
<path d="M0 -200H34V920H0zM630 -200H1200V920H630z" fill="#26364a"/><path d="M34 -200h6V920h-6zM624 -200h6V920h-6z" fill="#3a4d64"/>
{"".join(f'<rect x="{x}" y="{y}" width="14" height="14" rx="2" fill="#0d1520"/>' for x in (10,640) for y in range(-180,900,54) if not 180<y<520)}
<rect x="0" y="204" width="1200" height="326" fill="#0d0f10" opacity=".22"/>
<rect x="0" y="196" width="1200" height="324" fill="url(#m)"/><path d="M0 198H1200" stroke="#52667e" stroke-width="4"/>
{screws}{cab}{mod}</svg>'''

LOGO = '<svg width="34" height="34" viewBox="0 0 34 34" aria-hidden="true"><rect width="34" height="34" rx="6" fill="#17396b"/><path d="M8 7h18v14h-4v5H12v-5H8z" fill="#fff"/><path d="M12.5 10v6M17 10v6M21.500 10v6" stroke="#7db1ff" stroke-width="2.600"/></svg>'

fmt = lambda p: f"{p[:3]} {p[3:8]} {p[8:]}"
WA = f"https://wa.me/{WHATSAPP}?text=" + "Hello%20Cloud%20AI%20Edge%2C%20I%20have%20an%20enquiry."
tels = lambda: "".join(f'<li><a href="tel:{p}">{fmt(p)}</a></li>' for p in PHONES)
def social():
    live = "".join(f'<a href="{e(v)}" rel="me noopener">{k}</a>' for k, v in SOCIAL.items() if v)
    slots = "".join(f"<span>{k} (link needed)</span>" for k, v in SOCIAL.items() if not v)
    return f'<div class="social"><a href="{WA}">WhatsApp</a>{live}<!--S-->{slots}<!--/S--></div>'

def contact_lines():
    return ('<div class="callcard red"><p>Phone</p>' + "".join(f'<p class="big"><a href="tel:{p}">{fmt(p)}</a></p>' for p in PHONES) +
            f'<p>WhatsApp</p><p class="big"><a href="{WA}">{fmt("+" + WHATSAPP)}</a></p><p>Email</p><p class="big"><a href="mailto:{EMAIL}">{EMAIL}</a></p><p>Office</p><p class="big">{CITY}, {REGION}</p></div>')

def org():
    o = {"@type": "ProfessionalService", "@id": DOMAIN + "/#business", "name": NAME, "url": DOMAIN + "/", "email": EMAIL,
         "logo": DOMAIN + "/assets/og.png", "image": DOMAIN + "/assets/og.png",
         "areaServed": {"@type": "Country", "name": "India"},
         "description": "IT services on Azure, AWS and Google Cloud, server and firewall support, and IT certification training.",
         "knowsAbout": [s["name"] for s in SERVICES]}
    o["telephone"] = PHONES
    o["address"] = {"@type": "PostalAddress", "addressLocality": CITY, "addressRegion": REGION, "addressCountry": "IN"}
    if any(SOCIAL.values()): o["sameAs"] = [v for v in SOCIAL.values() if v]
    return o

def faq_html(faqs, h="Questions people ask"):
    d = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faqs)
    return f'<section class="band"><div class="in two"><h2>{h}</h2><div class="faq">{d}</div></div></section>'
faq_ld = lambda f: {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in f]}

def cta(h, p, b="Send an enquiry"):
    return f'<section class="band red cta"><div class="in"><div><h2>{h}</h2><p>{p}</p></div><div class="acts"><a class="btn" href="contact.html">{b}</a><a class="btn alt" href="{WA}">Chat on WhatsApp</a></div></div></section>'

def page(slug, title, desc, body, ld=(), crumbs=(), cur="", index=True):
    full = title if NAME in title else f"{title} | {NAME}"
    graph = [org(), {"@type": "WebSite", "@id": DOMAIN + "/#website", "url": DOMAIN + "/", "name": NAME, "inLanguage": "en-IN"}] + list(ld)
    if crumbs:
        trail = [("Home", "index")] + list(crumbs)
        graph.append({"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": url(s)} for i, (n, s) in enumerate(trail)]})
    mega = '<button class="caret" type="button" aria-expanded="false" aria-label="Show all services"></button><div class="mega"><div class="in">' + "".join(f"<div><b>{g}</b><ul>" + "".join(f'<li><a href="{u(s["slug"])}">{s["name"]}</a></li>' for s in SERVICES if s["group"] == g) + "</ul></div>" for g in (G1, G2, G3)) + "</div></div>"
    nav = "".join(f'<li{" class=has" if s=="it-services" else ""}><a {"class=btn " if s=="contact" else ""}href="{u(s)}"{" aria-current=page" if s==cur else ""}>{n}</a>{mega if s=="it-services" else ""}</li>' for n, s in
                  [("Services","it-services"),("Certifications","it-certification-training"),("Training","it-training"),("About","about"),("Contact us","contact")])
    li = lambda xs: "".join(f'<li><a href="{u(s)}">{n}</a></li>' for n, s in xs)
    foot = f'''<footer><div class="in"><div class="cols"><div><a class="logo" href="index.html">{LOGO}{NAME}</a><p>Cloud, server and network services, and the training to run them, from {CITY}, {REGION}.</p><ul class="reach">{tels()}<li><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul>{social()}</div>
{"".join(f"<div><h2>{g}</h2><ul>" + li([(s["name"], s["slug"]) for s in SERVICES if s["group"] == g]) + "</ul></div>" for g in (G1, G2, G3))}
<div><h2>Training</h2><ul>{li([("Training programmes","it-training")]+[(c["name"]+" certification", c["slug"]) for c in CERTS])}{li([("About","about"),("Feedback","feedback"),("Privacy","privacy-policy")])}</ul></div></div>
<div class="legal"><p>© {YEAR} {NAME}. Microsoft, Azure, AWS, Google Cloud, Red Hat, Fortinet, Palo Alto Networks, Cisco, CompTIA and other names are trademarks of their owners. {NAME} is independent, and their mention does not imply endorsement or partnership.</p></div></div></footer>'''
    base = '<base href="/">' if slug == "404" else ""
    html = f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">{base}
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(full)}</title>
<!--PREVIEW-->
<meta name="description" content="{e(desc)}">
<meta name="robots" content="{"index,follow,max-image-preview:large" if index else "noindex"}">
{f'<link rel="canonical" href="{url(slug)}">' if index else ""}
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}"><meta property="og:locale" content="en_IN">
<meta property="og:title" content="{e(full)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url(slug)}">
<meta property="og:image" content="{DOMAIN}/assets/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0d1520">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..800&display=swap">
<link rel="stylesheet" href="assets/style.css">
<script>document.documentElement.classList.add('js')</script>
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":graph},ensure_ascii=False).replace("</","<\\/")}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="strip"><div class="in">{"".join(f'<a href="tel:{p}">{fmt(p)}</a>' for p in PHONES)}<a class="mail" href="mailto:{EMAIL}">{EMAIL}</a><span class="push">{CITY}, {REGION}</span></div></div>
<header><div class="in"><a class="logo" href="index.html">{LOGO}{NAME}</a><button class="menu" type="button" aria-expanded="false" aria-controls="nav">Menu</button><nav id="nav" aria-label="Main"><ul>{nav}</ul></nav></div></header>
<main id="main">
{body}
</main>
{foot}
<div class="quick"><a class="ph" href="tel:{PHONES[0]}">Call us</a><a href="{WA}">WhatsApp</a></div>
<script src="assets/site.js" defer></script>
</body>
</html>'''
    PAGES.append((slug, html, index))

def top(h1, intro, crumbs, btn="Discuss your requirement"):
    t = "".join(f'<li><a href="{u(s)}">{n}</a></li>' for n, s in [("Home","index")]+crumbs[:-1]) + f'<li aria-current="page">{crumbs[-1][0]}</li>'
    b = f'<div class="acts"><a class="btn" href="contact.html">{btn}</a></div>' if btn else ""
    return f'<section class="band steel top"><div class="in"><nav-c class="crumb" role="navigation" aria-label="Breadcrumb"><ol>{t}</ol></nav-c><h1>{h1}</h1><p class="lead">{intro}</p>{b}</div></section>'

def index_rows(h="h3"):
    out = ""
    for g in (G1, G2, G3):
        out += f'<div class="idx"><{h}>{g}</{h}><ul>' + "".join(f'<li><a href="{u(s["slug"])}"><b>{s["name"]}</b><span>{s["short"]}</span></a></li>' for s in SERVICES if s["group"] == g) + "</ul></div>"
    return out
steps = lambda xs: '<ol class="steps">' + "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in xs) + "</ol>"
rel = lambda xs: '<div class="rel">' + "".join(f'<a href="{u(s)}"><b>{n}</b><span>{t}</span></a>' for n, s, t in xs) + "</div>"

HOW = [("Talk","A short call about what you run, what hurts and what you want to change."),
       ("Review","Read-only access, a look at the facts and a written list of findings."),
       ("Propose","A fixed scope with price, timeline, risks and who does what."),
       ("Deliver","Work in agreed windows, then documentation and handover or ongoing support.")]

def cert_overview():
    rows = "".join(f'<tr><td><a href="{u(c["slug"])}">{c["name"]}</a></td><td>{", ".join(x)}</td><td>{w}</td></tr>' for c, x, w in [
        (CERTS[0], ["AZ-900","AZ-104","AZ-305","AZ-400","SC-500"], "Administrators, architects and DevOps engineers"),
        (CERTS[1], ["CLF-C02","SAA-C03","SOA-C03","DVA-C03"], "Cloud engineers and developers"),
        (CERTS[2], ["Associate Cloud Engineer","Professional Cloud Architect"], "Cloud and data teams"),
        (CERTS[3], ["EX200","EX294","AZ-802"], "System administrators"),
        (CERTS[4], ["CCNA","NSE 4","Security+"], "Network and security engineers")])
    return f'<table><thead><tr><th>Track</th><th>Exams include</th><th>Good for</th></tr></thead><tbody>{rows}</tbody></table>'

def feedback_block():
    q = "".join(f"<figure><blockquote>{e(t)}</blockquote><figcaption>{e(n)}, {e(r)}</figcaption></figure>" for t, n, r in FEEDBACK)
    if q: q = f'<div class="quotes">{q}</div>'
    return f'<h2>{"What customers say" if q else "Tell us how we did"}</h2>{q}<p class="lead">Worked or trained with us? Your feedback goes straight to the people who did the work, and we publish it only if you agree.</p><div class="acts"><a class="btn" href="feedback.html">Give feedback</a></div>'

# ---- Home
page("index", f"IT Services and IT Training in {CITY}, India | {NAME}",
 "IT services in Noida: Azure, AWS and Google Cloud, servers, firewalls, networks and IT audits, plus IT certification training across India.",
 f'''<section class="hero"><div class="in"><div class="say"><h1>IT services for cloud, servers and networks, and training to run them</h1>
<p class="lead">We set up and support Azure, AWS, Google Cloud, Windows, Linux and firewalls for businesses in India. We also train the people who look after them.</p>
<div class="acts"><a class="btn" href="{WA}">Chat on WhatsApp</a><a class="btn alt" href="#services">View services</a></div><p class="ring">Or call <a href="tel:{PHONES[0]}">{fmt(PHONES[0])}</a></p></div>
<div class="panel">{panel()}</div></div></section>
<section class="band steel"><div class="in"><h2>Where most businesses start</h2>{rel([("Move to the cloud","cloud-migration-services","Servers and applications moved to Azure, AWS or Google Cloud in small, tested steps."),("Close security gaps","firewall-network-security","Firewall rules, VPN access and network zones reviewed and put in order."),("Find out where you stand","it-audit-security-assessment","An IT audit with findings ranked by risk and a practical fix list."),("Be able to recover","backup-disaster-recovery","Backups that ransomware cannot change, proven by restore tests.")])}</div></section>
<section class="band" id="services"><div class="in"><h2>IT services we provide</h2><p class="lead">Hire us for one project or for ongoing support. Each page explains what is included and the signs that you need it.</p>{index_rows()}</div></section>
<section class="band steel"><div class="in"><h2>How a project runs</h2>{steps(HOW)}</div></section>
<section class="band black"><div class="in"><h2>IT certification training</h2><p class="lead">Vendors changed many exams in 2026. Our tracks follow the current versions.</p>{cert_overview()}<p class="small">Exam list last checked December 2026. Confirm on the vendor's website before you book.</p></div></section>
<section class="band"><div class="in"><h2>Training that fits how you learn</h2>{rel([("For individuals","it-training","Live sessions, labs and a study plan towards one certification."),("For companies","it-training","A batch built around your own platforms, tools and working hours."),("For career changers","it-training","Networking, Linux and cloud basics before any exam.")])}</div></section>
<section class="band steel"><div class="in">{feedback_block()}</div></section>
{faq_html(HOME_FAQS)}
{cta("Tell us what you run today","A few lines about your servers, cloud or training goal is enough to start.")}''',
 ld=[faq_ld(HOME_FAQS)])

# ---- Services hub and pages
page("it-services", "IT Services: Cloud, Servers, Firewall and DevOps",
 "IT services for businesses in India: Azure, AWS, GCP, servers, firewalls, Wi-Fi, cabling, CCTV, audits, migration, DevOps and backup.",
 top("IT services for cloud, servers and networks","Pick the service closest to your problem. If you are not sure which it is, describe the symptom and we will point you to the right one.",[("Services","it-services")])
 + f'<section class="band"><div class="in">{index_rows("h2").replace("margin-top:44px","")}</div></section><section class="band steel"><div class="in"><h2>How a project runs</h2>{steps(HOW)}</div></section>'
 + cta("Not sure where to start?","Describe the problem in your own words. We will suggest a first step."),
 ld=[{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"name":s["name"],"url":url(s["slug"])} for i,s in enumerate(SERVICES)]}],
 crumbs=[("Services","it-services")], cur="it-services")

TRAIN = {"azure-cloud-services":0,"aws-cloud-services":1,"google-cloud-services":2,"windows-server-support":3,"linux-server-support":3,"firewall-network-security":4,"devops-services":0}
for s in SERVICES:
    c = [("Services","it-services"),(s["name"],s["slug"])]
    r = [(S[x]["name"], x, S[x]["short"]) for x in s["rel"]]
    if s["slug"] in TRAIN:
        t = CERTS[TRAIN[s["slug"]]]; r.append((t["name"]+" training", t["slug"], "Certification training for your own team."))
    page(s["slug"], s["title"], s["desc"],
     top(s["h1"], s["intro"], c)
     + f'<section class="band"><div class="in two"><h2>What is included</h2><div class="incl">{"".join(f"<div><h3>{a}</h3><p>{b}</p></div>" for a,b in s["inc"])}</div></div></section>'
     + f'<section class="band steel"><div class="in two"><h2>Signs you need this</h2><ul class="ticks">{"".join(f"<li>{x}</li>" for x in s["signs"])}</ul></div></section>'
     + faq_html(s["faqs"], f'{s["name"]}: common questions')
     + f'<section class="band steel"><div class="in"><h2>Related services</h2>{rel(r)}</div></section>'
     + cta("Get a second opinion on your setup","Tell us what you have and what worries you. We will reply with questions or a suggested first step."),
     ld=[{"@type":"Service","name":s["name"]+" services" if "services" not in s["name"] else s["name"],"serviceType":s["name"],"description":s["desc"],"url":url(s["slug"]),"provider":{"@id":DOMAIN+"/#business"},"areaServed":{"@type":"Country","name":"India"}}, faq_ld(s["faqs"])],
     crumbs=c, cur="it-services")

# ---- Certifications
page("it-certification-training", "IT Certification Training: Azure, AWS, GCP, Linux",
 "Certification training for Azure, AWS, Google Cloud, Linux, Windows Server and firewalls, based on the current exam versions. Compare the tracks.",
 top("IT certification training","Choose a track by the systems you want to work with. Each page lists the current exams, a sensible order and the labs you will do.",[("Certifications","it-certification-training")],"Ask about a course")
 + f'<section class="band"><div class="in"><h2>Compare the tracks</h2>{cert_overview()}<p class="small">Exam list last checked December 2026. Confirm on the vendor\'s website before you book.</p></div></section>'
 + '<section class="band steel"><div class="in two"><h2>How we prepare you</h2><ul class="ticks"><li>Start with a short skills check, so you do not repeat what you know</li><li>Follow the public exam objectives, one topic at a time</li><li>Practise each topic in a lab, not only on slides</li><li>Answer original practice questions, with the reasons explained</li><li>Never use exam dumps, which break vendor rules and can cost you the certification</li></ul></div></section>'
 + cta("Not sure which exam to take?","Tell us your current role and the one you want next.","Ask for advice"),
 crumbs=[("Certifications","it-certification-training")], cur="it-certification-training")
for k in CERTS:
    c = [("Certifications","it-certification-training"),(k["name"],k["slug"])]
    rows = "".join(f'<tr><td>{a}</td><td data-l="Exam">{b}</td><td data-l="Level">{l}</td><td data-l="Suits">{w}</td></tr>' for a,b,l,w in k["rows"])
    page(k["slug"], k["title"], k["desc"],
     top(k["h1"], k["intro"], c, "Ask about the next batch")
     + f'<section class="band"><div class="in"><h2>Current exams</h2><table><thead><tr><th>Certification</th><th>Exam</th><th>Level</th><th>Suits</th></tr></thead><tbody>{rows}</tbody></table><p class="note">{k["note"]}</p><p class="small">Last checked December 2026. Exams are set and sold by the vendor, and its website has the final word on versions and fees.</p></div></section>'
     + f'<section class="band black"><div class="in"><h2>A sensible order</h2>{steps(k["path"])}</div></section>'
     + f'<section class="band steel"><div class="in two"><h2>Labs you will work through</h2><ul class="ticks">{"".join(f"<li>{x}</li>" for x in k["labs"])}</ul></div></section>'
     + faq_html(k["faqs"], "Exam questions, answered")
     + f'<section class="band steel"><div class="in"><h2>Other tracks</h2>{rel([(o["name"],o["slug"],"Exams: "+", ".join(dict.fromkeys(r[1] if r[1]!="By name" else r[0] for r in o["rows"][:3]))) for o in CERTS if o is not k])}</div></section>'
     + cta("Plan your certification","Share your experience and target exam. We will suggest a study plan.","Ask about training"),
     ld=[{"@type":"Course","name":k["h1"],"description":k["desc"],"url":url(k["slug"]),"provider":{"@id":DOMAIN+"/#business"}}, faq_ld(k["faqs"])],
     crumbs=c, cur="it-certification-training")

# ---- Training
TF = [("Who is the training for?","Working administrators, support engineers, developers, students and company teams. Each track states the level it suits."),
      ("What do I need to join?","A laptop, a stable internet connection and, for cloud tracks, an account with the cloud provider. We show you how to set spending limits before the first lab."),
      ("Can you train our whole team?","Yes. We agree the topics, dates and lab environment with you first, and can base exercises on the kind of systems you run."),
      ("What do courses cost?","Fees depend on the track, the format and the batch size. Ask us for the current fee. Vendor exam fees are separate.")]
PROG = [("Cloud administration","Azure, AWS or Google Cloud","Networks, virtual machines, storage, identity, monitoring and backup"),
        ("DevOps engineering","Azure DevOps, GitHub Actions, Terraform, Kubernetes","Pipelines, infrastructure as code, containers and releases"),
        ("Linux administration","RHEL, Ubuntu","Command line, services, storage, security and Ansible"),
        ("Windows Server administration","Active Directory, Hyper-V, PowerShell","Domains, policy, patching and hybrid identity"),
        ("Firewall and network security","Fortinet, Palo Alto Networks, Cisco","Routing, policies, NAT, VPN and logs"),
        ("IT foundations","Networking, operating systems, cloud basics","For beginners, before choosing a specialism")]
page("it-training", "IT Training: Cloud, DevOps, Linux and Firewall",
 "Hands-on IT training for individuals and company teams: cloud administration, DevOps, Linux, Windows Server and firewalls. Ask about dates.",
 top("IT training for individuals and company teams","Learn by building and fixing real systems. Work towards a certification, or simply get better at the job you have.",[("Training","it-training")],"Ask about dates and fees")
 + '<section class="band"><div class="in"><h2>Training programmes</h2><table><thead><tr><th>Programme</th><th>Tools</th><th>What you will cover</th></tr></thead><tbody>'+"".join(f'<tr><td>{a}</td><td data-l="Tools">{b}</td><td data-l="Covers">{d}</td></tr>' for a,b,d in PROG)+'</tbody></table></div></section>'
 + f'<section class="band black"><div class="in"><h2>How corporate training works</h2>{steps([("Agree the goal","What should your team be able to do afterwards?"),("Check the starting point","A short skills check decides the level."),("Train and practise","Live sessions, each followed by a lab."),("Review","A final exercise and a note on what to practise next.")])}</div></section>'
 + faq_html(TF, "Before you join")
 + f'<section class="band steel"><div class="in"><h2>Prepare for an exam</h2>{rel([(o["name"],o["slug"],"Exams, study order and labs.") for o in CERTS])}</div></section>'
 + cta("Plan training for yourself or your team","Tell us the topic, the number of people and your preferred timing.","Ask about training"),
 ld=[faq_ld(TF)], crumbs=[("Training","it-training")], cur="it-training")

# ---- About, contact, privacy, 404
page("about", f"About {NAME}: IT Services and Training",
 "Cloud AI Edge is a Noida-based provider of cloud, server and network services and IT training. Read how we work and what you can expect from us.",
 top(f"About {NAME}","We do two things that support each other: we run cloud, server and network projects, and we teach the skills behind them.",[("About","about")],None)
 + '<section class="band"><div class="in two"><h2>What you can expect</h2><div class="incl">'+"".join(f"<div><h3>{a}</h3><p>{b}</p></div>" for a,b in [
   ("Plain language","Findings and proposals you can follow without an engineer beside you."),("Written scope","Price, timeline and responsibilities agreed before work begins."),
   ("Least access","We ask for the smallest permissions that do the job, and you can remove them at any time."),("Your systems stay yours","Accounts, passwords and documentation remain in your name."),
   ("Independent advice","We compare Azure, AWS and Google Cloud on your workload."),("Honest training","Labs and original practice questions. No exam dumps and no pass guarantees.")])+'</div></div></section>'
 + f'<section class="band steel"><div class="in"><h2>Where to go next</h2>{rel([("IT services","it-services","All services, by category."),("Certification training","it-certification-training","Compare tracks and current exams."),("Training programmes","it-training","For individuals and company teams.")])}</div></section>'
 + cta("Work with us","Start with a short description of what you need."),
 crumbs=[("About","about")], cur="about")

SEND = f'''<div><div class="acts" style="margin-top:0"><button class="btn" type="submit" value="wa">Send on WhatsApp</button><button class="btn alt" type="submit" value="mail">Send by email</button></div><p class="small">This opens WhatsApp or your email app with the message filled in. It is sent when you press send there.</p></div>
<div id="out" tabindex="-1" hidden><b>Nothing opened?</b> Copy this message and send it to {fmt(PHONES[0])} or {EMAIL}.<pre id="text"></pre><a class="btn" id="go" href="{WA}">Open it again</a> <button class="btn alt" type="button" id="copy">Copy message</button></div>'''

page("feedback", "Customer and Trainee Feedback",
 "Share feedback on an IT project, support or training from Cloud AI Edge. Tell us what went well and what we should improve.",
 top("Give feedback","Tell us what went well and what we should do better. It takes about two minutes.",[("Feedback","feedback")],None)
 + f'''<section class="band"><div class="in two"><div><h2>What happens next</h2><p class="lead">We read every message. If something went wrong, tell us how to reach you and we will reply. We publish feedback only with your permission.</p></div>
<form id="feedback" data-title="Feedback"><div class="pair"><div><label for="name">Your name</label><input id="name" autocomplete="name" required></div><div><label for="contact">Phone or email (optional)</label><input id="contact"></div></div>
<div class="pair"><div><label for="about">What did we help with?</label><select id="about"><option>IT project</option><option>Ongoing support</option><option>Certification training</option><option>Corporate training</option><option>Something else</option></select></div>
<div><label for="rating">Overall rating</label><select id="rating" required><option value="">Choose a rating</option><option>5 - Excellent</option><option>4 - Good</option><option>3 - Fair</option><option>2 - Poor</option><option>1 - Very poor</option></select></div></div>
<div><label for="well">What went well?</label><textarea id="well" required></textarea></div><div><label for="improve">What should we improve? (optional)</label><textarea id="improve"></textarea></div>
<div><label for="publish">May we publish this?</label><select id="publish"><option>No, keep it private</option><option>Yes, with my name</option><option>Yes, without my name</option></select></div>
{SEND}</form></div></section>''', crumbs=[("Feedback","feedback")])

opts = "".join(f"<option>{o}</option>" for o in [s["name"] for s in SERVICES]+["Certification training","Corporate training","Feedback","Something else"])
page("contact", f"Contact {NAME}: IT Services and Training Enquiries",
 "Contact Cloud AI Edge about Azure, AWS, Google Cloud, servers, firewalls, managed IT support or certification training in India.",
 top("Contact us","Tell us what you run, what you need and when. Please leave out passwords and other confidential details.",[("Contact","contact")],None)
 + f'''<section class="band"><div class="in two"><div><h2>Call or write to us</h2>{contact_lines()}{social()}<p style="margin-top:26px">Already a customer or trainee? <a href="feedback.html">Use the feedback form</a> or <a href="#enquiry" data-feedback>send a quick note here</a>.</p></div>
<form id="enquiry" data-title="Enquiry"><div class="pair"><div><label for="name">Your name</label><input id="name" autocomplete="name" required></div><div><label for="company">Company (optional)</label><input id="company" autocomplete="organization"></div></div>
<div class="pair"><div><label for="email">Email</label><input id="email" type="email" autocomplete="email" required></div><div><label for="phone">Phone (optional)</label><input id="phone" type="tel" autocomplete="tel"></div></div>
<div><label for="topic">What is it about?</label><select id="topic">{opts}</select></div>
<div><label for="message">Your message</label><textarea id="message" required></textarea></div>
{SEND}</form></div></section>''',
 ld=[{"@type":"ContactPage","url":url("contact"),"name":"Contact "+NAME}], crumbs=[("Contact","contact")], cur="contact")

page("privacy-policy", "Privacy Policy",
 "How Cloud AI Edge handles the information you share through this website and by email, and how to ask for it to be corrected or deleted.",
 top("Privacy policy","What this website collects, why, and what you can ask us to do about it.",[("Privacy","privacy-policy")],None)
 + f'''<section class="band"><div class="in prose"><h2>What we receive</h2><p>If you call, email or message us on WhatsApp, we receive the details you choose to share, such as your name, company, contact details and message. The enquiry and feedback forms prepare a message in WhatsApp or your own email app and do not send anything to us by themselves. A draft is kept in your browser until you close the tab.</p>
<h2>How we use it</h2><p>We use your details to answer your enquiry and, if you become a customer or trainee, to deliver the service. We do not sell them. Feedback is published only if you say we may.</p>
<h2>Fonts and hosting</h2><p>This site loads its typeface from Google Fonts, so your browser connects to Google's servers. Our hosting provider may keep standard server logs. The site sets no advertising or analytics cookies.</p>
<h2>Your choices</h2><p>You can ask us what we hold about you, or ask us to correct or delete it, by writing to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p><p class="small">Last updated {datetime.date.today().strftime("%d %B %Y").lstrip("0")}.</p></div></section>''',
 crumbs=[("Privacy","privacy-policy")])

page("404", "Page not found", "This page does not exist.",
 f'<section class="band steel top"><div class="in"><h1>This page does not exist</h1><p class="lead">The address may have changed. Try the services or training pages, or tell us what you were looking for.</p><div class="acts"><a class="btn" href="it-services.html">See services</a><a class="btn alt" href="it-certification-training.html">See certifications</a></div></div></section>', index=False)

# ---- Write files
(ROOT/"assets/favicon.svg").write_text(LOGO.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1))
META = '<meta name="claude:search" content="Website for Cloud AI Edge, an IT services and training company in India. Visitors browse cloud, server and firewall services, compare certification tracks and send an enquiry or feedback by WhatsApp or email. Dark navy design with a calm blue accent and a patch panel picture.">'
for out, meta in (("public", ""), ("preview", META)):
    d = ROOT/out
    shutil.rmtree(d, ignore_errors=True); shutil.copytree(ROOT/"assets", d/"assets")
    for slug, html, _ in PAGES:
        html = html.replace("nav-c", "div").replace("<!--PREVIEW-->\n", meta + "\n" if meta else "")
        if meta: html = html.replace("<!--S-->", "").replace("<!--/S-->", "")
        else: html = re.sub("<!--S-->.*?<!--/S-->", "", html)
        (d/u(slug)).write_text(html)
P = ROOT/"public"
(P/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{url(s)}</loc><lastmod>{TODAY}</lastmod></url>\n" for s, _, i in PAGES if i) + "</urlset>\n")
(P/"robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
(P/".htaccess").write_text("""# Used by Apache hosting (most cPanel plans). Other hosts ignore it.
ErrorDocument 404 /404.html
<IfModule mod_rewrite.c>
RewriteEngine On
RewriteCond %{HTTP:X-Forwarded-Proto} !https
RewriteCond %{HTTPS} off
RewriteRule ^ https://cloudaiedge.in%{REQUEST_URI} [R=301,L]
RewriteCond %{HTTP_HOST} ^www\\. [NC]
RewriteRule ^ https://cloudaiedge.in%{REQUEST_URI} [R=301,L]
RewriteCond %{THE_REQUEST} \\s/index\\.html[\\s?] [NC]
RewriteRule ^index\\.html$ / [R=301,L]
</IfModule>
<IfModule mod_expires.c>
ExpiresActive On
ExpiresByType text/css "access plus 1 week"
ExpiresByType image/png "access plus 1 month"
ExpiresByType image/svg+xml "access plus 1 month"
</IfModule>
""")
print(len(PAGES), "pages")
