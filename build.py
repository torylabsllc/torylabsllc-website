import json,pathlib,html,re
D=pathlib.Path('dist')
items=json.load(open('projects.json'))
assert len(set(i[0] for i in items))==len(items)
base='https://torylabs.tech'
logo='<img src="/beaker.png" alt="" width="36" height="36">'
mail='mailto:torylabsllc@gmail.com'
measurement=pathlib.Path('analytics-id.txt').read_text().strip()
if measurement and not re.fullmatch(r'G-[A-Z0-9]{6,20}',measurement):
 raise ValueError('Invalid GA4 measurement ID')
analytics=f"""<script async src="https://www.googletagmanager.com/gtag/js?id={measurement}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{measurement}',{{allow_google_signals:false,allow_ad_personalization_signals:false}});</script>""" if measurement else ''
descriptions={
'drum-kit':'Trending Sounds is a digital drum kit from Tory Labs with WAV samples for beat making.',
'roomboards':'Explore Room Boards AI, a Tory Labs project for redesigning a room from a photo, choosing an interior style and discovering real furniture.',
'furnishavenue':'Discover Furnish Avenue, a Tory Labs furniture marketplace for comparing home furnishings, lighting and decor across retailers.',
'browser':'Discover the Tory Labs Private Browser project for separate browsing profiles and clearer connection privacy information.',
'coverlab':'Discover CoverLab AI, a Tory Labs project for exploring single and album cover art ideas.',
'web-engine':'Explore Web Engine, a Tory Labs website design project for businesses that want a clearer, more useful online presence.',
'gifts':'Discover Animated Gifts, a Tory Labs digital gifting project for personal gift card surprises.'
}
related_resources={
'roomboards':'<p>Planning your next makeover? Explore practical <a href="https://roomboardsai.com/design-guides/">room design guides from Room Boards AI</a>.</p>',
'furnishavenue':'<p>Before you shop, explore <a href="https://furnishavenue.com/guides/">furniture buying guides from Furnish Avenue</a>.</p>'
}
covers={
 'systems-over-hype':('systems-over-hype.jpg','Systems Over Hype, the 2027 Technology Book from Tory Labs Press'),
 'drum-kit':('trending-sounds-vol-1.jpg','Tory Labs Trending Sounds Vol. 1 drum kit cover'),
 'roomboards':('roomboards-house.png','Room Boards AI green perspective house logo'),
 'tory-studio-pro':('tory-studio-pro.jpg','Tory Studio logo with a vinyl record')}
kit_download='https://torystudio.com/downloads/Tory-Labs-Drum-Kit.zip'
kit_ready=True
sprite_order=['roomboards','furnishavenue','browser','coverlab','web-engine','gifts']
def page(title,desc,body,slug=''):
 image,alt=covers.get(slug,('tory-labs.png','Tory Labs, independent software studio in Minnesota'))
 canonical=base+'/'+(slug+'/' if slug else '')
 org={'@type':'Organization','@id':base+'/#studio','name':'Tory Labs','legalName':'Tory Labs LLC','url':base+'/','logo':base+'/beaker.png'}
 site={'@type':'WebSite','@id':base+'/#website','name':'Tory Labs','url':base+'/','publisher':{'@id':org['@id']}}
 info={'@type':'WebPage','name':html.unescape(title),'description':html.unescape(desc),'url':canonical,'isPartOf':{'@id':site['@id']},'publisher':{'@id':org['@id']}}
 graph=[org,site,info]
 if slug:
  if url:
   info['about']={'@type':'Thing','name':html.unescape(name),'url':html.unescape(url)}
  if slug=='systems-over-hype':
   info['about']={'@type':'Book','name':name,'url':canonical,'numberOfPages':64,'bookFormat':'https://schema.org/EBook','publisher':{'@id':org['@id']},'encoding':{'@type':'MediaObject','encodingFormat':'application/pdf','contentUrl':base+url}}
  graph.append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Tory Labs','item':base+'/'},{'@type':'ListItem','position':2,'name':html.unescape(name),'item':canonical}]})
 share_tags=f'<meta name="twitter:image" content="{base}/{image}"><meta name="twitter:image:alt" content="{alt}">' if slug in ('roomboards','drum-kit') else ''
 structured=json.dumps({'@context':'https://schema.org','@graph':graph}).replace('<',r'\u003c')
 return f"""<!doctype html><html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<link rel="icon" sizes="96x96" type="image/png" href="/favicon.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#030306">
<meta property="og:site_name" content="Tory Labs"><meta property="og:type" content="website">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}"><meta property="og:image" content="{base}/{image}">
<meta property="og:image:alt" content="{alt}">
<meta name="twitter:card" content="summary_large_image">{share_tags}
<script type="application/ld+json">{structured}</script>
<link rel="stylesheet" href="/style.css">{analytics}</head><body>
<header><nav><a class=brand href="/">{logo}Tory Labs</a>
<details><summary aria-label="Navigation menu">Menu</summary><div class=menu><a href="/">Home</a><a href="/#studio">Studio</a><a href="/#projects">Portfolio</a><a href="/#contact">Contact</a></div></details>
<a class=contact href="{mail}">Get in touch <svg width="13" height="13" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M2 14L14 2M3 2H14V13"/></svg></a></nav></header><main>{body}</main><footer><span>© 2026 Tory Labs LLC</span><a href="mailto:t@roomboardsai.com">t@roomboardsai.com</a></footer><script src="/home.js"></script></body></html>"""
partner_brands=["Ashley Furniture","TOV Furniture","ARIEL Bath","Decorbites","Balarugs","SICOTAS","Sleep Zone","Tribesigns","SUNJOY"]
partner_section='<section class="partner-section"><h2>Retail affiliate partners</h2><p>Room Boards AI has approved affiliate relationships with these brands. Product selection varies by catalog and availability.</p><ul class="partner-grid">'+''.join('<li>'+html.escape(brand)+'</li>' for brand in partner_brands)+'</ul></section>'
web_engine_examples = """
<section class="engine-examples" aria-labelledby="engine-examples-title">
  <div class="engine-example-intro">
    <h2 id="engine-examples-title">Web Engine in action</h2>
    <p>Discover candidate businesses, review opportunities and prepare tailored website redesign proposals with a human in control.</p>
  </div>
  <div class="engine-example-grid">
    <figure class="engine-example-card">
      <h3>Business discovery</h3>
      <p>Results from an actual source-growth run.</p>
      <dl class="engine-example-stats">
        <div><dt>New candidates</dt><dd>253</dd></div>
        <div><dt>Datasets discovered</dt><dd>4</dd></div>
        <div><dt>Total candidates</dt><dd>6,209</dd></div>
      </dl>
      <div class="engine-example-image"><img src="/web-engine/source-growth.png" width="582" height="57" alt="Web Engine source growth status: 253 new business candidates, 4 new datasets discovered and 6209 total candidates." loading="lazy" decoding="async"></div>
      <figcaption>Captured from the Web Engine on December 20, 2026. Candidates require review; they are not verified leads or sales.</figcaption>
    </figure>
    <figure class="engine-example-card">
      <h3>Website redesign &amp; proposal</h3>
      <p>Review a tailored website concept alongside a personalized draft email before approving any outreach.</p>
      <div class="engine-example-image engine-example-image--proposal"><img src="/web-engine/proposal-redacted.webp" width="964" height="538" alt="Actual Web Engine redesign review showing a proposed website and personalized proposal email with identifying business details redacted." loading="lazy" decoding="async"></div>
      <figcaption>Illustrative website proposal, not a live client website. Business-identifying details have been redacted.</figcaption>
    </figure>
    <figure class="engine-example-card">
      <h3>Approved proposal submission</h3>
      <p>After review and manual approval, the engine displays the email provider's submission status.</p>
      <div class="engine-example-image engine-example-image--gmail"><img src="/web-engine/gmail-accepted.webp" width="408" height="205" alt="Web Engine status confirming that Gmail accepted the message and delivery is not guaranteed." loading="lazy" decoding="async"></div>
      <figcaption>Gmail accepted the message. This does not guarantee delivery or a response.</figcaption>
    </figure>
  </div>
</section>
"""
accents={
 'stem-isolation-lab':'M9 46Q9 41 15 41T21 46V54Q21 59 15 59T9 54Z M26 35Q26 29 32 29T38 35V65Q38 71 32 71T26 65Z M80 46Q80 41 86 41T92 46V54Q92 59 86 59T80 54Z',
 'website-audit-lab':'M20 15H80Q91 15 91 26V74Q91 85 80 85H20Q9 85 9 74V26Q9 15 20 15Z M19 26V74H81V26Z',
 'eberly-paint':'M80 27H91V53L49 62V69H41V56L84 47V35H80Z M21 25H53V29H21Z'
}
cards=''
for i,row in enumerate(items):
 slug,name,kind,brief,detail,url,bg,ink,path=map(html.escape,row)
 assert re.fullmatch('[a-z0-9-]+',slug)
 offset=sprite_order.index(slug) if slug in sprite_order else i
 art=f'<div class="art logo-art"><span aria-hidden="true" class="project-mark" style="--logo-x:{(offset%3)*50}%;--logo-y:{(offset//3)*100}%"></span></div>'
 if slug=='drum-kit':
  url=kit_download if kit_ready else ''
  if kit_ready:
   detail='Download 32 WAV samples (2.9 MB ZIP). Extract the files and drag an 808, drum hit or synth sound into your sampler.'
 if slug in ('drum-kit','roomboards'):
  cover,label=covers[slug]
  bg,height=('#080f12',100) if slug=='drum-kit' else ('#eee5d9',84)
  art=f'<div class="art logo-art" style="background:{bg}"><img src="/{cover}" alt="{label}" style="position:absolute;width:auto;height:{height}%;object-fit:contain;border-radius:{22 if slug=="roomboards" else 0}%" decoding="async"></div>'
 elif slug=='systems-over-hype':
  cover,label=covers[slug]
  art=f'<div class="art logo-art" style="background:radial-gradient(ellipse at 45% 45%,#133d59,#080e1d 70%)"><img src="/{cover}" alt="{label}" style="position:absolute;height:84%;width:auto;transform:perspective(950px) rotateY(-14deg) rotateZ(-5deg);box-shadow:1px 0 #ccc,4px 1px #9aa5bc,6px 2px #102038,12px 14px 24px #0009;outline:1px solid #ffffff25"></div>'
 elif slug in covers:
  cover,_=covers[slug]
  art=f'<div class="art logo-art"><img alt="" src="/{cover}" style="width:100%;height:100%;object-fit:contain;position:absolute"></div>'
 elif slug in accents:
  art=f'<div class="art logo-art"><svg aria-hidden="true" viewBox="0 0 100 100" style="width:36%"><path fill="#{ink}" d="{path}"/><path fill="#{bg}" fill-rule="evenodd" d="{accents[slug]}"/></svg></div>'
 status='<small class=live>Live</small>' if url else '<small>In development</small>'
 if slug=='drum-kit' and not kit_ready:
  status='<small>Coming soon</small>'
 partner_summary='<p class="partner-summary">9 approved retail affiliates, including Ashley Furniture &amp; TOV Furniture.</p>' if slug=='roomboards' else ''
 cards+=f'<a class=card data-state="{int(bool(url))}" href="/{slug}/">{art}<div class=row><h3>{name}</h3>{status}</div><p>{brief}</p>{partner_summary}</a>'
 cta=f'<a class=cta href="{url}">Visit {name}</a>' if url else f'<a class=cta href="{mail}?subject={slug}">Ask about this project</a>'
 if slug=='drum-kit':
  cta=f'<a class=cta href="{kit_download}">Download drum kit (ZIP)</a>' if kit_ready else '<a class=cta href="https://torystudio.com/">Open Tory Studio Pro</a>'
 if slug=='systems-over-hype':
  cta=f'<div style="display:flex;align-items:center;flex-wrap:wrap;gap:18px"><a class=cta href="{url}">Read the book</a><a href="{url}" download style="text-decoration:underline;text-underline-offset:4px">Download PDF</a></div><p style="font-size:14px;margin:16px 0 0">Tory Labs Press · 64 pages · 1.5 MB</p>'
 partners=partner_section if slug=='roomboards' else web_engine_examples if slug=='web-engine' else ''
 nxt=items[(i+1)%len(items)]
 body=f'<article><div><div class=meta>{kind} {status}</div><h1>{name}</h1><h2>{brief}</h2><p>{detail}</p>{related_resources.get(slug,'')}{cta}</div>{art}</article>{partners}<section class=links><a href="/#projects">All projects</a><a href="/{nxt[0]}/">Next project · {html.escape(nxt[1])}</a></section>'
 (D/slug).mkdir(exist_ok=True)
 (D/slug/'index.html').write_text(page(name+' · '+kind+' | Tory Labs',descriptions.get(slug,brief),body,slug))
(D/'index.html').write_text(page('Tory Labs | Independent Software Studio in Minnesota','Explore Tory Studio Pro, the Trending Sounds drum kit, Room Boards AI and Stem Isolation Lab from Tory Labs, an independent Minnesota software studio.',f'''<div class=hero>
<div class=orb aria-hidden=true><i></i><i></i><i></i></div>
<section><h1>Apps and websites,<br><span>made in Minnesota.</span></h1>
<p>Tory Labs is an independent software studio building tools for music, home design and the web.</p>
<a class=cta href="#projects">Explore our work <span>→</span></a></section>
<a href="#studio" class=down aria-label="Scroll to studio">↓</a></div>
<section id=studio><div class=tunnel aria-hidden=true></div><div>
<h2>Inside the lab</h2><p>We build our own apps and take on client projects. That can mean helping a musician isolate a drum track or giving a local painter a better way to book work.</p><a href="#contact">Start a project <svg width="13" height="13" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M2 14L14 2M3 2H14V13"/></svg></a></div></section>
<section id=projects><div class=bar><h2>Portfolio</h2><div role=group aria-label="Filter projects"><button aria-pressed=true>All</button><button aria-pressed=false>Live</button><button aria-pressed=false>In development</button></div></div><div class=grid>{cards}</div></section>
<section id=contact><h2>What are you building?</h2><p>Tell us about your app or website.</p><a class=cta href="{mail}">torylabsllc@gmail.com <svg width="13" height="13" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M2 14L14 2M3 2H14V13"/></svg></a></section>'''))
urls=[base+'/']+[base+'/'+row[0]+'/' for row in items]
(D/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('<url><loc>'+url+'</loc></url>\n' for url in urls)+'</urlset>')
(D/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+base+'/sitemap.xml\n')
