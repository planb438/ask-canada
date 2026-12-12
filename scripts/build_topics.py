"""Build one static guide page per Civic Hub topic (topics/<slug>/index.html),
a topics index page, and sitemap.xml. Runs daily after collect.py so every page
shows the latest official updates as plain HTML that search engines can read."""
import html, json, os
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://ask-canada.ca"
YT = "https://www.youtube.com/channel/UCpfnGIfxEx3qksNV-S2r40A"

TOPICS = [
  {"name": "Immigration & citizenship", "slug": "immigration-citizenship", "emoji": "🇨🇦",
   "title": "Immigration & citizenship in Canada: plain-language guide",
   "intro": "Visiting, moving to Canada, becoming a permanent resident or a citizen: what to know first, the official pages to use, and the latest changes from the Government of Canada.",
   "points": ["There are several ways to immigrate, including economic, family and refugee programs. Each has its own rules and documents.",
              "Permanent residents can apply for citizenship once they meet the requirements, including time lived in Canada. Use the official calculator to count your days.",
              "IRCC publishes current processing times. Check them right before you apply and while you wait.",
              "Use official websites only. Federal government sites end in canada.ca or gc.ca, and nobody can guarantee you a visa or a job."],
   "links": [("Immigrate to Canada", "https://www.canada.ca/en/immigration-refugees-citizenship/services/immigrate-canada.html"),
             ("Canadian citizenship", "https://www.canada.ca/en/immigration-refugees-citizenship/services/canadian-citizenship.html"),
             ("Check processing times", "https://www.canada.ca/en/immigration-refugees-citizenship/services/application/check-processing-times.html"),
             ("Free newcomer services near you", "https://ircc.canada.ca/english/newcomers/services/index.asp"),
             ("Report immigration scams or fraud", "https://www.canada.ca/en/immigration-refugees-citizenship/services/protect-fraud/report-fraud.html")],
   "faq": [("Do I need a lawyer or consultant to apply?", "No. You can apply yourself on the official IRCC website. If you want advice on your own case, use a lawyer or a licensed immigration consultant (RCIC)."),
           ("How do I know if an immigration website is real?", "Federal government websites end in canada.ca or gc.ca. The government will never ask you to pay with gift cards or cryptocurrency."),
           ("Where do I check how long my application will take?", "IRCC publishes processing times on its website. They change often, so check them again while you wait.")]},
  {"name": "Jobs & benefits", "slug": "jobs-benefits", "emoji": "💼",
   "title": "Jobs & benefits in Canada: find work and the support you qualify for",
   "intro": "How to find a job, what you need to work in Canada, and how to find the federal benefits you may qualify for, with the latest official updates.",
   "points": ["Job Bank is the Government of Canada's free job site. It has no hidden fees, and you don't need to register to search.",
              "You need a Social Insurance Number (SIN) to work or get government benefits. Keep it private and share it only when the law requires it, such as with your employer.",
              "Most people who aren't citizens or permanent residents need a work permit to work in Canada.",
              "The official Benefits Finder lists federal benefits you may qualify for, such as Employment Insurance, child benefits and dental care."],
   "links": [("Job Bank: find a job", "https://www.jobbank.gc.ca/findajob"),
             ("Jobs and the workplace", "https://www.canada.ca/en/services/jobs.html"),
             ("Social Insurance Number (SIN)", "https://www.canada.ca/en/employment-social-development/services/sin.html"),
             ("Benefits Finder", "https://www.canada.ca/en/services/benefits/finder.html"),
             ("All federal benefits", "https://www.canada.ca/en/services/benefits.html")],
   "faq": [("Is Job Bank free?", "Yes. Job Bank is run by the Government of Canada and is free for job seekers."),
           ("How do I find out which benefits I can get?", "Use the official Benefits Finder on canada.ca. It shows federal benefits only, so also check your province's website."),
           ("Should I share my SIN with a landlord?", "No. Share your SIN only when the law requires it, for example with your employer or the CRA.")],
   "video": ("Skilled trades in Canada", "https://www.youtube.com/watch?v=Tj7KQZeBqKY")},
  {"name": "Taxes & money", "slug": "taxes-money", "emoji": "🧾",
   "title": "Taxes & money in Canada: filing, benefits and banking basics",
   "intro": "Filing your taxes, getting the benefits tied to your return, opening a bank account and avoiding money scams, explained simply with official links.",
   "points": ["Canada's tax year is the calendar year. Most people file a return with the CRA each spring.",
              "You need to file every year to get, or keep getting, benefit and credit payments, even with little or no income.",
              "You have the right to open a basic bank account if you show acceptable ID, even without a job or money to deposit.",
              "The CRA will never ask you to pay with gift cards or cryptocurrency. Check the official scam alerts if a call or text seems off."],
   "links": [("CRA: newcomers to Canada", "https://www.canada.ca/en/revenue-agency/services/tax/international-non-residents/individuals-leaving-entering-canada-non-residents/newcomers-canada-immigrants.html"),
             ("Tax credits and benefits for individuals", "https://www.canada.ca/en/services/taxes/child-and-family-benefits.html"),
             ("Opening a bank account (FCAC)", "https://www.canada.ca/en/financial-consumer-agency/services/banking/opening-bank-account.html"),
             ("CRA scams and fraud", "https://www.canada.ca/en/revenue-agency/campaigns/fraud-scams")],
   "faq": [("Do I need to file taxes if I had no income?", "Often yes. Many benefits and credits, like the GST/HST credit, are based on your tax return, so filing can put money in your pocket."),
           ("Can a bank refuse to open an account for me?", "You have the right to open a basic account if you show acceptable ID. The FCAC explains your rights."),
           ("Someone says they're from the CRA and wants gift cards. Is it real?", "No. That's a scam. Hang up and report it to the Canadian Anti-Fraud Centre.")]},
  {"name": "Housing", "slug": "housing", "emoji": "🏠",
   "title": "Housing in Canada: renting, buying and federal housing help",
   "intro": "Renting safely, saving for a first home, and the federal programs and rebates that can help, plus the latest official housing news.",
   "points": ["Renting rules are set by each province, so your rights depend on where you live. Get the lease in writing and keep a record of every payment.",
              "Never pay a deposit for a place you haven't seen or verified.",
              "First-time buyers can look at the First Home Savings Account (FHSA), the Home Buyers' Plan and the home buyers' amount.",
              "The GST/HST new housing rebate can return part of the GST/HST paid on a new or substantially renovated home that is your main residence."],
   "links": [("Renting a home (CMHC)", "https://www.cmhc-schl.gc.ca/consumers/renting-a-home"),
             ("Housing: federal programs", "https://www.canada.ca/en/services/finance/manage/housing.html"),
             ("Housing benefits and rebates", "https://www.canada.ca/en/services/benefits/housing.html"),
             ("Benefits Finder", "https://www.canada.ca/en/services/benefits/finder.html")],
   "faq": [("Who sets the rules for renters?", "Each province and territory. Search your province's landlord and tenant board for your rights."),
           ("Is there a new rent relief payment?", "Be careful. The Government of Canada has warned about false claims of a new Canada Housing Benefit top-up. Check housing benefits on canada.ca."),
           ("What help is there for first-time buyers?", "Options include the First Home Savings Account, the Home Buyers' Plan and the home buyers' amount. Details are on canada.ca.")]},
  {"name": "Health", "slug": "health", "emoji": "🩺",
   "title": "Health care in Canada: health cards and coverage explained",
   "intro": "How public health insurance works in Canada, getting your provincial health card, and the latest official health updates.",
   "points": ["Each province and territory runs its own health insurance plan and issues its own health card.",
              "Who qualifies, and whether there is a waiting period, depends on where you live.",
              "Consider private coverage until your provincial plan starts.",
              "Federal programs like the Canadian Dental Care Plan have their own eligibility rules. The Benefits Finder can help."],
   "links": [("Health cards by province (Health Canada)", "https://www.canada.ca/en/health-canada/services/health-cards.html"),
             ("Benefits Finder (health and dental)", "https://www.canada.ca/en/services/benefits/finder.html")],
   "faq": [("Is health care free in Canada?", "Many medically necessary services are covered by your provincial or territorial plan once you qualify. What's covered and when coverage starts depends on your province."),
           ("How do I get a health card?", "Apply through your own province or territory. Health Canada links to each one."),
           ("Do I need private insurance?", "If your province has a waiting period, or you need things the public plan doesn't cover, private insurance can fill the gap.")]},
  {"name": "Travel & borders", "slug": "travel-borders", "emoji": "✈️",
   "title": "Travel & borders: entering Canada and travelling abroad",
   "intro": "What you need to enter Canada, official travel advice for trips abroad, and the latest updates on travel and the border.",
   "points": ["Depending on your passport, you may need an eTA or a visitor visa to enter Canada. Check before you book your flight.",
              "Apply for an eTA only on the Government of Canada website. Other sites may charge extra.",
              "Travel Advice and Advisories are the government's official guidance for destinations worldwide, covering safety, entry rules and health.",
              "Check the advice for your destination twice: once when planning and again shortly before you leave."],
   "links": [("Visit Canada", "https://www.canada.ca/en/immigration-refugees-citizenship/services/visit-canada.html"),
             ("Travel advice by destination", "https://travel.gc.ca/destinations")],
   "faq": [("Do I need an eTA or a visa?", "It depends on your passport and how you travel. Use the official tool on canada.ca to check."),
           ("Is that eTA website official?", "Only apply on canada.ca. Other sites look official but may charge extra fees."),
           ("Where do I check if a country is safe to visit?", "Use the Government of Canada's Travel Advice and Advisories at travel.gc.ca.")],
   "video": ("Canada eTA application guide", "https://www.youtube.com/watch?v=whgm0IUEkRM")},
  {"name": "Safety", "slug": "safety", "emoji": "🛡️",
   "title": "Safety in Canada: scams, fraud and emergency preparedness",
   "intro": "How to spot and report scams, what to do if you were defrauded, how to prepare for emergencies, and the latest official safety updates.",
   "points": ["Report all scams and fraud to the Canadian Anti-Fraud Centre, even if you didn't lose money.",
              "The Canadian Anti-Fraud Centre does not contact people to ask for money. Scammers sometimes pretend to be from it.",
              "If you gave personal or financial details by mistake, contact your bank and your local police.",
              "Be ready to take care of yourself for at least 72 hours in an emergency. Build a basic emergency kit."],
   "links": [("Canadian Anti-Fraud Centre", "https://www.antifraudcentre-centreantifraude.ca/index-eng.htm"),
             ("Report fraud and cybercrime", "https://antifraudcentre-centreantifraude.ca/report-signalez-eng.htm"),
             ("Scams and fraud (Government of Canada)", "https://www.canada.ca/be-scam-smart"),
             ("Emergency kits", "https://www.canada.ca/en/services/policing/emergencies/preparedness/get-prepared/emergency-kits.html")],
   "faq": [("Should I report a scam if I didn't lose money?", "Yes. The Canadian Anti-Fraud Centre asks people to report all scams, so it can warn others."),
           ("Someone from the 'Anti-Fraud Centre' says they can get my money back. Is it real?", "Be careful. The real centre does not contact people to ask for money. This is a known scam."),
           ("What goes in an emergency kit?", "Enough water, food and supplies for at least 72 hours. The Government of Canada has a full checklist.")]},
]

def e(s):
    return html.escape(str(s), quote=True)

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Ask Canada</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<link rel="icon" type="image/svg+xml" href="/assets/mark.svg">
<link rel="apple-touch-icon" href="/assets/icon-192.png">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://ask-canada.ca/assets/og.png">
<meta property="og:type" content="article">
<meta name="theme-color" content="#081F3D">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
{ld}
<style>
:root{{--bg:#081F3D;--card:#0F2D55;--ink:#fff;--mute:#B5C3D8;--acc:#FF4D63;--line:rgba(255,255,255,.08);--line2:rgba(255,255,255,.18)}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:var(--bg);color:var(--ink);line-height:1.6;-webkit-font-smoothing:antialiased}}
a{{color:inherit}}.c{{max-width:860px;margin:0 auto;padding:0 20px}}
nav.top{{position:sticky;top:0;z-index:10;background:rgba(8,31,61,.92);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}}
nav.top .c{{display:flex;align-items:center;gap:18px;height:64px;max-width:1080px}}
.brand{{display:flex;align-items:center;gap:10px;text-decoration:none;font-weight:800;font-size:18px}}.brand img{{width:34px;height:34px}}
.links{{display:flex;gap:18px;margin-left:auto;font-size:14.5px;font-weight:600}}.links a{{text-decoration:none;color:var(--mute)}}.links a:hover,.links a.on{{color:var(--ink)}}
header{{padding:48px 0 24px;background:radial-gradient(900px 420px at 85% -10%,#1a4f8a 0%,transparent 60%)}}
.crumb{{font-size:13.5px;color:var(--mute);margin-bottom:12px}}.crumb a{{text-decoration:none}}.crumb a:hover{{color:#fff}}
.eyebrow{{font-size:13px;font-weight:800;letter-spacing:1.6px;text-transform:uppercase;color:var(--acc)}}
h1{{font-size:clamp(30px,5vw,46px);line-height:1.1;letter-spacing:-1px;font-weight:800;margin:10px 0 14px}}
h2{{font-size:clamp(22px,3vw,28px);letter-spacing:-.5px;margin:40px 0 14px}}
.lead{{font-size:clamp(16px,2vw,18.5px);color:var(--mute)}}
.note{{margin-top:14px;font-size:14px;color:var(--mute)}}
ul.pts{{list-style:none}}ul.pts li{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 16px 14px 40px;margin-bottom:10px;position:relative}}
ul.pts li:before{{content:"";position:absolute;left:16px;top:22px;width:9px;height:9px;border-radius:2px;background:var(--acc)}}
.links2 a{{display:flex;justify-content:space-between;gap:12px;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:13px 16px;margin-bottom:8px;text-decoration:none;font-weight:600}}
.links2 a:hover{{border-color:var(--line2)}}.links2 a span{{color:var(--acc)}}
.item{{display:block;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 16px;margin-bottom:8px;text-decoration:none}}
.item:hover{{border-color:var(--line2)}}.item b{{display:block;font-size:15.5px;line-height:1.35}}.item span{{display:block;color:var(--mute);font-size:13.5px;margin-top:4px}}
details{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 18px;margin-bottom:10px}}summary{{cursor:pointer;font-weight:700}}details p{{color:var(--mute);margin-top:8px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px}}
.tile{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px;text-decoration:none;display:block}}.tile:hover{{border-color:var(--line2)}}
.tile b{{display:block;font-size:17px;margin:6px 0 4px}}.tile span{{color:var(--mute);font-size:14px}}.tile i{{font-style:normal;font-size:26px}}
.btn{{display:inline-flex;align-items:center;gap:8px;font-weight:700;font-size:15px;text-decoration:none;padding:12px 20px;border-radius:12px;background:var(--acc);color:#fff;margin-top:8px}}
.btn.s{{background:none;border:1px solid var(--line2)}}
.vid{{background:var(--card);border:1px solid var(--line2);border-radius:14px;padding:18px;display:flex;justify-content:space-between;align-items:center;gap:14px;flex-wrap:wrap}}
footer{{border-top:1px solid var(--line);padding:32px 0 44px;color:var(--mute);font-size:14px;margin-top:48px}}footer a{{text-decoration:none}}footer a:hover{{color:#fff}}
.small{{font-size:12.5px;opacity:.8;margin-top:12px}}
@media(max-width:720px){{.links{{display:none}}}}
</style>
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-K5TWK5W6"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());dataLayer.push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});</script>
</head>
<body>
<nav class="top"><div class="c">
  <a class="brand" href="/"><img src="/assets/mark.svg" alt="" width="34" height="34">Ask Canada</a>
  <div class="links"><a class="on" href="/topics/">Guides</a><a href="/civic.html">Civic Hub</a><a href="/#videos">Videos</a><a href="/#ask">Ask a question</a></div>
</div></nav>
"""

FOOT = """<footer><div class="c">
  <div>© {yr} Ask Canada · <a href="/">Home</a> · <a href="/topics/">All guides</a> · <a href="/civic.html">Civic Hub</a> · part of <a href="https://planb438.github.io/askauthority/">Ask Authority</a></div>
  <p class="small">Independent information site. Not affiliated with the Government of Canada. Not legal, tax or immigration advice. Always check the official page before you apply or pay. · Built by <a href="https://planb438.github.io/cloudkanata-site/">CloudKanata</a></p>
</div></footer>
</body>
</html>
"""

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"

def topic_page(t, items, updated):
    url = f"{SITE}/topics/{t['slug']}/"
    latest = [i for i in items if i.get("topic") == t["name"]][:10]
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}
    crumbs_ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Ask Canada", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Guides", "item": SITE + "/topics/"},
        {"@type": "ListItem", "position": 3, "name": t["name"], "item": url}]}
    out = [HEAD.format(title=e(t["title"]), desc=e(t["intro"]), url=url, ld=ld(faq_ld) + "\n" + ld(crumbs_ld))]
    out.append(f'<header><div class="c"><div class="crumb"><a href="/">Ask Canada</a> › <a href="/topics/">Guides</a> › {e(t["name"])}</div>'
               f'<div class="eyebrow">{t["emoji"]} {e(t["name"])}</div><h1>{e(t["title"])}</h1><p class="lead">{e(t["intro"])}</p>'
               f'<p class="note">Rules, fees and processing times change. Always confirm on the official page before you apply or pay. Updates last checked {e(updated)}.</p></div></header>')
    out.append('<main class="c">')
    out.append('<h2>What to know first</h2><ul class="pts">' + "".join(f"<li>{e(p)}</li>" for p in t["points"]) + "</ul>")
    out.append('<h2>Official pages to use</h2><div class="links2">' + "".join(
        f'<a href="{e(u)}" target="_blank" rel="noopener">{e(n)} <span>→</span></a>' for n, u in t["links"]) + "</div>")
    out.append(f'<h2>Latest official updates: {e(t["name"])}</h2>')
    if latest:
        out.append("".join(f'<a class="item" href="{e(i["link"])}" target="_blank" rel="noopener"><b>{e(i["title"])}</b>'
                           f'<span>{e(i["published"])} · {e(i["source"])}</span></a>' for i in latest))
    else:
        out.append('<p class="note">No new updates on this topic right now.</p>')
    out.append(f'<a class="btn s" href="/civic.html?topic={e(t["name"])}">See every {e(t["name"])} update →</a>')
    if t.get("video"):
        vt, vu = t["video"]
        out.append(f'<h2>Watch the explainer</h2><div class="vid"><div><b>{e(vt)}</b><div class="note" style="margin:4px 0 0">A short video from our YouTube channel.</div></div>'
                   f'<a class="btn" href="{e(vu)}" target="_blank" rel="noopener">Watch on YouTube</a></div>')
    out.append('<h2>Common questions</h2>' + "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in t["faq"]))
    others = [o for o in TOPICS if o is not t]
    out.append('<h2>More guides</h2><div class="grid">' + "".join(
        f'<a class="tile" href="/topics/{o["slug"]}/"><i>{o["emoji"]}</i><b>{e(o["name"])}</b></a>' for o in others) + "</div>")
    out.append(f'<h2>Get new guides first</h2><p class="lead">We turn the most useful updates into short videos.</p><a class="btn" href="{YT}?sub_confirmation=1" target="_blank" rel="noopener">Subscribe on YouTube</a>')
    out.append("</main>")
    out.append(FOOT.format(yr=date.today().year))
    return "".join(out)

def index_page(items, updated):
    url = SITE + "/topics/"
    out = [HEAD.format(title="Guides: life in Canada, explained simply", desc="Plain-language guides to immigration, jobs and benefits, taxes, housing, health, travel and safety in Canada, each with official links and the latest government updates.", url=url, ld="")]
    out.append('<header><div class="c"><div class="crumb"><a href="/">Ask Canada</a> › Guides</div><div class="eyebrow">Guides</div>'
               '<h1>Life in Canada, explained simply.</h1><p class="lead">Pick a topic. Each guide covers what to know first, the official pages to use, and the latest updates from the Government of Canada.</p></div></header>')
    out.append('<main class="c"><div class="grid" style="margin-top:12px">')
    for t in TOPICS:
        n = sum(1 for i in items if i.get("topic") == t["name"])
        out.append(f'<a class="tile" href="/topics/{t["slug"]}/"><i>{t["emoji"]}</i><b>{e(t["name"])}</b><span>{n} recent official updates</span></a>')
    out.append("</div></main>")
    out.append(FOOT.format(yr=date.today().year))
    return "".join(out)

def link_home():
    """Add 'Guides' links to the home page once (safe to run every day)."""
    p = os.path.join(ROOT, "index.html")
    s = open(p, encoding="utf-8").read()
    if 'href="/topics/"' in s:
        return
    s = s.replace('<a href="#topics">Topics</a><a href="/civic.html">Civic Hub</a>', '<a href="#topics">Topics</a><a href="/topics/">Guides</a><a href="/civic.html">Civic Hub</a>', 1)
    s = s.replace('with the official page for each one.</p>', 'with the official page for each one. Want more detail? <a href="/topics/" style="color:#FF4D63;font-weight:700">Read the full guides →</a></p>', 1)
    s = s.replace('<a class="btn p" href="/civic.html">Open the Civic Hub →</a></div>', '<a class="btn p" href="/civic.html">Open the Civic Hub →</a><a class="btn s" href="/topics/">Browse guides by topic</a></div>', 1)
    open(p, "w", encoding="utf-8").write(s)

def main():
    data = json.load(open(os.path.join(ROOT, "data", "updates.json")))
    items = sorted(data.get("items", []), key=lambda i: i.get("published", ""), reverse=True)
    updated = data.get("updated", "")[:10] or date.today().isoformat()
    today = date.today().isoformat()
    for t in TOPICS:
        d = os.path.join(ROOT, "topics", t["slug"])
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(topic_page(t, items, updated))
    open(os.path.join(ROOT, "topics", "index.html"), "w", encoding="utf-8").write(index_page(items, updated))
    urls = [("/", "weekly"), ("/civic.html", "daily"), ("/topics/", "daily")] + [(f"/topics/{t['slug']}/", "daily") for t in TOPICS]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sm += [f"  <url><loc>{SITE}{p}</loc><lastmod>{today}</lastmod><changefreq>{f}</changefreq></url>" for p, f in urls]
    sm.append("</urlset>")
    open(os.path.join(ROOT, "sitemap.xml"), "w").write("\n".join(sm) + "\n")
    link_home()
    print(f"built {len(TOPICS)} topic pages + index + sitemap ({len(urls)} urls)")

if __name__ == "__main__":
    main()
