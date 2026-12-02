# Adds platforms, OrbitCite and the 15 website designs to portfolio.html (idempotent).
import os, re
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W = 'https://websites.datasparktech.com/'; DOM = 'https://domain.datasparktech.com/'
TPL = [('plumbing','Lone Star Plumbing','Flow','Plumbing'),('salon','Bloom Hair Studio','Bloom','Hair salon'),('restaurant','Spice Route Kitchen','Table','Restaurant'),
       ('landscaping','GreenEdge Lawn Care','Evergreen','Landscaping'),('dental','Willow Family Dental','Bright Smile','Dental'),('fitness','Forge Strength Studio','Pulse','Fitness'),
       ('bakery','Golden Crust Bakery','Crumb','Bakery'),('roofing','Ridgeline Roofing','Summit','Roofing'),('hvac','Northwind Heating &amp; Air','Cool Air','HVAC'),
       ('real-estate','Harper &amp; Co. Realty','Keystone','Real estate'),('pet-grooming','Happy Tails Grooming','Wag','Pet grooming'),('accountant','Clearview Tax','Ledger','Accounting'),
       ('auto-repair','Precision Auto Care','Torque','Auto repair'),('photographer','Juniper Lane Photography','Aperture','Photography'),('cleaning','Fresh Nest Cleaning','Sparkle','Cleaning')]
cards = ''.join(f'<a class="x-tpl x-rv" href="{W}templates/{t[0]}/"><img src="assets/img/templates/{t[0]}.jpg" alt="{t[1]} website design" loading="lazy" width="1200" height="656"><span>{t[3]}<em>{t[2]} design</em></span></a>' for t in TPL)
def prod(href, img, status, title, text, tags, go, alt):
    tg = ''.join(f'<span>{t}</span>' for t in tags)
    return f'<a class="x-prod x-rv" href="{href}"><div class="shot"><img src="assets/img/shots/{img}.jpg" alt="{alt}" loading="lazy" width="1200" height="538"></div><div class="body"><span class="status"><span class="x-dot"></span>{status}</span><h3>{title}</h3><p>{text}</p><div class="tags">{tg}</div><span class="go">{go} <span class="x-arrow">&rarr;</span></span></div></a>'
NEW = f'''<!-- v2:platforms -->
<section class="x-sec" id="platforms">
  <div class="wrap">
    <div class="x-head x-rv"><span class="x-kicker"><span class="x-dot"></span>More we built and run</span><h2>Platforms and products behind our services</h2><p>Our websites and domains businesses run on software we wrote ourselves: storefronts, checkout, provisioning, a client portal and an AI assistant.</p></div>
    <div class="x-bento">
      {prod(W, 'websites', 'Live', 'DataSpark Websites', 'Our website studio for local businesses: free previews, an instant design builder, 15 designs, Stripe checkout and automated site provisioning.', ['Python generator','Supabase','Stripe'], 'Visit websites.datasparktech.com', 'DataSpark Websites home page')}
      {prod(DOM, 'domains', 'Live', 'DataSpark Domains &amp; Hosting', 'Domain search and registration with per-ending prices, business email, static and WordPress hosting, and automated server ordering.', ['Registrar API','Cloudflare Pages','Edge functions'], 'Visit domain.datasparktech.com', 'DataSpark Domains home page')}
      {prod('https://orbitcite.vercel.app/', 'orbitcite', 'Live', 'OrbitCite', 'An AI SEO service that gets local businesses ranked on Google and recommended by ChatGPT, Gemini and Perplexity, with a client portal that shows every task.', ['AI SEO','Client portal','Vercel'], 'Visit OrbitCite', 'OrbitCite home page')}
      {prod(DOM+'hosting.html', 'hosting', 'Live', 'Hosting &amp; server provisioning', 'Customers upload a site and it deploys in seconds. Paid plans and servers are ordered from our wholesale partners automatically after checkout.', ['Automation','Stripe webhooks','Supabase'], 'See hosting plans', 'DataSpark hosting page')}
    </div>
  </div>
</section>
<section class="x-sec x-dark" id="designs">
  <div class="wrap">
    <div class="x-head center x-rv"><span class="x-kicker">Website designs</span><h2>Fifteen website designs, each built from scratch</h2><p>Every design has its own layout, typography and motion, made for a different kind of local business. Each one is a live, working site: click to explore.</p></div>
    <div class="x-tplgrid">{cards}</div>
    <p style="text-align:center;margin-top:40px"><a href="{W}templates.html" class="btn btn-primary">Use one of these designs <span class="x-arrow">&rarr;</span></a></p>
  </div>
</section>
<!-- /v2:platforms -->'''
s = open('portfolio.html').read()
s = re.sub(r'\n?<!-- v2:platforms -->.*?<!-- /v2:platforms -->', '', s, flags=re.S)
s = s.replace('<h1>The kind of work we do.</h1>', '<h1>Products, platforms and designs we built.</h1>')
s = re.sub(r"<p>Below are the products we've built and shipped ourselves[^<]*</p>", "<p>Everything on this page is real and live: products we run, the platforms behind our websites and hosting businesses, and fifteen website designs. Further down are examples of the kinds of client projects we take on.</p>", s, count=1)
s = s.replace('<section class="hrgrove-showcase"', NEW + '\n<section class="hrgrove-showcase"', 1)
s = s.replace('THE KIND OF CLIENTS WE WORK WITH (SAMPLE PROFILES)', 'EXAMPLE PROJECTS WE TAKE ON (ILLUSTRATIVE, NOT CLIENT RESULTS)')
s = s.replace('<span class="k">OUTCOME</span>', '<span class="k">TYPICAL GOAL</span>')
open('portfolio.html', 'w').write(s)
print('portfolio updated')
