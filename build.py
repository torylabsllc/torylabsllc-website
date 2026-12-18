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
'roomboards':'Upload a room photo to Room Boards AI, try a new interior design style and shop for furniture and decor that fit your space.',
'furnishavenue':'Browse furniture across brands with Furnish Avenue. Compare styles and prices in one marketplace and shop directly with retailers.',
'browser':'Explore the Tory Labs Private Browser project for separate browsing sessions, IP address checks and privacy settings for each workspace.',
'coverlab':'Meet CoverLab AI, a tool in development for musicians who want to explore album cover art ideas from the mood of a song or release.',
'web-engine':'See how Tory Labs uses Web Engine to draft business website redesigns and preview changes to layouts, images and copy.',
'gifts':'Explore an animated gift card experience in development at Tory Labs, with digital wrapping paper, personal notes and a surprise reveal.'}
def page(title,desc,body,slug=''):
 canonical=base+'/'+(slug+'/' if slug else '')
 org={'@type':'Organization','@id':base+'/#studio','name':'Tory Labs','legalName':'Tory Labs LLC','url':base+'/','logo':base+'/beaker.png'}
 site={'@type':'WebSite','@id':base+'/#website','name':'Tory Labs','url':base+'/','publisher':{'@id':org['@id']}}
 info={'@type':'WebPage','name':html.unescape(title),'description':html.unescape(desc),'url':canonical,'isPartOf':{'@id':site['@id']}}
 graph=[org,site,info]
 if slug:
  graph.append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Tory Labs','item':base+'/'},{'@type':'ListItem','position':2,'name':html.unescape(name),'item':canonical}]})
 structured=json.dumps({'@context':'https://schema.org','@graph':graph}).replace('<',r'\u003c')
 return f"""<!doctype html><html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<link rel="icon" sizes="96x96" type="image/png" href="/favicon.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#0a0b0c">
<meta property="og:site_name" content="Tory Labs"><meta property="og:type" content="website">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}"><meta property="og:image" content="{base}/tory-labs.png">
<meta property="og:image:alt" content="Tory Labs, independent software studio in Minnesota">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{structured}</script>
<link rel="stylesheet" href="/style.css">{analytics}</head><body>
<header><nav><a class=brand href="/">{logo}TORY LABS</a><a href="/#projects">Projects</a><a class=contact href="{mail}">Get in touch</a></nav></header><main>{body}</main><footer><span>© 2026 Tory Labs LLC</span><a href="{mail}">torylabsllc@gmail.com</a></footer></body></html>"""
cards=''
for i,row in enumerate(items):
 slug,name,kind,brief,detail,url,bg,ink,path=map(html.escape,row)
 assert re.fullmatch('[a-z0-9-]+',slug)
 art=f'<div class=art style="--bg:#{bg};--ink:#{ink}"><svg aria-hidden=true viewBox="0 0 100 100" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"><path d="{path}"/></svg></div>'
 status='<small class=live>Live</small>' if url else '<small>In development</small>'
 cards+=f'<a class=card data-state="{int(bool(url))}" href="/{slug}/">{art}<div class=row><h3>{name}</h3>{status}</div><p>{brief}</p></a>'
 cta=f'<a class=cta href="{url}">Visit {name}</a>' if url else f'<a class=cta href="{mail}?subject={slug}">Ask about this project</a>'
 nxt=items[(i+1)%len(items)]
 body=f'<article><div><div class=meta>{kind} {status}</div><h1>{name}</h1><h2>{brief}</h2><p>{detail}</p>{cta}</div>{art}</article><section class=links><a href="/#projects">All projects</a><a href="/{nxt[0]}/">Next project · {html.escape(nxt[1])}</a></section>'
 (D/slug).mkdir(exist_ok=True)
 (D/slug/'index.html').write_text(page(name+' · '+kind+' | Tory Labs',descriptions.get(slug,brief),body,slug))
(D/'index.html').write_text(page('Tory Labs | Independent Software Studio in Minnesota','Explore Room Boards AI, Furnish Avenue and new projects in browser privacy, cover art and digital gifting from Minnesota software studio Tory Labs.',f'''<div class=hero><canvas aria-hidden=true></canvas><section><div class=meta>Independent software studio</div><h1>TORY LABS<b>.</b></h1><p>We’re a Minnesota studio building apps for home design, online privacy and creative projects.</p></section></div>
<section id=projects><div class=bar><h2>Projects</h2><div role=group aria-label="Filter projects"><button aria-pressed=true>All</button><button aria-pressed=false>Live</button><button aria-pressed=false>In development</button></div></div><div class=grid>{cards}</div></section><script src="/home.js"></script>'''))
urls=[base+'/']+[base+'/'+row[0]+'/' for row in items]
(D/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('<url><loc>'+url+'</loc></url>\n' for url in urls)+'</urlset>')
(D/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+base+'/sitemap.xml\n')
