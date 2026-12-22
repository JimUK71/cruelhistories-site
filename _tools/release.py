"""Release day: make an episode the homepage's "Latest episode", replace the
"Coming Sunday" card with the next episode, add the released episode's card,
and rebuild sitemap.xml from the episodes folder.
Rebuilt 22 Dec 2026; lives in _tools/ (not published by GitHub Pages).

Usage (repo root): python3 _tools/release.py _tools/specs/epNN.json [--date YYYY-MM-DD]
The spec needs a "release" block:
  "release": {"meta": "Bradford · 1858 · 7 min", "lede": "...", "card_meta": "Ep 9 · Bradford, 1858",
              "card_blurb": "...", "soon": {"when": "Coming Sunday 10 January",
              "meta": "Ep 10 · Boston, 1919", "title": "...", "blurb": "..."}}
"""
import json, os, sys

def main(spec_path, date=None):
    e = json.load(open(spec_path)); r = e['release']; soon = r['soon']
    date = date or e['date']
    p = 'index.html'; s = open(p).read()
    latest_old = s[s.index('<section id="latest">'):s.index('<section id="episodes"')]
    latest_new = f'''<section id="latest"><div class="wrap">
  <div class="latest">
    <div class="video">
      <a class="play" href="https://youtu.be/{e['yt']}" data-yt="{e['yt']}" aria-label="Play: {e['h1']}">
        <img src="img/{e['img']}" alt="{e['alt']}">
      </a>
    </div>
    <div>
      <p class="eyebrow">Latest episode · Episode {e['num']}</p>
      <h3>{e['h1']}</h3>
      <p class="meta">{r['meta']}</p>
      <p class="lede">{r['lede']}</p>
      <a class="btn ghost sm" href="episodes/{e['slug']}/index.html">Watch &amp; read the full story</a>
    </div>
  </div>
</div></section>

'''
    s = s.replace(latest_old, latest_new)
    card = f'    <a class="card" href="episodes/{e["slug"]}/index.html">'
    a = s.index('    <div class="card soon">')
    b = s.index('</div>\n\n', s.index('<div class="body">', a)) + len('</div>\n\n')
    soon_new = f'''    <div class="card soon">
      <div class="ph">{soon['when']}</div>
      <div class="body">
        <span class="meta">{soon['meta']}</span>
        <h3>{soon['title']}</h3>
        <p>{soon['blurb']}</p>
      </div>
    </div>

'''
    if card not in s:
        soon_new += f'''{card}
      <img src="img/{e['img']}" alt="">
      <div class="body">
        <span class="meta">{r['card_meta']}</span>
        <h3>{e['h1']}</h3>
        <p>{r['card_blurb']}</p>
        <span class="more">Watch &amp; read the full story →</span>
      </div>
    </a>

'''
    s = s[:a] + soon_new + s[b:]
    open(p, 'w').write(s)
    slugs = sorted(x for x in os.listdir('episodes') if os.path.isfile(f'episodes/{x}/index.html'))
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
         ''.join(f'  <url><loc>https://cruelhistories.com/{u}</loc><lastmod>{date}</lastmod></url>\n'
                 for u in [''] + [f'episodes/{x}/' for x in slugs]) + '</urlset>\n'
    open('sitemap.xml', 'w').write(sm)
    print('homepage + sitemap updated:', e['slug'], '| soon:', soon['title'], '|', len(slugs), 'episodes')

if __name__ == '__main__':
    d = sys.argv[sys.argv.index('--date') + 1] if '--date' in sys.argv else None
    main(sys.argv[1], d)
