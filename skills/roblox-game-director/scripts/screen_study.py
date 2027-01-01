"""Offline HUD geometry and contrast study. Python 3.10+, standard library."""
from pathlib import Path
import argparse
import json
import math
import re
from html import escape


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def vector(values, n):
    check(isinstance(values, list) and len(values) == n and
          all(type(x) in (int, float) and math.isfinite(x) and abs(x) <= 1000000
              for x in values), f"Expected {n} finite coordinates")
    return values


def luminance(color):
    check(isinstance(color, str) and re.fullmatch(r"#[0-9a-fA-F]{6}", color), "Expected #RRGGBB")
    rgb = [int(color[i:i+2], 16)/255 for i in (1, 3, 5)]
    return sum(k * (x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4)
               for k, x in zip((.2126, .7152, .0722), rgb))


def contrast(a, b):
    lo, hi = sorted(map(luminance, [a, b]))
    return (hi+.05)/(lo+.05)


def intersect(a, b):
    x, y, w, h = a
    u, v, m, n = b
    return max(0, min(x+w,u+m)-max(x,u))*max(0, min(y+h,v+n)-max(y,v))


def label(value):
    check(isinstance(value, str) and value.strip() and value.isprintable(), "Expected a label")
    return value


def keys(item, required, optional=()):
    check(isinstance(item, dict) and set(required) <= item.keys() <= set(required) | set(optional),
          f"Expected fields {required}, optional {optional}")


def study(project):
    keys(project, ['title','minTouch','minContrast','views','variants'])
    label(project['title'])
    minimum, ratio = vector([project['minTouch'], project['minContrast']], 2)
    check(minimum >= 0 and 1 <= ratio <= 21, "Invalid thresholds")
    views, variants = project['views'], project['variants']
    check(isinstance(views,list) and views and isinstance(variants,dict) and variants, "Empty study")
    names, results = set(), []
    for v in views:
        keys(v, ['name','size','insets','state','reserve'])
        check(label(v['name']) not in names, "Duplicate view")
        names.add(v['name'])
        label(v['state'])
        w,h = vector(v['size'],2)
        l,t,r,b = vector(v['insets'],4)
        check(min(l,t,r,b) >= 0 and l+r < w and t+b < h, "Invalid safe area")
        sw,sh = w-l-r,h-t-b
        check(isinstance(v['reserve'],dict), "Expected reserved areas")
        zones = {}
        for name, rect in v['reserve'].items():
            x,y,a,d = vector(rect,4)
            check(min(x,y)>=0 and min(a,d)>0 and x+a<=1+1e-9 and y+d<=1+1e-9, "Invalid reserve")
            zones[label(name)] = [x*w,y*h,a*w,d*h]
        for name, controls in variants.items():
            label(name)
            check(isinstance(controls,list) and controls, "Missing controls")
            issues, boxes, seen = [], {}, set()
            for c in controls:
                keys(c, ['id','place','fill','ink'], ['touch','states','narrow'])
                key = label(c['id'])
                check(key not in seen, "Duplicate control")
                seen.add(key)
                check(type(c.get('touch',False)) is bool, "Invalid touch flag")
                cr = contrast(c['fill'], c['ink'])
                coords = vector(c['place'],6)
                if 'narrow' in c:
                    threshold,*alt = vector(c['narrow'],7)
                    if sw < threshold:
                        coords = alt
                ax,ay,dx,dy,cw,ch = coords
                check(0<=ax<=1 and 0<=ay<=1 and min(cw,ch)>0, "Invalid placement")
                if 'states' in c:
                    check(isinstance(c['states'],list) and c['states'] and
                          all(label(s) in {u['state'] for u in views} for s in c['states']), "Unknown state")
                    if v['state'] not in c['states']:
                        continue
                x,y = l+(sw-cw)*ax+dx, t+(sh-ch)*ay+dy
                rect = [x,y,cw,ch]
                if x<l or y<t or x+cw>w-r or y+ch>h-b:
                    issues.append(f"{key} outside safe area")
                if c.get('touch') and min(cw,ch)<minimum:
                    issues.append(f"{key} too small")
                if cr < ratio:
                    issues.append(f"{key} contrast {cr:.2f}")
                for other,zone in zones.items():
                    area = intersect(rect,zone)
                    if area>1e-7:
                        issues.append(f"{key} covers {other} ({area:.1f} px²)")
                for other, (zone,_) in boxes.items():
                    if intersect(rect,zone)>1e-7:
                        issues.append(f"{key} overlaps {other}")
                boxes[key] = (rect,c)
            results.append(dict(view=v['name'], variant=name, size=[w,h], safe=[l,t,sw,sh],
                                zones=zones, boxes=boxes, issues=issues, state=v['state']))
    return results


def preview(title, rows):
    out = ['<!doctype html><html lang="en"><meta charset="utf-8">',
           '<meta name="viewport" content="width=device-width,initial-scale=1">',
           '<title>'+escape(title)+'</title>', """<style>
    *{box-sizing:border-box}body{background:#101f29;color:#eaf4ef;margin:5%;font:16px system-ui}
    main{display:grid;gap:20px;grid-template-columns:repeat(auto-fit,minmax(min(410px,100%),1fr))}
    article{background:#192f3e;padding:20px;border-radius:14px}h1{font-size:clamp(28px,4vw,58px)}
    h2{font-size:20px;margin:0 0 8px}small{color:#87e8c8;letter-spacing:1px}p{color:#c5d8df}
    svg{display:block;width:100%;max-height:400px;margin:16px auto}li{color:#ffb593}
    </style><body>""", '<small>ROBLOX GAME DIRECTOR &nbsp; / &nbsp; 04</small><h1>'+escape(title)+'</h1>',
           '<p>Offline study · Dashed line shows the safe area. Amber regions are reserved for play. All measurements use simulated pixels.</p><main>']
    def rect(box, attrs):
        x,y,w,h = box
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" {attrs}/>'
    def caption(box, txt, ink):
        x,y,w,h = box
        return f'<text x="{x+w/2}" y="{y+h/2}" dominant-baseline="middle" text-anchor="middle" font-size="14" font-weight="bold" fill="{ink}">{escape(txt)}</text>'
    for row in rows:
        w,h = row['size']
        out.extend(['<article><h2>'+escape(row['variant'])+'</h2>',
                    f'<small>{escape(row["view"])} · {escape(row["state"])} · {w} × {h}</small>',
                    f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">',
                    rect([0,0,w,h],'fill="#0c1e2b" rx="12"'),
                    rect(row['safe'],'fill="none" stroke="#8daebf" stroke-dasharray="6 5"')])
        for name, box in row['zones'].items():
            out.extend([rect(box,'fill="#513e31" stroke="#f4b56f"'),caption(box,name,'#ffce8b')])
        for name,(box,c) in row['boxes'].items():
            out.extend([rect(box,f'fill="{c["fill"]}" rx="6"'),caption(box,name,c['ink'])])
        out.append('</svg>')
        if row['issues']:
            out.append('<ul>'+''.join('<li>'+escape(s)+'</li>' for s in row['issues'])+'</ul>')
        else:
            out.append('<small>Clear in this model</small>')
        out.append('</article>')
    return ''.join(out)+'</main><p>Check actual text, input, motion and focus in Studio.</p></body></html>'


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file',type=Path)
    parser.add_argument('--html',type=Path)
    parser.add_argument('--strict',action='store_true')
    args=parser.parse_args()
    try:
        project=json.loads(args.file.read_text(encoding='utf8'))
        results=study(project)
        if args.html:
            check(args.html.suffix.lower()=='.html' and args.html.resolve()!=args.file.resolve(), "Choose a separate HTML output")
            args.html.write_text(preview(project['title'],results),encoding='utf8')
        for row in results:
            print(json.dumps({k:row[k] for k in ('view','variant','state','issues')}))
        if args.strict and any(row['issues'] for row in results):
            raise SystemExit(1)
    except (ValueError,TypeError,KeyError,OSError,OverflowError) as exc:
        parser.error(str(exc))
