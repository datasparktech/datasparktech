# Adds published prices for websites, domains, email, hosting and servers to pricing.html (idempotent).
import os, re
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W = 'https://websites.datasparktech.com/'; DOM = 'https://domain.datasparktech.com/'
def table(title, rows, href, cta):
    tr = ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in rows)
    return f'<div class="x-rv"><h3>{title}</h3><table class="x-ptable"><tbody>{tr}</tbody></table><p style="margin:12px 0 0"><a href="{href}" style="color:var(--violet);font-weight:600">{cta} &rarr;</a></p></div>'
NEW = f'''<!-- v2:prices -->
<section class="x-sec x-paper" id="published-prices">
  <div class="wrap">
    <div class="x-head"><span class="x-kicker"><span class="x-dot"></span>Published prices</span><h2>Websites, domains, email, hosting and servers</h2><p>Unlike custom software, these have fixed prices. Texas sales tax applies to website services.</p></div>
    <div class="x-ptables">
      {table('Websites', [('Starter Website (up to 5 pages, pay once)','$350'),('Care Plan (hosting, SSL, 30 min edits/month)','$39/mo'),('Pro Plan (payments, booking, AI chat)','$59/mo'),('Template Plan (one of 15 designs, set up for you)','$19/mo'),('Free custom website, 10 DFW businesses','Free')], W+'pricing.html', 'Website pricing details')}
      {table('Domains &amp; email', [('.com domain (renews at the same price)','$17.99/yr'),('.net / .org first year','$12.99/yr'),('.co / .us first year','$9.99 / $8.99'),('Zoho business email','$5/user/mo'),('Google Workspace or Microsoft 365','$12/user/mo')], DOM+'domains.html', 'All 50+ domain prices')}
      {table('Web hosting', [('Free (static site on a free address)','$0'),('Starter (1 domain)','$5/mo'),('Business (3 domains)','$12/mo'),('Pro (10 domains, 30 min help/month)','$25/mo'),('Yearly billing','10&times; monthly')], DOM+'hosting.html', 'Compare hosting plans')}
      {table('Servers &amp; SSL', [('VPS 4 / 8 / 16','$24 / $44 / $84 per mo'),('Semi-dedicated L / XL','$29 / $45 per mo'),('Dedicated Xeon servers','from $119/mo'),('Standard SSL (free for our clients)','$39/yr'),('Wildcard SSL','$149/yr')], DOM+'hosting.html#servers', 'See server plans')}
    </div>
  </div>
</section>
<!-- /v2:prices -->'''
s = open('pricing.html').read()
s = re.sub(r'\n?<!-- v2:prices -->.*?<!-- /v2:prices -->', '', s, flags=re.S)
s = s.replace('<h1>Three ways to work with us.</h1>', '<h1>Clear pricing for everything we do.</h1>')
s = s.replace("<p>Custom software doesn't price like a subscription. Here's how engagements are structured, what's included either way, and how to compare the three models side by side.</p>",
 "<p>Custom software is scoped and quoted, in one of three ways below. Websites, domains, email, hosting and servers have fixed, published prices further down the page.</p>", 1)
s = s.replace('No published rate card &mdash; here\'s why', 'Why custom software has no rate card')
s = s.replace('<div class="cta-banner">', NEW + '\n<div class="cta-banner">', 1)
open('pricing.html', 'w').write(s)
print('pricing updated')
