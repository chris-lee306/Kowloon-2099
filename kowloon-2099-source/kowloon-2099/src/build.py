#!/usr/bin/env python3
"""Build site/index.html (one self-contained file) from src/.  Run: python3 src/build.py"""
import re,base64,pathlib
S=pathlib.Path(__file__).resolve().parent;O=S.parent/'site'
rd=lambda p:(S/p).read_text('utf8');b64=lambda p:base64.b64encode((S/p).read_bytes()).decode()
mime={'.png':'image/png','.webp':'image/webp'}
css=re.sub(r'(?<![\w#.-])(-?\d*\.?\d+)u\b',r'calc(var(--u)*\1)',rd('style.css'))
fonts=''.join(f"@font-face{{font-family:{n};src:url(data:font/woff2;base64,{b64('fonts/'+f)}) format('woff2');font-display:swap}}" for n,f in [('Anton','anton.woff2'),('HKB','hk.woff2'),('Kai','kai.woff2'),('HKL','hk-light.woff2'),('Dot','dot.woff2')])
h=rd('index.src.html')
for k,v in (('fonts',fonts),('css',css),('js',rd('app.js'))): h=h.replace('{{%s}}'%k,v)
h=re.sub(r'\{\{svg:(\w+)\}\}',lambda m:rd(f'art/{m[1]}.svg').strip(),h)
h=re.sub(r'\{\{img:([\w.]+)\}\}',lambda m:f"data:{mime[pathlib.Path(m[1]).suffix]};base64,"+b64('img/'+m[1]),h)
O.mkdir(exist_ok=True);(O/'index.html').write_text(h,'utf8');print('built',len(h)//1024,'KB')
