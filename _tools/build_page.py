"""Build one episode page for cruelhistories.com from a JSON spec.
Rebuilt 22 Dec 2026 (the old /home/claude/build_eps.py was lost in a workspace reset).
Lives in _tools/ (not published by GitHub Pages).

Usage: python3 _tools/build_page.py spec.json      (run from the repo root)
spec keys: slug, num, img, yt, date (YYYY-MM-DD), time (HH:MM), title, h1, og, desc,
  short, about [..], standfirst, alt, body (HTML of the <article> story part, from
  <h2 style="margin-top:0">The story</h2> to the end of the sources div),
  facts [[label, value], ..], next [href, img, label, title]
"""
import json, os, sys, html

def esc_json(s):
    return s.replace('\\', '\\\\').replace('"', '\\"')

def a(s):
    return html.escape(s, quote=False).replace('"', '&quot;')

def build(e, site='.'):
    url = f"https://cruelhistories.com/episodes/{e['slug']}/"
    img = f"https://cruelhistories.com/img/{e['img']}"
    about = ','.join(f'"{esc_json(x)}"' for x in e['about'])
    facts = '\n'.join(f'          <li><b>{l}</b><span>{v}</span></li>' for l, v in e['facts'])
    nh, nimg, nlabel, ntitle = e['next']
    page = f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{a(e['title'])} | Cruel Histories</title>
<meta name="description" content="{a(e['desc'])}">
<meta property="og:title" content="{a(e['og'])}">
<meta property="og:description" content="{a(e['short'])}">
<meta property="og:image" content="{img}">
<link rel="icon" href="../../favicon.png">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#0e0b0a">
<meta property="og:type" content="article">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="Cruel Histories">
<meta property="og:image:width" content="1280"><meta property="og:image:height" content="720">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{a(e['og'])}">
<meta name="twitter:description" content="{a(e['short'])}">
<meta name="twitter:image" content="{img}">
<link rel="apple-touch-icon" href="../../img/icon.png">
<script type="application/ld+json">
{{"@context":"https://schema.org","@graph":[
 {{"@type":"Article","headline":"{esc_json(e['title'])}",
  "description":"{esc_json(e['desc'])}",
  "image":"{img}","datePublished":"{e['date']}","inLanguage":"en-GB",
  "author":{{"@id":"https://cruelhistories.com/#org"}},"publisher":{{"@type":"Organization","@id":"https://cruelhistories.com/#org","name":"Cruel Histories","logo":{{"@type":"ImageObject","url":"https://cruelhistories.com/img/icon.png"}}}},
  "mainEntityOfPage":"{url}","about":[{about}]}},
 {{"@type":"VideoObject","name":"{esc_json(e['og'])}",
  "description":"{esc_json(e['standfirst'])}",
  "thumbnailUrl":"{img}","uploadDate":"{e['date']}T{e['time']}:00+00:00",
  "contentUrl":"https://youtu.be/{e['yt']}","embedUrl":"https://www.youtube.com/embed/{e['yt']}"}},
 {{"@type":"BreadcrumbList","itemListElement":[
  {{"@type":"ListItem","position":1,"name":"Episodes","item":"https://cruelhistories.com/#episodes"}},
  {{"@type":"ListItem","position":2,"name":"{esc_json(e['h1'])}","item":"{url}"}}]}}
]}}
</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@700;900&family=EB+Garamond:ital,wght@0,400;0,500;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../../style.css">
</head>
<body>

<header class="site-head"><div class="wrap">
  <a class="brand" href="../../index.html"><img src="../../img/icon.png" alt=""><span>CRUEL HISTORIES</span></a>
  <nav class="nav">
    <a href="../../index.html#episodes">Episodes</a>
    <a class="hide-sm" href="../../index.html#about">About</a>
    <a class="btn sm" href="https://www.youtube.com/@CruelHistoriesOfficial?sub_confirmation=1" target="_blank" rel="noopener">Subscribe</a>
  </nav>
</div></header>

<div class="wrap">
  <div class="ep-hero">
    <div class="crumbs"><a href="../../index.html#episodes">Episodes</a> &nbsp;/&nbsp; <span style="color:var(--blood2)">Episode {e['num']}</span></div>
    <h1>{e['h1']}</h1>
    <p class="standfirst">{e['standfirst']}</p>
  </div>

  <div class="video">
    <a class="play" href="https://youtu.be/{e['yt']}" data-yt="{e['yt']}" aria-label="Play: {a(e['h1'])}">
      <img src="../../img/{e['img']}" alt="{a(e['alt'])}">
    </a>
  </div>

  <div class="ep-layout">
    <article>
{e['body'].rstrip()}

      <a class="next" href="{nh}">
        <img src="../../img/{nimg}" alt="">
        <div><span class="meta">{nlabel}</span><br><span>{ntitle}</span></div>
      </a>
    </article>

    <aside>
      <div class="box">
        <h4>At a glance</h4>
        <ul class="facts">
{facts}
        </ul>
        <div style="margin-top:20px"><a class="btn sm" style="width:100%;justify-content:center" href="https://youtu.be/{e['yt']}" target="_blank" rel="noopener">Watch on YouTube</a></div>
        <div style="margin-top:10px"><a class="btn ghost sm" style="width:100%;justify-content:center" href="https://www.youtube.com/@CruelHistoriesOfficial?sub_confirmation=1" target="_blank" rel="noopener">Subscribe</a></div>
      </div>
    </aside>
  </div>
</div>

<footer><div class="wrap">
  <div>© 2026 Cruel Histories · Dark history, told in stick figures.</div>
  <div class="social">
    <a href="https://www.youtube.com/@CruelHistoriesOfficial" target="_blank" rel="noopener">YouTube</a>
    <a href="https://www.facebook.com/profile.php?id=61551614425413" target="_blank" rel="noopener">Facebook</a>
    <a href="https://www.instagram.com/cruelhistories/" target="_blank" rel="noopener">Instagram</a>
    <a href="https://www.tiktok.com/@cruelhistories" target="_blank" rel="noopener">TikTok</a>
  </div>
</div></footer>

<script>
document.querySelectorAll('a.play[data-yt]').forEach(function(a){{
  a.addEventListener('click',function(e){{
    if(!a.dataset.yt||a.dataset.yt.indexOf('{{')===0) return;
    if(!/cruelhistories\\.com$|github\\.io$/.test(location.hostname)) return;
    e.preventDefault();
    var f=document.createElement('iframe');
    f.src='https://www.youtube-nocookie.com/embed/'+a.dataset.yt+'?autoplay=1&rel=0';
    f.allow='autoplay; encrypted-media; picture-in-picture'; f.allowFullscreen=true;
    a.parentNode.replaceChild(f,a);
  }});
}});
</script>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "10c882af0653441db4226ada389ac26a"}}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
'''
    d = os.path.join(site, 'episodes', e['slug'])
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(page)
    return os.path.join(d, 'index.html')

if __name__ == '__main__':
    print(build(json.load(open(sys.argv[1]))))
