"""Reel 23 'Wichteln ist langweilig' – Papierfiguren.
python3 reel33.py frames t1 t2 ...   |   python3 reel33.py render [szenen...]"""
import asyncio, sys, os, subprocess, random
sys.path.insert(0, '/home/claude/duell-connect/render')
import duell as D
from playwright.async_api import async_playwright

W, H, FPS, DUR = 1080, 1920, 30, 35.0
A = '/home/claude/duell-connect/assets'
OUT = '/home/claude/work/reel33'; os.makedirs(OUT, exist_ok=True)
INK, PAPER, RED, MUTE, SAND, NAVY, TANNE, BROWN = '#2a2622', '#F3F0E8', '#B3341F', '#5E584D', '#C4B498', '#1C2638', '#1F4D3A', '#7A5C3E'
BODY = 'M95,180 C95,240 40,300 34,392 Q34,416 60,416 L200,416 Q226,416 226,392 C220,300 165,240 165,180 Z'
HEAD = 'M130,25 a85,85 0 1,1 -0.1,0 Z'

def zet(w, inner, pad='6px 0 8px'):
    return f'{D.edge(w,"top")}<div class="paper" style="padding:{pad}">{inner}</div>{D.edge(w,"bottom")}'

def figure(fid, band, name=None, tip=None):
    tag = f'<div class="tag">{zet(180, f"<div style=\"text-align:center;font:700 44px/1 Oswald;text-transform:uppercase\">{name}</div>")}</div>' if name else ''
    return f'''<div class="fig" id="{fid}"><svg viewBox="0 0 260 430" width="260" height="430" style="overflow:visible">
  <defs><clipPath id="cl{fid}"><path d="{HEAD}"/><path d="{BODY}"/></clipPath></defs>
  <g filter="url(#cut)"><path d="{HEAD}" fill="{PAPER}"/><path d="{BODY}" fill="{PAPER}"/>
   <rect x="0" y="300" width="260" height="56" fill="{band}" clip-path="url(#cl{fid})"/>
   <rect x="0" y="0" width="260" height="430" fill="url(#shade)" clip-path="url(#cl{fid})"/></g>
  <g class="eyes" style="transform-origin:130px 112px">
   <ellipse cx="98" cy="112" rx="22" ry="27" fill="#fff"/><ellipse cx="162" cy="112" rx="22" ry="27" fill="#fff"/>
   <g class="pup"><ellipse cx="98" cy="116" rx="11" ry="14" fill="{INK}"/><ellipse cx="162" cy="116" rx="11" ry="14" fill="{INK}"/>
   <circle cx="102" cy="110" r="3.5" fill="#fff"/><circle cx="166" cy="110" r="3.5" fill="#fff"/></g></g>
 </svg>{tag}</div>'''

def sofa():
    return f'''<svg width="1000" height="330" viewBox="0 0 1000 330"><g filter="url(#cut)">
 <rect x="70" y="20" width="860" height="200" rx="60" fill="{SAND}"/>
 <rect x="70" y="20" width="860" height="200" rx="60" fill="url(#shade)"/>
 <rect x="40" y="170" width="920" height="130" rx="36" fill="#B5A487"/>
 <rect x="0" y="110" width="130" height="200" rx="50" fill="{SAND}"/><rect x="870" y="110" width="130" height="200" rx="50" fill="{SAND}"/>
 <rect x="480" y="40" width="40" height="150" rx="16" fill="#B5A487" opacity=".55"/></g></svg>'''
