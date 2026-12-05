# Builds terms.html, privacy.html, cookies.html and msa.html from _tools/legal_lib.py (copy of websites/_generator/legal_lib.py).
# Run before chrome.py: python3 _tools/legal.py && python3 _tools/chrome.py && python3 _tools/seo.py && python3 _tools/blog.py
import os, re, html
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
exec(open('_tools/legal_lib.py').read())
SHELL = open('terms.html').read()
head, rest = SHELL.split('<main>', 1)
foot = rest.split('</main>', 1)[1]
PAGES = [('terms.html', 'terms-of-use', 'Terms of Use'), ('privacy.html', 'privacy', None), ('cookies.html', 'cookies', None), ('msa.html', 'msa', None), ('privacy-choices.html', 'privacy-choices', None), ('disclaimer.html', 'disclaimer', None), ('legal.html', None, 'Legal center')]
for f, key, h1 in PAGES:
    if key is None:
        t, d, lead, secs = 'Legal center', 'All DataSpark Tech LLC terms, policies and agreements in one place.', 'Every DataSpark Tech LLC term, policy and agreement in one place.', [('all', 'All policies', legal_center_html(MAIN))]
    else:
        t, d, lead, secs = DOCS[key]
    h1 = h1 or t
    if key == 'terms-of-use':
        secs = list(secs)
        secs.insert(1, ('engagements', '1a. Software and consulting engagements', f'<p>Custom software, automation, AI, integration, cloud, QA, support and dedicated-team services, and partner services we resell, are governed by our <a href="msa.html">Software Services Agreement</a> and the quote or statement of work for each project. Website services are governed by the <a href="{W}/terms.html">Website Services Terms</a>, and domains and hosting by the <a href="{DOM}/terms.html">Domains and Hosting Terms</a>. Our <a href="{W}/acceptable-use.html">Acceptable Use Policy</a>, <a href="{W}/dpa.html">Data Processing Addendum</a>, <a href="{W}/sla.html">Service Level Policy</a> and <a href="{W}/ai-terms.html">AI Terms</a> apply to all of them.</p>'))
    toc = ''.join(f'<li><a href="#{i}">{html.unescape(re.sub(r"^[0-9a]+\. ", "", tt))}</a></li>' for i, tt, _ in secs)
    body = ''.join(f'<h2 id="{i}">{tt}</h2>{c}' for i, tt, c in secs)
    main = f'''<main>

<div class="page-header">
  <div class="wrap">
    <span class="eyebrow">LEGAL</span>
    <h1>{h1}</h1>
    <p>{lead}</p>
  </div>
</div>

<section class="section">
  <div class="legal-wrap">
    <p class="legal-meta">Effective date: {LEGAL_EFFECTIVE} &nbsp;&middot;&nbsp; Last updated: {LEGAL_EFFECTIVE}</p>
    <div class="legal-toc"><span class="toc-title">ON THIS PAGE</span><ol>{toc}</ol></div>
    <div class="legal-content">
{body}
      <div class="legal-callout">
        <strong>DataSpark Tech LLC</strong><br>Texas, USA<br>Email: <a href="mailto:{MAIL}">{MAIL}</a><br>All policies: <a href="{W}/legal.html">Legal center</a>
      </div>
    </div>
  </div>
</section>

</main>'''
    out = head + main + foot
    out = re.sub(r'<title>.*?</title>', f'<title>{h1} | DataSpark Tech LLC</title>', out, count=1, flags=re.S)
    out = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{html.escape(d)}">', out, count=1)
    out = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="https://datasparktech.com/{f}">', out, count=1)
    out = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="https://datasparktech.com/{f}">', out, count=1)
    open(f, 'w').write(out)
    print('wrote', f)
