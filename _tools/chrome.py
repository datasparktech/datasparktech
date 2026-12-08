# Shared header, footer and v2 assets for every root page of datasparktech.com.
# Run:  python3 _tools/chrome.py && python3 _tools/seo.py && python3 _tools/blog.py
# (blog.py copies the header and footer from about.html, so run this first.)
import re, glob, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
V = '20261205c'
W = 'https://websites.datasparktech.com/'
DOM = 'https://domain.datasparktech.com/'
EXT = '<span class="ext" aria-hidden="true">&#8599;</span>'
NAV = [('services.html', 'Services'), ('packages.html', 'Packages'), (W, 'Websites'), (DOM, 'Domains'), ('portfolio.html', 'Portfolio'),
       ('pricing.html', 'Pricing'), ('partners.html', 'Partners'), ('about.html', 'About'), ('contact.html', 'Contact')]
LOGO = '''<a href="index.html" class="logo-lockup">
      <img class="badge" src="assets/img/badge.svg" alt="" width="40" height="40">
      <span class="logo-text">
        <span class="word">Data<span>Spark</span></span>
        <span class="sub">TECH LLC</span>
      </span>
    </a>'''

def links(cls=''):
    out = []
    for href, label in NAV:
        ext = href.startswith('http')
        out.append(f'<a href="{href}"{" target=\"_blank\" rel=\"noopener\"" if False else ""}>{label}{EXT if ext and cls != "m" else ""}</a>')
    return '\n      '.join(out)

HEADER = f'''<header class="site-header">
  <nav>
    {LOGO}
    <div class="nav-links">
      {links()}
    </div>
    <div class="nav-cta">
      <a href="contact.html" class="btn btn-primary">Start a project</a>
    </div>
    <button class="nav-toggle" aria-label="Open menu"><span></span></button>
  </nav>
  <div class="mobile-menu">
    <a href="index.html">Home</a>
    {links("m")}
    <a href="contact.html" class="btn btn-primary btn-block">Start a project</a>
  </div>
</header>'''

FOOTER = f'''<footer>
  <div class="wrap">
    <div class="footer-top">
      {LOGO}
      <div class="footer-cols">
        <div><h4>Software &amp; AI</h4>
          <a href="services.html">All services</a><a href="packages.html">Packages &amp; prices</a><a href="partners.html">Partners &amp; products</a><a href="services.html#ai">AI &amp; automation</a><a href="portfolio.html">Portfolio</a><a href="pricing.html">How pricing works</a></div>
        <div><h4>Websites</h4>
          <a href="{W}">Small business websites</a><a href="{W}templates.html">15 website designs</a><a href="{W}free-website.html">Free website (DFW)</a><a href="{W}pricing.html">Website pricing</a><a href="{W}online-store.html">Online stores</a><a href="{W}local-seo.html">Local SEO</a><a href="{W}branding.html">Branding kit</a><a href="{W}website-care.html">Website care</a><a href="{W}reseller.html">Reseller program</a></div>
        <div><h4>Domains &amp; Hosting</h4>
          <a href="{DOM}">Find a domain</a><a href="{DOM}hosting.html">Web hosting &amp; servers</a><a href="{DOM}email.html">Business email</a><a href="{DOM}services.html">SSL &amp; servers</a><a href="{DOM}transfer.html">Transfer a domain</a><a href="{DOM}help.html">Help center</a><a href="{W}status.html">Service status</a></div>
        <div><h4>Company</h4>
          <a href="about.html">About</a><a href="careers.html">Careers</a><a href="faq.html">FAQ</a><a href="blog/">Blog</a><a href="contact.html">Contact</a></div>
      </div>
    </div>
    <div class="footer-bottom">
      <span>&copy; 2026 DataSpark Tech LLC &middot; Dallas, TX &middot; <a href="mailto:connect@datasparktech.com">connect@datasparktech.com</a></span>
      <span>Innovation Through Data</span>
    </div>
    <div class="footer-legal">
      <a href="privacy.html">Privacy Policy</a>
      <a href="terms.html">Terms of Service</a>
      <a href="cookies.html">Cookie Policy</a>
      <a href="msa.html">Software Services Agreement</a>
      <a href="privacy-choices.html">Your Privacy Choices</a>
      <a href="legal.html">All legal policies</a>
      <a href="accessibility.html">Accessibility Statement</a>
    </div>
  </div>
</footer>'''

for f in sorted(glob.glob('*.html')):
    s = open(f).read()
    s = re.sub(r'<header class="site-header">.*?</header>', lambda m: HEADER, s, count=1, flags=re.S)
    # footer: replace from <footer> to the last </footer> (older pages had a stray duplicate close)
    s = re.sub(r'<footer>.*</footer>', lambda m: FOOTER, s, count=1, flags=re.S)
    s = re.sub(r'\n?<link rel="stylesheet" href="assets/css/v2\.css[^"]*">', '', s)
    s = re.sub(r'(<link rel="stylesheet" href="assets/css/style\.css)[^"]*(">)', r'\1?v=' + V + r'\2' + f'\n<link rel="stylesheet" href="assets/css/v2.css?v={V}">', s, count=1)
    s = re.sub(r'\n?<script src="assets/js/v2\.js[^"]*" defer></script>', '', s)
    s = re.sub(r'<script src="assets/js/main\.js[^"]*" defer></script>', f'<script src="assets/js/main.js?v={V}" defer></script>\n<script src="assets/js/v2.js?v={V}" defer></script>', s)
    # mark the current page in the nav
    s = s.replace(f'<a href="{f}">', f'<a href="{f}" class="active">', 2) if f != 'index.html' else s
    open(f, 'w').write(s)
print('chrome updated')
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'links.py')).read())
print('Home links fixed in', fix_home_links(os.getcwd()), 'pages')
