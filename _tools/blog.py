#!/usr/bin/env python3
"""Builds the blog for datasparktech.com from Markdown files in _blog/posts/.

Add an article: create _blog/posts/<slug>.md with this header, then run  python3 _tools/blog.py

    ---
    title: Article title
    description: One or two sentences for Google and the blog list.
    date: 2026-11-28
    updated: 2026-12-05   (optional)
    ---

Markdown supported: ## and ### headings, paragraphs, - lists, 1. lists, **bold**, *italic*, [links](blog/other.html).
Links are relative to the site root (contact.html, blog/other-post.html).
The pages reuse the header and footer of about.html, so the design always matches the rest of the site.
"""
import os, re, json, html, glob, datetime, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
D = 'https://datasparktech.com'
subprocess.run([sys.executable, '_tools/seo.py'], check=True)  # make sure root pages (and the template) are current

def strip(x): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip()

def md(src):
    out, lst = [], None
    for line in html.escape(src, quote=False).split('\n'):
        l = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', line)
        l = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<em>\1</em>', l)
        l = re.sub(r'\[([^\]]+)\]\(((?:https?://|mailto:)[^\s)]+|[a-z0-9/\-]+\.html|blog/)\)', r'<a href="\2">\1</a>', l)
        m, n = re.match(r'^\s*[-*] (.*)', l), re.match(r'^\s*\d+\. (.*)', l)
        if m or n:
            kind = 'ul' if m else 'ol'
            if lst != kind:
                if lst: out.append(f'</{lst}>')
                out.append(f'<{kind}>'); lst = kind
            out.append(f'<li>{(m or n).group(1)}</li>'); continue
        if lst: out.append(f'</{lst}>'); lst = None
        if l.startswith('### '): out.append(f'<h3>{l[4:]}</h3>')
        elif l.startswith('## '):
            hid = re.sub(r'[^a-z0-9]+', '-', strip(l[3:]).lower()).strip('-')
            out.append(f'<h2 id="{hid}">{l[3:]}</h2>')
        elif l.strip(): out.append(f'<p>{l}</p>')
    if lst: out.append(f'</{lst}>')
    return '\n'.join(out)

def load(path):
    raw = open(path, encoding='utf-8').read()
    m = re.match(r'^---\n(.*?)\n---\n(.*)$', raw, re.S)
    meta = {}
    for ln in m.group(1).splitlines():
        if ':' in ln:
            k, v = ln.split(':', 1); meta[k.strip()] = v.strip().strip('"')
    slug = os.path.splitext(os.path.basename(path))[0]
    body = md(m.group(2).strip())
    words = len(strip(body).split())
    return dict(slug=slug, seo_title=meta.get('seo_title'), title=meta['title'], desc=meta['description'], date=meta['date'], updated=meta.get('updated', meta['date']),
                body=body, words=words, minutes=max(1, round(words / 230)))

posts = sorted((load(p) for p in glob.glob('_blog/posts/*.md')), key=lambda p: (p['date'], p['title']), reverse=True)

tpl = open('about.html', encoding='utf-8').read()
tpl = re.sub(r'\n?<!-- seo:start -->.*?<!-- seo:end -->', '', tpl, flags=re.S)
tpl = tpl.replace(' class="active"', '')
head, rest = tpl.split('<main>', 1)
foot = rest.split('</main>', 1)[1]

ORG = {'@type': 'Organization', '@id': D + '/#org', 'name': 'DataSpark Tech LLC', 'url': D + '/', 'logo': D + '/assets/img/logo-lockup.png'}

def page(url_path, title, desc, main, ld, og_type='website', extra=''):
    url = D + '/' + url_path
    h = head
    h = re.sub(r'<title>.*?</title>', '<title>' + html.escape(title, quote=False) + '</title>', h, count=1, flags=re.S)
    h = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + html.escape(desc) + m.group(2), h, count=1)
    block = f'''<base href="/">
<!-- seo:start -->
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#0B0920">
<meta name="google-adsense-account" content="ca-pub-2742837566701449">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="DataSpark Tech LLC">
<meta property="og:locale" content="en_US">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{D}/assets/img/logo-lockup.png">
<meta name="twitter:card" content="summary">{extra}
<link rel="alternate" type="application/rss+xml" title="DataSpark Tech blog" href="{D}/blog/feed.xml">
<script type="application/ld+json">{json.dumps({'@context': 'https://schema.org', '@graph': ld}, separators=(',', ':'), ensure_ascii=False).replace('</', '<\\/')}</script>
<!-- seo:end -->'''
    h = h.replace('<link rel="icon"', block + '\n<link rel="icon"', 1)
    return h + '<main>\n' + main + '\n</main>' + foot

def nice(d): return datetime.date.fromisoformat(d).strftime('%B %-d, %Y')
os.makedirs('blog', exist_ok=True)
for f in glob.glob('blog/*.html'): os.remove(f)

STYLE = '''<style>
.post-list{list-style:none;padding:0;margin:0}
.post-list li{padding:28px 0;border-bottom:1px solid var(--paper-line)}
.post-list li:first-child{padding-top:0}
.post-list h2{font-family:var(--display);font-size:24px;line-height:1.25;margin:6px 0 10px}
.post-list h2 a{color:var(--ink)}
.post-list h2 a:hover{color:var(--violet)}
.post-list p{color:var(--ink-soft);line-height:1.7;margin:0 0 10px}
.post-list .more{color:var(--violet);font-weight:600;font-size:14px}
.post-foot{margin-top:48px;padding-top:28px;border-top:1px solid var(--paper-line)}
.post-foot h2{font-family:var(--display);font-size:20px;margin:0 0 12px}
.post-foot ul{padding-left:20px;margin:0 0 28px}
.post-foot li{margin-bottom:8px}
.post-foot a:not(.btn){color:var(--violet)}
.post-cta{background:var(--paper);border:1px solid var(--paper-line);border-radius:16px;padding:24px 26px}
.post-cta p{margin:0 0 14px;color:var(--ink-soft);line-height:1.7}
</style>'''

for p in posts:
    path = f"blog/{p['slug']}.html"
    others = [q for q in posts if q is not p][:3]
    main = f'''{STYLE}
<div class="page-header">
  <div class="wrap">
    <span class="eyebrow">BLOG</span>
    <h1>{html.escape(p['title'])}</h1>
    <p>{html.escape(p['desc'])}</p>
  </div>
</div>
<section class="section">
  <div class="legal-wrap">
    <p class="legal-meta"><a href="blog/">All articles</a> &nbsp;&middot;&nbsp; <time datetime="{p['date']}">{nice(p['date'])}</time> &nbsp;&middot;&nbsp; {p['minutes']} min read &nbsp;&middot;&nbsp; DataSpark Tech LLC</p>
    <article class="legal-content" style="margin-top:28px">
{p['body']}
    </article>
    <div class="post-foot">
      <h2>Keep reading</h2>
      <ul>{''.join(f'<li><a href="blog/{q["slug"]}.html">{html.escape(q["title"])}</a></li>' for q in others)}</ul>
      <div class="post-cta"><p><strong>Have a project in mind?</strong> We build custom software, automate workflows and run IT for small and mid-sized businesses. Tell us what you&rsquo;re working on and we&rsquo;ll give you an honest recommendation.</p><a href="contact.html" class="btn btn-primary">Start a project</a></div>
    </div>
  </div>
</section>'''
    url = f'{D}/{path}'
    ld = [ORG,
          {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': D + '/'}, {'@type': 'ListItem', 'position': 2, 'name': 'Blog', 'item': D + '/blog/'}, {'@type': 'ListItem', 'position': 3, 'name': p['title'], 'item': url}]},
          {'@type': 'BlogPosting', '@id': url + '#article', 'headline': p['title'][:110], 'description': p['desc'], 'url': url, 'mainEntityOfPage': url,
           'datePublished': p['date'], 'dateModified': p['updated'], 'wordCount': p['words'], 'inLanguage': 'en-US', 'image': D + '/assets/img/logo-lockup.png',
           'author': {'@type': 'Organization', '@id': D + '/#org', 'name': 'DataSpark Tech LLC', 'url': D + '/about.html'}, 'publisher': {'@id': D + '/#org'}}]
    extra = f'\n<meta property="article:published_time" content="{p["date"]}">\n<meta property="article:modified_time" content="{p["updated"]}">'
    open(path, 'w', encoding='utf-8').write(page(path, p.get('seo_title') or (f"{p['title']} | DataSpark Tech Blog" if len(p['title']) < 44 else p['title']), p['desc'], main, ld, 'article', extra))

items = ''.join(f'''<li><span class="legal-meta"><time datetime="{p['date']}">{nice(p['date'])}</time> &nbsp;&middot;&nbsp; {p['minutes']} min read</span><h2><a href="blog/{p['slug']}.html">{html.escape(p['title'])}</a></h2><p>{html.escape(p['desc'])}</p><a class="more" href="blog/{p['slug']}.html">Read the article</a></li>''' for p in posts)
main = f'''{STYLE}
<div class="page-header">
  <div class="wrap">
    <span class="eyebrow">BLOG</span>
    <h1>Notes on software, automation and IT.</h1>
    <p>Practical guides for owners and managers of small and mid-sized businesses, written by the DataSpark Tech team.</p>
  </div>
</div>
<section class="section">
  <div class="legal-wrap">
    <ul class="post-list">{items}</ul>
    <div class="post-foot"><div class="post-cta"><p>Looking for help with your website instead? Our <a href="https://websites.datasparktech.com/blog.html">small business websites blog</a> covers local SEO, Google reviews and more.</p></div></div>
  </div>
</section>'''
ld = [ORG, {'@type': 'Blog', '@id': D + '/blog/#blog', 'name': 'DataSpark Tech Blog', 'url': D + '/blog/', 'publisher': {'@id': D + '/#org'},
            'blogPost': [{'@type': 'BlogPosting', 'headline': p['title'], 'url': f"{D}/blog/{p['slug']}.html", 'datePublished': p['date']} for p in posts]},
      {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': D + '/'}, {'@type': 'ListItem', 'position': 2, 'name': 'Blog', 'item': D + '/blog/'}]}]
open('blog/index.html', 'w', encoding='utf-8').write(page('blog/', 'Software, Automation & IT Guides | DataSpark Tech Blog', 'Practical guides on custom software, workflow automation, AI, cloud and IT for small and mid-sized businesses.', main, ld))

# RSS feed
rss = ''.join(f'''<item><title>{html.escape(p['title'])}</title><link>{D}/blog/{p['slug']}.html</link><guid>{D}/blog/{p['slug']}.html</guid><pubDate>{datetime.datetime.fromisoformat(p['date']).strftime('%a, %d %b %Y 12:00:00 +0000')}</pubDate><description>{html.escape(p['desc'])}</description></item>''' for p in posts)
open('blog/feed.xml', 'w', encoding='utf-8').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>DataSpark Tech Blog</title><link>{D}/blog/</link><description>Software, automation and IT guides for small and mid-sized businesses.</description>{rss}</channel></rss>\n')

subprocess.run([sys.executable, '_tools/seo.py'], check=True)  # refresh sitemap with the blog pages
print('Blog:', len(posts), 'articles ->', 'blog/')
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'links.py')).read())
print('Home links fixed in', fix_home_links(os.getcwd()), 'pages')
