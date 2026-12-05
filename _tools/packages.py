# Builds packages.html (software packages with starting prices) and partners.html (our brands and partner products),
# using pricing.html as the page shell. Also adds a "Starting prices" link to pricing.html (idempotent).
# Prices are starting points, set Dec 2026 from US small-business market ranges; the owner edits them here.
# Run:  python3 _tools/packages.py && python3 _tools/chrome.py && python3 _tools/seo.py && python3 _tools/blog.py
import os, re, html
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = 'https://datasparktech.com'
esc = lambda s: html.escape(s, quote=True)

# ---------------- software packages ----------------
# (anchor, title, intro, [(name, price, unit, blurb, [includes], contact service value)])
GROUPS = [
 ('build', 'Build', 'New software, shaped around how your business actually works.', [
  ('Workflow automation', '$2,500', 'starting at', 'Automate one repetitive process end to end, using the tools you already have.',
   ['One workflow, up to 2 connected tools', 'Approvals, notifications and data sync', 'Error alerts and a short handover guide', '30 days of fixes after launch'], 'Workflow automation'),
  ('API integration', '$4,000', 'starting at', 'Two systems that finally talk to each other, so nobody retypes data.',
   ['Two-way sync between 2 systems (CRM, ERP, payments, accounting)', 'Field mapping and duplicate handling', 'Logging and retry on failures', '30 days of fixes after launch'], 'API integrations'),
  ('Data dashboard', '$3,500', 'starting at', 'The numbers you check every week, in one place and always current.',
   ['Connect up to 3 data sources', 'Up to 8 charts or KPIs built around your decisions', 'Scheduled email reports', 'Training for your team'], 'Data analytics/dashboarding'),
  ('Customer or partner portal', '$15,000', 'starting at', 'A secure portal for customers, partners or staff, built to your process.',
   ['Logins, roles and permissions', 'Your forms, records and documents', 'Integration with your CRM or accounting tool', 'Milestones you approve as we build'], 'CRM/portal development'),
  ('Mobile app (MVP)', '$25,000', 'starting at', 'An iOS and Android app for a focused first release.',
   ['React Native app for iOS and Android', 'Sign-in, core screens and push notifications', 'App Store and Play Store submission', '60 days of fixes after launch'], 'Mobile app development'),
 ]),
 ('ai', 'AI', 'Practical AI that saves hours, with guardrails and no hype.', [
  ('AI readiness assessment', '$1,500', 'fixed price', 'Find out where AI will actually save time in your business, and what to leave alone.',
   ['Interviews with your team and a review of your tools', 'Ranked list of use cases with effort and payback', 'Data and privacy risks flagged', 'Delivered in about 2 weeks'], 'AI & machine learning solutions'),
  ('AI assistant on your documents', '$5,000', 'starting at', 'A private assistant that answers questions from your policies, manuals or knowledge base.',
   ['Trained on your documents, with sources shown', 'Website, Slack or Teams', 'Admin controls and usage reporting', 'Model usage billed at cost'], 'Generative AI & LLM integration'),
  ('Document and email automation', '$6,000', 'starting at', 'Read, sort and draft: invoices, intake forms, emails and reports.',
   ['Extract data from PDFs and emails', 'Human review before anything is sent', 'Connected to your existing systems', '30 days of tuning after launch'], 'Generative AI & LLM integration'),
 ]),
 ('operate', 'Operate', 'Cloud, quality and support after launch.', [
  ('Cloud setup or migration', '$5,000', 'starting at', 'Move to AWS, Azure or Google Cloud, or tidy up what you already run.',
   ['Architecture, access (IAM) and cost review', 'Low-downtime migration plan', 'Backups and monitoring set up', 'Post-migration tuning'], 'Cloud setup & migration'),
  ('QA and test automation', '$3,000', 'starting at', 'Automated tests so new releases stop breaking old features.',
   ['Test plan for your key user journeys', 'Automated regression suite', 'Runs on every release', 'Bug reports your developers can act on'], 'QA/testing'),
 ]),
]
RETAINERS = [
 ('Essential support', '$600', '/month', ['Up to 5 hours a month', 'Bug fixes, updates and security patches', 'Uptime monitoring', 'Reply within 1 business day']),
 ('Growth', '$1,500', '/month', ['Up to 15 hours a month', 'Small features and improvements', 'Monthly check-in call', 'Reply within 1 business day, outages same day'], True),
 ('Priority', '$3,800', '/month', ['Up to 40 hours a month', 'A named lead engineer', 'Weekly check-in', 'Outages handled within 4 business hours']),
]
EXTRAS = [('Paid discovery and fixed quote', '$750', 'A scoping workshop, written plan and fixed price. Credited in full if you go ahead within 60 days.'),
          ('Hourly work', '$95/hour', 'For small, one-off jobs. Billed in 15-minute steps, quoted before we start.'),
          ('Dedicated engineer', 'from $5,500/month', 'A full-time engineer on your team, in your tools and standups. Month to month.')]

def card(name, price, unit, blurb, inc, svc):
    return f'''<div class="price-card">
        <span class="pill">{esc(unit.upper())}</span>
        <h3>{esc(name)}</h3>
        <div class="pk-price">{esc(price)}</div>
        <p class="desc">{esc(blurb)}</p>
        <ul>{''.join(f'<li>{esc(i)}</li>' for i in inc)}</ul>
        <a href="contact.html?service={html.escape(svc)}&amp;package={html.escape(name)}" class="btn btn-ghost-dark btn-block">Start this project</a>
      </div>'''

def retainer(name, price, per, inc, featured=False):
    return f'''<div class="price-card{' featured' if featured else ''}">
        <span class="pill">MONTHLY</span>
        <h3>{esc(name)}</h3>
        <div class="pk-price">{esc(price)}<small>{esc(per)}</small></div>
        <ul>{''.join(f'<li>{esc(i)}</li>' for i in inc)}</ul>
        <a href="contact.html?service=Maintenance%20%26%20support&amp;package={html.escape(name)}" class="btn {'btn-primary' if featured else 'btn-ghost-dark'} btn-block">Choose {esc(name)}</a>
      </div>'''

CSS = '''<style>
.pk-price{font-size:2rem;font-weight:800;line-height:1.1;margin:6px 0 10px;color:var(--ink,#141225)}
.pk-price small{font-size:1rem;font-weight:600;opacity:.7}
.pk-nav{display:flex;flex-wrap:wrap;gap:10px;margin-top:18px}
.pk-nav a{padding:8px 14px;border-radius:999px;border:1px solid rgba(255,255,255,.35);color:inherit;text-decoration:none;font-weight:600;font-size:.95rem}
.pk-sec h2{margin:0 0 6px}.pk-sec .lead{margin:0 0 22px;opacity:.8}
.pk-note{font-size:.92rem;opacity:.75;margin-top:18px}
.pk-extras{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}
.pk-extras div{border:1px solid rgba(20,18,37,.12);border-radius:14px;padding:18px}
.pk-extras b{display:block;font-size:1.05rem}.pk-extras span{display:block;font-weight:800;margin:4px 0 8px;color:var(--violet,#5B2EC9)}
.pt-card{border:1px solid rgba(20,18,37,.12);border-radius:16px;padding:24px;margin-bottom:22px;background:#fff}
.pt-card h2{margin:0 0 4px}.pt-card .tag{display:inline-block;font-size:.8rem;font-weight:700;letter-spacing:.02em;padding:3px 10px;border-radius:999px;background:rgba(91,46,201,.1);color:var(--violet,#5B2EC9);margin-bottom:10px}
.pt-table{width:100%;border-collapse:collapse;margin:14px 0}.pt-table td{padding:9px 6px;border-top:1px solid rgba(20,18,37,.08);vertical-align:top}.pt-table td:last-child{text-align:right;font-weight:700;white-space:nowrap}
.pt-table small{display:block;font-weight:400;opacity:.7}
</style>'''

def shell(fname, title, desc, body):
    s = open('pricing.html').read()
    s = re.sub(r'<title>.*?</title>', f'<title>{esc(title)}</title>', s, count=1, flags=re.S)
    s = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + esc(desc) + m.group(2), s, count=1)
    s = re.sub(r'(<link rel="canonical" href=")[^"]*(")', lambda m: m.group(1) + f'{D}/{fname}' + m.group(2), s, count=1)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1) + esc(title) + m.group(2), s, count=1)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda m: m.group(1) + esc(desc) + m.group(2), s, count=1)
    s = re.sub(r'(<meta property="og:url" content=")[^"]*(")', lambda m: m.group(1) + f'{D}/{fname}' + m.group(2), s, count=1)
    s = re.sub(r'\n?<!-- seo:start -->.*?<!-- seo:end -->', '', s, flags=re.S)
    s = re.sub(r'<main>.*</main>', lambda m: '<main>\n' + CSS + body + '\n</main>', s, count=1, flags=re.S)
    s = s.replace('<a href="pricing.html" class="active">', '<a href="pricing.html">')
    open(fname, 'w').write(s)

nav = ''.join(f'<a href="#{a}">{t}</a>' for a, t, _, _ in GROUPS) + '<a href="#support">Support plans</a><a href="#other">Other ways to work</a>'
body = f'''
<div class="page-header">
  <div class="wrap">
    <span class="eyebrow">SOFTWARE PACKAGES</span>
    <h1>Software and AI, with prices up front.</h1>
    <p>Starting prices for the projects small and mid-sized businesses ask us for most. Every project gets a written, fixed quote before work starts, and you approve each milestone as we deliver it.</p>
    <div class="pk-nav">{nav}</div>
  </div>
</div>
''' + ''.join(f'''
<section class="section pk-sec" id="{a}">
  <div class="wrap">
    <h2>{esc(t)}</h2><p class="lead">{esc(intro)}</p>
    <div class="pricing-grid">
      {''.join(card(*p) for p in items)}
    </div>
  </div>
</section>''' for a, t, intro, items in GROUPS) + f'''
<section class="section pk-sec" id="support">
  <div class="wrap">
    <h2>Support plans</h2><p class="lead">After launch, keep your software healthy with a monthly plan. Unused hours roll into backlog work for one month. Month to month, cancel with 30 days' notice.</p>
    <div class="pricing-grid">
      {''.join(retainer(*r) for r in RETAINERS)}
    </div>
  </div>
</section>
<section class="section pk-sec" id="other">
  <div class="wrap">
    <h2>Other ways to work with us</h2><p class="lead">Not sure which package fits? Start with a free 30-minute discovery call.</p>
    <div class="pk-extras">{''.join(f'<div><b>{esc(n)}</b><span>{esc(p)}</span>{esc(d)}</div>' for n, p, d in EXTRAS)}</div>
    <p class="pk-note">Prices are starting points in US dollars for typical scope. Your final price is a written, fixed quote after a free discovery call. Third-party costs (cloud hosting, app store fees, AI model usage, software licenses) are billed at cost. Code is yours once paid in full, per our <a href="terms.html">Terms of Service</a>. Also see our <a href="partners.html">partner products</a>, including HRGrove for HR and Zielit for marketing and compliance.</p>
  </div>
</section>
<div class="cta-banner"><div class="wrap"><h2>Tell us what you need done.</h2><p>We reply within 1 business day with next steps and, if it fits, a time for a free discovery call.</p><a href="contact.html" class="btn btn-primary">Start a project</a></div></div>
'''
shell('packages.html', 'Software Development Packages & Prices | DataSpark Tech', 'Starting prices for workflow automation, API integrations, dashboards, portals, mobile apps, AI assistants, cloud migration and support plans. Fixed quotes, Dallas team.', body)

# ---------------- partners (our brands and partner products) ----------------
PARTNERS = [
 ('HRGrove', 'https://hrgrove.com/', 'HR software', 'All-in-one HR platform for teams of 1 to 50: hiring, onboarding, time and attendance, time off, performance, compensation, compliance and analytics, with Grove AI. Flat pricing per company plus a small per-employee fee, no per-module fees, 30-day free trial with no card.',
  [('Basic plan', 'Core HR and hiring', '$19/mo + $4 per employee'),
   ('Full plan', 'Everything, including Grove AI (32 AI actions), performance, compensation and analytics', '$39/mo + $6 per employee'),
   ('Annual billing (Full)', '2 months free', 'about 17% off'),
   ('HRGrove setup and data import', 'We import your employee list, time-off balances and documents and configure policies (by DataSpark)', '$299 one-time'),
   ('Payroll or HR integration', 'Connect HRGrove to your payroll, accounting or ATS tools (by DataSpark)', 'from $1,500')],
  'https://hrgrove.com/pricing', 'See HRGrove plans'),
 ('Zielit', 'https://zielit.com/', 'Marketing and compliance', 'Email, phone and direct-message marketing for relationship-driven businesses, plus privacy, AI governance and security reviews, so every campaign is consented, documented and defensible.',
  [('Email marketing', 'Up to 4 campaigns a month, 1 automated flow, list hygiene and consent checks, monthly report', 'from $750/mo'),
   ('Phone marketing', 'Trained callers, scripts, do-not-call screening, every call logged (minimum 20 hours)', 'from $45/caller-hour'),
   ('Direct-message outreach', 'Researched targets and short sequences on the platforms your buyers use', 'from $900/mo'),
   ('Advertising campaigns', 'Google, Meta and LinkedIn campaigns with tracking; ad spend paid directly to the platform', 'from $750/mo + ad spend'),
   ('Privacy assessment', 'What data you collect, where it lives and how it is used, with a fix list and documentation (up to 50 staff)', 'from $2,500'),
   ('Privacy governance', 'Ongoing policies, consent records, vendor reviews and data-request handling', 'from $750/mo'),
   ('AI governance', 'AI use policy, risk map, approval workflow and audit trail for your team and clients', 'from $3,500'),
   ('Security audit', 'Website, cloud and Microsoft 365 / Google Workspace review against common controls, with a prioritized fix list', 'from $1,500'),
   ('AI enablement', 'Practical AI for drafting, lead scoring and reply routing inside your existing tools', 'from $2,000')],
  'https://zielit.com/', 'Visit Zielit'),
 ('DataSpark Websites', 'https://websites.datasparktech.com/', 'Websites for local businesses', 'Custom small-business websites with a free preview first, local SEO and plans for every budget.',
  [('Starter website', 'Up to 5 pages, pay once', '$350'), ('Care plan', 'Hosting, SSL and 30 minutes of edits a month', '$39/mo'), ('Pro plan', 'Care plus online payments and booking', '$59/mo'), ('Template plan', 'One of our designs, set up for you', '$19/mo')],
  'https://websites.datasparktech.com/pricing.html', 'See website pricing'),
 ('DataSpark Domains', 'https://domain.datasparktech.com/', 'Domains, email and hosting', 'Domain names with renewal prices shown up front, business email, hosting from free and servers.',
  [('.com domain', 'Free WHOIS privacy; renews at the same price', '$17.99/yr'), ('Business email', 'Zoho Mail on your domain', '$5/user/mo'), ('Web hosting', 'Free static plan, paid plans with free SSL', 'from $0'), ('VPS servers', 'Full root access', 'from $24/mo')],
  'https://domain.datasparktech.com/', 'Find a domain'),
]
def pcard(name, url, tag, about, rows, more, cta):
    tr = ''.join(f'<tr><td>{esc(a)}<small>{esc(b)}</small></td><td>{esc(c)}</td></tr>' for a, b, c in rows)
    return f'''<div class="pt-card" id="{re.sub(r'[^a-z0-9]+', '-', name.lower())}">
      <span class="tag">{esc(tag)}</span>
      <h2>{esc(name)}</h2>
      <p>{esc(about)}</p>
      <table class="pt-table"><tbody>{tr}</tbody></table>
      <p style="margin:0"><a href="{more}" target="_blank" rel="noopener" class="btn btn-ghost-dark">{esc(cta)} &#8599;</a> <a href="contact.html?service={html.escape(name)}" class="btn btn-primary">Ask about {esc(name)}</a></p>
    </div>'''
pbody = f'''
<div class="page-header">
  <div class="wrap">
    <span class="eyebrow">PARTNERS &amp; PRODUCTS</span>
    <h1>One team, a family of products.</h1>
    <p>Besides custom software, we run and partner with products that small and mid-sized businesses use every day: HR software, marketing and compliance services, websites, and domains and hosting. Pick what you need, or ask us to put it together for you.</p>
  </div>
</div>
<section class="section">
  <div class="wrap">
    {''.join(pcard(*p) for p in PARTNERS)}
    <p class="pk-note">Prices in US dollars. HRGrove prices are from hrgrove.com. Zielit and setup service prices are starting points; your final price is confirmed in writing before work starts. Third-party costs (ad spend, licenses, calling fees) are billed at cost.</p>
  </div>
</section>
<div class="cta-banner"><div class="wrap"><h2>Want these working together?</h2><p>We can connect HRGrove, your website, your email and your marketing so data flows on its own.</p><a href="contact.html" class="btn btn-primary">Talk to us</a></div></div>
'''
shell('partners.html', 'Partners & Products: HRGrove, Zielit, Websites, Domains | DataSpark', 'HRGrove HR software from $19/month, Zielit marketing, privacy, AI governance and security audits, plus DataSpark websites, domains, email and hosting.', pbody)

# ---------------- pricing.html: point to the new starting prices ----------------
s = open('pricing.html').read()
s = re.sub(r'\n?<!-- v2:pk -->.*?<!-- /v2:pk -->', '', s, flags=re.S)
s = s.replace('<section class="pricing section">', '<!-- v2:pk --><section class="section" style="padding-bottom:0"><div class="wrap"><div class="pk-extras" style="border:1px solid rgba(91,46,201,.25);border-radius:16px;padding:20px;display:block"><b style="font-size:1.1rem">Want a ballpark first?</b> See starting prices for automation (from $2,500), integrations (from $4,000), dashboards, portals, mobile apps, AI assistants and monthly support plans (from $600/month) on our <a href="packages.html" style="color:var(--violet);font-weight:700">software packages</a> page.</div></div></section><!-- /v2:pk -->\n<section class="pricing section">', 1)
open('pricing.html', 'w').write(s)
print('packages.html, partners.html and pricing.html updated')
