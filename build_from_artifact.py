#!/usr/bin/env python3
from pathlib import Path
from lxml import html, etree
import base64, hashlib, html as htmlmod, json, re, copy
ROOT=Path(__file__).parent
BASE='https://angelabank.github.io/OfficialProps.ca'
SRC=Path.home()/'workspace/your_files/avertissement-officialprops-ca/avertissement-officialprops-ca.html'
doc=html.fromstring(SRC.read_bytes())
pages=doc.xpath('//article[contains(concat(" ",normalize-space(@class)," ")," page ")]')
css=doc.xpath('//style/text()')[0]
css += '\n.page{display:block!important}.wrap{max-width:1120px;margin:auto;padding:24px}img{max-width:100%;height:auto}nav.crumbs{display:none}.static-nav a{color:var(--ink,#111);text-decoration:none;background:#fff1f2;padding:8px 12px;border-radius:999px}.static-nav details summary{cursor:pointer;font-weight:900;color:#a3161b;padding:8px}.shot figcaption strong,.videoproof li strong{display:inline!important}.static-nav{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;padding:14px;background:#fff}.static-nav a{font-weight:700}.static-nav details{width:100%;text-align:center}.static-nav details[open]{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:8px;text-align:left}\n'
(ROOT/'assets').mkdir(exist_ok=True)
(ROOT/'assets/style.css').write_text(css,encoding='utf-8')
imgmap={
'ac8fc2089015':'officialprops-shop-top.jpg','82c3192b0f1f':'officialprops-products.jpg','5eadf9316f99':'officialprops-payment-guarantee.jpg','d014a68ee7ff':'trustpilot-profile.jpg','40e81a996d47':'trustpilot-scam-reviews.jpg','7e57d102e0b7':'trustpilot-280-review.jpg','759141529946':'trustpilot-rating.jpg','4d953d121c9d':'zoom-bundle.jpg','79834ee105de':'zoom-100.jpg','6d01fc7c7f48':'zoom-50.jpg','6787c460dc72':'zoom-20.jpg','57fb0905a531':'zoom-starter.jpg','157000550e58':'zoom-adhesive.jpg','04b8e3c0beb6':'zoom-custom.jpg'}
routes={}
info=[]
for p in pages:
    pid=p.get('id')  # page-fr-accueil
    rest=pid[5:]
    lang,slug=rest.split('-',1)
    path='' if slug in ('accueil','home') else slug+'/'
    url=f'{BASE}/{lang}/{path}'
    routes[f'#/{lang}/{slug}']=url
    routes[f'#/{lang}/{slug}/']=url
    info.append((lang,slug,path,url,p))
# pair by order
pairs={}
for i,(lang,slug,path,url,p) in enumerate(info):
    pairs[i]=info[i+32] if i<32 else info[i-32]
def clean_text(x): return re.sub(r'\s+',' ',x).strip()
for i,(lang,slug,path,url,p0) in enumerate(info):
    p=copy.deepcopy(p0)
    p.set('style','display:block')
    # replace images and links
    for img in p.xpath('.//img'):
        src=img.get('src') or ''
        if src.startswith('data:image'):
            b64=src.split(',',1)[1]
            h=hashlib.sha256(base64.b64decode(b64)).hexdigest()[:12]
            fn=imgmap.get(h)
            if fn: img.set('src',f'{BASE}/assets/img/{fn}')
        img.set('loading','lazy')
    for a in p.xpath('.//a[@href]'):
        href=a.get('href')
        if href and href.startswith('data:image'):
            h=hashlib.sha256(base64.b64decode(href.split(',',1)[1])).hexdigest()[:12]
            if h in imgmap: a.set('href',f'{BASE}/assets/img/{imgmap[h]}')
        elif href in routes: a.set('href',routes[href])
        elif href and href.startswith('#/'):
            # try without trailing parts
            a.set('href',routes.get(href.rstrip('/'),href))
    h1s=p.xpath('.//h1')
    h1=clean_text(h1s[0].text_content()) if h1s else 'OfficialProps.ca'
    paras=[clean_text(x.text_content()) for x in p.xpath('.//p') if len(clean_text(x.text_content()))>60]
    desc=(paras[0][:240] if paras else h1)
    title=h1 if 'OfficialProps' in h1 else h1+' — OfficialProps.ca'
    other=pairs[i]
    same=[x for x in info if x[0]==lang]
    nav=''.join(f'<a href="{x[3]}">{htmlmod.escape(clean_text(x[4].xpath(".//h1")[0].text_content()) if x[4].xpath(".//h1") else x[1])}</a>' for x in same[:8])
    allnav=''.join(f'<a href="{x[3]}">{htmlmod.escape(clean_text(x[4].xpath(".//h1")[0].text_content()) if x[4].xpath(".//h1") else x[1])}</a>' for x in same)
    article=etree.tostring(p,encoding='unicode',method='html')
    ld={'@context':'https://schema.org','@type':'WebPage','name':title,'description':desc,'inLanguage':'fr-CA' if lang=='fr' else 'en-CA','url':url,'about':{'@type':'WebSite','name':'OfficialProps.ca','url':'https://officialprops.ca/shop/'}}
    doc_html=f'''<!doctype html><html lang="{'fr-CA' if lang=='fr' else 'en-CA'}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{htmlmod.escape(title)}</title><meta name="description" content="{htmlmod.escape(desc)}"><meta name="robots" content="index,follow"><link rel="canonical" href="{url}"><link rel="alternate" hreflang="{'fr-CA' if lang=='fr' else 'en-CA'}" href="{url}"><link rel="alternate" hreflang="{'en-CA' if lang=='fr' else 'fr-CA'}" href="{other[3]}"><link rel="alternate" hreflang="x-default" href="{BASE}/"><meta property="og:type" content="website"><meta property="og:title" content="{htmlmod.escape(title)}"><meta property="og:description" content="{htmlmod.escape(desc)}"><meta property="og:url" content="{url}"><meta name="twitter:card" content="summary_large_image"><link rel="stylesheet" href="{BASE}/assets/style.css"><script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script></head><body><div class="hazard"></div><div class="topnav"><div class="inner"><a class="brand" href="{BASE}/{lang}/">⚠ OfficialProps.ca</a><nav><a href="{other[3]}">{'English' if lang=='fr' else 'Français'}</a></nav></div></div><nav class="static-nav">{nav}<details><summary>{'Toutes les pages' if lang=='fr' else 'All pages'}</summary>{allnav}</details></nav><main class="wrap">{article}</main><footer class="wrap"><p>{'Ce site rapporte le témoignage d’un acheteur et des avis publics vérifiés le 14 décembre 2026. Fraude présumée; aucune décision de tribunal.' if lang=='fr' else 'This site reports one buyer’s account and public reviews checked on December 14, 2026. Alleged fraud; no court decision.'}</p></footer></body></html>'''
    out=ROOT/lang/path/'index.html'
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(doc_html,encoding='utf-8')
(ROOT/'index.html').write_text(f'''<!doctype html><html lang="en-CA"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0; url=en/"><title>OfficialProps.ca — Warning / Avertissement</title><meta name="description" content="Bilingual warning about OfficialProps.ca / Avertissement bilingue sur OfficialProps.ca"><link rel="canonical" href="{BASE}/"><link rel="alternate" hreflang="fr-CA" href="{BASE}/fr/"><link rel="alternate" hreflang="en-CA" href="{BASE}/en/"></head><body><h1>OfficialProps.ca</h1><p><a href="en/">English warning</a> · <a href="fr/">Avertissement en français</a></p></body></html>''',encoding='utf-8')
urls=[BASE+'/']+[x[3] for x in info]
(ROOT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{u}</loc></url>' for u in urls)+'</urlset>',encoding='utf-8')
(ROOT/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n',encoding='utf-8')
(ROOT/'404.html').write_text(f'<!doctype html><title>404</title><h1>Page not found / Page introuvable</h1><p><a href="{BASE}/en/">English</a> · <a href="{BASE}/fr/">Français</a></p>',encoding='utf-8')
print('Generated',len(info),'full pages')
