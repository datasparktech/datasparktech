# Builds index.html (the v2 home page). Header/footer come from chrome.py, SEO tags from seo.py.
# Run:  python3 _tools/home.py && python3 _tools/chrome.py && python3 _tools/seo.py && python3 _tools/blog.py
import os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W = 'https://websites.datasparktech.com/'
DOM = 'https://domain.datasparktech.com/'
def ic(p): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
I = {
 'code': '<path d="m8 7-5 5 5 5M16 7l5 5-5 5"/>',
 'web': '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M7 6.5h.01M10 6.5h.01"/>',
 'server': '<rect x="3" y="4" width="18" height="7" rx="2"/><rect x="3" y="13" width="18" height="7" rx="2"/><path d="M7 7.5h.01M7 16.5h.01"/>',
 'pulse': '<path d="M3 12h4l2-5 4 10 2-5h6"/>',
 'users': '<circle cx="9" cy="8" r="3"/><path d="M3 20c0-3 3-5 6-5s6 2 6 5"/><path d="M16 4a3 3 0 0 1 0 6M21 20c0-2-1.5-4-4-4.6"/>',
 'spark': '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
 'search': '<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 'chat': '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
}
TPL = [('plumbing','Lone Star Plumbing','Flow'),('salon','Bloom Hair Studio','Bloom'),('restaurant','Spice Route Kitchen','Table'),('landscaping','GreenEdge Lawn Care','Evergreen'),
       ('dental','Willow Family Dental','Bright Smile'),('fitness','Forge Strength Studio','Pulse'),('bakery','Golden Crust Bakery','Crumb'),('roofing','Ridgeline Roofing','Summit'),
       ('hvac','Northwind Heating & Air','Cool Air'),('real-estate','Harper & Co. Realty','Keystone'),('pet-grooming','Happy Tails Grooming','Wag'),('accountant','Clearview Tax','Ledger'),
       ('auto-repair','Precision Auto Care','Torque'),('photographer','Juniper Lane Photography','Aperture'),('cleaning','Fresh Nest Cleaning','Sparkle')]
def tcard(t): return f'<a class="x-tpl" href="{W}templates/{t[0]}/"><img src="assets/img/templates/{t[0]}.jpg" alt="{t[1].replace("&","&amp;")} website design" loading="lazy" width="1200" height="656"><span>{t[1].replace("&","&amp;")}<em>{t[2]}</em></span></a>'
row1 = ''.join(tcard(t) for t in TPL[:8]); row2 = ''.join(tcard(t) for t in TPL[7:])
def sat(cls, icn, icls, title, sub, href):
    return f'<div class="x-sat {cls}"><a class="card" href="{href}"><span class="ic {icls}">{ic(I[icn])}</span><span><b>{title}</b><small>{sub}</small></span></a></div>'

MAIN = f'''<main>
<section class="x-hero">
  <div class="wrap">
    <div>
      <a class="x-pill" href="{W}free-website.html"><b>10 free sites</b>Dallas&ndash;Fort Worth businesses: apply for a free custom website</a>
      <h1>One Dallas studio for your <span class="x-swap" data-swap="software|website|domain|hosting|AI tools">software</span>,<br>built and kept running.</h1>
      <p class="lead">DataSpark Tech builds custom software and AI tools for growing companies, websites for local businesses, and the domains, email and hosting they run on. One team, one point of contact, from first sketch to year three.</p>
      <div class="x-ctas"><a href="contact.html" class="btn btn-primary">Start a project <span class="x-arrow">&rarr;</span></a><a href="#divisions" class="btn btn-ghost">See what we do</a></div>
      <div class="x-hero-facts">
        <div><b>3</b><span>divisions, one team</span></div>
        <div><b>15</b><span>website designs</span></div>
        <div><b>50+</b><span>domain endings</span></div>
        <div><b>1 day</b><span>typical reply time</span></div>
      </div>
    </div>
    <div class="x-orbit" aria-label="DataSpark Tech services: software and AI, websites, domains and hosting">
      <div class="ring r2"></div><div class="ring r1"></div>
      <div class="x-core"><img src="assets/img/badge.svg" alt="DataSpark Tech" width="80" height="80"></div>
      <div class="x-spin inner">
        {sat('small s0','spark','ic-v','AI agents','','services.html#ai')}
        {sat('small s1','mail','ic-s','Business email','',DOM+'email.html')}
        {sat('small s2','search','ic-c','Local SEO','',W+'services.html')}
      </div>
      <div class="x-spin">
        {sat('big p0','code','ic-v','Software &amp; AI','Portals, apps, automation','services.html')}
        {sat('big p1','web','ic-c','Websites','For local businesses',W)}
        {sat('big p2','server','ic-s','Domains &amp; Hosting','Domains, email, servers',DOM)}
      </div>
    </div>
  </div>
</section>

<section class="x-sec x-paper" id="divisions">
  <div class="wrap">
    <div class="x-head x-rv"><span class="x-kicker"><span class="x-dot"></span>What we do</span><h2>Three ways we help a business run better online</h2><p>Pick one, or let us handle all three. Every division shares the same team, the same client portal and the same standard: fast, tested and supported after launch.</p></div>
    <div class="x-divs">
      <article class="x-div x-rv">
        <div class="x-div-body">
          <span class="x-div-tag"><span class="ic ic-v">{ic(I['code'])}</span>Custom software &amp; AI</span>
          <h3>Software built around how your business already works.</h3>
          <p>Portals, integrations, mobile apps and AI assistants that take manual work off your team. We build it, test it and keep it running.</p>
          <ul><li>Customer &amp; partner portals</li><li>API integrations</li><li>Mobile apps (iOS &amp; Android)</li><li>AI agents &amp; automation</li><li>Cloud setup &amp; migration</li><li>Maintenance &amp; QA</li></ul>
          <div class="x-price"><span><b>Fixed-scope</b> projects</span><span><b>Monthly</b> retainers</span><span><b>Dedicated</b> engineers</span></div>
          <div class="x-links"><a href="services.html" class="btn btn-primary">Explore software services <span class="x-arrow">&rarr;</span></a><a class="txt" href="portfolio.html">See our products</a></div>
        </div>
        <div class="x-div-media">
          <div class="x-stack">
            <div class="x-code"><span class="c">// new order arrives in Shopify</span><br><span class="k">on</span>(<span class="s">"order.created"</span>, <span class="k">async</span> order =&gt; {{<br>&nbsp;&nbsp;<span class="k">await</span> <span class="f">crm</span>.upsertCustomer(order.customer)<br>&nbsp;&nbsp;<span class="k">await</span> <span class="f">quickbooks</span>.createInvoice(order)<br>&nbsp;&nbsp;<span class="k">await</span> <span class="f">ai</span>.summarize(order.notes)<br>}})</div>
            <div class="x-chips"><span><em>&#10003;</em>Tests passed</span><span><em>&#10003;</em>Deployed</span><span><em>&#9679;</em>Monitored 24/7</span></div>
          </div>
        </div>
      </article>
      <article class="x-div x-rv">
        <div class="x-div-body">
          <span class="x-div-tag"><span class="ic ic-c">{ic(I['web'])}</span>Websites for local businesses</span>
          <h3>A website that makes the phone ring.</h3>
          <p>Fast, custom websites for plumbers, salons, restaurants, clinics and every local business in between. You see your finished site before you pay a cent.</p>
          <ul><li>Free preview first</li><li>15 distinct designs</li><li>Local SEO &amp; Google setup</li><li>Contact forms &amp; click-to-call</li><li>Client portal with leads</li><li>Updates &amp; support plans</li></ul>
          <div class="x-price"><span>From <b>$350</b> one-time</span><span>or <b>$39</b>/month</span><span><b>Free</b> for 10 DFW businesses</span></div>
          <div class="x-links"><a href="{W}" class="btn btn-primary">Visit DataSpark Websites <span class="x-arrow">&rarr;</span></a><a class="txt" href="{W}free-website.html">Apply for a free site</a></div>
        </div>
        <div class="x-div-media soft">
          <div class="x-browser"><div class="bar"><i></i><i></i><i></i><u>websites.datasparktech.com</u></div><img src="assets/img/shots/websites.jpg" alt="DataSpark Websites home page" loading="lazy" width="1200" height="538"></div>
        </div>
      </article>
      <article class="x-div x-rv">
        <div class="x-div-body">
          <span class="x-div-tag"><span class="ic ic-s">{ic(I['server'])}</span>Domains, email &amp; hosting</span>
          <h3>Your name online, with real people behind it.</h3>
          <p>Register a domain, set up business email and host your site or app, all in one account. Need more power? We provide VPS, semi-dedicated and dedicated servers too.</p>
          <ul><li>50+ domain endings</li><li>Free privacy &amp; DNS</li><li>Business email (Zoho, Google, Microsoft)</li><li>Static &amp; WordPress hosting</li><li>VPS &amp; dedicated servers</li><li>SSL certificates</li></ul>
          <div class="x-price"><span>.com <b>$17.99</b>/yr</span><span>Hosting from <b>$0</b></span><span>Email <b>$5</b>/user</span></div>
          <div class="x-links"><a href="{DOM}" class="btn btn-primary">Find your domain <span class="x-arrow">&rarr;</span></a><a class="txt" href="{DOM}hosting.html">Hosting &amp; servers</a></div>
        </div>
        <div class="x-div-media warm">
          <div class="x-browser"><div class="bar"><i></i><i></i><i></i><u>domain.datasparktech.com</u></div><img src="assets/img/shots/domains.jpg" alt="DataSpark Domains home page" loading="lazy" width="1200" height="538"></div>
        </div>
      </article>
    </div>
  </div>
</section>

<section class="x-sec x-dark" id="designs" style="padding-bottom:70px">
  <div class="wrap">
    <div class="x-head center x-rv"><span class="x-kicker">Website designs</span><h2>Fifteen designs, each with its own personality</h2><p>Not one template with fifteen photos. Every design has its own layout, type and motion, made for a different kind of business. Click any one to see it live.</p></div>
  </div>
  <div class="x-marquee"><div class="x-track">{row1}{row1}</div></div>
  <div class="x-marquee rev"><div class="x-track">{row2}{row2}</div></div>
  <div class="wrap" style="text-align:center;margin-top:20px"><a href="{W}templates.html" class="btn btn-ghost">Browse all designs <span class="x-arrow">&rarr;</span></a></div>
</section>

<section class="x-sec" id="products">
  <div class="wrap">
    <div class="x-head x-rv"><span class="x-kicker"><span class="x-dot"></span>Built and run by us</span><h2>Products we designed, shipped and operate today</h2><p>The same team that builds for clients builds its own products. Each one is live, used by real people and maintained by us.</p></div>
    <div class="x-bento">
      <a class="x-prod x-rv" href="https://myhealthyglucose.com">
        <div class="shot"><img src="assets/img/shots/myhealthyglucose.jpg" alt="MyHealthyGlucose website" loading="lazy" width="1200" height="538"></div>
        <div class="body"><span class="status"><span class="x-dot"></span>Live on Google Play</span><h3>MyHealthyGlucose</h3><p>A diabetes companion built around the food people actually eat: glucose, blood pressure, medication reminders, 1,100+ foods and doctor-ready reports.</p><div class="tags"><span>React + Capacitor</span><span>Firebase</span><span>Android</span></div><span class="go">Visit myhealthyglucose.com <span class="x-arrow">&rarr;</span></span></div>
      </a>
      <a class="x-prod x-rv" data-d=".08" href="https://orbitcite.vercel.app/">
        <div class="shot"><img src="assets/img/shots/orbitcite.jpg" alt="OrbitCite website" loading="lazy" width="1200" height="538"></div>
        <div class="body"><span class="status"><span class="x-dot"></span>Live</span><h3>OrbitCite</h3><p>AI search visibility for local and growing businesses: rank on Google and get recommended by ChatGPT, Gemini and Perplexity, with every task shown in plain English.</p><div class="tags"><span>AI SEO</span><span>Client portal</span><span>Vercel</span></div><span class="go">Visit OrbitCite <span class="x-arrow">&rarr;</span></span></div>
      </a>
      <a class="x-prod w2 x-rv" href="https://hrgrove.com">
        <div class="x-art hr"><div class="x-mini"><div class="row"><span class="av"></span><span class="ln"></span><span class="tag">Onboarded</span></div><div class="row"><span class="av" style="background:#7C55F0"></span><span class="ln s"></span><span class="ln s"></span></div><div class="row"><span class="av" style="background:#FFC94D"></span><span class="ln"></span><span class="tag">Time off</span></div></div></div>
        <div class="body"><span class="status"><span class="x-dot"></span>Free during beta</span><h3>HRGrove</h3><p>A complete HR platform for teams of 1&ndash;50, with hiring, onboarding, reviews, time off and a built-in AI HR agent.</p><div class="tags"><span>Next.js</span><span>Supabase</span></div><span class="go">Visit HRGrove <span class="x-arrow">&rarr;</span></span></div>
      </a>
      <a class="x-prod w2 x-rv" data-d=".08" href="{W}portal/">
        <div class="x-art portal"><div class="x-mini dark"><div class="kpis"><div><b>12</b><small>New leads</small></div><div><b>3</b><small>Edits done</small></div><div><b>99</b><small>Speed score</small></div></div><div class="row"><span class="ln"></span><span class="ln s"></span></div></div></div>
        <div class="body"><span class="status"><span class="x-dot"></span>Live for every client</span><h3>Client portal</h3><p>Where our clients see their leads, approve previews, request edits, manage domains and pay invoices, all in one login.</p><div class="tags"><span>Supabase</span><span>Stripe</span></div><span class="go">Open the portal <span class="x-arrow">&rarr;</span></span></div>
      </a>
      <a class="x-prod w2 x-rv" data-d=".16" href="{W}">
        <div class="x-art sparky"><div class="x-chat"><span class="b u">How much is a .com?</span><span class="b a">$17.99 a year, and it renews at the same price. Want me to check if your name is free?</span></div></div>
        <div class="body"><span class="status"><span class="x-dot"></span>Live on our sites</span><h3>Sparky, our AI assistant</h3><p>Answers visitor questions about websites, domains, hosting and pricing day and night, and hands real leads to our team.</p><div class="tags"><span>Claude</span><span>Edge functions</span></div><span class="go">Chat with Sparky <span class="x-arrow">&rarr;</span></span></div>
      </a>
    </div>
    <p class="x-rv" style="text-align:center;margin-top:40px"><a href="portfolio.html" class="btn btn-ghost-dark">See the full portfolio <span class="x-arrow">&rarr;</span></a></p>
  </div>
</section>

<section class="x-sec x-dark tight">
  <div class="wrap">
    <div class="x-nums">
      <div class="x-num x-rv"><b>3</b><span>divisions under one roof: software &amp; AI, websites, and domains &amp; hosting</span></div>
      <div class="x-num x-rv" data-d=".08"><b>5</b><span>live products and platforms we built and run ourselves</span></div>
      <div class="x-num x-rv" data-d=".16"><b>2</b><span>countries, one team working across US business hours</span></div>
      <div class="x-num x-rv" data-d=".24"><b>1 day</b><span>typical time to a real reply from the engineer on your project</span></div>
    </div>
  </div>
</section>

<section class="x-sec x-paper">
  <div class="wrap">
    <div class="x-head center x-rv"><span class="x-kicker">How we work</span><h2>From first call to something live</h2><p>The same simple process whether it&rsquo;s a five-page website or a multi-team platform.</p></div>
    <div class="x-steps">
      <div class="x-step x-rv"><h3>Talk it through</h3><p>A short call about what&rsquo;s slow, manual or missing. We tell you honestly if we&rsquo;re the right fit.</p></div>
      <div class="x-step x-rv" data-d=".08"><h3>Clear scope</h3><p>A written plan with a fixed price or a monthly rate. No surprise invoices.</p></div>
      <div class="x-step x-rv" data-d=".16"><h3>Build &amp; preview</h3><p>You see working previews early and often, and we change course while it&rsquo;s cheap.</p></div>
      <div class="x-step x-rv" data-d=".24"><h3>Launch &amp; look after</h3><p>We launch, monitor and keep it updated, with a direct line to the people who built it.</p></div>
    </div>
  </div>
</section>

<section class="x-sec tight">
  <div class="wrap">
    <div class="x-offer x-rv">
      <div><span class="x-kicker" style="color:#3B1F87">Dallas&ndash;Fort Worth only</span><h2>Ten local businesses get a custom website, free.</h2><p>We&rsquo;re growing our local portfolio. No plan, no contract and free hosting on our address. Want your own domain later? You pay only for the domain and low-cost hosting.</p><p style="margin-top:22px"><a href="{W}free-website.html" class="btn btn-primary">Apply for a free website <span class="x-arrow">&rarr;</span></a></p></div>
      <div class="seal" aria-hidden="true"><div><b>10</b><span>spots only</span></div></div>
    </div>
  </div>
</section>

<section class="x-cta">
  <div class="wrap">
    <h2>Have something slow, manual or missing? Let&rsquo;s fix it.</h2>
    <p>Tell us what you&rsquo;re working on. You&rsquo;ll hear back from a real engineer within one business day.</p>
    <div class="x-ctas"><a href="contact.html" class="btn btn-primary">Start a project <span class="x-arrow">&rarr;</span></a><a href="mailto:connect@datasparktech.com" class="btn btn-ghost">connect@datasparktech.com</a></div>
  </div>
</section>
</main>'''

s = open('index.html').read()
head = s[:s.index('<body>')]
head = head.replace('<script src="assets/js/v2.js" defer></script>', '')
out = head + '<body class="v2-home">\n<header class="site-header"></header>\n\n' + MAIN + '\n\n<footer></footer>\n<script src="assets/js/main.js" defer></script>\n<script src="assets/js/v2.js" defer></script>\n</body>\n</html>\n'
open('index.html', 'w').write(out)
print('home written')
