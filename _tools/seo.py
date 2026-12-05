# Adds SEO tags, structured data, the Blog link, sitemap.xml, robots.txt and ads.txt to the root pages.
# Run from anywhere:  python3 _tools/seo.py && python3 _tools/blog.py
import re, glob, json, html, datetime, os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = 'https://datasparktech.com'
TODAY = datetime.date.today().isoformat()
FIX = {
 'index.html': ('DataSpark Tech | Software, AI, Websites & Hosting, Dallas TX', 'DataSpark Tech LLC builds custom software and AI tools, websites for local businesses, and the domains, email and hosting they run on. One Dallas team.'),
 'services.html': ('Software, AI, Website & Hosting Services | DataSpark Tech', 'Custom software and AI, websites for local businesses, and domains, business email, hosting and servers, all from one Dallas team. See every service and price.'),
 'portfolio.html': ('Portfolio: Products, Platforms & Website Designs | DataSpark', 'Products and platforms DataSpark Tech built and runs: MyHealthyGlucose, HRGrove, OrbitCite, our websites and domains platforms, and 15 website designs.'),
 'about.html': ('About DataSpark Tech LLC | Dallas Software Company', None),
 'contact.html': ('Contact DataSpark Tech LLC | Start a Software Project', None),
 'pricing.html': ('Pricing: Software, Websites, Domains & Hosting | DataSpark', 'How DataSpark Tech prices custom software, plus clear prices for websites, domains, business email, hosting and servers.'),
 'faq.html': ('FAQ: Software, Websites & Hosting | DataSpark Tech LLC', None),
 'careers.html': ('Careers at DataSpark Tech LLC | Remote Engineering Jobs', 'Join DataSpark Tech LLC, a Dallas software company with a distributed team of engineers across the US and India. See open roles and how to apply.'),
 'cookies.html': ('Cookie Policy | DataSpark Tech LLC', 'Which cookies and similar technologies datasparktech.com uses, why we use them, and how you can control or turn them off in your browser.'),
 'accessibility.html': ('Accessibility Statement | DataSpark Tech LLC', 'How DataSpark Tech LLC works to make datasparktech.com usable for everyone, the standards we aim for, and how to tell us about an accessibility problem.'),
 'apply.html': ('Apply for a Job | DataSpark Tech LLC Careers', None),
 'packages.html': ('Software Development Packages & Prices | DataSpark Tech', None),
 'partners.html': ('Partners & Products: HRGrove, Zielit & More | DataSpark', None),
}
ORG = {'@type': 'Organization', '@id': D + '/#org', 'name': 'DataSpark Tech LLC', 'alternateName': 'DataSpark Tech', 'url': D + '/',
       'logo': {'@type': 'ImageObject', 'url': D + '/assets/img/logo-lockup.png', 'width': 1800, 'height': 520},
       'email': 'connect@datasparktech.com', 'slogan': 'Innovation Through Data',
       'address': {'@type': 'PostalAddress', 'addressLocality': 'Dallas', 'addressRegion': 'TX', 'addressCountry': 'US'},
       'sameAs': ['https://websites.datasparktech.com/', 'https://domain.datasparktech.com/'],
       'knowsAbout': ['Custom software development', 'Workflow automation', 'Cloud migration', 'Artificial intelligence', 'IT services', 'Website design', 'Domain registration', 'Web hosting', 'Business email'],
       'subOrganization': [{'@type': 'ProfessionalService', 'name': 'DataSpark Tech Websites', 'url': 'https://websites.datasparktech.com/', 'description': 'Websites and local SEO for small businesses.'}, {'@type': 'ProfessionalService', 'name': 'DataSpark Domains', 'url': 'https://domain.datasparktech.com/', 'description': 'Domain names, business email, web hosting and servers.'}]}
def strip(x): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip()
pages = sorted(glob.glob('*.html'))
for f in pages:
    s = open(f).read()
    # remove anything this script added before (idempotent)
    s = re.sub(r'\n?<!-- seo:start -->.*?<!-- seo:end -->', '', s, flags=re.S)
    t, d = FIX.get(f, (None, None))
    if t: s = re.sub(r'<title>.*?</title>', '<title>' + html.escape(t, quote=False) + '</title>', s, count=1, flags=re.S)
    if d: s = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + html.escape(d) + m.group(2), s, count=1)
    title = strip(re.search(r'<title>(.*?)</title>', s, re.S).group(1))
    desc = strip(re.search(r'name="description" content="(.*?)"', s).group(1))
    url = D + ('/' if f == 'index.html' else '/' + f)
    noindex = f == 'apply.html' and False
    g = [ORG, {'@type': 'WebSite', '@id': D + '/#website', 'url': D + '/', 'name': 'DataSpark Tech LLC', 'publisher': {'@id': D + '/#org'}}]
    wp = {'@type': {'about.html': 'AboutPage', 'contact.html': 'ContactPage', 'faq.html': 'FAQPage'}.get(f, 'WebPage'), '@id': url + '#page', 'url': url, 'name': title, 'description': desc, 'isPartOf': {'@id': D + '/#website'}, 'about': {'@id': D + '/#org'}}
    if f != 'index.html':
        g.append({'@type': 'BreadcrumbList', '@id': url + '#crumbs', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': D + '/'}, {'@type': 'ListItem', 'position': 2, 'name': re.split(r' [|—] ', title)[0], 'item': url}]})
        wp['breadcrumb'] = {'@id': url + '#crumbs'}
    if f == 'faq.html':
        qa = re.findall(r'<button class="faq-q"><span>(.*?)</span>.*?<div class="faq-a-inner">(.*?)</div>', s, re.S)
        wp['mainEntity'] = [{'@type': 'Question', 'name': strip(q), 'acceptedAnswer': {'@type': 'Answer', 'text': strip(a)}} for q, a in qa]
    g.append(wp)
    ld = json.dumps({'@context': 'https://schema.org', '@graph': g}, separators=(',', ':'), ensure_ascii=False).replace('</', '<\\/')
    block = f'''<!-- seo:start -->
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#0B0920">
<meta name="google-adsense-account" content="ca-pub-2742837566701449">
<meta property="og:type" content="website">
<meta property="og:site_name" content="DataSpark Tech LLC">
<meta property="og:locale" content="en_US">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{D}/assets/img/logo-lockup.png">
<meta property="og:image:width" content="1800">
<meta property="og:image:height" content="520">
<meta name="twitter:card" content="summary">
<link rel="apple-touch-icon" href="assets/img/favicon.png">
<script type="application/ld+json">{ld}</script>
<!-- seo:end -->'''
    s = s.replace('<link rel="icon"', block + '\n<link rel="icon"', 1)
    s = s.replace('<script src="assets/js/main.js"></script>', '<script src="assets/js/main.js" defer></script>')
    # logo text is right next to the badge, so the badge image is decorative
    s = s.replace('<img class="badge" src="assets/img/badge.svg" alt="DataSpark Tech LLC">', '<img class="badge" src="assets/img/badge.svg" alt="" width="40" height="40">')
    # Blog link in the main menu, mobile menu and footer
    if 'href="blog/"' not in s:
        s = s.replace('<a href="faq.html">FAQ</a>', '<a href="faq.html">FAQ</a>\n      <a href="blog/">Blog</a>')
    # link to the websites service from every footer
    if 'websites.datasparktech.com' not in s.split('<footer')[-1]:
        s = s.replace('<a href="contact.html">Contact</a>\n      </div>\n    </div>\n    <div class="footer-bottom">', '<a href="contact.html">Contact</a>\n        <a href="https://websites.datasparktech.com/">Small business websites</a>\n      </div>\n    </div>\n    <div class="footer-bottom">', 1)
    open(f, 'w').write(s)
pr = {'index.html': '1.0', 'services.html': '0.9', 'portfolio.html': '0.8', 'pricing.html': '0.8', 'contact.html': '0.8', 'about.html': '0.7', 'faq.html': '0.7', 'careers.html': '0.5', 'apply.html': '0.4'}
blog_pages = sorted(glob.glob('blog/*.html'))
def lm(p):
    m = re.search(r'"dateModified":"([0-9-]{10})', open(p).read()) if p.startswith('blog/') else None
    return m.group(1) if m else TODAY
with open('sitemap.xml', 'w') as fh:
    fh.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
        f'  <url><loc>{D}/{"" if p == "index.html" else p.replace("blog/index.html", "blog/")}</loc><lastmod>{lm(p)}</lastmod><priority>{pr.get(p, "0.7" if p.startswith("blog/") else "0.3")}</priority></url>\n' for p in pages + blog_pages) + '</urlset>\n')
with open('robots.txt', 'w') as fh:
    fh.write(f'User-agent: *\nAllow: /\nDisallow: /_blog/\nDisallow: /_tools/\nSitemap: {D}/sitemap.xml\n')
open('ads.txt','w').write('google.com, pub-2742837566701449, DIRECT, f08c47fec0942fa0\n')
print('patched', len(pages), 'pages')
