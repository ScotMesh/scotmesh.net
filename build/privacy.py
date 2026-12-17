"""The privacy policy page, /privacy/, from build/privacy.md.

Takes its chrome and styles from the built news page, so run this after news.py.
The Markdown is the source of truth: edit it, then rebuild. The converter below
covers only what the policy uses (headings, paragraphs, lists, tables, bold,
links), with no dependency beyond the standard library.
"""
import html
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
URL = 'https://scotmesh.net/privacy/'
TITLE = 'Privacy policy'
DESC = 'What personal data the ScotMesh websites, maps and MQTT services hold, why, for how long, and how to remove your node or make a request.'

CSS = '''<style>
  /* Privacy policy. The site's own tokens; nothing here introduces a colour. */
  .policy { max-width: 760px; margin: 0 auto; padding-block: 28px 56px; }
  .policy h1 { margin: 0 0 6px; }
  .policy .updated { margin: 0 0 28px; color: var(--muted); font: 13px/1.6 var(--mono); }
  .policy h2 { margin: 40px 0 12px; scroll-margin-top: 72px; }
  .policy h3 { margin: 26px 0 8px; font-size: 1.05rem; scroll-margin-top: 72px; }
  .policy p, .policy li { line-height: 1.6; }
  .policy p { margin: 0 0 14px; }
  .policy ul, .policy ol { margin: 0 0 14px; padding-left: 22px; display: grid; gap: 6px; }
  .policy .tw { overflow-x: auto; margin: 0 0 16px; border: 1px solid var(--line); border-radius: 10px; }
  .policy table { width: 100%; border-collapse: collapse; font-size: .95rem; }
  .policy th, .policy td { text-align: left; vertical-align: top; padding: 10px 14px; border-bottom: 1px solid var(--line); }
  .policy tr:last-child td { border-bottom: 0; }
  .policy th { font: 600 12px/1.5 var(--mono); color: var(--muted); text-transform: uppercase; letter-spacing: .05em; background: var(--card); }
  .policy td:first-child { min-width: 9.5em; }
  .policy .toc { background: var(--card); border: 1px solid var(--line); border-radius: 12px; padding: 16px 20px; margin: 0 0 8px; }
  .policy .toc b { display: block; font: 600 12px/1.6 var(--mono); color: var(--muted); text-transform: uppercase; letter-spacing: .06em; margin-bottom: 6px; }
  .policy .toc ol { margin: 0; gap: 3px; }
</style>'''


def slug(text):
    return re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-')


def inline(text):
    out = html.escape(text, quote=False)
    out = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', lambda m: f'<a href="{html.escape(m.group(2))}">{m.group(1)}</a>', out)
    out = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', out)
    return out.replace("'", '&rsquo;')


def convert(md):
    lines = md.strip('\n').split('\n')
    out, toc, i, title, updated = [], [], 0, '', ''
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
        elif line.startswith('# '):
            title = line[2:].strip()
            i += 1
        elif line.startswith('Last updated'):
            updated = line.strip()
            i += 1
        elif line.startswith('## ') or line.startswith('### '):
            level = 2 if line.startswith('## ') else 3
            text = line[level + 1:].strip()
            if level == 2:
                toc.append(text)
            out.append(f'<h{level} id="{slug(text)}">{inline(text)}</h{level}>')
            i += 1
        elif line.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                cells = [c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r'-+', c) for c in cells):
                    rows.append(cells)
                i += 1
            head = ''.join(f'<th scope="col">{inline(c)}</th>' for c in rows[0])
            body = ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in rows[1:])
            out.append(f'<div class="tw"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>')
        elif re.match(r'(- |\d+\. )', line):
            tag = 'ol' if line[0].isdigit() else 'ul'
            items = []
            while i < len(lines) and re.match(r'(- |\d+\. )', lines[i]):
                items.append(re.sub(r'^(- |\d+\. )', '', lines[i]))
                i += 1
            out.append(f'<{tag}>' + ''.join(f'<li>{inline(t)}</li>' for t in items) + f'</{tag}>')
        else:
            para = []
            while i < len(lines) and lines[i].strip() and not re.match(r'(#|\||- |\d+\. )', lines[i]):
                para.append(lines[i].strip())
                i += 1
            out.append(f'<p>{inline(" ".join(para))}</p>')
    contents = '<nav class="toc" aria-label="Contents"><b>Contents</b><ol>' + ''.join(
        f'<li><a href="#{slug(t)}">{inline(t)}</a></li>' for t in toc) + '</ol></nav>'
    return f'<h1>{inline(title)}</h1><p class="updated">{inline(updated)}</p>{contents}' + '\n'.join(out)


def build():
    body = convert((ROOT / 'build/privacy.md').read_text(encoding='utf-8'))
    main = f'<main><section><div class="wrap"><article class="policy">\n{body}\n</article></div></section></main>'
    s = (ROOT / 'news/index.html').read_text(encoding='utf-8')
    s = re.sub(r'<title>.*?</title>', f'<title>{TITLE} — ScotMesh</title>', s, count=1)
    s = re.sub(r'(<meta name="description" content=")[^"]*', rf'\g<1>{DESC}', s, count=1)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*', rf'\g<1>{DESC}', s, count=1)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', rf'\g<1>{TITLE}', s, count=1)
    s = s.replace('https://scotmesh.net/news/', URL)
    s = s.replace('</head>', CSS + '\n</head>', 1)
    s = re.sub(r'<main.*?</main>', lambda _: main, s, count=1, flags=re.S)
    s = re.sub(r'<script src="/news/news\.js"[^>]*></script>\n?', '', s)
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', s, flags=re.S)
    (ROOT / 'privacy').mkdir(exist_ok=True)
    (ROOT / 'privacy/index.html').write_text(s, encoding='utf-8')


if __name__ == '__main__':
    build()
