# Adds the Websites and Domains & Hosting divisions to services.html (idempotent: replaces the marked blocks).
import os, re
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W = 'https://websites.datasparktech.com/'; DOM = 'https://domain.datasparktech.com/'
def ic(p): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
CODE='<path d="m8 7-5 5 5 5M16 7l5 5-5 5"/>'; WEB='<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M7 6.5h.01M10 6.5h.01"/>'; SRV='<rect x="3" y="4" width="18" height="7" rx="2"/><rect x="3" y="13" width="18" height="7" rx="2"/><path d="M7 7.5h.01M7 16.5h.01"/>'
HEADER = '''<div class="page-header">
  <div class="wrap">
    <span class="eyebrow">SERVICES</span>
    <h1>Every service your business runs on, from one team.</h1>
    <p>Custom software and AI for growing companies, websites for local businesses, and the domains, email, hosting and servers underneath. Jump to the division you need.</p>
  </div>
</div>'''
ECO = f'''<!-- v2:eco -->
<section class="x-sec tight x-paper" style="padding:60px 0">
  <div class="wrap">
    <div class="x-eco">
      <a href="#software" class="x-rv"><span class="ic ic-v">{ic(CODE)}</span><b>Custom software &amp; AI</b><span>Portals, integrations, mobile apps, cloud, QA and AI agents. Ten services across the software lifecycle.</span><em>Jump to software &darr;</em></a>
      <a href="#websites" class="x-rv" data-d=".08"><span class="ic ic-c">{ic(WEB)}</span><b>Websites for local businesses</b><span>Custom sites with a free preview first, local SEO, and plans from $19 a month.</span><em>Jump to websites &darr;</em></a>
      <a href="#domains" class="x-rv" data-d=".16"><span class="ic ic-s">{ic(SRV)}</span><b>Domains, email &amp; hosting</b><span>50+ domain endings, business email, hosting from $0, VPS and dedicated servers.</span><em>Jump to domains &darr;</em></a>
    </div>
  </div>
</section>
<div class="wrap" id="software" style="padding-top:70px"><div class="x-head" id="ai"><span class="x-kicker"><span class="x-dot"></span>Division 1</span><h2>Custom software &amp; AI</h2><p>Organized by the stage your project is at. Pick a tab to see what each service covers.</p></div></div>
<!-- /v2:eco -->'''
def card(title, price, desc, feats, href, cta):
    li = ''.join(f'<li>{f}</li>' for f in feats)
    return f'<div class="service-detail-card x-rv"><h3>{title}</h3><p style="font-family:var(--display);font-size:22px;color:var(--ink);margin:4px 0 8px">{price}</p><p>{desc}</p><ul>{li}</ul><p style="margin-top:16px"><a href="{href}" style="color:var(--violet);font-weight:600">{cta} &rarr;</a></p></div>'
DIVS = f'''<!-- v2:divs -->
<section class="x-sec x-paper" id="websites">
  <div class="wrap">
    <div class="x-head"><span class="x-kicker"><span class="x-dot"></span>Division 2</span><h2>Websites for local businesses</h2><p>Run through <a href="{W}" style="color:var(--violet);font-weight:600">DataSpark Websites</a>. We design and build your site first, you see a free preview, and you only pay if you love it.</p></div>
    <div class="explorer-grid">
      {card('Starter Website', '$350 one-time', 'Pay once and own a custom website.', ['Up to 5 custom pages','Mobile-first design and local SEO','Free hosting included'], W+'pricing.html', 'See website pricing')}
      {card('Care Plan', '$39/month', '$0 down. We handle hosting, security and edits.', ['Managed hosting and SSL','30 minutes of edits every month','12-month minimum, then monthly'], W+'pricing.html', 'Compare plans')}
      {card('Pro Plan', '$59/month', 'For businesses that take payments or bookings.', ['Everything in Care','Online payments and booking','AI chat assistant included'], W+'pricing.html', 'Compare plans')}
      {card('Template Plan', '$19/month', 'One of our 15 designs, set up with your details.', ['Free setup and first-year domain','Hosting and SSL included','Edit it yourself in the portal'], W+'templates.html', 'Browse the designs')}
      {card('Local SEO &amp; Google', 'Included', 'Get found by people nearby.', ['Google-friendly page structure','Google Business Profile guidance','Service-area pages for your cities'], W+'services.html', 'How we do local SEO')}
      {card('Free website (DFW)', 'Free for 10 businesses', 'A fully custom site for Dallas&ndash;Fort Worth small businesses, hosted free on our address.', ['No plan, no contract, no card','Pay only if you want your own domain','Limited to 10 businesses'], W+'free-website.html', 'Apply now')}
    </div>
  </div>
</section>
<section class="x-sec" id="domains">
  <div class="wrap">
    <div class="x-head"><span class="x-kicker"><span class="x-dot"></span>Division 3</span><h2>Domains, email, hosting &amp; servers</h2><p>Run through <a href="{DOM}" style="color:var(--violet);font-weight:600">DataSpark Domains</a>. Everything in one account, with real people in Texas answering your emails.</p></div>
    <div class="explorer-grid">
      {card('Domain names', '.com $17.99/year', '50+ endings, each with its renewal price shown up front.', ['Free WHOIS privacy and DNS','.net $12.99, .org $12.99, .co $9.99, .us $8.99','Transfers in at the renewal price'], DOM+'domains.html', 'Search for a domain')}
      {card('Business email', 'From $5/user/month', 'Email on your own domain, set up for free.', ['Zoho Mail: $5 per user','Google Workspace or Microsoft 365: $12 per user','We set up DNS and migrate old mail'], DOM+'email.html', 'Set up email')}
      {card('Web hosting', 'From $0', 'Static and WordPress hosting with free SSL.', ['Free plan for a simple site','Starter $5, Business $12, Pro $25 a month','14-day money-back on paid plans'], DOM+'hosting.html', 'Compare hosting plans')}
      {card('VPS servers', 'From $24/month', 'Your own virtual server with full root access.', ['VPS 4: $24, VPS 8: $44, VPS 16: $84','KVM virtualization, SSD storage','Ubuntu, Debian or AlmaLinux'], DOM+'hosting.html#servers', 'See server plans')}
      {card('Semi-dedicated &amp; dedicated', 'From $29/month', 'More power for busy sites and apps.', ['Semi-dedicated L $29, XL $45','Dedicated Xeon servers from $119','Live stock shown at checkout'], DOM+'hosting.html#servers', 'See server plans')}
      {card('SSL certificates', 'Free for our clients', 'Website and hosting clients get SSL free, renewed automatically.', ['Standard SSL $39/year for others','Wildcard SSL $149/year','Installed and renewed for you'], DOM+'services.html', 'Learn about SSL')}
    </div>
  </div>
</section>
<!-- /v2:divs -->'''
s = open('services.html').read()
s = re.sub(r'<div class="page-header">.*?</div>\n</div>', lambda m: HEADER, s, count=1, flags=re.S)
s = re.sub(r'\n?<!-- v2:eco -->.*?<!-- /v2:eco -->', '', s, flags=re.S)
s = re.sub(r'\n?<!-- v2:divs -->.*?<!-- /v2:divs -->', '', s, flags=re.S)
s = s.replace('<section class="section explorer"', ECO + '\n<section class="section explorer"', 1)
s = s.replace('<div class="cta-banner">', DIVS + '\n<div class="cta-banner">', 1)
s = s.replace('<h2>Not sure which service fits? Tell us the problem, not the solution.</h2>', '<h2>Not sure which service fits? Tell us the problem, not the solution.</h2>')
open('services.html', 'w').write(s)
print('services updated')
