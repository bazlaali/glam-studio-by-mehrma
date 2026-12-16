#!/usr/bin/env python3
"""Run once you know your real domain:  python3 set-domain.py yourdomain.com
Adds canonical URL, Open Graph/Twitter image + URL and JSON-LD url/logo/image to index.html,
creates sitemap.xml and adds the Sitemap line to robots.txt. Safe to re-run."""
import sys,re,json,datetime,pathlib
if len(sys.argv)<2: sys.exit("Usage: python3 set-domain.py yourdomain.com")
d=re.sub(r'^https?://','',sys.argv[1].strip().lower()).strip('/')
base=f"https://{d}/";here=pathlib.Path(__file__).parent
p=here/"index.html";s=p.read_text(encoding="utf-8")
s=re.sub(r'<!--domain-->.*?<!--/domain-->','',s,flags=re.S)
blk=('<!--domain--><link rel="canonical" href="%s"><meta property="og:url" content="%s"><meta property="og:image" content="%simages/hero-banner.webp">'
     '<meta property="og:image:width" content="800"><meta property="og:image:height" content="1000"><meta name="twitter:image" content="%simages/hero-banner.webp"><!--/domain-->')%(base,base,base,base)
s=s.replace('<meta name="twitter:card" content="summary">','<meta name="twitter:card" content="summary_large_image">')
s=s.replace('<script type="application/ld+json">',blk+'<script type="application/ld+json">',1)
def fix(m):
    j=json.loads(m.group(1))
    if isinstance(j,list) and j and j[0].get("@type")=="BeautySalon":
        j[0]["url"]=base;j[0]["image"]=base+"images/hero-banner.webp";j[0]["logo"]=base+"images/glam-studio-logo.webp"
    return '<script type="application/ld+json">'+json.dumps(j,ensure_ascii=False)+'</script>'
s=re.sub(r'<script type="application/ld\+json">(.*?)</script>',fix,s,flags=re.S)
p.write_text(s,encoding="utf-8")
(here/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>%s</loc><lastmod>%s</lastmod></url></urlset>\n'%(base,datetime.date.today().isoformat()),encoding="utf-8")
(here/"robots.txt").write_text("User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n"%base,encoding="utf-8")
print("Done. Domain set to",base)
