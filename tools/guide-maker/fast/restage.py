# จัดฉากของรอบข้างใหม่ให้ตรงชื่อเรื่อง (เก็บพื้นหลัง/คน/น้องม้วนไว้ ลบของกลางฉาก แล้ววางชุดใหม่ที่ตั้งบนพื้น/เคาน์เตอร์จริง)
# ใช้: python3 restage.py [slug ...]   (ไม่ใส่ = ทำทุกฉากใน RECIPES)
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pk import *
import pk
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'public', 'guide-panels')

# ---------- ชิ้นส่วนใหม่ (ตั้งบนพื้นเสมอ) ----------
def counter(x0, w, c='#c8915a', top='#8a5a32', y=112):
    return (shadow(x0+w/2, 147, w*.52, .18) + f'<g filter="{SH}"><rect x="{x0}" y="{y+3}" width="{w}" height="{146-y-3}" rx="2" fill="{c}"/></g>'
            f'<rect x="{x0+6}" y="{y+10}" width="{w-12}" height="{146-y-18}" rx="2" fill="#000" opacity=".07"/>'
            f'<path d="M{x0+w/3:.0f} {y+10}v{146-y-18}M{x0+2*w/3:.0f} {y+10}v{146-y-18}" stroke="#000" stroke-opacity=".08"/>'
            f'<rect x="{x0-4}" y="{y-2}" width="{w+8}" height="6" rx="2" fill="{top}"/><rect x="{x0-4}" y="{y-2}" width="{w+8}" height="1.6" rx=".8" fill="#fff" opacity=".3"/>')
def plate(x, y, w, t, c='#2e5a4a', fg='#fff6dc'):
    """ป้ายร้านติดผนัง มีน็อต 2 ตัว"""
    return (f'<g filter="{SH}"><rect x="{x}" y="{y}" width="{w}" height="17" rx="3" fill="{c}"/></g><rect x="{x+2}" y="{y+2}" width="{w-4}" height="13" rx="2" fill="none" stroke="{fg}" stroke-opacity=".5" stroke-width=".8"/>'
            f'<circle cx="{x+5}" cy="{y+8.5}" r="1.1" fill="{fg}" opacity=".7"/><circle cx="{x+w-5}" cy="{y+8.5}" r="1.1" fill="{fg}" opacity=".7"/>'
            f'<text x="{x+w/2}" y="{y+12}" font-size="7.6" text-anchor="middle" fill="{fg}" font-weight="800" font-family="sans-serif">{t}</text>')
def shelfwall(x, y, w, rows=2, items=('#e8833a', '#3d7ea6', '#5a9e6f', '#e0b040', '#c0504a', '#8a6abf')):
    s = ''
    for r in range(rows):
        yy = y + r*20
        for i in range(int((w-6)/11)):
            c = items[(i+r*2) % len(items)]; h = 11 + (i % 3)*2
            s += f'<rect x="{x+4+i*11}" y="{yy+16-h}" width="9" height="{h}" rx="1.5" fill="{c}"/><rect x="{x+5+i*11}" y="{yy+18-h}" width="7" height="2.4" fill="#fff" opacity=".5"/>'
        s += f'<g filter="{SH}"><rect x="{x}" y="{yy+16}" width="{w}" height="4" rx="1" fill="#a8784a"/></g>'
    return s
def crack(x, y):
    return (f'<path d="M{x} {y}l5 9-4 7 6 9-3 8 5 10" stroke="#6a5a4a" stroke-width="1.8" fill="none" stroke-linejoin="round"/>'
            f'<path d="M{x+6} {y+16}l7-3M{x+4} {y+33}l-6 4" stroke="#6a5a4a" stroke-width="1.1"/>')
def drips(x, y, n=3):
    return ''.join(f'<path d="M{x+i*7} {y+(i%2)*6}q-2.4 4 0 5.6q2.4-1.6 0-5.6z" fill="#7ab8e0"/>' for i in range(n))
def calc(x, y):
    return (f'<g filter="{SH}"><rect x="{x}" y="{y-20}" width="15" height="20" rx="2" fill="#3a4a5a"/></g><rect x="{x+2}" y="{y-18}" width="11" height="5" rx="1" fill="#bfe8c8"/>'
            + ''.join(f'<rect x="{x+2+(i%3)*4}" y="{y-11+(i//3)*4}" width="3" height="3" rx=".6" fill="#e8e2d0"/>' for i in range(6)))
def payslips(x, y, n=4):
    return ''.join(f'<g transform="rotate({(-6,3,-2,5,-4)[i]} {x+13} {y})"><g filter="{SH}"><rect x="{x}" y="{y-16-i*1.5}" width="26" height="16" rx="1" fill="#fffdf6"/></g><rect x="{x+3}" y="{y-13-i*1.5}" width="12" height="2" fill="#3d7ea6"/><rect x="{x+3}" y="{y-9-i*1.5}" width="18" height="1.4" fill="#c8bfae"/><text x="{x+22}" y="{y-3-i*1.5}" font-size="4" text-anchor="end" fill="#5a9e6f" font-weight="900" font-family="sans-serif">฿</text></g>' for i in range(n))
def chickens(x, y, n=2):
    s = f'<path d="M{x-6} {y}h{n*16+4}" stroke="#7a6a5a" stroke-width="1.6"/>'
    for i in range(n):
        cx = x+i*16
        s += f'<path d="M{cx} {y}v4" stroke="#7a6a5a"/><path d="M{cx-6} {y+8}q6-6 12 0q2 10-6 14q-8-4-6-14z" fill="#f2c88a"/><path d="M{cx-3} {y+10}q3-2 6 0" stroke="#fff" stroke-opacity=".5" fill="none"/>'
    return s
def pot(x, y=112, c='#c0392b'):
    return (f'<g filter="{SH}"><path d="M{x-12} {y}v-12q0-3 3-3h18q3 0 3 3v12z" fill="#b8bcc4"/></g><rect x="{x-14}" y="{y-16}" width="28" height="3" rx="1.5" fill="#8a8f9a"/>' + steam(x, y-20))
def drum(x, y=146):
    return (shadow(x, y, 24, .16) + f'<g filter="{SH}"><ellipse cx="{x}" cy="{y-14}" rx="13" ry="13" fill="#c0392b"/></g><ellipse cx="{x}" cy="{y-14}" rx="9" ry="9" fill="#f6f0e6"/>'
            f'<rect x="{x+14}" y="{y-26}" width="14" height="14" rx="2" fill="#a8302a"/><ellipse cx="{x+21}" cy="{y-26}" rx="7" ry="2" fill="#f6f0e6"/>'
            f'<path d="M{x-20} {y}l4-30M{x-24} {y-31}h16" stroke="#8a8f9a" stroke-width="1.4"/><ellipse cx="{x-16}" cy="{y-32}" rx="9" ry="2" fill="#e8c04a"/>')
def mic(x, y=146):
    return f'<path d="M{x-6} {y}h12M{x} {y}v-40" stroke="#4a4a52" stroke-width="2" stroke-linecap="round"/><rect x="{x-2.6}" y="{y-48}" width="5.2" height="9" rx="2.6" fill="#2a2a32"/>'
def beam(x, y0, w=46):
    return f'<path d="M{x-4} {y0}h8l{w/2} {146-y0}h-{w+8}z" fill="#fff6c8" opacity=".22"/><rect x="{x-6}" y="{y0-6}" width="12" height="7" rx="2" fill="#3a3a42"/>'
def stage(x0, w):
    return shadow(x0+w/2, 147, w*.5, .16) + f'<rect x="{x0}" y="{136}" width="{w}" height="10" rx="1.5" fill="#6a4a3a"/><rect x="{x0}" y="136" width="{w}" height="2" fill="#fff" opacity=".2"/>'
def pizzaoven(x, y=112):
    return (f'<g filter="{SH}"><path d="M{x-22} {y}v-6q0-22 22-22t22 22v6z" fill="#c8744a"/></g>'
            + ''.join(f'<path d="M{x-20+i*8} {y-8-(i%2)*6}h6" stroke="#a8582e" stroke-width="1.2"/>' for i in range(6))
            + f'<path d="M{x-9} {y}v-8a9 9 0 0 1 18 0v8z" fill="#2a1a14"/><path d="M{x-6} {y-2}q6-8 12 0z" fill="#f2a03a"/>')
def soaps(x, y=112):
    cs = ['#a8dcc8', '#f6c8d8', '#f8e0a0', '#c8d8f8']
    return ''.join(f'<g filter="{SH}"><rect x="{x+(i%4)*15}" y="{y-9-(i//4)*9}" width="13" height="8" rx="2.6" fill="{cs[(i+i//4)%4]}"/></g><rect x="{x+3+(i%4)*15}" y="{y-6-(i//4)*9}" width="7" height="1.4" rx=".7" fill="#fff" opacity=".7"/>' for i in range(7))
def adscreen(x, y, w=64, h=40):
    return (f'<g filter="{SH}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="#2a2a32"/></g><rect x="{x+3}" y="{y+3}" width="{w-6}" height="{h-6}" rx="1.5" fill="#d8f4ec"/>'
            f'<rect x="{x+w/2-9}" y="{y+8}" width="18" height="11" rx="3.6" fill="#a8dcc8"/><text x="{x+w/2}" y="{y+16}" font-size="5" text-anchor="middle" fill="#2e6a5a" font-weight="900" font-family="sans-serif">SOAP</text>'
            f'<rect x="{x+3}" y="{y+h-12}" width="{w-6}" height="9" fill="#f2c832"/><text x="{x+w/2}" y="{y+h-5.6}" font-size="5.2" text-anchor="middle" fill="#2a2a2a" font-weight="900" font-family="sans-serif">⚠ คำเตือน</text>'
            f'<rect x="{x+w/2-2}" y="{y+h}" width="4" height="6" fill="#4a4a52"/>')
def shrine(x, y=146):
    return (shadow(x, y, 10, .15) + f'<rect x="{x-2.4}" y="{y-40}" width="4.8" height="40" fill="#e8d8b8"/><rect x="{x-12}" y="{y-42}" width="24" height="4" fill="#c8a040"/>'
            f'<g filter="{SH}"><rect x="{x-9}" y="{y-60}" width="18" height="18" fill="#f6efe2"/></g><path d="M{x-13} {y-60}l13-12 13 12z" fill="#c0392b"/><path d="M{x} {y-74}v4" stroke="#e8b83a" stroke-width="1.6"/>'
            f'<rect x="{x-4}" y="{y-55}" width="8" height="10" fill="#c8a040"/><circle cx="{x+12}" cy="{y-46}" r="2" fill="#f29ab8"/>')
def walkway(x0, x1):
    return ''.join(f'<path d="M{x} 150l-6 30" stroke="#fff" stroke-width="5" opacity=".45"/>' for x in range(int(x0), int(x1), 16))
def bucket(x, y=112, c='#f29ab8'):
    return (f'<path d="M{x-8} {y}l-2-14h20l-2 14z" fill="#8a9aa8"/>'
            + ''.join(f'<path d="M{x-4+i*4} {y-14}v-{10+(i%2)*5}" stroke="#4a8a4a" stroke-width="1.2"/><circle cx="{x-4+i*4}" cy="{y-25-(i%2)*5}" r="4" fill="{c}"/><circle cx="{x-4+i*4}" cy="{y-25-(i%2)*5}" r="1.6" fill="#fff" opacity=".5"/>' for i in range(3)))
def wetdoc(x, y):
    return (f'<g transform="rotate(-6 {x+15} {y+18})"><g filter="{SH}"><rect x="{x}" y="{y}" width="30" height="36" rx="1" fill="#eef4fa"/></g><rect x="{x+4}" y="{y+5}" width="16" height="3" fill="#3d7ea6"/>'
            + ''.join(f'<rect x="{x+4}" y="{y+12+i*5}" width="{20-(i%2)*6}" height="1.6" fill="#a8b8c8"/>' for i in range(4))
            + f'<path d="M{x+6} {y+28}q8 4 18-2" stroke="#7ab8e0" stroke-width="3" opacity=".5" fill="none"/></g>' + drips(x+8, y+40, 2))
def phonephoto(x, y):
    return (f'<g transform="rotate(8 {x+10} {y+16})"><g filter="{SH}"><rect x="{x}" y="{y}" width="20" height="34" rx="3" fill="#2a2a32"/></g><rect x="{x+2}" y="{y+4}" width="16" height="26" rx="1" fill="#fffdf6"/>'
            f'<rect x="{x+4}" y="{y+7}" width="10" height="2" fill="#3d7ea6"/><rect x="{x+4}" y="{y+12}" width="12" height="1.2" fill="#c8bfae"/><rect x="{x+4}" y="{y+15}" width="9" height="1.2" fill="#c8bfae"/><path d="M{x+5} {y+24}q3-3 5 0t5 0" stroke="#3d7ea6" fill="none"/></g>')
def burnt(x, y=146, w=58, h=62):
    return (shadow(x+w/2, y, w*.5, .2) + f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="#7a7a80"/><path d="M{x} {y-h}l{w*.3} -8 {w*.4} 6 {w*.3} -4v6h-{w}z" fill="#4a4a50"/>'
            f'<rect x="{x+8}" y="{y-h+12}" width="{w*.3}" height="16" fill="#2a2a30"/><rect x="{x+w*.55}" y="{y-h+12}" width="{w*.3}" height="16" fill="#2a2a30"/>'
            f'<rect x="{x+6}" y="{y-26}" width="{w-12}" height="26" fill="#3a3a40"/><path d="M{x+10} {y-h+12}q4-10 2-18M{x+w*.6} {y-h+10}q5-9 1-16" stroke="#9a9aa2" stroke-width="3" opacity=".35" fill="none" stroke-linecap="round"/>')
def silk(x, y, c):
    return f'<g filter="{SH}"><rect x="{x}" y="{y-9}" width="34" height="9" rx="4.5" fill="{c}"/></g><ellipse cx="{x+34}" cy="{y-4.5}" rx="2.4" ry="4.5" fill="#fff" opacity=".45"/><path d="M{x+4} {y-6}h24" stroke="#fff" stroke-opacity=".35"/>'
def typodoc(x, y):
    return (f'<g filter="{SH}"><rect x="{x}" y="{y}" width="34" height="40" rx="1" fill="#fffdf6"/></g><rect x="{x}" y="{y}" width="34" height="7" fill="#5a4a7a"/>'
            f'<text x="{x+17}" y="{y+5.4}" font-size="4.6" text-anchor="middle" fill="#fff" font-weight="900" font-family="sans-serif">คำชี้ขาด</text>'
            + ''.join(f'<rect x="{x+4}" y="{y+11+i*5}" width="{24-(i%2)*7}" height="1.6" fill="#c8bfae"/>' for i in range(4))
            + f'<text x="{x+8}" y="{y+36}" font-size="6" fill="#2a2a32" font-weight="900" font-family="sans-serif">฿ 18<tspan fill="#c0392b">0</tspan>,000</text><ellipse cx="{x+23}" cy="{y+34}" rx="5" ry="4.6" fill="none" stroke="#c0392b" stroke-width="1.2"/>')
def potsbench(x0, w):
    s = shadow(x0+w/2, 147, w*.5, .16) + f'<g filter="{SH}"><rect x="{x0}" y="122" width="{w}" height="5" rx="1" fill="#a87a4a"/></g><rect x="{x0+4}" y="127" width="4" height="19" fill="#8a5a32"/><rect x="{x0+w-8}" y="127" width="4" height="19" fill="#8a5a32"/>'
    for i in range(int(w/26)):
        s += plant(x0+13+i*26, 122, s=.62, pot=('#c8744a', '#e8d8c0', '#5a8aa8')[i % 3], leaf=('#5aa06a', '#3a8a5a', '#7ab86a')[i % 3])
    return s
def regmail(x, y):
    return (f'<g transform="rotate(-5 {x+16} {y+11})"><g filter="{SH}"><rect x="{x}" y="{y}" width="32" height="22" rx="1.5" fill="#fffaf0"/></g><path d="M{x} {y}l16 11 16-11" stroke="#e6dccb" fill="none" stroke-width="1.4"/>'
            f'<rect x="{x+2}" y="{y+14}" width="16" height="6" rx="1" fill="#c0392b"/><text x="{x+10}" y="{y+18.6}" font-size="3.8" text-anchor="middle" fill="#fff" font-weight="900" font-family="sans-serif">ลงทะเบียน</text></g>')
def wrench(x, y, rot=-30):
    return f'<g transform="rotate({rot} {x} {y})"><rect x="{x-2}" y="{y}" width="4" height="22" rx="2" fill="#8a8f9a"/><path d="M{x-6} {y+2}a6 6 0 1 1 12 0l-3 0-1-3h-4l-1 3z" fill="#8a8f9a"/></g>'
def tires(x, y=146, n=3):
    return shadow(x, y, 18, .18) + ''.join(f'<ellipse cx="{x}" cy="{y-5-i*9}" rx="16" ry="5" fill="#2a2a30"/><ellipse cx="{x}" cy="{y-6-i*9}" rx="8" ry="2.2" fill="#5a5a62"/>' for i in range(n))
def bubbletea(x, y=112, c='#d8b890'):
    return (f'<path d="M{x-6} {y}l-2-22h16l-2 22z" fill="{c}"/><path d="M{x-7.6} {y-22}h15.2" stroke="#fff" stroke-width="1.4" opacity=".8"/><rect x="{x-9}" y="{y-25}" width="18" height="3" rx="1.5" fill="#f6f2ec"/>'
            f'<path d="M{x+2} {y-25}l3-9" stroke="#e85a8a" stroke-width="2"/>' + ''.join(f'<circle cx="{x-4+i*3}" cy="{y-3}" r="1.3" fill="#3a2a20"/>' for i in range(3)))
def piechart(x, y, w=58, h=46):
    return (f'<g filter="{SH}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="#fff"/></g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="none" stroke="#b8c0c8" stroke-width="1.6"/>'
            f'<circle cx="{x+18}" cy="{y+h/2+2}" r="13" fill="#3d7ea6"/><path d="M{x+18} {y+h/2+2}v-13a13 13 0 0 1 12.4 9z" fill="#e8833a"/><path d="M{x+18} {y+h/2+2}l12.4-4a13 13 0 0 1-6 15z" fill="#5a9e6f"/>'
            + ''.join(f'<rect x="{x+36}" y="{y+12+i*9}" width="5" height="5" rx="1" fill="{c}"/><rect x="{x+43}" y="{y+13.4+i*9}" width="10" height="2" fill="#c8bfae"/>' for i, c in enumerate(['#3d7ea6', '#e8833a', '#5a9e6f'])))
def firemap(x, y, w=62, h=44):
    return (f'<g filter="{SH}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="#f8fbff"/></g><rect x="{x}" y="{y}" width="{w}" height="7" fill="#c0392b"/>'
            f'<text x="{x+w/2}" y="{y+5.4}" font-size="4.6" text-anchor="middle" fill="#fff" font-weight="900" font-family="sans-serif">แผนผังเขตเพลิงไหม้</text>'
            f'<path d="M{x+4} {y+20}h{w-8}M{x+4} {y+32}h{w-8}M{x+20} {y+10}v{h-14}M{x+42} {y+10}v{h-14}" stroke="#c8d4e0" stroke-width="2"/>'
            f'<path d="M{x+16} {y+14}h22v16h-14v8h-8z" fill="#e8833a" opacity=".45" stroke="#c0392b" stroke-dasharray="2 1.4"/>')
def slide(x, y=146):
    return (shadow(x+10, y, 34, .15) + f'<path d="M{x-24} {y}v-50M{x-10} {y}v-50" stroke="#3d7ea6" stroke-width="3"/>' + ''.join(f'<path d="M{x-24} {y-8-i*10}h14" stroke="#3d7ea6" stroke-width="2"/>' for i in range(5))
            + f'<rect x="{x-27}" y="{y-54}" width="20" height="5" rx="2" fill="#f2c832"/><path d="M{x-8} {y-52}q20 4 30 34q4 14 18 18" stroke="#e8833a" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M{x-8} {y-54}q20 4 30 34q4 14 18 18" stroke="#fff" stroke-opacity=".4" stroke-width="1.6" fill="none"/>')
def minitrain(x, y=146):
    return (shadow(x+20, y, 30, .12) + f'<path d="M{x-14} {y-1}h70" stroke="#8a6a4a" stroke-width="2"/>' + ''.join(f'<path d="M{x-12+i*8} {y-3}v4" stroke="#8a6a4a" stroke-width="2"/>' for i in range(9))
            + f'<g filter="{SH}"><rect x="{x}" y="{y-16}" width="18" height="12" rx="2" fill="#c0392b"/><rect x="{x+22}" y="{y-12}" width="16" height="8" rx="2" fill="#3d7ea6"/></g><rect x="{x+10}" y="{y-24}" width="6" height="8" fill="#2a2a32"/>'
            + ''.join(f'<circle cx="{x+cx}" cy="{y-3}" r="2.6" fill="#2a2a32"/>' for cx in (4, 14, 26, 34)))
def motorbike_old(x, y=146):
    return (shadow(x, y, 30, .18) + f'<rect x="{x-28}" y="{y-6}" width="56" height="6" rx="1.5" fill="#5a5f6a"/>'
            f'<circle cx="{x-16}" cy="{y-15}" r="9" fill="#2a2a30"/><circle cx="{x-16}" cy="{y-15}" r="3.6" fill="#a8aeb8"/><circle cx="{x+17}" cy="{y-15}" r="9" fill="#2a2a30"/><circle cx="{x+17}" cy="{y-15}" r="3.6" fill="#a8aeb8"/>'
            f'<g filter="{SH}"><path d="M{x-16} {y-17}q4-14 18-14h8l6-10h6l-4 12q-2 10 0 12z" fill="#e8833a"/></g><rect x="{x-14}" y="{y-34}" width="20" height="5" rx="2.5" fill="#2a2a32"/><path d="M{x+20} {y-41}l6-2" stroke="#2a2a32" stroke-width="2.4" stroke-linecap="round"/>')
def kitchenshelf(x, y, w=60):
    return shelfwall(x, y, w, rows=1, items=('#e8e2d8', '#c8bcae', '#f2c832', '#c0392b'))

def fence(x0, x1, y=146, c='#e8d8b8'):
    s_ = f'<rect x="{x0}" y="{y-24}" width="{x1-x0}" height="3" fill="{c}"/><rect x="{x0}" y="{y-12}" width="{x1-x0}" height="3" fill="{c}"/>'
    for x in range(int(x0)+2, int(x1)-4, 11):
        s_ += f'<path d="M{x} {y}v-30l3-3 3 3v30z" fill="{c}"/><path d="M{x+1} {y}v-29" stroke="#000" stroke-opacity=".08"/>'
    return s_
def bed(x0, w, n=5):
    s_ = shadow(x0+w/2, 147, w*.5, .14) + f'<rect x="{x0}" y="136" width="{w}" height="10" rx="2" fill="#a0683a"/><path d="M{x0+3} 137h{w-6}" stroke="#6e4426" stroke-width="3" stroke-linecap="round"/>'
    for i in range(n):
        x = x0+8+i*(w-16)/(n-1)
        s_ += f'<path d="M{x:.1f} 136v-8" stroke="#4a8a3a" stroke-width="1.4"/><path d="M{x:.1f} 130q-6-2-7-7q6 0 7 7zM{x:.1f} 129q5-3 6-8q-6 1-6 8z" fill="#6ab84a"/>'
    return s_
def bicycle(x, y=146, c='#3d7ea6'):
    return (shadow(x, y, 26, .16) + f'<circle cx="{x-15}" cy="{y-11}" r="10" fill="none" stroke="#2a2a30" stroke-width="2.6"/><circle cx="{x+15}" cy="{y-11}" r="10" fill="none" stroke="#2a2a30" stroke-width="2.6"/>'
            f'<path d="M{x-15} {y-11}l9-15h16l5 15M{x-6} {y-26}l6 15 10-15M{x} {y-11}h-15" stroke="{c}" stroke-width="2.4" fill="none" stroke-linejoin="round"/>'
            f'<path d="M{x-9} {y-30}h7M{x+8} {y-30}l3-4h5" stroke="#2a2a30" stroke-width="2.2" stroke-linecap="round"/>')
def pegboard(x, y, w=70, h=40):
    s_ = f'<g filter="{SH}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="#d8b888"/></g>' + ''.join(f'<circle cx="{x+6+i*8}" cy="{y+6+j*8}" r=".8" fill="#a8885a"/>' for i in range(int((w-8)/8)+1) for j in range(int((h-8)/8)+1))
    s_ += f'<circle cx="{x+16}" cy="{y+18}" r="9" fill="none" stroke="#2a2a30" stroke-width="3"/><path d="M{x+16} {y+6}v3" stroke="#6a6a72" stroke-width="1.6"/>'
    s_ += f'<path d="M{x+36} {y+10}v18M{x+44} {y+10}v14M{x+52} {y+10}v20" stroke="#8a8f9a" stroke-width="2.4" stroke-linecap="round"/><rect x="{x+58}" y="{y+10}" width="8" height="12" rx="1" fill="#e8833a"/>'
    return s_
def rightsenv(x, y, t, c):
    return (f'<g transform="rotate({-4 if c<"#8" else 5} {x+18} {y+12})"><g filter="{SH}"><rect x="{x}" y="{y}" width="36" height="24" rx="2" fill="#fffaf0"/></g><path d="M{x} {y}l18 12 18-12" fill="none" stroke="#e6dccb" stroke-width="1.4"/>'
            f'<rect x="{x+3}" y="{y+15}" width="30" height="7" rx="1.5" fill="{c}"/><text x="{x+18}" y="{y+20.4}" font-size="4.6" text-anchor="middle" fill="#fff" font-weight="900" font-family="sans-serif">{t}</text></g>')
def signpost(x, t1, t2='', c='#c0392b', y=146):
    w = max(len(t1), len(t2))*4.4+12
    return (shadow(x, y, 8, .15) + f'<rect x="{x-1.8}" y="{y-26}" width="3.6" height="26" fill="#8a8f9a"/><g filter="{SH}"><rect x="{x-w/2:.0f}" y="{y-46}" width="{w:.0f}" height="{22 if t2 else 14}" rx="2.4" fill="#fff"/></g>'
            f'<rect x="{x-w/2+1.6:.0f}" y="{y-44.4}" width="{w-3.2:.0f}" height="{19 if t2 else 11}" rx="1.6" fill="none" stroke="{c}" stroke-width="1.4"/>'
            f'<text x="{x}" y="{y-36}" font-size="6.4" text-anchor="middle" fill="{c}" font-weight="900" font-family="sans-serif">{t1}</text>'
            + (f'<text x="{x}" y="{y-28}" font-size="5.6" text-anchor="middle" fill="#2a2a32" font-weight="800" font-family="sans-serif">{t2}</text>' if t2 else ''))
def cashstack(x, y=116, t='1/3'):
    return ''.join(f'<rect x="{x-11}" y="{y-3-i*3}" width="22" height="3" rx=".6" fill="{("#7ac08a","#8ad09a")[i%2]}" stroke="#4a8a5a" stroke-width=".5"/>' for i in range(5)) + f'<rect x="{x-8}" y="{y-24}" width="16" height="8" rx="1.5" fill="#fff" stroke="#e8833a"/><text x="{x}" y="{y-18}" font-size="5.6" text-anchor="middle" fill="#e8833a" font-weight="900" font-family="sans-serif">{t}</text>'
def doors(x0, n=3):
    return ''.join(f'<g filter="{SH}"><rect x="{x0+i*42}" y="84" width="30" height="62" rx="1.5" fill="{("#7ab8a8","#8ac0b0","#6aa898")[i%3]}"/></g><rect x="{x0+i*42+4}" y="90" width="22" height="22" rx="1" fill="#000" opacity=".06"/><circle cx="{x0+i*42+25}" cy="118" r="1.6" fill="#e8c04a"/><rect x="{x0+i*42+9}" y="76" width="12" height="6" rx="1" fill="#fffdf6"/><text x="{x0+i*42+15}" y="81" font-size="4.4" text-anchor="middle" fill="#2a2a32" font-weight="900" font-family="sans-serif">{101+i}</text>' for i in range(n))
def wallet(x, y=116):
    return (f'<g filter="{SH}"><path d="M{x-14} {y}v-14q0-3 3-3h22q3 0 3 3v14z" fill="#7a4a2a"/></g><rect x="{x-10}" y="{y-20}" width="18" height="9" rx="1" fill="#7ac08a" transform="rotate(-10 {x} {y-15})"/><rect x="{x-6}" y="{y-21}" width="18" height="9" rx="1" fill="#8ad09a" transform="rotate(8 {x+3} {y-16})"/><path d="M{x-14} {y-8}h28" stroke="#5a3418"/>')
def woodhouse(x, y=146, w=78):
    return (shadow(x, y, w*.55, .16) + f'<g filter="{SH}"><rect x="{x-w/2:.0f}" y="{y-46}" width="{w}" height="46" fill="#c89a6a"/></g><path d="M{x-w/2-8:.0f} {y-44}L{x} {y-74}L{x+w/2+8:.0f} {y-44}z" fill="#a0503a"/>'
            + ''.join(f'<path d="M{x-w/2:.0f} {y-40+i*8}h{w}" stroke="#a8784a" stroke-width=".8"/>' for i in range(5))
            + f'<rect x="{x-8}" y="{y-28}" width="16" height="28" fill="#7a4a2a"/><circle cx="{x+5}" cy="{y-14}" r="1.2" fill="#e8c04a"/><rect x="{x-w/2+8:.0f}" y="{y-36}" width="14" height="12" fill="#cfe6f5" stroke="#fff" stroke-width="1.4"/><rect x="{x+w/2-22:.0f}" y="{y-36}" width="14" height="12" fill="#cfe6f5" stroke="#fff" stroke-width="1.4"/>')
def mannequin(x, y=146):
    return (shadow(x, y, 12, .16) + f'<path d="M{x-8} {y}h16M{x} {y}v-30" stroke="#6a5a4a" stroke-width="2.4" stroke-linecap="round"/>'
            f'<g filter="{SH}"><path d="M{x-10} {y-56}q10-6 20 0l-2 12q-1 6 4 14h-24q5-8 4-14z" fill="#f4efe6"/></g><path d="M{x-10} {y-56}q10-6 20 0" stroke="#c8b8a0" fill="none" stroke-dasharray="2 1.6"/><rect x="{x-2}" y="{y-62}" width="4" height="6" rx="1" fill="#6a5a4a"/>')
def fabricrack(x, y=146):
    cs = ['#c83a7a', '#8a6abf', '#e8b83a', '#3d9a8a']
    return (shadow(x, y, 22, .14) + f'<path d="M{x-22} {y}v-62h44v62" stroke="#8a8f9a" stroke-width="2" fill="none"/>'
            + ''.join(f'<path d="M{x-18+i*12} {y-62}v4" stroke="#8a8f9a"/><path d="M{x-23+i*12} {y-58}h10v26q-5 4-10 0z" fill="{cs[i]}"/>' for i in range(4)))
def kiln(x, y=146):
    return (shadow(x, y, 36, .2) + f'<g filter="{SH}"><path d="M{x-34} {y}v-26q0-30 34-30t34 30v26z" fill="#b8643a"/></g>'
            + ''.join(f'<path d="M{x-30+(j%2)*7+i*14} {y-6-j*9}h10" stroke="#8a4424" stroke-width="1.2"/>' for i in range(5) for j in range(5))
            + f'<path d="M{x-12} {y}v-14a12 12 0 0 1 24 0v14z" fill="#2a1a14"/><path d="M{x-7} {y-2}q7-12 14 0z" fill="#f2a03a"/>'
            f'<path d="M{x+6} {y-54}l-4 10 6 6-5 10" stroke="#3a2418" stroke-width="2" fill="none"/><path d="M{x-4} {y-58}q-6-10 2-18q8-6 2-14" stroke="#4a4a52" stroke-width="5" opacity=".35" fill="none" stroke-linecap="round"/>')
def brokenvase(x, y=146):
    return (f'<path d="M{x-10} {y}l3-9 6 2-2 7z" fill="#d8784a"/><path d="M{x+2} {y}l2-8 7 1 1 7z" fill="#c8683a"/><path d="M{x+14} {y}l4-5 4 3-1 2z" fill="#d8784a"/>'
            f'<path d="M{x-14} {y-1}h40" stroke="#000" stroke-opacity=".1" stroke-width="2"/>')
def dumbbells(x, y=146):
    s_ = shadow(x, y, 26, .15) + f'<rect x="{x-24}" y="{y-20}" width="48" height="4" rx="1" fill="#5a5f6a"/><path d="M{x-20} {y-16}v16M{x+20} {y-16}v16" stroke="#5a5f6a" stroke-width="3"/>'
    for i in range(3):
        cx = x-14+i*14
        s_ += f'<rect x="{cx-5}" y="{y-25}" width="10" height="2" fill="#8a8f9a"/><rect x="{cx-7}" y="{y-28}" width="3.4" height="8" rx="1" fill="#2a2a30"/><rect x="{cx+3.6}" y="{y-28}" width="3.4" height="8" rx="1" fill="#2a2a30"/>'
    return s_
def shutter(x, y0, w, h, note='ปิดกิจการ'):
    s_ = f'<rect x="{x-4}" y="{y0-6}" width="{w+8}" height="8" rx="1.5" fill="#6a6f7a"/><rect x="{x}" y="{y0}" width="{w}" height="{h}" fill="#a8aeb8"/>' + ''.join(f'<path d="M{x} {y0+5+i*6}h{w}" stroke="#8a909a" stroke-width="1.2"/>' for i in range(int(h/6)))
    s_ += f'<g transform="rotate(-4 {x+w/2} {y0+h/2})"><g filter="{SH}"><rect x="{x+w/2-17}" y="{y0+h/2-12}" width="34" height="22" fill="#fffdf6"/></g><text x="{x+w/2}" y="{y0+h/2+2}" font-size="6.4" text-anchor="middle" fill="#c0392b" font-weight="900" font-family="sans-serif">{note}</text></g>'
    return s_
def tape(x0, x1, y=144, t='0.80 ม.'):
    return (f'<g filter="{SH}"><rect x="{x0-10}" y="{y-9}" width="12" height="12" rx="3" fill="#f2c832"/></g><rect x="{x0}" y="{y-2}" width="{x1-x0}" height="4" fill="#f8e070"/>'
            + ''.join(f'<path d="M{x} {y-2}v2" stroke="#6a5a2a" stroke-width=".7"/>' for x in range(int(x0)+4, int(x1), 5))
            + f'<rect x="{(x0+x1)/2-14:.0f}" y="{y-16}" width="28" height="10" rx="2" fill="#fff" stroke="#3d7ea6"/><text x="{(x0+x1)/2:.0f}" y="{y-8.6}" font-size="6" text-anchor="middle" fill="#3d7ea6" font-weight="900" font-family="sans-serif">{t}</text>')
def hooded(x, y=146, c='#3a3a48', s=1):
    return (shadow(x, y, 10*s, .2) + f'<g transform="translate({x} {y}) scale({s})"><path d="M-10 0v-18q0-8 10-8t10 8v18z" fill="{c}"/><path d="M-6 0v-6M6 0v-6" stroke="#1e1e26" stroke-width="3"/>'
            f'<circle cx="0" cy="-32" r="8" fill="{c}"/><circle cx="0" cy="-30.6" r="5.4" fill="#1e1e26"/><circle cx="-2" cy="-31" r=".9" fill="#e8e2d0"/><circle cx="2" cy="-31" r=".9" fill="#e8e2d0"/></g>')
def bed(x, y=146, w=86):
    return (shadow(x, y, w*.5, .16) + f'<rect x="{x-w/2:.0f}" y="{y-16}" width="{w}" height="12" rx="2" fill="#8a6a4a"/><rect x="{x-w/2+2:.0f}" y="{y-24}" width="{w-4}" height="9" rx="3" fill="#e8eef6"/>'
            f'<rect x="{x-w/2:.0f}" y="{y-36}" width="6" height="32" rx="2" fill="#7a5a3a"/><rect x="{x-w/2+8:.0f}" y="{y-30}" width="20" height="7" rx="3" fill="#fff"/>'
            f'<ellipse cx="{x+8}" cy="{y-21}" rx="14" ry="3" fill="#7ab8e0" opacity=".55"/><path d="M{x-w/2+3:.0f} {y-4}v4M{x+w/2-5:.0f} {y-4}v4" stroke="#6a4a2a" stroke-width="3"/>')
def leakstain(x, y=62):
    return f'<ellipse cx="{x}" cy="{y}" rx="18" ry="5" fill="#8a7a5a" opacity=".25"/><ellipse cx="{x+3}" cy="{y+1}" rx="9" ry="2.6" fill="#6a5a3a" opacity=".25"/>' + drips(x-6, y+10, 3) + drips(x-2, y+28, 2)
def pail(x, y=146, c='#3d9ac8'):
    return shadow(x, y, 11, .15) + f'<path d="M{x-10} {y}l-2-16h24l-2 16z" fill="{c}"/><ellipse cx="{x}" cy="{y-16}" rx="12" ry="2.6" fill="#a8d8f0"/><path d="M{x-11} {y-15}q11-14 22 0" stroke="#5a6a7a" fill="none"/>'
def phonepost(x, y, t='ประกัน 8%'):
    return (f'<g filter="{SH}"><rect x="{x}" y="{y}" width="26" height="44" rx="4" fill="#2a2a32"/></g><rect x="{x+2.4}" y="{y+5}" width="21" height="34" rx="1.5" fill="#fff"/>'
            f'<circle cx="{x+7}" cy="{y+10}" r="2.6" fill="#e8b896"/><rect x="{x+11}" y="{y+8.6}" width="10" height="2" fill="#c8bfae"/><rect x="{x+4}" y="{y+16}" width="18" height="12" rx="1" fill="#fde8ef"/>'
            f'<text x="{x+13}" y="{y+24}" font-size="4.6" text-anchor="middle" fill="#c0392b" font-weight="900" font-family="sans-serif">{t}</text><rect x="{x+4}" y="{y+31}" width="12" height="2" fill="#c8bfae"/>')
def closedsignco(x, y=146, t='บริษัทประกัน'):
    return (shadow(x, y, 12, .15) + f'<rect x="{x-1.8}" y="{y-34}" width="3.6" height="34" fill="#8a8f9a"/><g filter="{SH}"><rect x="{x-24}" y="{y-56}" width="48" height="24" rx="2" fill="#f6efe2"/></g>'
            f'<text x="{x}" y="{y-46}" font-size="5.6" text-anchor="middle" fill="#3a3a48" font-weight="900" font-family="sans-serif">{t}</text><rect x="{x-18}" y="{y-41}" width="36" height="7" rx="1.5" fill="#c0392b"/>'
            f'<text x="{x}" y="{y-35.8}" font-size="5" text-anchor="middle" fill="#fff" font-weight="900" font-family="sans-serif">เลิกกิจการแล้ว</text>')
def powerplant(x, y=146):
    s_ = shadow(x, y, 50, .16)
    for dx in (-26, 6):
        s_ += f'<g filter="{SH}"><path d="M{x+dx-14} {y}q6-24 2-46h24q-4 22 2 46z" fill="#c8ccd4"/></g><path d="M{x+dx-12} {y-36}h24" stroke="#a8aeb8" stroke-width="2"/><path d="M{x+dx} {y-48}q-6-10 2-18q8-6 0-14" stroke="#fff" stroke-width="7" opacity=".6" fill="none" stroke-linecap="round"/>'
    return s_ + f'<rect x="{x+22}" y="{y-30}" width="32" height="30" fill="#e0d8c8"/><rect x="{x+26}" y="{y-24}" width="8" height="8" fill="#8a9aaa"/><rect x="{x+40}" y="{y-24}" width="8" height="8" fill="#8a9aaa"/>'
def moneyjar(x, y=116, t='86,000'):
    return (f'<g filter="{SH}"><rect x="{x-14}" y="{y-34}" width="28" height="34" rx="5" fill="#e8f4f8" opacity=".9"/></g><rect x="{x-12}" y="{y-18}" width="24" height="16" rx="3" fill="#7ac08a"/>'
            f'<rect x="{x-15}" y="{y-38}" width="30" height="5" rx="2" fill="#8a6abf"/><rect x="{x-12}" y="{y-30}" width="24" height="8" rx="1.5" fill="#fff"/><text x="{x}" y="{y-24}" font-size="5.4" text-anchor="middle" fill="#2e7a4a" font-weight="900" font-family="sans-serif">{t}</text>')
def landline(x, y=116):
    return (f'<g filter="{SH}"><path d="M{x-14} {y}l3-12h22l3 12z" fill="#e8dcc8"/></g><path d="M{x-15} {y-14}q15-8 30 0l-2 4q-13-5-26 0z" fill="#c0392b"/>'
            + ''.join(f'<circle cx="{x-6+(i%3)*6}" cy="{y-6+(i//3)*3}" r="1" fill="#8a7a6a"/>' for i in range(6))
            + f'<path d="M{x+18} {y-20}l5-4M{x+19} {y-14}h6M{x-18} {y-20}l-5-4" stroke="#e8833a" stroke-width="1.6" stroke-linecap="round"/>')
def heartphone(x, y):
    return (f'<g filter="{SH}"><rect x="{x}" y="{y}" width="28" height="46" rx="4" fill="#2a2a32"/></g><rect x="{x+2.4}" y="{y+5}" width="23" height="36" rx="1.5" fill="#fde8f0"/>'
            f'<circle cx="{x+14}" cy="{y+16}" r="6" fill="#e8b896"/><path d="M{x+8} {y+14}q6-8 12 0" fill="#3a2a20"/><path d="M{x+20} {y+7}q2-3 4 0q2-3 4 0l-4 4z" fill="#e85a8a"/>'
            f'<rect x="{x+6}" y="{y+26}" width="16" height="3" rx="1.5" fill="#e85a8a"/><text x="{x+14}" y="{y+36}" font-size="4.2" text-anchor="middle" fill="#c0392b" font-weight="900" font-family="sans-serif">โอนลงทุน?</text>')
def nightstand(x, y=146):
    return shadow(x, y, 12, .15) + f'<rect x="{x-11}" y="{y-24}" width="22" height="24" rx="2" fill="#8a6a4a"/><rect x="{x-8}" y="{y-16}" width="16" height="6" rx="1" fill="#000" opacity=".1"/><path d="M{x-4} {y-24}v-8M{x} {y-32}h-8l3-10h10l3 10z" stroke="#5a4a3a" fill="#f8d878"/><circle cx="{x}" cy="{y-36}" r="12" fill="#f8d878" opacity=".18"/>'
def notes(x, y):
    return ''.join(f'<path d="M{x+i*12} {y+(i%2)*8}v-10l6-2v10" stroke="#8a6abf" stroke-width="1.4" fill="none"/><circle cx="{x+i*12-2}" cy="{y+(i%2)*8}" r="2.4" fill="#8a6abf"/>' for i in range(3))
def daydial(x, n='30', t='วัน', y=146, c='#e8833a'):
    return (shadow(x, y, 9, .15) + f'<rect x="{x-1.8}" y="{y-28}" width="3.6" height="28" fill="#8a8f9a"/><g filter="{SH}"><circle cx="{x}" cy="{y-44}" r="17" fill="#fff"/></g>'
            f'<circle cx="{x}" cy="{y-44}" r="13" fill="none" stroke="#eee" stroke-width="4"/><path d="M{x} {y-57}a13 13 0 1 1 -12.4 9" stroke="{c}" stroke-width="4" fill="none" stroke-linecap="round"/>'
            f'<text x="{x}" y="{y-42}" font-size="9" text-anchor="middle" fill="#2a2a32" font-weight="900" font-family="sans-serif">{n}</text><text x="{x}" y="{y-35.6}" font-size="4.6" text-anchor="middle" fill="#6a6a72" font-weight="800" font-family="sans-serif">{t}</text>')
def sewing(x, y=116):
    return (f'<g filter="{SH}"><path d="M{x-20} {y}v-6h40v6z" fill="#5a6a7a"/><path d="M{x-16} {y-6}v-18q0-4 4-4h22q4 0 4 4v4h-20v14z" fill="#e8eef4"/></g>'
            f'<rect x="{x-4}" y="{y-14}" width="3" height="8" fill="#8a8f9a"/><circle cx="{x+10}" cy="{y-24}" r="3" fill="#c0392b"/><path d="M{x-12} {y-20}h8" stroke="#3d7ea6" stroke-width="1.4"/>')
def wrappedsofa(x, y=146, t='ยังไม่ชำระ'):
    return (shadow(x, y, 32, .16) + f'<g filter="{SH}"><rect x="{x-30}" y="{y-34}" width="60" height="24" rx="6" fill="#4a7a5a"/></g><rect x="{x-34}" y="{y-20}" width="68" height="14" rx="5" fill="#5a8a6a"/>'
            f'<rect x="{x-34}" y="{y-36}" width="68" height="32" rx="7" fill="#e8f4fa" opacity=".4"/><path d="M{x-26} {y-32}l10 24M{x+8} {y-34}l12 26" stroke="#fff" stroke-width="2" opacity=".6"/>'
            f'<path d="M{x-24} {y-6}v6M{x+24} {y-6}v6" stroke="#3a2a20" stroke-width="3"/><g transform="rotate(-8 {x+20} {y-26})"><rect x="{x+6}" y="{y-32}" width="30" height="11" rx="1.5" fill="#fff" stroke="#c0392b"/><text x="{x+21}" y="{y-24.6}" font-size="5" text-anchor="middle" fill="#c0392b" font-weight="900" font-family="sans-serif">{t}</text></g>')
def hardhat(x, y=146):
    return shadow(x, y, 9, .15) + f'<path d="M{x-9} {y-2}q0-11 9-11t9 11z" fill="#f2c832"/><rect x="{x-12}" y="{y-3}" width="24" height="3" rx="1.5" fill="#e0b020"/><path d="M{x} {y-13}v6" stroke="#e0b020" stroke-width="2"/>'
def scaffold(x, y=146, w=86, h=86):
    s_ = shadow(x+w/2, y, w*.5, .15) + f'<rect x="{x+10}" y="{y-h}" width="{w-20}" height="{h}" fill="#d8cfc4"/><rect x="{x+10}" y="{y-h}" width="{w-20}" height="{h*.33:.0f}" fill="#e8dcd0" stroke="#c0392b" stroke-dasharray="3 2"/>'
    s_ += ''.join(f'<path d="M{x+i*w/3:.0f} {y}V{y-h-4}" stroke="#8a8f9a" stroke-width="2"/>' for i in range(4)) + ''.join(f'<path d="M{x} {y-j*h/4:.0f}h{w}" stroke="#8a8f9a" stroke-width="1.6"/>' for j in range(1, 5))
    return s_ + f'<path d="M{x} {y}l{w/3:.0f} -{h/4:.0f}M{x+w/3:.0f} {y-h/4:.0f}l{w/3:.0f} {h/4:.0f}" stroke="#8a8f9a" stroke-width="1"/>'
def stakes(x0, x1, y=150):
    return f'<path d="M{x0} {y}H{x1}" stroke="#c0392b" stroke-width="1.6" stroke-dasharray="5 3"/>' + ''.join(f'<path d="M{x} {y}v-12" stroke="#a87a4a" stroke-width="3"/><rect x="{x-2.4}" y="{y-14}" width="4.8" height="4" fill="#c0392b"/>' for x in (x0, x1))
def hoteldoor(x, y=146):
    return (shadow(x, y, 22, .12) + f'<rect x="{x-24}" y="{y-80}" width="48" height="80" fill="#e8dcc8"/><g filter="{SH}"><rect x="{x-20}" y="{y-76}" width="40" height="76" rx="1.5" fill="#a0683a"/></g>'
            f'<rect x="{x-15}" y="{y-70}" width="30" height="28" rx="1" fill="#000" opacity=".07"/><circle cx="{x+14}" cy="{y-36}" r="2" fill="#e8c04a"/><g filter="{SH}"><rect x="{x-12}" y="{y-66}" width="24" height="20" rx="1" fill="#fffdf6"/></g>'
            f'<rect x="{x-12}" y="{y-66}" width="24" height="5" fill="#c0392b"/><text x="{x}" y="{y-54}" font-size="3.8" text-anchor="middle" fill="#2a2a32" font-weight="900" font-family="sans-serif">ไม่รับผิดชอบ</text><text x="{x}" y="{y-49}" font-size="3.8" text-anchor="middle" fill="#2a2a32" font-weight="900" font-family="sans-serif">ทุกกรณี</text>')
def metalbox(x, y=116):
    return f'<g filter="{SH}"><rect x="{x-16}" y="{y-16}" width="32" height="16" rx="2" fill="#7a8a9a"/></g><rect x="{x-16}" y="{y-16}" width="32" height="4" rx="1" fill="#9aa8b8"/><rect x="{x-3}" y="{y-11}" width="6" height="5" rx="1" fill="#e8c04a"/><rect x="{x-12}" y="{y-21}" width="22" height="6" rx="1" fill="#f6efdc" transform="rotate(-6 {x} {y-18})"/>'
def temple(x, y=146):
    return (shadow(x, y, 34, .15) + f'<rect x="{x-30}" y="{y-8}" width="60" height="8" fill="#e8dcc0"/>' + ''.join(f'<rect x="{x-24+i*16}" y="{y-34}" width="4" height="26" fill="#f6efe2"/>' for i in range(4))
            + f'<g filter="{SH}"><path d="M{x-38} {y-34}L{x} {y-58}L{x+38} {y-34}z" fill="#c0392b"/></g><path d="M{x-24} {y-46}L{x} {y-66}L{x+24} {y-46}z" fill="#e8a03a"/><path d="M{x-38} {y-34}l-6 -6M{x+38} {y-34}l6 -6M{x} {y-66}v-6" stroke="#e8c04a" stroke-width="2"/>')
def palm(x, y=146):
    return (shadow(x, y, 12, .14) + f'<path d="M{x} {y}q-4-30 2-56" stroke="#a07a4a" stroke-width="5" fill="none"/>'
            + ''.join(f'<path d="M{x+2} {y-56}q{dx} -8 {dx*1.6:.0f} {dy}" stroke="#4a9a5a" stroke-width="4" fill="none" stroke-linecap="round"/>' for dx, dy in ((-14, 6), (14, 6), (-10, -4), (10, -4), (0, 10)))
            + f'<circle cx="{x-1}" cy="{y-52}" r="3" fill="#8a6a2a"/><circle cx="{x+4}" cy="{y-51}" r="3" fill="#8a6a2a"/>')
def chain(x, y=146):
    return ''.join(f'<ellipse cx="{x+i*7}" cy="{y-2-(i%2)}" rx="4" ry="2.4" fill="none" stroke="#8a8f9a" stroke-width="1.6"/>' for i in range(5)) + f'<path d="M{x+34} {y-3}l4 -2M{x+36} {y-1}l5 1" stroke="#8a8f9a" stroke-width="1.6"/>'
def garage(x, y=146, w=96, no='12/3'):
    return (f'<rect x="{x}" y="{y-70}" width="{w}" height="70" fill="#e8e0d0"/><path d="M{x-6} {y-70}h{w+12}l-8 -10h-{w-4}z" fill="#8a6a4a"/><rect x="{x+8}" y="{y-60}" width="{w-16}" height="60" fill="#5a5a62" opacity=".35"/>'
            f'<path d="M{x+24} {y}q8-30 4-60M{x+w-24} {y}q-8-30-4-60" stroke="#2a2a30" stroke-width="5" opacity=".15" fill="none"/><rect x="{x+w-28}" y="{y-80}" width="22" height="9" rx="1.5" fill="#3d7ea6"/><text x="{x+w-17}" y="{y-73.6}" font-size="5" text-anchor="middle" fill="#fff" font-weight="900" font-family="sans-serif">{no}</text>')
def doc2(x, y, t, c):
    return (f'<g filter="{SH}"><rect x="{x}" y="{y}" width="30" height="38" rx="1" fill="#fffdf6"/></g><rect x="{x}" y="{y}" width="30" height="8" fill="{c}"/><text x="{x+15}" y="{y+6}" font-size="4.6" text-anchor="middle" fill="#fff" font-weight="900" font-family="sans-serif">{t}</text>'
            + ''.join(f'<rect x="{x+4}" y="{y+13+i*5}" width="{22-(i%2)*6}" height="1.6" fill="#c8bfae"/>' for i in range(4)) + f'<path d="M{x+6} {y+33}q4-4 7 0t7 0" stroke="#3d7ea6" fill="none"/>')
def twosig(x, y):
    return doc2(x, y, 'สัญญากู้', '#3d7ea6') + f'<path d="M{x+4} {y+28}q3-3 5 0t5 0M{x+16} {y+28}q3-3 5 0t5 0" stroke="#c0392b" fill="none"/>'
def shopclosed(x, y=146, w=86):
    return (f'<rect x="{x}" y="{y-74}" width="{w}" height="74" fill="#e8d0a8"/><path d="M{x-4} {y-74}h{w+8}" stroke="#a0683a" stroke-width="5"/><g filter="{SH}"><rect x="{x+w/2-18}" y="{y-62}" width="36" height="62" fill="#8a5a3a"/></g>'
            f'<circle cx="{x+w/2+12}" cy="{y-30}" r="1.8" fill="#e8c04a"/><g transform="rotate(-3 {x+w/2} {y-44})"><g filter="{SH}"><rect x="{x+w/2-12}" y="{y-54}" width="24" height="18" fill="#fffdf6"/></g><rect x="{x+w/2-12}" y="{y-54}" width="24" height="4" fill="#c0392b"/><rect x="{x+w/2-9}" y="{y-46}" width="18" height="1.4" fill="#c8bfae"/><rect x="{x+w/2-9}" y="{y-42}" width="13" height="1.4" fill="#c8bfae"/></g>')
def timeclock(x, y):
    return f'<g filter="{SH}"><rect x="{x}" y="{y}" width="26" height="34" rx="3" fill="#5a6a7a"/></g><rect x="{x+4}" y="{y+4}" width="18" height="8" rx="1" fill="#1e2430"/><text x="{x+13}" y="{y+10.4}" font-size="5.4" text-anchor="middle" fill="#7af0a0" font-weight="900" font-family="sans-serif">08:05</text><rect x="{x+7}" y="{y+16}" width="12" height="3" fill="#2a2a30"/><rect x="{x+9}" y="{y+19}" width="8" height="12" fill="#f6efdc"/>'
def shield(x, y=112, c='#3d7ea6'):
    return f'<g filter="{SH}"><path d="M{x} {y-34}l14 5v11q0 12-14 18q-14-6-14-18v-11z" fill="{c}"/></g><path d="M{x-6} {y-19}l5 5 8-9" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round"/><path d="M{x-10} {y}h20" stroke="#000" stroke-opacity=".1" stroke-width="2"/>'
def fridge(x, y=146, note=True):
    s_ = shadow(x, y, 16, .15) + f'<g filter="{SH}"><rect x="{x-16}" y="{y-74}" width="32" height="74" rx="4" fill="#e8eef2"/></g><path d="M{x-16} {y-48}h32" stroke="#c8d0d8" stroke-width="1.6"/><rect x="{x+10}" y="{y-66}" width="2.4" height="12" rx="1" fill="#a8b0b8"/><rect x="{x+10}" y="{y-40}" width="2.4" height="14" rx="1" fill="#a8b0b8"/>'
    if note: s_ += f'<g transform="rotate(-5 {x-3} {y-62})"><rect x="{x-11}" y="{y-70}" width="16" height="16" fill="#f8e070"/><rect x="{x-9}" y="{y-65}" width="11" height="1.4" fill="#8a7a3a"/><rect x="{x-9}" y="{y-61}" width="8" height="1.4" fill="#8a7a3a"/><circle cx="{x-3}" cy="{y-70}" r="1.8" fill="#d9363e"/></g>'
    return s_
def sealedbox(x, y=146, w=32, h=24):
    return box(x, y, w, h, '#d8b080', '#c8a070') + f'<path d="M{x+3} {y-h+3}l{w-6} {h-6}M{x+w-3} {y-h+3}l-{w-6} {h-6}" stroke="#c0392b" stroke-width="3"/><rect x="{x+w/2-8}" y="{y-h/2-4}" width="16" height="8" rx="1" fill="#fff"/><text x="{x+w/2}" y="{y-h/2+1.6}" font-size="4.4" text-anchor="middle" fill="#c0392b" font-weight="900" font-family="sans-serif">ปิดผนึก</text>'
def beach(x0, x1):
    return f'<path d="M{x0} 146q20-4 40 0t40 0t40 0t40 0t40 0" stroke="#fff" stroke-width="2.4" fill="none" opacity=".7"/><rect x="{x0}" y="146" width="{x1-x0}" height="6" fill="#f2dca8" opacity=".6"/>'
def towelcam(x, y=146):
    return (f'<path d="M{x-24} {y}l6-8h40l-6 8z" fill="#e85a6a"/><path d="M{x-18} {y-8}l2 8M{x-6} {y-8}l2 8M{x+6} {y-8}l2 8" stroke="#fff" stroke-width="2.4" opacity=".7"/>'
            f'<g filter="{SH}"><rect x="{x-10}" y="{y-20}" width="22" height="14" rx="2.4" fill="#2a2a30"/></g><circle cx="{x+1}" cy="{y-13}" r="4.6" fill="#5a6a7a" stroke="#a8b0b8"/><rect x="{x-8}" y="{y-23}" width="7" height="3" rx="1" fill="#2a2a30"/>' + drips(x+14, y-22, 2))
def beachumbrella(x, y=146):
    return shadow(x, y, 20, .12) + f'<path d="M{x} {y}v-56" stroke="#8a8f9a" stroke-width="2.4"/><path d="M{x-28} {y-52}q28-22 56 0z" fill="#f2a03a"/><path d="M{x-10} {y-60}q10-14 20 0" stroke="#fff" stroke-width="5" fill="none" opacity=".7"/>'
def scooterdown_old(x, y=146):
    return (shadow(x, y, 24, .16) + f'<g transform="rotate(-62 {x} {y-4})"><circle cx="{x-14}" cy="{y-8}" r="7" fill="#2a2a30"/><circle cx="{x+14}" cy="{y-8}" r="7" fill="#2a2a30"/>'
            f'<path d="M{x-14} {y-10}q6-10 18-10h6l4-10h5l-3 10q-1 6 1 10z" fill="#c0392b"/></g>')
def barn(x, y=146, w=84):
    return (shadow(x+w/2, y, w*.5, .15) + f'<g filter="{SH}"><path d="M{x} {y}v-46l{w/2} -24 {w/2} 24v46z" fill="#b8483a"/></g><path d="M{x+w/2-20} {y}v-36h40v36" fill="#7a2a22"/>'
            f'<path d="M{x+w/2-20} {y-36}l40 36M{x+w/2+20} {y-36}l-40 36" stroke="#e8dcc8" stroke-width="2"/><path d="M{x} {y-46}l{w/2} -24 {w/2} 24" stroke="#e8dcc8" stroke-width="2.4" fill="none"/>')
def tarptruck_old(x, y=146):
    return (shadow(x, y, 34, .18) + f'<circle cx="{x-18}" cy="{y-7}" r="7" fill="#2a2a30"/><circle cx="{x+20}" cy="{y-7}" r="7" fill="#2a2a30"/>'
            f'<g filter="{SH}"><path d="M{x-36} {y-8}q0-24 10-30h46q14 4 18 18v12z" fill="#5a7a5a"/></g><path d="M{x-28} {y-34}q6 10 2 24M{x-6} {y-38}q4 14 0 28M{x+16} {y-36}q-4 12 2 26" stroke="#4a6a4a" stroke-width="1.6" fill="none"/>')
def grassplot(x, w, c='#8ac46a', star=False):
    s_ = f'<path d="M{x} 150l8-16h{w}l-8 16z" fill="{c}"/><path d="M{x+8} 134h{w}" stroke="#fff" stroke-width="1.4" stroke-dasharray="3 2" opacity=".8"/>'
    if star: s_ += f'<path d="M{x+w/2+4} 116l3 6 6 1-4.4 4 1 6-5.6-3-5.6 3 1-6-4.4-4 6-1z" fill="#f2c832"/><path d="M{x+w/2+4} 128v8" stroke="#8a8f9a" stroke-width="1.6"/>'
    return s_
def roundtablecup(x):
    return teaktable(x, 146, 60)
def washers(x, n=2, y=146):
    s_ = shadow(x+n*17, y, n*18, .14)
    for i in range(n):
        xx = x+i*34
        s_ += f'<g filter="{SH}"><rect x="{xx}" y="{y-38}" width="32" height="38" rx="3" fill="#f2f4f6"/></g><rect x="{xx}" y="{y-38}" width="32" height="7" rx="2" fill="#d8dee4"/><circle cx="{xx+16}" cy="{y-16}" r="10" fill="#a8d0e8" stroke="#8a9aa8" stroke-width="2"/><path d="M{xx+9} {y-14}q7 4 14 0" stroke="#fff" stroke-width="1.6" fill="none"/>'
    return s_
def lanterns(x0, x1, y=80):
    return f'<path d="M{x0} {y}q{(x1-x0)/2} 8 {x1-x0} 0" stroke="#3a2a20" fill="none"/>' + ''.join(f'<ellipse cx="{x}" cy="{y+9}" rx="6" ry="8" fill="#d9363e"/><path d="M{x-6} {y+9}h12" stroke="#f2c832" stroke-width="1"/><rect x="{x-2}" y="{y+16}" width="4" height="3" fill="#f2c832"/>' for x in range(int(x0)+12, int(x1), 26))
def polposter(x, t1, t2, y=146):
    return (shadow(x, y, 8, .15) + f'<rect x="{x-2.4}" y="{y-86}" width="4.8" height="86" fill="#8a8f9a"/><g transform="rotate(-3 {x} {y-50})"><g filter="{SH}"><rect x="{x-17}" y="{y-66}" width="34" height="40" fill="#fffdf6"/></g>'
            f'<rect x="{x-17}" y="{y-66}" width="34" height="8" fill="#e8833a"/><text x="{x}" y="{y-60}" font-size="4.6" text-anchor="middle" fill="#fff" font-weight="900" font-family="sans-serif">{t1}</text>'
            f'<circle cx="{x}" cy="{y-46}" r="7" fill="#f2b06a"/><path d="M{x-6} {y-51}l2-5 3 4M{x+6} {y-51}l-2-5-3 4" fill="#f2b06a"/><text x="{x}" y="{y-30}" font-size="5.4" text-anchor="middle" fill="#2e7a4a" font-weight="900" font-family="sans-serif">{t2}</text></g>')
def mangotree(x, y=146, over=1):
    return (tree(x, y, '#4a9a5a') + ''.join(fruit(x+dx, y+dy, '#f2b632', 4) for dx, dy in ((-14, -54), (10, -60), (over*24, -48), (over*34, -44))))
def fence2(x0, x1, y=146):
    return fence(x0, x1, y, '#d8c8a8')
def govbuilding(x, y=146, w=110):
    s_ = shadow(x+w/2, y, w*.5, .14) + f'<rect x="{x}" y="{y-8}" width="{w}" height="8" fill="#e8e0d0"/><g filter="{SH}"><path d="M{x-4} {y-62}L{x+w/2} {y-80}L{x+w+4} {y-62}z" fill="#d8ccb8"/></g><rect x="{x}" y="{y-62}" width="{w}" height="6" fill="#c8bca8"/>'
    s_ += ''.join(f'<rect x="{x+6+i*(w-16)/4:.0f}" y="{y-56}" width="7" height="48" fill="#f6f0e4"/>' for i in range(5))
    return s_ + f'<circle cx="{x+w/2}" cy="{y-69}" r="4" fill="#e8c04a"/>'
def bowls(x, y=112, n=2):
    return ''.join(f'<path d="M{x+i*18-8} {y-7}h16q-1 7-8 7t-8-7z" fill="#f6f2ea"/><path d="M{x+i*18-7} {y-7}h14" stroke="#c8602a" stroke-width="2"/>' + steam(x+i*18, y-10) for i in range(n))
def deskwin(x, y=70):
    return window(x, y, 60, 46)
def ringbox(x, y=116):
    return f'<g filter="{SH}"><rect x="{x-9}" y="{y-9}" width="18" height="9" rx="2" fill="#c0392b"/></g><path d="M{x-9} {y-9}q9-12 18 0z" fill="#a0302a"/><circle cx="{x}" cy="{y-11}" r="3.6" fill="none" stroke="#e8c04a" stroke-width="1.6"/><circle cx="{x}" cy="{y-15}" r="1.6" fill="#cfefff"/>'
def torndoc(x, y):
    return (f'<g transform="rotate(-8 {x+10} {y+18})"><g filter="{SH}"><path d="M{x} {y}h18l-3 10 4 8-3 10 2 10h-18z" fill="#fffdf6"/></g><rect x="{x+3}" y="{y+5}" width="10" height="2" fill="#3a7a4a"/></g>'
            f'<g transform="rotate(10 {x+30} {y+20})"><g filter="{SH}"><path d="M{x+22} {y+2}h16v38h-16l2-10-4-8 3-10z" fill="#fffdf6"/></g><rect x="{x+26}" y="{y+12}" width="9" height="1.6" fill="#c8bfae"/></g>')
def hospitalbed(x, y=146):
    return (shadow(x, y, 36, .14) + f'<rect x="{x-34}" y="{y-24}" width="68" height="8" rx="2" fill="#e8eef4"/><rect x="{x-32}" y="{y-30}" width="64" height="7" rx="3" fill="#cfe6f5"/>'
            f'<rect x="{x-36}" y="{y-40}" width="4" height="40" fill="#a8b0b8"/><rect x="{x+32}" y="{y-32}" width="4" height="32" fill="#a8b0b8"/><rect x="{x-30}" y="{y-36}" width="16" height="7" rx="3" fill="#fff"/>'
            f'<circle cx="{x-26}" cy="{y-3}" r="3" fill="#5a5f6a"/><circle cx="{x+26}" cy="{y-3}" r="3" fill="#5a5f6a"/>')
def monitor(x, y=146):
    return (shadow(x, y, 8, .14) + f'<rect x="{x-1.6}" y="{y-44}" width="3.2" height="44" fill="#8a8f9a"/><g filter="{SH}"><rect x="{x-14}" y="{y-66}" width="28" height="22" rx="2.4" fill="#2a2a32"/></g>'
            f'<path d="M{x-11} {y-55}h5l2-6 3 12 3-9 2 3h7" stroke="#5af08a" stroke-width="1.4" fill="none"/>')
def tanks(x, y=146, n=2):
    return shadow(x+n*14, y, n*16, .15) + ''.join(f'<g filter="{SH}"><rect x="{x+i*28}" y="{y-56}" width="24" height="56" rx="10" fill="#cfe6f5"/></g><rect x="{x+i*28}" y="{y-36}" width="24" height="4" fill="#3d7ea6"/><path d="M{x+i*28+12} {y-56}v-8h10" stroke="#8a8f9a" stroke-width="2.4" fill="none"/>' for i in range(n))
def forklift(x, y=146):
    return (shadow(x, y, 26, .18) + f'<circle cx="{x-12}" cy="{y-6}" r="6" fill="#25252d"/><circle cx="{x+12}" cy="{y-6}" r="6" fill="#25252d"/>'
            f'<g filter="{SH}"><path d="M{x-20} {y-8}v-14h30l6 14z" fill="#f2b632"/></g><path d="M{x-16} {y-22}v-22h18v22" stroke="#3a3a42" stroke-width="2.4" fill="none"/><path d="M{x+18} {y}v-44M{x+18} {y-2}h14" stroke="#5a5f6a" stroke-width="3"/>')
def pallets(x, y=146, n=2):
    return ''.join(f'<rect x="{x}" y="{y-6-i*24}" width="40" height="6" fill="#c8945a"/><rect x="{x+2}" y="{y-24-i*24}" width="36" height="18" fill="#d8b080"/><path d="M{x+20} {y-24-i*24}v18" stroke="#c09060"/>' for i in range(n)) + shadow(x+20, y, 22, .15)
def cans(x, y=146):
    return ''.join(f'<rect x="{x+i*7}" y="{y-10}" width="6" height="10" rx="1.4" fill="{c}"/><rect x="{x+i*7}" y="{y-10}" width="6" height="2" fill="#d8dee4"/>' for i, c in enumerate(['#2e8a4a', '#e8c04a'])) + f'<g transform="rotate(80 {x+20} {y-3})"><rect x="{x+17}" y="{y-8}" width="6" height="10" rx="1.4" fill="#2e8a4a"/></g>'
def moneybag(x, y=116, t='≤1'):
    return f'<g filter="{SH}"><path d="M{x-11} {y}q-3-14 6-18l-3-5h16l-3 5q9 4 6 18z" fill="#d8b070"/></g><path d="M{x-5} {y-18}h10" stroke="#8a6a3a" stroke-width="2"/><text x="{x}" y="{y-5}" font-size="6.4" text-anchor="middle" fill="#6a4a1a" font-weight="900" font-family="sans-serif">{t}</text>'
def cctv(x, y):
    return f'<path d="M{x} {y}v6" stroke="#8a8f9a" stroke-width="2"/><g transform="rotate(14 {x} {y+6})"><rect x="{x-4}" y="{y+5}" width="18" height="8" rx="2" fill="#e8eef2"/><circle cx="{x+12}" cy="{y+9}" r="2.4" fill="#2a2a32"/><circle cx="{x-1}" cy="{y+9}" r="1.2" fill="#d9363e"/></g>'
def door204(x, y=146, no='204', ajar=True):
    return (f'<rect x="{x-20}" y="{y-76}" width="40" height="76" fill="#5a4a6a"/><g filter="{SH}"><path d="M{x-18} {y}v-74h{30 if ajar else 36}l{6 if ajar else 0} 4v70z" fill="#a0683a"/></g>'
            f'<circle cx="{x+8}" cy="{y-36}" r="2" fill="#e8c04a"/><rect x="{x-8}" y="{y-68}" width="16" height="7" rx="1" fill="#fffdf6"/><text x="{x}" y="{y-62.6}" font-size="5" text-anchor="middle" fill="#2a2a32" font-weight="900" font-family="sans-serif">{no}</text>')
def xray(x, y=146):
    return (shadow(x+20, y, 40, .15) + f'<rect x="{x-20}" y="{y-14}" width="80" height="8" rx="2" fill="#5a5f6a"/><path d="M{x-20} {y-6}v6M{x+56} {y-6}v6" stroke="#4a4f5a" stroke-width="3"/>'
            f'<g filter="{SH}"><path d="M{x} {y-14}v-30h40v30z" fill="#a8b8c8"/></g><rect x="{x+4}" y="{y-40}" width="32" height="18" rx="1" fill="#2a3a4a"/><path d="M{x+4} {y-30}h32" stroke="#5ae0f0" stroke-width="1.2" opacity=".8"/>'
            f'<path d="M{x+2} {y-14}v-12h4v12M{x+10} {y-14}v-12h4v12M{x+18} {y-14}v-12h4v12M{x+26} {y-14}v-12h4v12M{x+34} {y-14}v-12h4v12" fill="#2a2a30" opacity=".4"/>')
def showcase(x0, w, y=146):
    return (counter(x0, w, '#7a2a22', '#e8c04a', y=118) + f'<rect x="{x0+6}" y="{y-24}" width="{w-12}" height="14" rx="1" fill="#cfefff" opacity=".55"/>'
            + ''.join(f'<path d="M{x0+12+i*14} {y-20}q5 8 10 0" stroke="#e8c04a" stroke-width="1.6" fill="none"/>' for i in range(int((w-20)/14))))
def tripodphone(x, y=146):
    return f'<path d="M{x} {y-40}l-8 40M{x} {y-40}l8 40M{x} {y-40}v40" stroke="#4a4a52" stroke-width="1.6"/><g filter="{SH}"><rect x="{x-6}" y="{y-58}" width="12" height="20" rx="2" fill="#2a2a32"/></g><circle cx="{x}" cy="{y-53}" r="1.4" fill="#d9363e"/>'
def sushi(x, y=112, n=3):
    return ''.join(f'<ellipse cx="{x+i*18}" cy="{y-2}" rx="8" ry="2.4" fill="#e8eef2"/><rect x="{x+i*18-5}" y="{y-8}" width="10" height="5" rx="2" fill="#fff"/><rect x="{x+i*18-5}" y="{y-10}" width="10" height="3" rx="1.4" fill="{("#f27a5a","#f2a07a","#e85a5a")[i%3]}"/>' for i in range(n))
def stall(x, y=146, c='#f2a03a'):
    return (shadow(x, y, 30, .14) + f'<path d="M{x} {y}v-62" stroke="#8a8f9a" stroke-width="2.4"/><path d="M{x-34} {y-58}q34-20 68 0z" fill="{c}"/><path d="M{x-14} {y-64}q14-12 28 0" stroke="#fff" stroke-width="5" opacity=".6" fill="none"/>'
            + teaktable(x, y, 62) + ''.join(fruit(x-18+i*9, y-34, ('#e8833a', '#f2c832', '#7ab86a', '#e85a5a', '#e8833a')[i], 4) for i in range(5)))
def tinshed(x, y=146, w=70):
    return (shadow(x+w/2, y, w*.5, .15) + f'<rect x="{x}" y="{y-44}" width="{w}" height="44" fill="#a8b0b8"/>' + ''.join(f'<path d="M{x+i*6} {y-44}v44" stroke="#8a929c" stroke-width="1"/>' for i in range(1, int(w/6)))
            + f'<path d="M{x-6} {y-44}l{w/2+6} -14 {w/2+6} 14z" fill="#8a929c"/><rect x="{x+w/2-9}" y="{y-26}" width="18" height="26" fill="#5a5f6a"/>')
def rope(x0, x1, y=138):
    return f'<path d="M{x0} {y}q{(x1-x0)/2} 6 {x1-x0} 0" stroke="#d9363e" stroke-width="1.6" fill="none"/>' + ''.join(f'<path d="M{x} 146v-10" stroke="#a87a4a" stroke-width="3"/>' for x in (x0, x1))
def chequebook(x, y=116):
    return f'<g filter="{SH}"><rect x="{x-20}" y="{y-6}" width="40" height="6" rx="1" fill="#3a6a5a"/></g><path d="M{x-18} {y-6}l2-12h36l-2 12z" fill="#e8f4ec"/><path d="M{x-12} {y-14}h18M{x-12} {y-10}q4-3 7 0t7 0" stroke="#3a6a5a" stroke-width="1" fill="none"/>'
def busstop(x, y=146):
    return (shadow(x, y, 34, .14) + f'<path d="M{x-30} {y}v-56M{x+30} {y}v-56" stroke="#8a8f9a" stroke-width="3"/><path d="M{x-36} {y-58}h72l-6 -8h-60z" fill="#e8b830"/>'
            f'<rect x="{x-24}" y="{y-24}" width="48" height="4" rx="1" fill="#a87a4a"/><path d="M{x-20} {y-20}v20M{x+20} {y-20}v20" stroke="#8a8f9a" stroke-width="2"/><rect x="{x-26}" y="{y-50}" width="20" height="22" fill="#cfe6f5" opacity=".7"/><rect x="{x+34}" y="{y-80}" width="16" height="16" rx="8" fill="#3d7ea6"/><path d="M{x+42} {y-64}v64" stroke="#8a8f9a" stroke-width="2"/>')
def paintset(x, y=146):
    return (shadow(x, y, 20, .14) + f'<path d="M{x-12} {y}l-2-18h24l-2 18z" fill="#f6f2ec"/><ellipse cx="{x}" cy="{y-18}" rx="12" ry="2.6" fill="#f2a07a"/><path d="M{x-11} {y-10}h22" stroke="#e8833a" stroke-width="3"/>'
            f'<rect x="{x+16}" y="{y-6}" width="22" height="6" rx="3" fill="#f2a07a"/><path d="M{x+27} {y-6}v-18h-6" stroke="#8a8f9a" stroke-width="2" fill="none"/>')
def flames(x, y):
    return f'<path d="M{x-14} {y}q-4-14 6-24q0 10 6 10q-2-14 8-22q2 16 10 20q4 8-2 16z" fill="#f2a03a"/><path d="M{x-6} {y}q-2-8 4-12q0 6 4 6q0-8 6-12q2 10 4 14q1 4-2 4z" fill="#f2d03a"/>'
def ratesboard(x, y):
    return (f'<g filter="{SH}"><rect x="{x}" y="{y}" width="54" height="34" rx="2" fill="#1e2a2a"/></g>'
            + ''.join(f'<text x="{x+5}" y="{y+11+i*9}" font-size="6" fill="#7af0a0" font-weight="900" font-family="sans-serif">{c}</text><text x="{x+49}" y="{y+11+i*9}" font-size="6" text-anchor="end" fill="#f2c832" font-weight="900" font-family="sans-serif">{v}</text>' for i, (c, v) in enumerate((('USD', '35.2'), ('EUR', '38.1'), ('JPY', '0.23')))))
def floorlamp(x, y=146):
    return shadow(x, y, 8, .12) + f'<path d="M{x} {y}v-62M{x-6} {y}h12" stroke="#4a4a52" stroke-width="2"/><path d="M{x-10} {y-62}l4-12h12l4 12z" fill="#f2d890"/><circle cx="{x}" cy="{y-56}" r="18" fill="#fff4c0" opacity=".2"/>'
def mat(x0, w, y=146):
    return f'<path d="M{x0} {y}l6-6h{w}l-6 6z" fill="#d8b878"/>' + ''.join(f'<path d="M{x0+4+i*8} {y-1}l5-5" stroke="#b8985a" stroke-width="1"/>' for i in range(int(w/8)))
def goldchain(x, y=116):
    return f'<path d="M{x-10} {y-2}q10 8 20 0" stroke="#e8c04a" stroke-width="2.2" fill="none"/><circle cx="{x}" cy="{y+2}" r="2.4" fill="#e8c04a"/>'
def bridal(x, y=146):
    return (shadow(x, y, 16, .16) + f'<path d="M{x} {y}v-24M{x-8} {y}h16" stroke="#6a5a4a" stroke-width="2"/><g filter="{SH}"><path d="M{x-8} {y-70}q8-5 16 0l-2 14q8 10 14 32h-40q6-22 14-32z" fill="#fff"/></g>'
            f'<path d="M{x-14} {y-30}q14 6 28 0" stroke="#f2d0dc" stroke-width="1.4" fill="none"/><rect x="{x-2}" y="{y-76}" width="4" height="6" fill="#6a5a4a"/>')
def deskclock(x, y=116):
    return f'<g filter="{SH}"><circle cx="{x}" cy="{y-16}" r="15" fill="#f6efe2" stroke="#a0683a" stroke-width="3"/></g><path d="M{x} {y-16}v-9M{x} {y-16}l6 3" stroke="#2a2a32" stroke-width="1.6" stroke-linecap="round"/><path d="M{x-10} {y}l3-4M{x+10} {y}l-3-4" stroke="#a0683a" stroke-width="3"/>'
def railing(x0, x1, y=146):
    return f'<path d="M{x0} {y-28}H{x1}" stroke="#8a6a4a" stroke-width="3"/>' + ''.join(f'<path d="M{x} {y}v-28" stroke="#a0784a" stroke-width="2.4"/>' for x in range(int(x0), int(x1)+1, 14))
def carlift(x, y=146):
    return (f'<rect x="{x-40}" y="{y-4}" width="80" height="4" fill="#5a5f6a"/><path d="M{x-30} {y}v-30M{x+30} {y}v-30" stroke="#e8c04a" stroke-width="4"/><rect x="{x-38}" y="{y-34}" width="76" height="4" fill="#8a8f9a"/>'
            + usedcar(x, y-34, '#c0392b'))
def bench(x, y=146):
    return shadow(x, y, 26, .14) + f'<rect x="{x-26}" y="{y-20}" width="52" height="4" rx="1" fill="#5a6a5a"/><rect x="{x-26}" y="{y-34}" width="52" height="3" rx="1" fill="#5a6a5a"/><path d="M{x-22} {y}v-34M{x+22} {y}v-34" stroke="#3a4a3a" stroke-width="2.4"/>'
def candles(x, y=116):
    return (f'<path d="M{x-14} {y}h28l-4-6h-20z" fill="#c8a040"/><path d="M{x-6} {y-6}q-6-10 0-18q6 8 0 18zM{x+6} {y-6}q-6-10 0-18q6 8 0 18z" fill="#f2b0c8"/>'
            + ''.join(f'<rect x="{x+dx-1.6}" y="{y-24}" width="3.2" height="18" fill="#f6efe2"/><path d="M{x+dx} {y-24}q-2-4 0-7q2 3 0 7z" fill="#f2a03a"/><circle cx="{x+dx}" cy="{y-27}" r="6" fill="#fff4c0" opacity=".3"/>' for dx in (-22, 22)))
def torebarn(x, y=146, w=90):
    return (shadow(x+w/2, y, w*.5, .15) + f'<rect x="{x}" y="{y-46}" width="{w}" height="46" fill="#c8b8a0"/><path d="M{x-6} {y-46}l{w/2+6} -18 {w/2+6} 18" fill="#a8b0b8"/><path d="M{x+w/2} {y-64}l{w/2+6} 18h-30l-8-8z" fill="#c8b8a0"/>'
            f'<path d="M{x+w/2+4} {y-58}l6 6-4 4 6 4" stroke="#6a5a4a" stroke-width="1.4" fill="none"/><rect x="{x+w/2+28}" y="{y-80}" width="20" height="5" fill="#a8b0b8" transform="rotate(-25 {x+w/2+38} {y-78})"/>'
            f'<rect x="{x+10}" y="{y-30}" width="24" height="30" fill="#7a6a5a"/><rect x="{x+w/2}" y="{y-24}" width="{w/2-6}" height="24" fill="#5a6a7a" opacity=".3"/>')
def pump(x, y=146):
    return (shadow(x, y, 16, .15) + f'<g filter="{SH}"><rect x="{x-14}" y="{y-20}" width="28" height="20" rx="3" fill="#3d7ea6"/></g><circle cx="{x-4}" cy="{y-10}" r="6" fill="#2e5a7a"/><path d="M{x+14} {y-12}h14v-30" stroke="#8a8f9a" stroke-width="3" fill="none"/>' + drips(x+26, y-6, 2))
def balloons(x, y):
    return ''.join(f'<path d="M{x+dx} {y+dy+9}q-2 14 2 28" stroke="#8a8f9a" stroke-width=".8" fill="none"/><ellipse cx="{x+dx}" cy="{y+dy}" rx="7" ry="9" fill="{c}"/><circle cx="{x+dx-2}" cy="{y+dy-3}" r="1.6" fill="#fff" opacity=".6"/>' for dx, dy, c in ((0, 0, '#e85a8a'), (12, 6, '#f2c832'), (-10, 8, '#3d7ea6')))
def safe(x, y=146):
    return (shadow(x, y, 20, .16) + f'<g filter="{SH}"><rect x="{x-20}" y="{y-40}" width="40" height="40" rx="3" fill="#5a5f6a"/></g><rect x="{x-16}" y="{y-36}" width="32" height="32" rx="2" fill="#2a2a30"/>'
            f'<rect x="{x-14}" y="{y-20}" width="28" height="14" fill="#7ac08a"/><rect x="{x-12}" y="{y-30}" width="24" height="8" fill="#8ad09a"/><path d="M{x+20} {y-38}l14 6v28l-14 4" fill="#7a7f8a"/><circle cx="{x+27}" cy="{y-20}" r="3" fill="#c8ccd4"/>')
def spray(x, y):
    return f'<path d="M{x} {y}h10" stroke="#8a8f9a" stroke-width="4"/><path d="M{x+10} {y}q14-10 26 6M{x+10} {y+2}q16-2 22 14M{x+10} {y-2}q10-16 22-8" stroke="#7ab8e0" stroke-width="2" fill="none"/>' + drips(x+26, y+16, 3)
def bubbletext(x, y, t, c='#3d7ea6'):
    return label(x, y, t, bg=c, fg='#fff', fs=6)
def cakebox(x, y=112):
    return f'<g filter="{SH}"><rect x="{x-12}" y="{y-16}" width="24" height="16" rx="1.5" fill="#fff"/></g><path d="M{x} {y-16}v16M{x-12} {y-8}h24" stroke="#e85a8a" stroke-width="2"/><path d="M{x} {y-16}q-6-6-8 0q2 3 8 0q6 3 8 0q-2-6-8 0" fill="#e85a8a"/>'
def podium(x, y=146):
    return (shadow(x, y, 20, .15) + f'<g filter="{SH}"><path d="M{x-18} {y}l3-36h30l3 36z" fill="#8a5a3a"/></g><rect x="{x-22}" y="{y-40}" width="44" height="6" rx="1.5" fill="#6a4426"/>'
            f'<g transform="rotate(-30 {x+6} {y-48})"><rect x="{x}" y="{y-52}" width="14" height="7" rx="2" fill="#5a3a24"/><rect x="{x+6}" y="{y-46}" width="2.4" height="12" fill="#5a3a24"/></g>')
def trophy(x, y=116):
    return f'<path d="M{x-8} {y-24}h16v6q0 10-8 10t-8-10z" fill="#e8c04a"/><path d="M{x-8} {y-20}q-6 0-5 5q1 4 6 3M{x+8} {y-20}q6 0 5 5q-1 4-6 3" stroke="#e8c04a" stroke-width="1.6" fill="none"/><rect x="{x-2}" y="{y-8}" width="4" height="4" fill="#c8a03a"/><rect x="{x-7}" y="{y-4}" width="14" height="4" rx="1" fill="#6a4426"/>'
def curtains(x0, x1, y=60):
    return f'<path d="M{x0} {y}h22q-6 40 4 86h-26z" fill="#a0302a"/><path d="M{x1} {y}h-22q6 40-4 86h26z" fill="#a0302a"/><path d="M{x0} {y}H{x1}" stroke="#e8c04a" stroke-width="3"/>'
def rattan(x, y=146):
    return shadow(x, y, 14, .14) + f'<path d="M{x-12} {y}l2-16h20l2 16M{x-10} {y-16}q-2-20 10-24q12 4 10 24" stroke="#b8844a" stroke-width="2.4" fill="#e8c890" fill-opacity=".5"/>' + ''.join(f'<path d="M{x-8+i*4} {y-34}v18" stroke="#c8945a" stroke-width=".8"/>' for i in range(5))
def slope(x0, x1, y=146):
    return f'<path d="M{x0} {y-50}q{(x1-x0)*.5} 10 {x1-x0} 50H{x0}z" fill="#7aa85a"/><path d="M{x0+10} {y-44}q{(x1-x0)*.4} 12 {(x1-x0)*.8} 40" stroke="#7ab8e0" stroke-width="3" fill="none" stroke-dasharray="6 4"/>'
def watermark(x0, x1, y=120):
    return f'<path d="M{x0} {y}H{x1}" stroke="#8a7a5a" stroke-width="3" opacity=".35"/><rect x="{x0}" y="{y}" width="{x1-x0}" height="{146-y}" fill="#8a7a5a" opacity=".08"/>'
def hangplants(x0, n=2, y=70):
    return ''.join(f'<path d="M{x0+i*40} 40v{y-40}" stroke="#8a8f9a"/><path d="M{x0+i*40-8} {y}h16l-3 8h-10z" fill="#c8744a"/><path d="M{x0+i*40-6} {y+6}q-4 10-2 16M{x0+i*40+5} {y+6}q4 8 2 14" stroke="#5aa06a" stroke-width="2.4" fill="none"/>' for i in range(n))
def cactus(x, y=116):
    return f'<path d="M{x-6} {y}l-1-8h14l-1 8z" fill="#c8744a"/><path d="M{x} {y-8}v-14q0-4 3-4t3 4v14" fill="#5a9e6f"/><path d="M{x+3} {y-14}h-6v-4" stroke="#5a9e6f" stroke-width="3" fill="none"/>'
def pipecut(x0, x1, y=150):
    return f'<rect x="{x0}" y="{y-4}" width="{x1-x0}" height="8" rx="4" fill="#8a9aa8"/><path d="M{x0} {y}H{x1}" stroke="#cfe6f5" stroke-width="2" stroke-dasharray="4 3"/>'
def tvstand(x, y=146):
    return shadow(x, y, 24, .14) + f'<rect x="{x-24}" y="{y-16}" width="48" height="16" rx="2" fill="#8a6a4a"/><g filter="{SH}"><rect x="{x-22}" y="{y-46}" width="44" height="28" rx="2" fill="#2a2a32"/></g><rect x="{x-19}" y="{y-43}" width="38" height="22" fill="#3d5a7a"/><path d="M{x} {y-18}v2" stroke="#2a2a32" stroke-width="3"/>'
def sofa(x, y=146, c='#c88aa0', w=70):
    return (shadow(x, y, w*.5, .16) + f'<g filter="{SH}"><rect x="{x-w/2+6:.0f}" y="{y-36}" width="{w-12}" height="22" rx="6" fill="{c}"/></g><rect x="{x-w/2:.0f}" y="{y-22}" width="{w}" height="14" rx="5" fill="{c}"/>'
            f'<rect x="{x-w/2-2:.0f}" y="{y-28}" width="10" height="20" rx="4" fill="{c}"/><rect x="{x+w/2-8:.0f}" y="{y-28}" width="10" height="20" rx="4" fill="{c}"/><path d="M{x-w/2+6:.0f} {y-8}v8M{x+w/2-6:.0f} {y-8}v8" stroke="#5a3a2a" stroke-width="2.4"/>')
def tractor_old(x, y=146):
    return (shadow(x, y, 22, .16) + f'<circle cx="{x-12}" cy="{y-11}" r="11" fill="#2a2a30"/><circle cx="{x-12}" cy="{y-11}" r="4" fill="#8a8f9a"/><circle cx="{x+14}" cy="{y-6}" r="6" fill="#2a2a30"/>'
            f'<g filter="{SH}"><path d="M{x-4} {y-12}v-14h22v14z" fill="#d9363e"/></g><path d="M{x-16} {y-24}v-16h12v16" stroke="#3a3a42" stroke-width="2" fill="#cfe6f5" fill-opacity=".5"/><path d="M{x+14} {y-26}v-8" stroke="#3a3a42" stroke-width="2.4"/>')
def ypost(x, y=146):
    return shadow(x, y, 6, .15) + f'<rect x="{x-4}" y="{y-34}" width="8" height="34" rx="2" fill="#f2c832"/>' + ''.join(f'<rect x="{x-4}" y="{y-30+i*10}" width="8" height="4" fill="#2a2a30"/>' for i in range(3))
def crane(x, y=146):
    return (f'<path d="M{x} {y}V{y-110}M{x+6} {y}V{y-110}" stroke="#e8b830" stroke-width="2.4"/>' + ''.join(f'<path d="M{x} {y-i*12}l6 -12M{x+6} {y-i*12}l-6 -12" stroke="#e8b830" stroke-width="1"/>' for i in range(9))
            + f'<path d="M{x-30} {y-110}H{x+70}" stroke="#e8b830" stroke-width="4"/><path d="M{x+56} {y-110}v30" stroke="#5a5f6a"/><rect x="{x+50}" y="{y-80}" width="12" height="8" fill="#8a8f9a"/><rect x="{x-30}" y="{y-116}" width="14" height="10" fill="#5a5f6a"/>')
def water(x0, x1, y=128):
    return f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="{150-y}" fill="#7a9ab8" opacity=".75"/><path d="M{x0} {y}q10-3 20 0t20 0t20 0t20 0t20 0t20 0t20 0t20 0" stroke="#cfe6f5" stroke-width="1.6" fill="none"/>'
def mural(x, y, w=60, h=40):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#f2e8d0"/><path d="M{x+4} {y+h-6}q12-20 24-6t28-10" stroke="#3d7ea6" stroke-width="3" fill="none"/><circle cx="{x+18}" cy="{y+12}" r="6" fill="#f2c832"/><path d="M{x+w*.5} {y}l{w*.5} 0v{h}h-{w*.3}q-8-20-{w*.2}-{h}z" fill="#3a3a40" opacity=".8"/>'
import vehicles as V
def van(x, y=146, c='#f2f0ea'): return V.van(x, y, c).replace("'+k+'", K)
def scooter_r(x, y=146): return V.scooter(x, y, '#3d7ea6').replace("'+k+'", K)
def motorbike(x, y=146): return V.scooter(x, y, '#e8833a').replace("'+k+'", K)
def tractor(x, y=146): return V.tractor(x, y).replace("'+k+'", K)
def usedcar(x, y=146, c='#4a8ac8'): return V.sedan(x, y, c).replace("'+k+'", K)
def pickup(x, y=146): return V.pickup(x, y).replace("'+k+'", K)
def tarptruck(x, y=146):
    return V.pickup(x, y, '#8a9aa8').replace("'+k+'", K) + f'<path d="M{x-44} {y-27}q22-14 46 0v6h-46z" fill="#5a7a5a"/><path d="M{x-36} {y-34}q4 6 2 12M{x-16} {y-37}q3 7 0 14" stroke="#4a6a4a" stroke-width="1.4" fill="none"/>'
def scooterdown(x, y=146):
    return f'<g transform="rotate(-70 {x} {y-3})">' + V.scooter(x, y, '#c0392b').replace("'+k+'", K) + '</g>'
def gradcap(x, y=116):
    return f'<path d="M{x-12} {y-14}l12-5 12 5-12 5z" fill="#2a2a32"/><path d="M{x-7} {y-11}v5q7 4 14 0v-5" fill="#2a2a32"/><path d="M{x+10} {y-13}v8" stroke="#e8c04a" stroke-width="1.2"/><circle cx="{x+10}" cy="{y-4}" r="1.6" fill="#e8c04a"/>'
def camera(x, y=116):
    return f'<g filter="{SH}"><rect x="{x-13}" y="{y-14}" width="26" height="14" rx="2.4" fill="#2a2a30"/></g><rect x="{x-6}" y="{y-17}" width="9" height="4" rx="1" fill="#2a2a30"/><circle cx="{x+1}" cy="{y-7}" r="5" fill="#5a6a7a" stroke="#a8b0b8" stroke-width="1.4"/><circle cx="{x+2.4}" cy="{y-8.4}" r="1.2" fill="#fff" opacity=".7"/>'
def pit(x, y=146, w=60):
    return f'<path d="M{x-w/2:.0f} {y}q{w/2:.0f} 18 {w} 0z" fill="#7a4a2a"/><path d="M{x-w/2-10:.0f} {y}q8-8 16-2M{x+w/2-6:.0f} {y-2}q8-6 16 2" fill="#a0683a"/><path d="M{x-8} {y+4}q-2-10 8-12q10 2 8 12z" fill="#c8744a"/><path d="M{x-6} {y-6}h12" stroke="#a8582e" stroke-width="2"/>' + ''.join(f'<circle cx="{x-3+i*3}" cy="{y-8-(i%2)}" r="1.6" fill="#e8c04a"/>' for i in range(3))
def shovel(x, y=146):
    return f'<path d="M{x} {y}l10-40" stroke="#a0683a" stroke-width="3"/><path d="M{x-5} {y+2}q-2-9 6-12l4 2q2 8-6 12z" fill="#8a8f9a"/>'
def treadmills(x, y=146, n=2):
    return ''.join(shadow(x+i*44, y, 20, .14) + f'<path d="M{x+i*44-20} {y-4}h34l6-4" stroke="#3a3a42" stroke-width="5" stroke-linecap="round"/><path d="M{x+i*44+14} {y-6}l6-34h6" stroke="#5a5f6a" stroke-width="3" fill="none"/><rect x="{x+i*44+18}" y="{y-46}" width="12" height="8" rx="1.5" fill="#2a3a4a"/>' for i in range(n))
def exitsign(x, y):
    return f'<g filter="{SH}"><rect x="{x}" y="{y}" width="26" height="12" rx="2" fill="#2e8a4a"/></g><text x="{x+13}" y="{y+9}" font-size="7" text-anchor="middle" fill="#fff" font-weight="900" font-family="sans-serif">EXIT</text>'
def roomdoors(x0, n=3, y=146):
    return ''.join(f'<g filter="{SH}"><rect x="{x0+i*44}" y="{y-66}" width="28" height="66" rx="1.5" fill="#8a5a3a"/></g><circle cx="{x0+i*44+22}" cy="{y-32}" r="1.6" fill="#e8c04a"/><rect x="{x0+i*44+7}" y="{y-60}" width="14" height="7" rx="1" fill="#e8dcc0"/><text x="{x0+i*44+14}" y="{y-54.6}" font-size="5" text-anchor="middle" fill="#2a2a32" font-weight="900" font-family="sans-serif">{301+i}</text>' for i in range(n))
def tamarind(x, y=146):
    return tree(x, y, '#5a8a3a') + f'<circle cx="{x+20}" cy="{y-56}" r="14" fill="#5a8a3a"/><circle cx="{x-20}" cy="{y-58}" r="12" fill="#5a8a3a"/>' + ''.join(f'<path d="M{x-14+i*8} {y-44}q2 5 0 8" stroke="#8a5a2a" stroke-width="2" fill="none"/>' for i in range(4))
def framehouse(x, y=146, w=80):
    return (shadow(x+w/2, y, w*.5, .14) + f'<rect x="{x}" y="{y-36}" width="{w}" height="36" fill="#c8ccd4"/><rect x="{x+6}" y="{y-30}" width="16" height="12" fill="#5a6a7a" opacity=".4"/><rect x="{x+w-22}" y="{y-30}" width="16" height="12" fill="#5a6a7a" opacity=".4"/>'
            f'<path d="M{x} {y-36}v-30M{x+w/2} {y-36}v-30M{x+w} {y-36}v-30M{x} {y-66}h{w}" stroke="#a87a4a" stroke-width="3"/><path d="M{x} {y-50}h{w}" stroke="#a87a4a" stroke-width="2"/><rect x="{x+w*.6:.0f}" y="{y-66}" width="{w*.4:.0f}" height="16" fill="#e8833a" opacity=".35" stroke="#c0392b" stroke-dasharray="3 2"/>')
def stationery(x, y=146):
    return box(x, y, 36, 24, '#d8b080', '#c8a070') + f'<path d="M{x+6} {y-24}l2-10M{x+12} {y-24}l1-12M{x+18} {y-24}l-1-9" stroke-width="2.4" stroke="#e8833a"/><path d="M{x+12} {y-24}l1-12" stroke="#3d7ea6" stroke-width="2.4"/><rect x="{x+22}" y="{y-34}" width="10" height="10" fill="#fff"/>'
def dowry(x, y=116):
    return f'<path d="M{x-16} {y}h32l-6-6h-20z" fill="#c8a040"/><path d="M{x-10} {y-6}h20" stroke="#a88030"/>' + ''.join(f'<rect x="{x-11+i*2}" y="{y-10-i*3}" width="20" height="4" rx=".6" fill="{("#e85a8a","#7ac08a","#e85a8a")[i]}"/>' for i in range(3)) + f'<circle cx="{x}" cy="{y-22}" r="3" fill="none" stroke="#e8c04a" stroke-width="1.4"/>'
def pool(x0, x1, y=146):
    return f'<path d="M{x0} {y}l8-12h{x1-x0-16}l8 12z" fill="#5ab8e0"/><path d="M{x0+14} {y-6}q10-3 20 0t20 0t20 0" stroke="#fff" stroke-width="1.4" fill="none" opacity=".7"/><path d="M{x1-14} {y-12}v-14h6M{x1-8} {y-12}v-14" stroke="#c8ccd4" stroke-width="1.6" fill="none"/>'
def lounger(x, y=146):
    return f'<path d="M{x-16} {y-8}h22l8-10" stroke="#e8e0d0" stroke-width="4" stroke-linecap="round" fill="none"/><path d="M{x-14} {y-8}v8M{x+4} {y-8}v8" stroke="#8a8f9a" stroke-width="2"/>'
def stove(x, y=146):
    return shadow(x, y, 24, .14) + f'<rect x="{x-24}" y="{y-28}" width="48" height="28" rx="2" fill="#8a8f9a"/><rect x="{x-20}" y="{y-20}" width="40" height="14" rx="1.5" fill="#5a5f6a"/><rect x="{x-26}" y="{y-32}" width="52" height="5" rx="1.5" fill="#c8ccd4"/>' + pot(x-10, y-32, '#c0392b') + pot(x+12, y-32)
def familytree(x, y):
    return (f'<g filter="{SH}"><rect x="{x}" y="{y}" width="56" height="40" rx="2" fill="#fffdf6"/></g><path d="M{x+28} {y+10}v8M{x+14} {y+18}h28M{x+14} {y+18}v6M{x+42} {y+18}v6M{x+14} {y+28}v4" stroke="#8a7a6a" stroke-width="1.2"/>'
            f'<circle cx="{x+28}" cy="{y+8}" r="3.4" fill="#c8a040"/><circle cx="{x+14}" cy="{y+26}" r="3.4" fill="#c0392b"/><path d="M{x+10} {y+22}l8 8M{x+18} {y+22}l-8 8" stroke="#c0392b" stroke-width="1.2"/><circle cx="{x+42}" cy="{y+26}" r="3.4" fill="#3d7ea6"/><circle cx="{x+14}" cy="{y+34}" r="3.4" fill="#3a9a5a"/>')
def vegcrates(x, y=146):
    return crate(x, y, w=34, h=20) + ''.join(fruit(x+6+i*7, y-22, ('#e8833a', '#4aa86a', '#e8833a', '#4aa86a')[i], 4) for i in range(4)) + crate(x+38, y, w=34, h=20) + ''.join(fruit(x+44+i*7, y-22, '#7ab86a', 4) for i in range(4))
def awningext(x0, x1, y=92):
    return f'<path d="M{x0} {y}h{x1-x0}l-8 10h-{x1-x0-8}z" fill="#8a8f9a"/>' + ''.join(f'<path d="M{x} {y}l-4 10" stroke="#6a6f7a"/>' for x in range(int(x0)+10, int(x1), 12))
def pricescreen(x, y):
    return f'<g filter="{SH}"><rect x="{x}" y="{y}" width="50" height="26" rx="2" fill="#1e2a2a"/></g><text x="{x+25}" y="{y+12}" font-size="7" text-anchor="middle" fill="#7af0a0" font-weight="900" font-family="sans-serif">฿1,250</text><path d="M{x+12} {y+9}h26" stroke="#e85a5a" stroke-width="1.6"/><text x="{x+25}" y="{y+22}" font-size="6.4" text-anchor="middle" fill="#f2c832" font-weight="900" font-family="sans-serif">฿1,520</text>'
def potholes(x0, x1, y=146):
    return f'<path d="M{x0} {y}l20-26h{x1-x0-40}l20 26z" fill="#8a8a90"/>' + ''.join(f'<ellipse cx="{x}" cy="{y-8+(i%2)*4}" rx="9" ry="2.6" fill="#5a7a9a" opacity=".7"/>' for i, x in enumerate(range(int(x0)+30, int(x1)-20, 30)))
def lotterystall(x, y=146):
    return (shadow(x, y, 30, .14) + f'<path d="M{x-32} {y-58}h64l-6-8h-52z" fill="#e85a5a"/><path d="M{x-20} {y-58}h8l-2-8h-6zM{x+4} {y-58}h8l-2-8h-6z" fill="#fff"/>' + teaktable(x, y, 60)
            + ''.join(f'<rect x="{x-24+i*8}" y="{y-40}" width="7" height="10" rx=".6" fill="{("#e8f4ec","#fdf2d8")[i%2]}" stroke="#c8a040" stroke-width=".4"/>' for i in range(6)))
def shirt(x, y, c='#fff', t='ABC'):
    return f'<g filter="{SH}"><path d="M{x-12} {y}l-8 6 4 6 4-3v19h24v-19l4 3 4-6-8-6q-4 4-12 4t-12-4z" fill="{c}"/></g><text x="{x}" y="{y+18}" font-size="5.6" text-anchor="middle" fill="#3d7ea6" font-weight="900" font-family="sans-serif">{t}</text>'
def condocut(x, y=146):
    s_ = shadow(x+40, y, 44, .14) + f'<rect x="{x}" y="{y-80}" width="80" height="80" fill="#e8e0f0"/>'
    for r in range(3):
        for c in range(2):
            xx, yy = x+6+c*38, y-74+r*26
            hl = (r == 1 and c == 0)
            s_ += f'<rect x="{xx}" y="{yy}" width="32" height="20" fill="{"#f2c832" if hl else "#cfe6f5"}" opacity="{1 if hl else .8}"/>'
    return s_ + f'<path d="M{x} {y}V{y-80}h80V{y}" stroke="#8a7aa8" stroke-width="2" fill="none"/>'
def fridgewasher(x, y=146):
    return fridge(x, y, False) + washers(x+22, 1, y) + label(x+16, y-80, 'ผ่อน 0%', bg='#e85a5a', fg='#fff', fs=5.6)
def mural2(x, y=146, w=96, h=70):
    return f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="#e8dcc8"/><path d="M{x+8} {y-14}q16-34 34-10t40-18" stroke="#3d7ea6" stroke-width="5" fill="none"/><circle cx="{x+26}" cy="{y-48}" r="9" fill="#f2a03a"/><path d="M{x+56} {y-58}l10 14h-20z" fill="#5a9e6f"/><path d="M{x+64} {y-34}q6-10 14 0" stroke="#e85a8a" stroke-width="4" fill="none"/>'
def emptystage(x, y=146):
    return stage(x-60, 120) + mic(x-20, 136) + f'<path d="M{x+20} 136l-6-60h18l-6 60" fill="#f2d0dc" opacity=".6"/>' + ''.join(f'<circle cx="{x-50+i*20}" cy="76" r="5" fill="#f2b0c8"/>' for i in range(6))
def durian(x, y=146):
    return tree(x, y, '#3a7a3a') + ''.join(f'<ellipse cx="{x+dx}" cy="{y+dy}" rx="3.6" ry="4.4" fill="#9ab84a"/>' for dx, dy in ((-8, -40), (6, -44), (12, -38)))
def irongate(x, y=146):
    return f'<rect x="{x}" y="{y-70}" width="40" height="70" fill="#5a5f6a"/>' + ''.join(f'<path d="M{x+5+i*6} {y-66}v62" stroke="#3a3a42" stroke-width="2"/>' for i in range(6)) + chain(x+6, y-34) + padlock(x+18, y-24)
def conveyor(x, y=146):
    return shadow(x+40, y, 42, .14) + f'<rect x="{x}" y="{y-26}" width="80" height="8" rx="4" fill="#3a3a42"/><path d="M{x+6} {y-18}v18M{x+74} {y-18}v18" stroke="#5a5f6a" stroke-width="4"/>' + ''.join(f'<rect x="{x+6+i*24}" y="{y-40}" width="16" height="14" fill="#d8a86a"/>' for i in range(3)) + f'<circle cx="{x+82}" cy="{y-50}" r="4" fill="#e85a3a"/><path d="M{x+82} {y-46}v20" stroke="#5a5f6a" stroke-width="2"/>'
def thaimap(x, y):
    return f'<g filter="{SH}"><rect x="{x}" y="{y}" width="44" height="52" rx="2" fill="#fffdf6"/></g><path d="M{x+16} {y+6}q10-2 14 6q4 6 0 12q-2 6 4 10l-4 4q-6-4-8 2l-2 10q-4-8-6-14q-4-6-2-12q-2-10 4-18z" fill="#8ac46a"/><circle cx="{x+22}" cy="{y+30}" r="14" fill="none" stroke="#c0392b" stroke-width="1.4"/><path d="M{x+12} {y+20}l20 20" stroke="#c0392b" stroke-width="1.4"/>'
def ladder(x, y=146, h=60):
    return shadow(x+6, y, 12, .14) + f'<path d="M{x} {y}l8-{h}M{x+16} {y}l8-{h}" stroke="#c8a060" stroke-width="2.6"/>' + ''.join(f'<path d="M{x+1.4*i/1.1+i*0.9:.1f} {y-8-i*10}h16" stroke="#c8a060" stroke-width="2"/>' for i in range(5))
def workbench(x, y=146, w=46):
    return shadow(x, y, w*.5, .15) + f'<g filter="{SH}"><rect x="{x-w/2:.0f}" y="{y-30}" width="{w}" height="6" rx="1" fill="#8a5a32"/></g><rect x="{x-w/2+3:.0f}" y="{y-24}" width="4" height="24" fill="#6a4426"/><rect x="{x+w/2-7:.0f}" y="{y-24}" width="4" height="24" fill="#6a4426"/><rect x="{x-w/2+3:.0f}" y="{y-12}" width="{w-6}" height="3" fill="#6a4426"/>'
def shirtrack(x, y=146, cs=('#f6f2ec', '#fff', '#e8eef6')):
    s_ = shadow(x, y, 30, .14) + f'<path d="M{x-30} {y}v-68h60v68M{x-36} {y}h12M{x+24} {y}h12" stroke="#8a8f9a" stroke-width="2.4" fill="none"/>'
    for i, c in enumerate(cs):
        xx = x-18+i*18
        s_ += f'<path d="M{xx} {y-68}v3l-6 4h12l-6-4" stroke="#5a5f6a" stroke-width="1" fill="none"/><g filter="{SH}"><path d="M{xx-7} {y-61}l-5 4 3 4 2-2v16h14v-16l2 2 3-4-5-4q-2 3-7 3t-7-3z" fill="{c}"/></g><text x="{xx}" y="{y-48}" font-size="4.2" text-anchor="middle" fill="#3d7ea6" font-weight="900" font-family="sans-serif">ABC</text>'
    return s_
def heatpress(x, y=116):
    return f'<g filter="{SH}"><rect x="{x-16}" y="{y-6}" width="32" height="6" rx="1" fill="#5a5f6a"/></g><rect x="{x-14}" y="{y-20}" width="28" height="6" rx="1.5" fill="#8a8f9a"/><path d="M{x+12} {y-14}v8M{x+12} {y-20}l8-8" stroke="#3a3a42" stroke-width="2.4"/><rect x="{x-12}" y="{y-10}" width="18" height="4" fill="#fff"/>'
def elevator(x, y=146):
    return (f'<rect x="{x-24}" y="{y-74}" width="48" height="74" fill="#c8ccd4"/><g filter="{SH}"><rect x="{x-20}" y="{y-66}" width="40" height="66" fill="#a8b0ba"/></g><path d="M{x} {y-66}v66" stroke="#8a929c" stroke-width="1.4"/>'
            f'<rect x="{x+26}" y="{y-46}" width="8" height="14" rx="2" fill="#5a5f6a"/><path d="M{x+30} {y-43}l-2 3h4z" fill="#f2c832"/><rect x="{x-14}" y="{y-80}" width="28" height="6" rx="1" fill="#2a2a32"/><text x="{x}" y="{y-75.4}" font-size="4.4" text-anchor="middle" fill="#f2c832" font-weight="900" font-family="sans-serif">ส่วนกลาง</text>')
def flowerarch(x, y=146, w=70):
    s_ = f'<path d="M{x-w/2:.0f} {y}v-50q0-26 {w/2:.0f}-26t{w/2:.0f} 26v50" stroke="#e8dcc8" stroke-width="4" fill="none"/>'
    for i in range(11):
        import math
        a = math.pi*(i/10); fx = x-math.cos(a)*w/2; fy = y-50-math.sin(a)*26
        s_ += f'<circle cx="{fx:.1f}" cy="{fy:.1f}" r="5" fill="{("#f2b0c8","#fff","#f6d0dc")[i%3]}"/>'
    return s_
def whitechairs(x0, n=4, y=146):
    return ''.join(f'<path d="M{x0+i*20} {y}v-14h12v14M{x0+i*20} {y-8}h12M{x0+i*20} {y-14}v-10h12v10" stroke="#f2ece4" stroke-width="2" fill="none"/><path d="M{x0+i*20} {y-14}v-10h12v10" stroke="#c8b8a8" stroke-width=".8" fill="none"/>' for i in range(n))
def fallenbag(x, y=146):
    return f'<g transform="rotate(-18 {x} {y-6})"><g filter="{SH}"><rect x="{x-11}" y="{y-14}" width="22" height="14" rx="3" fill="#a0502a"/></g><path d="M{x-6} {y-14}q6-10 12 0" stroke="#7a3a1a" stroke-width="2" fill="none"/></g>' + ''.join(f'<path d="M{x+14+i*6} {y-2}l3-2" stroke="#fff" stroke-width="1.6" opacity=".7"/>' for i in range(3))
def gate(x, y=146):
    return (shadow(x, y, 30, .14) + f'<rect x="{x-34}" y="{y-60}" width="8" height="60" fill="#5a5f6a"/><rect x="{x+26}" y="{y-60}" width="8" height="60" fill="#5a5f6a"/><rect x="{x-38}" y="{y-70}" width="76" height="12" rx="2" fill="#2a2a48"/>'
            f'<text x="{x}" y="{y-61.6}" font-size="6.4" text-anchor="middle" fill="#f2c832" font-weight="900" font-family="sans-serif">CONCERT</text>'
            f'<g filter="{SH}"><rect x="{x-8}" y="{y-34}" width="16" height="34" rx="2" fill="#3a3a48"/></g><rect x="{x-5}" y="{y-30}" width="10" height="7" rx="1" fill="#e85a5a"/><path d="M{x-3} {y-28}l6 4M{x+3} {y-28}l-6 4" stroke="#fff" stroke-width="1.2"/>')
def postbox(x, y=146):
    return shadow(x, y, 10, .15) + f'<rect x="{x-2}" y="{y-24}" width="4" height="24" fill="#5a5a62"/><g filter="{SH}"><path d="M{x-11} {y-24}v-22a11 11 0 0 1 22 0v22z" fill="#d9363e"/></g><rect x="{x-7}" y="{y-40}" width="14" height="3" rx="1.5" fill="#2a2a32"/>'
def cafefront(x, y=146, w=96):
    return (f'<rect x="{x}" y="{y-60}" width="{w}" height="60" fill="#e8d8c0"/>' + awning(x-4, x+w+4, y-66, '#8a5a3a', '#f6ead8')
            + f'<rect x="{x+8}" y="{y-44}" width="{w*.45:.0f}" height="30" fill="#cfe6f5" stroke="#fff" stroke-width="2"/><rect x="{x+w*.62:.0f}" y="{y-46}" width="22" height="46" fill="#6a4426"/>'
            + ''.join(f'<circle cx="{x+16+i*10}" cy="{y-24}" r="3" fill="#f6efe2"/>' for i in range(3)))
def cleaningcart(x, y=146):
    return shadow(x, y, 16, .14) + f'<rect x="{x-14}" y="{y-26}" width="28" height="20" rx="2" fill="#5ab0a0"/><circle cx="{x-9}" cy="{y-3}" r="3" fill="#3a3a42"/><circle cx="{x+9}" cy="{y-3}" r="3" fill="#3a3a42"/><path d="M{x+14} {y-26}l8-14" stroke="#a87a4a" stroke-width="2.4"/><path d="M{x-8} {y-26}v-8h6v8" fill="#f2c832"/>'
def pipeleak(x0, x1, y=74):
    return f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="8" rx="4" fill="#8a9aa8"/><circle cx="{(x0+x1)/2}" cy="{y+4}" r="5" fill="#6a7a88"/>' + drips((x0+x1)/2-4, y+14, 2) + drips((x0+x1)/2-2, y+30, 2)
def wetfloor(x, y=146):
    return shadow(x, y, 9, .14) + f'<path d="M{x-9} {y}l9-28 9 28z" fill="#f2c832"/><path d="M{x} {y-20}v8" stroke="#2a2a32" stroke-width="2"/><circle cx="{x}" cy="{y-8}" r="1.2" fill="#2a2a32"/>'
def weddingcake(x, y=116):
    return f'<g filter="{SH}"><rect x="{x-16}" y="{y-10}" width="32" height="10" rx="2" fill="#fff"/></g><rect x="{x-11}" y="{y-19}" width="22" height="9" rx="2" fill="#fff"/><rect x="{x-6}" y="{y-27}" width="12" height="8" rx="2" fill="#fff"/><path d="M{x-16} {y-6}h32M{x-11} {y-15}h22" stroke="#f2b0c8" stroke-width="1.4"/><circle cx="{x}" cy="{y-30}" r="3" fill="#f2b0c8"/>'
def plumeria(x, y=146):
    return tree(x, y, '#6a9a4a') + ''.join(f'<circle cx="{x+dx}" cy="{y+dy}" r="3" fill="#fff"/><circle cx="{x+dx}" cy="{y+dy}" r="1.2" fill="#f2c832"/>' for dx, dy in ((-10, -56), (4, -62), (14, -48), (-14, -42), (8, -40)))
def surveytripod(x, y=146):
    return shadow(x, y, 12, .14) + f'<path d="M{x} {y-34}l-10 34M{x} {y-34}l10 34M{x} {y-34}v34" stroke="#c8a040" stroke-width="2"/><rect x="{x-8}" y="{y-44}" width="16" height="10" rx="2" fill="#f2c832"/><circle cx="{x+9}" cy="{y-39}" r="3" fill="#2a2a32"/>'
def redpole(x, y=146):
    return ''.join(f'<rect x="{x-2}" y="{y-60+i*10}" width="4" height="10" fill="{("#d9363e","#fff")[i%2]}"/>' for i in range(6))
def pond(x, y=146, w=110):
    return f'<ellipse cx="{x}" cy="{y-2}" rx="{w/2:.0f}" ry="10" fill="#4aa0c8"/><ellipse cx="{x}" cy="{y-4}" rx="{w/2-8:.0f}" ry="6" fill="#6ab8d8"/>' + ''.join(f'<path d="M{x-30+i*20} {y-4}q4-3 8 0q-4 3-8 0z" fill="#f2833a"/>' for i in range(4))
def wirefence(x0, x1, y=146):
    return f'<path d="M{x0} {y-30}H{x1}M{x0} {y-18}H{x1}" stroke="#8a8f9a" stroke-width="1"/>' + ''.join(f'<path d="M{x} {y}v-34" stroke="#8a6a4a" stroke-width="2.4"/>' for x in range(int(x0), int(x1)+1, 28))
def hedge(x0, x1, y=146):
    return ''.join(f'<circle cx="{x}" cy="{y-24}" r="14" fill="#3a8a3a"/><circle cx="{x+7}" cy="{y-32}" r="10" fill="#4a9a4a"/>' for x in range(int(x0)+10, int(x1), 18)) + f'<rect x="{x0}" y="{y-20}" width="{x1-x0}" height="20" fill="#3a7a3a"/>'
def clothesline(x0, x1, y=96):
    return f'<path d="M{x0} 146v-{146-y}M{x1} 146v-{146-y}" stroke="#8a8f9a" stroke-width="2"/><path d="M{x0} {y}q{(x1-x0)/2} 8 {x1-x0} 0" stroke="#5a5f6a" fill="none"/>' + ''.join(f'<rect x="{x0+12+i*22}" y="{y+3}" width="14" height="16" fill="{c}"/>' for i, c in enumerate(['#f2b0c8', '#9ac8e8', '#f6e8a0']))
def factorywall(x, y=146, w=110):
    return f'<rect x="{x}" y="{y-70}" width="{w}" height="70" fill="#a8aeb8"/><path d="M{x} {y-70}l{w/4:.0f} -12v12l{w/4:.0f} -12v12l{w/4:.0f} -12v12l{w/4:.0f} -12v12" fill="#8a909a"/><rect x="{x+w/2-18:.0f}" y="{y-44}" width="36" height="44" fill="#6a707a"/>'
def carport(x, y=146, w=70):
    return f'<path d="M{x} {y}v-48M{x+w} {y}v-48" stroke="#5a5f6a" stroke-width="3"/><path d="M{x-6} {y-48}h{w+12}l-6-8h-{w}z" fill="#8a9aa8"/>'
def kioskq(x, y=146):
    return shadow(x, y, 9, .14) + f'<g filter="{SH}"><rect x="{x-9}" y="{y-46}" width="18" height="46" rx="3" fill="#3d7ea6"/></g><rect x="{x-6}" y="{y-40}" width="12" height="9" rx="1" fill="#cfe6f5"/><rect x="{x-4}" y="{y-26}" width="8" height="2" fill="#fff"/>'
def crossplate(x, y):
    return f'<g filter="{SH}"><circle cx="{x}" cy="{y}" r="9" fill="#fff"/></g><path d="M{x-2.6} {y-6}h5.2v3.4h3.4v5.2h-3.4v3.4h-5.2v-3.4h-3.4v-5.2h3.4z" fill="#3aa86a"/>'
# ---------- ชิ้นส่วนรุ่นสวย (ทับของ pk) ----------
def _sh(c, k):
    c = c.lstrip('#'); c = ''.join(ch*2 for ch in c) if len(c) == 3 else c
    return '#%02x%02x%02x' % tuple(max(0, min(255, int(int(c[i:i+2], 16)*k))) for i in (0, 2, 4))
def tree(x, y=146, c='#4a9a5a'):
    d, l, ll = _sh(c, .72), _sh(c, 1.15), _sh(c, 1.32)
    return (f'<ellipse cx="{x}" cy="{y}" rx="24" ry="4" fill="#000" opacity=".16"/>'
            f'<path d="M{x-4} {y}q2-20 1-38q-6-6-12-8M{x+4} {y}q-1-22 0-38q6-5 12-6" fill="#8a5a36"/><path d="M{x-4} {y}q2-20 1-40h6q-1 22 1 40z" fill="#8a5a36"/>'
            f'<path d="M{x-1} {y-14}v-14" stroke="#6a4226" stroke-width="1.2" opacity=".6"/>'
            f'<circle cx="{x-14}" cy="{y-44}" r="14" fill="{d}"/><circle cx="{x+14}" cy="{y-46}" r="15" fill="{d}"/><circle cx="{x}" cy="{y-58}" r="18" fill="{c}"/>'
            f'<circle cx="{x-16}" cy="{y-48}" r="11" fill="{c}"/><circle cx="{x+16}" cy="{y-50}" r="12" fill="{c}"/>'
            f'<circle cx="{x-6}" cy="{y-64}" r="10" fill="{l}"/><circle cx="{x+8}" cy="{y-58}" r="7" fill="{l}"/><circle cx="{x-9}" cy="{y-67}" r="4" fill="{ll}" opacity=".8"/>'
            f'<path d="M{x-26} {y-40}q26 10 52 0" stroke="{d}" stroke-width="3" fill="none" opacity=".5"/>')
def plant(x, y=146, s=1.0, pot='#c8744a', leaf='#5aa06a'):
    d, l = _sh(leaf, .75), _sh(leaf, 1.2); pd = _sh(pot, .8)
    lv = ''
    for a, ln, cc in ((-58, 24, d), (58, 24, d), (-28, 30, leaf), (28, 30, leaf), (-8, 34, l), (12, 32, leaf)):
        lv += f'<g transform="rotate({a} 0 -18)"><path d="M0 -18q-5 -{ln*.5:.0f} 0 -{ln}q5 {ln*.5:.0f} 0 {ln}z" fill="{cc}"/><path d="M0 -19v-{ln-4}" stroke="#fff" stroke-opacity=".25" stroke-width=".8"/></g>'
    return (f'<ellipse cx="{x}" cy="{y}" rx="{12*s:.1f}" ry="{2.6*s:.1f}" fill="#000" opacity=".15"/><g transform="translate({x} {y}) scale({s})">{lv}'
            f'<path d="M-10 0l-2.4-15h24.8l-2.4 15z" fill="{pot}"/><path d="M-10 0l-1-6h22l-1 6z" fill="{pd}" opacity=".5"/><rect x="-13.4" y="-19" width="26.8" height="5" rx="1.6" fill="{pd}"/><rect x="-13.4" y="-19" width="26.8" height="1.6" rx=".8" fill="#fff" opacity=".3"/></g>')
def woodhouse(x, y=146, w=78):
    h = 48
    s_ = (f'<ellipse cx="{x}" cy="{y}" rx="{w*.58:.0f}" ry="4" fill="#000" opacity=".16"/>'
          f'<g filter="{SH}"><rect x="{x-w/2:.0f}" y="{y-h}" width="{w}" height="{h}" fill="#d8a878"/></g>'
          + ''.join(f'<path d="M{x-w/2:.0f} {y-h+6+i*7}h{w}" stroke="#b8885a" stroke-width=".9"/>' for i in range(6))
          + f'<rect x="{x-w/2:.0f}" y="{y-h}" width="{w}" height="6" fill="#000" opacity=".1"/>'
          f'<path d="M{x-w/2-10:.0f} {y-h+2}L{x} {y-h-30}L{x+w/2+10:.0f} {y-h+2}z" fill="#b0503a"/><path d="M{x-w/2-10:.0f} {y-h+2}L{x} {y-h-30}L{x} {y-h-24}L{x-w/2-4:.0f} {y-h+2}z" fill="#c8664a"/>'
          f'<path d="M{x-w/2-12:.0f} {y-h+3}L{x} {y-h-32}L{x+w/2+12:.0f} {y-h+3}" stroke="#6a3022" stroke-width="2.4" fill="none" stroke-linejoin="round"/>'
          f'<circle cx="{x}" cy="{y-h-14}" r="5" fill="#f6efe2" stroke="#6a3022" stroke-width="1.4"/>'
          f'<rect x="{x-8}" y="{y-30}" width="16" height="30" rx="1" fill="#7a4a2a"/><rect x="{x-5}" y="{y-27}" width="10" height="10" rx="1" fill="#000" opacity=".12"/><circle cx="{x+5}" cy="{y-14}" r="1.3" fill="#e8c04a"/><rect x="{x-11}" y="{y-2}" width="22" height="3" fill="#a88a6a"/>')
    for wx in (x-w/2+7, x+w/2-23):
        s_ += f'<rect x="{wx:.0f}" y="{y-36}" width="16" height="14" fill="#cfe6f5"/><path d="M{wx+8:.0f} {y-36}v14M{wx:.0f} {y-29}h16" stroke="#fff" stroke-width="1.4"/><rect x="{wx-1:.0f}" y="{y-37}" width="18" height="16" fill="none" stroke="#fff" stroke-width="1.6"/><rect x="{wx-2:.0f}" y="{y-21}" width="20" height="2.4" fill="#a88a6a"/>'
    s_ += f'<circle cx="{x-w/2+6:.0f}" cy="{y-5}" r="6" fill="#4a8a4a"/><circle cx="{x+w/2-6:.0f}" cy="{y-5}" r="6" fill="#4a8a4a"/><circle cx="{x-w/2+3:.0f}" cy="{y-8}" r="2.4" fill="#6aaa5a"/>'
    return s_
def hedge(x0, x1, y=146):
    s_ = f'<ellipse cx="{(x0+x1)/2}" cy="{y}" rx="{(x1-x0)/2+4}" ry="3.6" fill="#000" opacity=".15"/><rect x="{x0}" y="{y-24}" width="{x1-x0}" height="24" rx="6" fill="#3a7a3a"/>'
    for i, x in enumerate(range(int(x0)+8, int(x1)-4, 14)):
        s_ += f'<circle cx="{x}" cy="{y-24}" r="10" fill="{("#3a7a3a","#428a42")[i%2]}"/><circle cx="{x-3}" cy="{y-28}" r="4" fill="#5aa05a" opacity=".8"/>'
    return s_ + f'<path d="M{x0+4} {y-8}H{x1-4}" stroke="#2e6a2e" stroke-width="2" opacity=".5"/>'
def rug2(x, y=150, w=110, c='#c8784a'):
    return f'<ellipse cx="{x}" cy="{y}" rx="{w/2:.0f}" ry="7" fill="{c}"/><ellipse cx="{x}" cy="{y}" rx="{w/2-7:.0f}" ry="4.4" fill="none" stroke="#f6e2c0" stroke-width="1.4" stroke-dasharray="4 3"/>'
def sofa2(x, y=146, c='#5aa08a', w=78):
    d = _sh(c, .78)
    return (f'<ellipse cx="{x}" cy="{y}" rx="{w*.55:.0f}" ry="3.6" fill="#000" opacity=".16"/><g filter="{SH}"><rect x="{x-w/2+6:.0f}" y="{y-40}" width="{w-12}" height="24" rx="8" fill="{d}"/></g>'
            f'<rect x="{x-w/2:.0f}" y="{y-24}" width="{w}" height="16" rx="6" fill="{c}"/><rect x="{x-w/2-3:.0f}" y="{y-30}" width="12" height="22" rx="5" fill="{d}"/><rect x="{x+w/2-9:.0f}" y="{y-30}" width="12" height="22" rx="5" fill="{d}"/>'
            f'<rect x="{x-w/2+10:.0f}" y="{y-36}" width="16" height="13" rx="4" fill="#f2c88a" transform="rotate(-8 {x-w/2+18:.0f} {y-30})"/><rect x="{x+w/2-26:.0f}" y="{y-36}" width="16" height="13" rx="4" fill="#f6e8d8" transform="rotate(8 {x+w/2-18:.0f} {y-30})"/>'
            f'<path d="M{x} {y-24}v12" stroke="{d}" stroke-width="1"/><path d="M{x-w/2+6:.0f} {y-8}v8M{x+w/2-6:.0f} {y-8}v8" stroke="#5a3a24" stroke-width="3" stroke-linecap="round"/>')
def wallframe(x, y, w=34, h=26, art='#9ac8e8'):
    return f'<path d="M{x+w/2} {y-8}l-10 8M{x+w/2} {y-8}l10 8" stroke="#8a6a4a" stroke-width=".8"/><circle cx="{x+w/2}" cy="{y-8}" r="1.4" fill="#8a8f9a"/><g filter="{SH}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1.5" fill="#a0683a"/></g><rect x="{x+3}" y="{y+3}" width="{w-6}" height="{h-6}" fill="{art}"/><path d="M{x+4} {y+h-5}l{w*.3:.0f}-{h*.4:.0f} {w*.2:.0f} {h*.2:.0f} {w*.3:.0f}-{h*.3:.0f}V{y+h-3}H{x+3}z" fill="#5a9e6f"/><circle cx="{x+w-9}" cy="{y+9}" r="3" fill="#f2c832"/>'
def sidetable(x, y=146):
    return f'<ellipse cx="{x}" cy="{y}" rx="12" ry="2.4" fill="#000" opacity=".14"/><rect x="{x-12}" y="{y-24}" width="24" height="4" rx="1.5" fill="#a0683a"/><path d="M{x-8} {y-20}l-2 20M{x+8} {y-20}l2 20" stroke="#7a4a2a" stroke-width="2.4"/>'
def jewelbox(x, y):
    return f'<g filter="{SH}"><rect x="{x-9}" y="{y-8}" width="18" height="8" rx="1.5" fill="#7a2a4a"/></g><path d="M{x-9} {y-8}l2-8h14l2 8z" fill="#9a3a5a"/><path d="M{x-5} {y-6}q5 4 10 0" stroke="#e8c04a" stroke-width="1.4" fill="none"/><circle cx="{x}" cy="{y-3.6}" r="1.4" fill="#cfefff"/>'
def mopbucket(x, y=146):
    return f'<ellipse cx="{x}" cy="{y}" rx="12" ry="2.4" fill="#000" opacity=".15"/><path d="M{x-10} {y}l-2-16h24l-2 16z" fill="#4ab0d8"/><ellipse cx="{x}" cy="{y-16}" rx="12" ry="2.6" fill="#8ad0ea"/><path d="M{x+4} {y-16}l10-40" stroke="#c8945a" stroke-width="2.6"/><path d="M{x-2} {y-14}q6 4 12 0" stroke="#f6f2ec" stroke-width="3"/>'
def banquet(x, y=146):
    return (f'<ellipse cx="{x}" cy="{y}" rx="30" ry="4" fill="#000" opacity=".14"/><path d="M{x-28} {y-30}h56l4 30h-64z" fill="#fff"/><path d="M{x-28} {y-30}h56" stroke="#f2b0c8" stroke-width="3"/><path d="M{x-20} {y-30}q-2 15 0 30M{x} {y-30}v30M{x+20} {y-30}q2 15 0 30" stroke="#f2e6ec" stroke-width="1.2"/>'
            f'<path d="M{x-4} {y-30}v-8h8v8" fill="#f6f2ec" opacity=".8"/><circle cx="{x}" cy="{y-42}" r="5" fill="#f2b0c8"/><circle cx="{x-4}" cy="{y-44}" r="2.6" fill="#fff"/>')
def sashchair(x, y=146):
    return f'<path d="M{x-7} {y}v-18h14v18" stroke="#f6f2ec" stroke-width="2.4" fill="none"/><rect x="{x-8}" y="{y-38}" width="16" height="22" rx="3" fill="#fff"/><path d="M{x-8} {y-28}h16" stroke="#f2a0c0" stroke-width="4"/><path d="M{x} {y-28}l-3 8M{x} {y-28}l3 8" stroke="#f2a0c0" stroke-width="2"/>'
def cakestand(x, y=146):
    return f'<ellipse cx="{x}" cy="{y}" rx="12" ry="2.4" fill="#000" opacity=".14"/><path d="M{x} {y}v-30M{x-10} {y}h20" stroke="#e8c04a" stroke-width="2.4"/><ellipse cx="{x}" cy="{y-30}" rx="16" ry="3" fill="#e8c04a"/>' + weddingcake(x, y-31)
def petals(x0, x1, y=150):
    return ''.join(f'<ellipse cx="{x}" cy="{y+(i%3)}" rx="2.4" ry="1.3" fill="#f2a0c0" transform="rotate({(i*37)%90} {x} {y})"/>' for i, x in enumerate(range(int(x0), int(x1), 9)))
def plumeria2(x, y=146):
    return tree(x, y, '#6a9a4a') + ''.join(f'<g transform="translate({x+dx} {y+dy})">' + ''.join(f'<ellipse cx="0" cy="-2.6" rx="1.8" ry="3" fill="#fff" transform="rotate({a})"/>' for a in (0, 72, 144, 216, 288)) + '<circle r="1.4" fill="#f2c832"/></g>' for dx, dy in ((-14, -48), (6, -66), (16, -52), (-4, -58), (-18, -38), (12, -40)))
def cementbags(x, y=146, n=3):
    s_ = f'<ellipse cx="{x+n*11}" cy="{y}" rx="{n*13}" ry="3" fill="#000" opacity=".15"/>'
    for r in range(2):
        for i in range(n-r):
            xx = x+i*22+r*11; yy = y-r*12
            s_ += f'<rect x="{xx}" y="{yy-12}" width="22" height="12" rx="3.6" fill="{("#d8d0c4","#cfc6b8")[(i+r)%2]}"/><rect x="{xx+4}" y="{yy-9}" width="14" height="5" rx="1" fill="#3d7ea6"/>'
    return s_
def brokencabinet(x, y=146):
    return f'<ellipse cx="{x}" cy="{y}" rx="20" ry="3" fill="#000" opacity=".15"/><g transform="rotate(-10 {x} {y})"><g filter="{SH}"><rect x="{x-16}" y="{y-50}" width="32" height="50" rx="2" fill="#a0683a"/></g><path d="M{x} {y-48}v46M{x-14} {y-24}h28" stroke="#7a4a2a"/><circle cx="{x-3}" cy="{y-30}" r="1.2" fill="#e8c04a"/><circle cx="{x+3}" cy="{y-30}" r="1.2" fill="#e8c04a"/></g>' + watermark(x-30, x+30, y-18)
def atm(x, y=146):
    return (f'<ellipse cx="{x}" cy="{y}" rx="18" ry="3" fill="#000" opacity=".16"/><g filter="{SH}"><rect x="{x-17}" y="{y-66}" width="34" height="66" rx="3" fill="#3a7a8a"/></g><rect x="{x-12}" y="{y-58}" width="24" height="16" rx="1.5" fill="#bfe8f0"/>'
            f'<rect x="{x-11}" y="{y-36}" width="22" height="12" rx="1" fill="#2a3a42"/>' + ''.join(f'<rect x="{x-9+(i%3)*7}" y="{y-34+(i//3)*5}" width="5" height="3" fill="#cfd8dc"/>' for i in range(6))
            + f'<rect x="{x-8}" y="{y-20}" width="16" height="3" rx="1" fill="#1e1e24"/><rect x="{x+2}" y="{y-21.4}" width="8" height="5.6" rx="1" fill="#e85a3a" opacity=".85"/><rect x="{x-14}" y="{y-72}" width="28" height="7" rx="1" fill="#2a2a32"/><text x="{x}" y="{y-66.6}" font-size="5" text-anchor="middle" fill="#7af0a0" font-weight="900" font-family="sans-serif">ATM</text>')
def screen(x, y, w=90, h=46):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#e8eef6"/><rect x="{x+4}" y="{y+4}" width="{w-8}" height="{h-8}" fill="#9ac8e8"/><path d="M{x+6} {y+h-6}l{w*.25:.0f}-{h*.4:.0f} {w*.18:.0f} {h*.2:.0f} {w*.25:.0f}-{h*.35:.0f} {w*.25:.0f} {h*.55:.0f}z" fill="#5a9e6f"/><circle cx="{x+w-18}" cy="{y+12}" r="5" fill="#f2c832"/>'
def cinemaseats(x0, n=5, y=146):
    return ''.join(f'<rect x="{x0+i*20}" y="{y-24}" width="18" height="14" rx="4" fill="#c0392b"/><rect x="{x0+i*20}" y="{y-12}" width="18" height="6" rx="2" fill="#a02a22"/><path d="M{x0+i*20+4} {y-6}v6M{x0+i*20+14} {y-6}v6" stroke="#3a3a42" stroke-width="2"/>' for i in range(n))
def fryer(x, y=146):
    return shadow(x, y, 22, .15) + f'<g filter="{SH}"><rect x="{x-20}" y="{y-40}" width="40" height="40" rx="2" fill="#c8ccd4"/></g><rect x="{x-17}" y="{y-38}" width="34" height="8" fill="#e8a83a"/><path d="M{x-12} {y-40}v-10h10v10M{x+2} {y-40}v-10h10v10" stroke="#5a5f6a" stroke-width="1.6" fill="none"/>' + steam(x-4, y-54) + f'<rect x="{x-16}" y="{y-24}" width="32" height="18" rx="1.5" fill="#8a8f9a"/>'
def gastank(x, y=146):
    return shadow(x, y, 10, .15) + f'<g filter="{SH}"><rect x="{x-9}" y="{y-34}" width="18" height="34" rx="8" fill="#d9363e"/></g><rect x="{x-4}" y="{y-40}" width="8" height="7" rx="1.5" fill="#8a8f9a"/><path d="M{x-9} {y-20}h18" stroke="#fff" stroke-width="1.6" opacity=".7"/>'
def cashdrawer(x, y=116):
    return f'<g filter="{SH}"><rect x="{x-20}" y="{y-12}" width="40" height="12" rx="1.5" fill="#3a3a48"/></g><rect x="{x-16}" y="{y-8}" width="32" height="4" rx="1" fill="#5a5a6a"/>' + padlock(x, y-4)
def fallenstall(x, y=146):
    return f'<g transform="rotate(14 {x+30} {y})">' + teaktable(x, y, 60) + '</g>' + ''.join(fruit(x-20+i*11, y-3-(i%2)*2, ('#e8833a', '#f2c832', '#e85a5a', '#7ab86a')[i % 4], 4.4) for i in range(6))
def ringlight(x, y=146):
    return shadow(x, y, 9, .14) + f'<path d="M{x} {y}v-56M{x-8} {y}l8-14 8 14" stroke="#4a4a52" stroke-width="2" fill="none"/><circle cx="{x}" cy="{y-66}" r="12" fill="none" stroke="#fff6dc" stroke-width="4"/><circle cx="{x}" cy="{y-66}" r="16" fill="#fff6dc" opacity=".25"/><rect x="{x-4}" y="{y-72}" width="8" height="13" rx="1.5" fill="#2a2a32"/>'
def mountains(x0, x1, y=120):
    return f'<path d="M{x0} {y}l{(x1-x0)*.25:.0f}-36 {(x1-x0)*.2:.0f} 22 {(x1-x0)*.2:.0f}-30 {(x1-x0)*.35:.0f} 44z" fill="#8ab8a0" opacity=".7"/>'
def hospital(x, y=146, w=96):
    return (shadow(x+w/2, y, w*.5, .14) + f'<g filter="{SH}"><rect x="{x}" y="{y-60}" width="{w}" height="60" fill="#f6f8fa"/></g><rect x="{x}" y="{y-60}" width="{w}" height="6" fill="#3aa86a"/>'
            + ''.join(f'<rect x="{x+8+i*22}" y="{y-46}" width="14" height="12" fill="#cfe6f5"/>' for i in range(4)) + f'<rect x="{x+w/2-11:.0f}" y="{y-26}" width="22" height="26" fill="#9ad0e8"/>'
            + crossplate(x+w/2, y-70))
def planewin(x, y, w=90, h=44):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#f6c89a"/><path d="M{x} {y+h*.6:.0f}h{w}" stroke="#fff" stroke-opacity=".5"/><g transform="translate({x+w*.55:.0f} {y+h*.35:.0f}) rotate(-12)"><path d="M-18 0h30q6 0 6 2t-6 2h-30z" fill="#fff"/><path d="M-4 0l-8-10h5l10 10zM-4 4l-6 8h5l8-8z" fill="#e8eef6"/></g><path d="M{x} {y}h{w}v{h}h-{w}z M{x+w/3:.0f} {y}v{h}M{x+2*w/3:.0f} {y}v{h}" stroke="#5a5f6a" stroke-width="2.4" fill="none"/>'
def roomwall(x, y, w, h, c='#c8b8a0'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>'
R = (92, 264)   # คนซ้าย น้องม้วนขวา
# ---------- สูตรแต่ละฉาก: (slug, scene, zone(x0,x1), parts) ----------
L = (98, 288)   # น้องม้วนซ้าย คนขวา
# ---- โต๊ะ/หน้าปัดหลายแบบ (ผู้ใช้ว่าจำเจ: โต๊ะไม้ + หน้าปัดกลมซ้ำทุกฉาก) · สุ่มตามฉาก, สูงเท่าเดิม (ผิวโต๊ะ y-30) ----
_teak0 = teaktable
def teaktable(x, y=146, w=60, c='#b8783e'):
    if __import__('os').environ.get('TBOLD') or not CUR[0]:
        return _teak0(x, y, w, c)
    v = _spick(6, 'tb')
    h = w / 2
    if v == 1:   # โต๊ะขาวขาเหล็ก + ลิ้นชัก
        return (shadow(x, y, h, .14) + f'<g filter="{SH}"><rect x="{x-h}" y="{y-30}" width="{w}" height="5" rx="1" fill="#f8f8f4"/></g><rect x="{x-h}" y="{y-25}" width="{w}" height="1.4" fill="#d8dcd6"/>'
                f'<path d="M{x-h+4} {y-25}v25M{x+h-4} {y-25}v25" stroke="#8a94a0" stroke-width="2.2"/><rect x="{x+h-24}" y="{y-24}" width="18" height="14" rx="1" fill="#eceee8" stroke="#d0d4ce" stroke-width=".6"/><path d="M{x+h-18} {y-17}h6" stroke="#8a94a0" stroke-width="1.2"/>')
    if v == 2:   # โต๊ะกระจกขาโครเมียม
        return (shadow(x, y, h, .12) + f'<rect x="{x-h}" y="{y-30}" width="{w}" height="4" rx="1" fill="#bfe0ee" opacity=".85"/><path d="M{x-h+3} {y-29}h{w*.4:.0f}" stroke="#fff" stroke-width="1"/>'
                f'<path d="M{x-h+6} {y-26}L{x+h-6} {y}M{x+h-6} {y-26}L{x-h+6} {y}" stroke="#a8b0ba" stroke-width="2"/>')
    if v == 3:   # โต๊ะกลมคาเฟ่
        return (shadow(x, y, h * .7, .14) + f'<g filter="{SH}"><ellipse cx="{x}" cy="{y-28}" rx="{h}" ry="4.6" fill="#f2e6d0"/></g><ellipse cx="{x}" cy="{y-29}" rx="{h-3}" ry="3" fill="#fbf4e6"/>'
                f'<path d="M{x} {y-24}v22" stroke="#3a3f4a" stroke-width="3"/><path d="M{x-12} {y}h24" stroke="#3a3f4a" stroke-width="3" stroke-linecap="round"/>')
    if v == 4:   # โต๊ะทำงานไม้เข้มทึบ มีลิ้นชัก
        return (shadow(x, y, h, .16) + f'<g filter="{SH}"><rect x="{x-h}" y="{y-30}" width="{w}" height="6" rx="1" fill="#6a4426"/></g><rect x="{x-h+2}" y="{y-24}" width="{w-4}" height="24" fill="#7a5232"/>'
                f'<rect x="{x-h+5}" y="{y-21}" width="{w/2-7}" height="9" rx="1" fill="#8a603c"/><rect x="{x+2}" y="{y-21}" width="{w/2-7}" height="9" rx="1" fill="#8a603c"/>'
                f'<circle cx="{x-h/2}" cy="{y-16.5}" r="1.2" fill="#e0c080"/><circle cx="{x+h/2}" cy="{y-16.5}" r="1.2" fill="#e0c080"/>')
    if v == 5:   # เคาน์เตอร์สีพาสเทล
        cc = [('#f2b8c6', '#e8a0b2'), ('#a8d8c8', '#8cc4b2'), ('#b8ccec', '#9cb4dc'), ('#f6d89a', '#e8c478')][_spick(4, 'tc')]
        return (shadow(x, y, h, .14) + f'<g filter="{SH}"><rect x="{x-h}" y="{y-30}" width="{w}" height="5" rx="1.4" fill="#fbf8f2"/></g><rect x="{x-h+2}" y="{y-25}" width="{w-4}" height="25" fill="{cc[0]}"/>'
                + ''.join(f'<path d="M{x-h+8+i*10} {y-22}v20" stroke="{cc[1]}" stroke-width="1.2"/>' for i in range(int((w-12)//10))))
    return _teak0(x, y, w, c)
_dd0 = daydial
def daydial(x, n='30', t='วัน', y=146, c='#e8833a'):
    if __import__('os').environ.get('TBOLD') or not CUR[0]:
        return _dd0(x, n, t, y, c)
    v = _spick(4, 'dd')
    fs = 15 if len(str(n)) < 3 else 11
    if v == 1:   # ปฏิทินตั้งโต๊ะใหญ่บนขาตั้ง
        return (shadow(x, y, 16, .14) + f'<path d="M{x-12} {y}l6-26M{x+12} {y}l-6-26" stroke="#7a5a3a" stroke-width="2.6"/><g filter="{SH}"><rect x="{x-20}" y="{y-66}" width="40" height="40" rx="3" fill="#fff"/></g>'
                f'<rect x="{x-20}" y="{y-66}" width="40" height="11" rx="3" fill="{c}"/><circle cx="{x-10}" cy="{y-66}" r="1.6" fill="#5a5f6a"/><circle cx="{x+10}" cy="{y-66}" r="1.6" fill="#5a5f6a"/>'
                f'<text x="{x}" y="{y-58}" font-size="6" text-anchor="middle" fill="#fff" font-weight="700">{t}</text><text x="{x}" y="{y-34}" font-size="{fs+2}" text-anchor="middle" fill="#2a2a32" font-weight="900">{n}</text>')
    if v == 2:   # ป้ายไฟ LED บนเสา
        return (shadow(x, y, 10, .14) + f'<rect x="{x-2}" y="{y-30}" width="4" height="30" fill="#5a5f6a"/><g filter="{SH}"><rect x="{x-24}" y="{y-62}" width="48" height="32" rx="3" fill="#1e2430"/></g>'
                f'<rect x="{x-21}" y="{y-59}" width="42" height="26" rx="2" fill="#10141c"/><text x="{x}" y="{y-41}" font-size="{fs}" text-anchor="middle" fill="{c}" font-weight="900" font-family="monospace">{n}</text>'
                f'<text x="{x}" y="{y-35}" font-size="4.8" text-anchor="middle" fill="#ffe08a">{t}</text>')
    if v == 3:   # ป้ายนับวันทรงโค้ง (มีนาฬิกาทรายเล็ก)
        return (shadow(x, y, 12, .14) + f'<path d="M{x-10} {y}v-26M{x+10} {y}v-26" stroke="#8a8f9a" stroke-width="2.4"/><g filter="{SH}"><path d="M{x-24} {y-26}v-24a24 16 0 0 1 48 0v24z" fill="{c}"/></g>'
                f'<path d="M{x-19} {y-30}v-20a19 12 0 0 1 38 0v20z" fill="#fff"/><text x="{x+4}" y="{y-38}" font-size="{fs}" text-anchor="middle" fill="#2a2a32" font-weight="900">{n}</text>'
                f'<text x="{x+4}" y="{y-32}" font-size="4.6" text-anchor="middle" fill="#6a6a72">{t}</text><path d="M{x-15} {y-56}h7l-7 10h7z" fill="none" stroke="{c}" stroke-width="1.2"/>')
    return _dd0(x, n, t, y, c)

RECIPES = [
 ('work-family-business-unpaid-sue-parents', 'w54father', (92, 288), lambda: plate(232, 84, 52, 'วัสดุก่อสร้าง', '#5a6a7a') + cementbags(116) + bricks(196) + handtruck(246)),
 ('hired-work-destroyed-maker-dies', 'o27flood', (92, 288), lambda: watermark(92, 288, 118) + plank(110, 140) + plank(114, 132) + brokencabinet(196) + pail(246)),
 ('court-summons-delivery', 'sdpost', (92, 288), lambda: shutter(112, 84, 110, 62, 'หยุดยาว') + summonsenv(130, 108) + daydial(256, '15')),
 ('declaration-timing-withdraw', 'o14letter', (92, 288), lambda: counter(110, 120, '#f6e8e0', '#d9363e', y=118) + plate(130, 126, 80, 'ไปรษณีย์', '#d9363e') + regmail(120, 92) + envelope(196, 100) + postbox(250)),
 ('rented-house-damaged-rent-cut', 'n24flood', (92, 288), lambda: woodhouse(170, 146, 90) + watermark(120, 220, 120) + pail(244)),
 ('stolen-card-online-use', 'f9skimmer', (92, 288), lambda: shopclosed(108, 146, 70) + atm(214) + label(244, 104, 'เครื่องสกิมเมอร์', bg='#c0392b', fg='#fff', fs=5)),
 ('cafe-screening-theater-license', 'cmscreen', (92, 288), lambda: screen(150, 62, 110, 54) + cinemaseats(116, 6)),
 ('shop-insurance-premium-rights', 'sffryer', (0, 288), lambda: kitchenshelf(112, 82, 70) + fryer(150) + gastank(194) + teaktable(238, 146, 44) + doc2(224, 78, 'กรมธรรม์', '#3d7ea6')),
 ('shop-snatch-robbery', 'srcounter', (92, 288), lambda: counter(110, 150, '#5a6a8a', '#2e3a5a') + plate(150, 124, 70, 'แคชเชียร์', '#2e3a5a') + cashdrawer(150) + register(200, 112)),
 ('cosmetic-produce-as-notified', 'kporder', (0, 288), lambda: factorywall(110, 146, 110) + noticeboard(238, 88) + '<path d="M246 122v24M270 122v24" stroke="#8a6a4a" stroke-width="2.4"/>'),
 ('neighbor-building-danger-shop', 'nbjoint', (40, 288), lambda: lanterns(110, 270, 72) + fallenstall(150) + crate(220, 146, w=34, h=22)),
 ('shop-asset-mortgage', 'mkbank', (92, 288), lambda: window(230, 70, 50, 40) + teaktable(170, 146, 110) + doc2(140, 78, 'สัญญาจำนอง', '#2e4a7a') + landtitle(176, 90) + stamp(232, 116)),
 ('domestic-worker-fired-notice-wage', 'w52fired', (40, 288), lambda: woodhouse(130, 146, 70) + '<path d="M172 146v-46h80v46" stroke="#5a5f6a" stroke-width="3" fill="none"/>' + ''.join('<path d="M%d 146v-44" stroke="#5a5f6a" stroke-width="2"/>' % xx for xx in range(180, 252, 10)) + suitcase(226)),
 ('ad-warning-sponsored-label', 'awinfluencer', (92, 288), lambda: ringlight(140) + armchair(190, 146, '#f2a0c0') + sidetable(238) + phonepost(225, 78, '#โฆษณา')),
 ('ss-medical-hospital-emergency-other', 'w38other', (92, 288), lambda: mountains(92, 288, 120) + hospital(130, 146, 100) + '<path d="M240 146v-30" stroke="#8a8f9a" stroke-width="2"/>' + label(240, 112, 'รพ.อำเภอ', bg='#3aa86a', fg='#fff', fs=5.6)),
 ('patent-filing-timing', 'kxairport', (92, 288), lambda: planewin(110, 62, 120, 50) + chairs3(130, 146, ('#3d6a9a', '#3d6a9a', '#3d6a9a')) + suitcase(226) + doc2(240, 86, 'ยื่นนอกก่อน', '#3d7ea6')),
 ('domestic-worker-fired-notice-wage', 'w52accused', (92, 288), lambda: wallframe(196, 84) + rug2(150, 152, 110) + sofa2(138, 146, '#5aa08a', 76) + sidetable(196) + jewelbox(196, 122) + mopbucket(234)),
 ('rescind-contract-deadline-impossible', 'o17cake', (92, 288), lambda: flowerarch(176, 132, 84) + sashchair(112) + banquet(150) + sashchair(188) + cakestand(234) + petals(104, 270)),
 ('promissory-note', 'pncourt', (40, 288), lambda: plumeria2(120) + teaktable(212, 146, 64) + cup(200, 116) + doc2(212, 82, 'ตั๋วเงิน', '#2e7a7a') + plant(258, 146, .7)),
 ('promissory-note', 'pncourt', (40, 288), lambda: plumeria(124) + teaktable(214, 146, 60) + cup(214, 116)),
 ('meetup-snatch-run-vehicle', 'f30fall', (92, 288), lambda: streetlamp(120) + fallenbag(176) + scooter_r(236)),
 ('concert-ticket-resale-fake-qr-scam', 'f37fake', (92, 288), lambda: gate(190) + bunting(64, 230, 290, ['#f2c832', '#e85a8a', '#3d7ea6'])),
 ('late-payment', 'ldpay', (40, 288), lambda: counter(110, 150, '#f6e8e0', '#d9363e') + plate(148, 124, 74, 'ไปรษณีย์', '#d9363e') + doc2(150, 74, 'หนังสือทวงถาม', '#d9363e') + envelope(206, 96) + postbox(270)),
 ('land-tax-vacant-refund', 'lvshop', (92, 288), lambda: cafefront(120, 146, 110) + plant(250, 146, .8)),
 ('court-hearing-report-deal-recorded', 'hrdesk', (40, 288), lambda: judgebench(110, 146, 120) + doc2(150, 70, 'รายงานศาล', '#6a4426')),
 ('domestic-worker-fired-notice-wage', 'w52accused', (92, 288), lambda: armchair(132, 146, '#7ab8a0') + cleaningcart(196) + plant(250, 146, .8)),
 ('condo-manager-committee', 'qmleak', (40, 288), lambda: pipeleak(110, 230, 86) + pail(170) + wetfloor(212) + roomdoors(110, 1)),
 ('rescind-contract-deadline-impossible', 'o17cake', (92, 288), lambda: whitechairs(110, 4, 146) + teaktable(222, 146, 56) + weddingcake(222)),
 ('lend-car-friend-crash-owner-liable', 'o46errand', (92, 288), lambda: shopclosed(112, 146, 70) + box(196, 146, 28, 20) + box(200, 126, 22, 18) + usedcar(250, 146, '#3d7ea6')),
 ('promissory-note', 'pncourt', (40, 288), lambda: plumeria(118) + railing(150, 290) + teaktable(214, 146, 60) + doc2(200, 80, 'ตั๋วเงิน', '#2e7a7a')),
 ('land-survey-boundary', 'svfield', (40, 288), lambda: grassplot(112, 120) + surveytripod(160) + redpole(206) + redpole(250)),
 ('land-building-tax-home', 'tqhouse', (40, 288), lambda: woodhouse(150, 146, 80) + mailbox(214) + signpost(262, 'บ้านหลังหลัก', 'ยกเว้น 50 ล้าน', '#3a7a4a')),
 ('co-owner-partition-debts', 'fmroof', (40, 288), lambda: woodhouse(160, 146, 92) + ladder(226)),
 ('abandoned-items-animals', 'rwpond', (92, 288), lambda: wirefence(100, 270) + pond(184)),
 ('boundary-fence-wall-shared-repair', 'n37hedge', (92, 288), lambda: hedge(100, 270) + shovel(150)),
 ('home-extension-permit', 'bqbackyard', (40, 288), lambda: woodhouse(140, 146, 70) + clothesline(196, 270, 100)),
 ('force-majeure-closure-ss-unemployment', 'w40flood', (92, 288), lambda: factorywall(110, 146, 140) + water(92, 288, 122)),
 ('vat-audit-assessment-appeal', 'vasearch', (92, 288), lambda: archive_shelf(110, 72, 90, 3) + sealedbox(214) + daydial(262, '7')),
 ('house-built-over-boundary-encroach', 'n35bad', (92, 288), lambda: carport(112, 146, 80) + usedcar(152, 146, '#5a6a8a') + '<path d="M226 150V80" stroke="#c0392b" stroke-width="1.6" stroke-dasharray="4 3"/>' + label(226, 76, 'แนวเขต', bg='#c0392b', fg='#fff', fs=5.4)),
 ('ss-medical-hospital-emergency-other', 'w38start', (40, 288), lambda: crossplate(120, 92) + counter(110, 140, '#eef6fa', '#3aa86a') + plate(146, 124, 66, 'คลินิก', '#3aa86a') + kioskq(270)),
 ('court-mediation-settle', 'cmsummon', (40, 290), lambda: toolrack(112, 74) + '<rect x="120" y="142" width="104" height="4" fill="#5a5f6a"/><path d="M128 146v-8M216 146v-8" stroke="#e8c04a" stroke-width="4"/>' + usedcar(170, 138, '#3d7ea6') + workbench(256, 146, 44) + summonsenv(240, 94)),
 ('vat-credit-debit-note', 'vndebit', (0, 290), lambda: pricescreen(104, 84) + counter(120, 150, '#f2e8d8', '#8a5a32') + plate(162, 124, 66, 'ร้านค้า', '#8a5a32') + doc2(170, 74, 'ใบเพิ่มหนี้', '#e8833a') + calc(226, 112) + box(132, 112, 26, 16)),
 ('usufruct-costs-repairs', 'ktroof', (40, 290), lambda: shopclosed(112, 146, 84) + drips(150, 80, 3) + pail(162, 146) + ladder(222) + wrench(256, 136, 70)),
 ('village-roads-parks-developer-duty', 'n36road', (92, 290), lambda: potholes(96, 290) + cone(150) + cone(220) + streetlamp(256)),
 ('shared-lottery-win', 'lwshop', (40, 264), lambda: lotterystall(176) + plant(118, 146, .7)),
 ('fake-brand-goods-online', 'f6label', (92, 290), lambda: shirtrack(140) + workbench(226, 146, 60) + heatpress(226, 116)),
 ('condo-title-common-share', 'ctroom', (40, 290), lambda: door204(132, 146, '1205', False) + elevator(204) + plant(250, 146, .7)),
 ('installment-sale', 'isshop', (40, 290), lambda: fridge(124, 146, False) + label(124, 104, 'ผ่อน 0%', bg='#e85a5a', fg='#fff', fs=5.6) + washers(146, 1) + tvstand(232) + label(232, 92, 'เช่าซื้อ?', bg='#3d7ea6', fg='#fff', fs=5.6)),
 ('penalty-clause-claim-rules', 'o19none', (92, 290), lambda: flowerarch(190, 136, 76) + stage(124, 136) + mic(160, 136) + whitechairs(120, 6, 158)),
 ('dorm-manager-license-shop', 'dmtravel', (92, 290), lambda: counter(110, 120, '#e8c090', '#9a6a2a', y=118) + plate(130, 126, 80, 'หอพัก', '#9a6a2a') + label(150, 112, 'แจ้งใน 15 วัน', bg='#fff', fg='#c0392b', fs=5.6) + suitcase(250)),
 ('unfair-employment-terms', 'w12noncomp', (92, 290), lambda: thaimap(104, 60) + armchair(132, 146, '#a88ac8') + teaktable(206, 146, 70) + doc2(192, 78, 'สัญญาจ้าง', '#7a4a9a')),
 ('rehab-missed-claim', 'rmforgot', L, lambda: vegcrates(120) + crate(196, 146, w=34, h=20) + signpost(262, 'ไม่ยื่นคำขอรับชำระหนี้', 'หมดสิทธิ', '#c0392b')),
 ('neighbor-overhang-airspace-ac', 'n48awning', L, lambda: woodhouse(150, 146, 70) + awningext(186, 260, 96) + aircon(232, 112) + signpost(268, 'เหนือที่ดิน', 'ก็เป็นแดนเรา', '#3a7a4a')),
 ('court-mediation-settle', 'cmsummon', L, lambda: toolrack(120, 70) + '<rect x="130" y="142" width="104" height="4" fill="#5a5f6a"/><path d="M138 146v-8M226 146v-8" stroke="#e8c04a" stroke-width="4"/>' + usedcar(180, 138, '#3d7ea6') + summonsenv(236, 84)),
 ('vat-credit-debit-note', 'vndebit', L, lambda: pricescreen(124, 72) + teaktable(194, 146, 100) + doc2(176, 78, 'ใบเพิ่มหนี้', '#e8833a') + calc(220, 116)),
 ('divorce-pending-who-stays-house', 'n51locked', L, lambda: door204(152, 146, '9/1', False) + padlock(162, 112) + suitcase(200) + signpost(262, 'ขอศาลสั่ง', 'เรื่องที่พักชั่วคราว', '#c8743a')),
 ('usufruct-costs-repairs', 'ktroof', (98, 266), lambda: shopclosed(108, 146, 70) + leakstain(144, 76) + pail(200) + signpost(244, 'ซ่อมเล็กทำเอง', 'ซ่อมใหญ่แจ้งเจ้าของ', '#3d7ea6')),
 ('village-roads-parks-developer-duty', 'n36road', R, lambda: potholes(96, 262) + streetlamp(240) + signpost(130, 'ยังไม่โอน', 'ผู้จัดสรรต้องซ่อม', '#c8743a')),
 ('criminal-mediation-session-shop', 'cslaundry', L, lambda: washers(118, 2) + fabricrack(214) + daydial(262, '7')),
 ('shared-lottery-win', 'lwshop', (98, 262), lambda: lotterystall(160) + signpost(240, 'ฝากซื้อ = ตัวแทน', 'ต้องส่งรางวัลให้', '#c0392b')),
 ('fake-brand-goods-online', 'f6label', R, lambda: teaktable(160, 146, 110) + shirt(136, 86) + shirt(184, 86, '#f6f2ec', 'ABC') + signpost(240, 'ปลอมโลโก้', 'คุก 3 ปี', '#c0392b')),
 ('condo-title-common-share', 'ctroom', L, lambda: condocut(130) + signpost(256, 'ห้องเป็นของเรา', 'ส่วนกลางของทุกคน', '#7a5aa8')),
 ('installment-sale', 'isshop', (98, 270), lambda: fridgewasher(134) + signpost(244, 'ดูหัวสัญญา', 'ซื้อขาย/เช่าซื้อ', '#3d7ea6')),
 ('public-art-photo-backdrop', 'xvalley', L, lambda: mural2(120) + tripodphone(238) + signpost(268, 'งานในที่สาธารณะ', 'ถ่ายรูปได้', '#3d7ea6')),
 ('public-art-photo-backdrop', 'xvshophouse', R, lambda: shophouse(150) + signpost(240, 'บูรณะแบบเดิม', 'ไม่ละเมิด', '#3a7a4a')),
 ('penalty-clause-claim-rules', 'o19none', R, lambda: emptystage(170)),
 ('dorm-manager-license-shop', 'dmtravel', R, lambda: counter(110, 110, '#e8c090', '#9a6a2a', y=118) + plate(124, 126, 80, 'หอพัก', '#9a6a2a') + suitcase(236) + daydial(244, '15')),
 ('sale-redemption-built-house-redeemed', 'n52trees', R, lambda: durian(120) + durian(166) + durian(212) + signpost(250, 'ต้นไม้ที่ปลูก', 'ใช้หลักเดียวกัน', '#3a7a3a')),
 ('detained-forced-scam-work', 'f20locked', L, lambda: irongate(140) + bed(210, 146, 70) + signpost(266, 'กักขังไม่ให้ออก', 'ผิดกฎหมาย', '#c0392b')),
 ('refuse-overtime-consent-holiday-work', 'w39urgent', R, lambda: conveyor(110) + signpost(240, 'งานฉุกเฉิน', 'ทำได้เท่าที่จำเป็น', '#c8743a')),
 ('unfair-employment-terms', 'w12noncomp', R, lambda: armchair(120, 146, '#a88ac8') + teaktable(184, 146, 70) + thaimap(162, 70) + signpost(244, 'ห้ามตลอดชีวิต', 'อาจเกินควร', '#c0392b')),
 ('graduation-photo-ceremony-cancelled', 'gpchat', R, lambda: armchair(120, 146, '#e8a0b0') + teaktable(182, 146, 66) + camera(170) + gradcap(196) + signpost(242, 'เลื่อนก่อนรับปริญญา', 'ขอเงินคืนได้', '#c85a8a')),
 ('built-on-wrong-land', 'n16eave', R, lambda: woodhouse(130, 146, 60) + woodhouse(210, 146, 56) + '<path d="M170 150V70" stroke="#c0392b" stroke-width="1.6" stroke-dasharray="4 3"/>' + label(170, 66, 'แนวเขต', bg='#c0392b', fg='#fff', fs=5.4)),
 ('found-buried-treasure-own-land', 'n40jar', L, lambda: pit(170) + shovel(214) + signpost(262, 'ไม่มีเจ้าของ', 'ตกเป็นของรัฐ', '#a0683a')),
 ('prepaid-membership', 'fngym', (98, 262), lambda: treadmills(132, 146, 2) + plate(118, 78, 92, 'ฟิตเนส · ปิดแล้ว', '#3a3a48') + signpost(244, 'ร้านไม่ให้บริการ', 'เลิกสัญญา ขอเงินคืน', '#c0392b')),
 ('hotel-manager-duties', 'hmcorridor', R, lambda: roomdoors(110, 3) + exitsign(176, 74)),
 ('split-land-no-road-boundary-tree', 'n31tree', R, lambda: fence(96, 264) + tamarind(178) + signpost(240, 'ต้นไม้บนแนวเขต', 'เป็นของร่วมกัน', '#3a7a4a')),
 ('house-built-not-match-permit-plan', 'n42wrong', L, lambda: framehouse(120) + blueprint(214, 96) + signpost(266, 'สร้างไม่ตรงแบบ', 'ผิดกฎหมาย', '#c0392b')),
 ('co-guarantors', 'kgfree', (98, 262), lambda: lamp(180, 64, '#e8c04a', 6) + armchair(124, 146, '#c8a060') + teaktable(190, 146, 70) + doc2(176, 78, 'ปลดผู้ค้ำ', '#c8902a') + signpost(244, 'ปลดคนหนึ่ง', 'คนอื่นได้ประโยชน์', '#c8902a')),
 ('seller-died-before-land-transfer', 'o47died', L, lambda: tree(130) + grassplot(150, 80) + stakes(160, 236, 146) + signpost(266, 'หน้าที่โอน', 'ตกทอดถึงทายาท', '#3a7a4a')),
 ('wht-government-buyer-1pct', 'wgschool', L, lambda: govbuilding(112, 146, 92).replace('#e8c04a', '#3d7ea6') + stationery(214) + signpost(266, 'รัฐจ่ายบริษัท', 'หัก 1%', '#3d7ea6')),
 ('water-leak-from-upstairs-unit', 'n44bath', L, lambda: leakstain(176, 66) + bed(170) + pail(234) + signpost(268, 'ประมาท', 'ต้องชดใช้', '#3d7ea6')),
 ('engagement-broken-ring-dowry-return', 'o48bride', R, lambda: mat(108, 120) + teaktable(160, 146, 80) + dowry(146) + ringbox(180) + signpost(240, 'หญิงผิด', 'คืนของหมั้น+สินสอด', '#3a8a6a')),
 ('common-area-land-tax-exempt', 'n1pool', L, lambda: pool(112, 236) + lounger(250) + plant(118, 132, .5) + signpost(270, 'ส่วนกลาง', 'ได้รับยกเว้น', '#3d7ea6')),
 ('defame-deceased-online-court', 'f26court', R, lambda: judgebench(112, 146, 110) + balance(167, 98)),
 ('land-survey-boundary', 'svletter', R, lambda: fence(140, 264) + mailbox(124) + regmail(170, 98) + daydial(244, '30')),
 ('pay-for-others', 'tpdesk', (98, 262), lambda: photoframe(124, 76) + armchair(126, 146, '#c8945a') + teaktable(192, 146, 64) + cashenvelope(180, 116) + signpost(244, 'จ่ายแทนได้', 'ถ้าไม่ขัดใจลูกหนี้', '#c8743a')),
 ('work-break-weekly-off', 'w9kitchen', L, lambda: stove(150) + wallclock(206, 84, 11) + signpost(262, 'ทำครบ 5 ชม.', 'ต้องได้พัก', '#c0392b')),
 ('hired-work-destroyed-maker-dies', 'o27fabric', L, lambda: mannequin(148) + fabricrack(204) + signpost(264, 'วัสดุเราไม่ดี', 'ช่างไม่ต้องรับผิด', '#7a4a9a')),
 ('grandchild-inherit-by-representation', 'b55grandparent', R, lambda: armchair(120, 146, '#a0683a') + teaktable(182, 146, 70) + familytree(154, 70) + plant(238, 146, .6)),
 ('life-insurance-claim', 'lisurrender', (98, 262), lambda: railing(100, 262) + hangplants(130, 2, 72) + teaktable(196, 146, 60) + calc(186, 116) + doc2(198, 80, 'คืนกรมธรรม์', '#3d7ea6')),
 ('sue-debtors-debtor', 'owsofa', R, lambda: tvstand(120) + sofa(186) + signpost(244, 'ลูกหนี้นิ่งเฉย', 'เจ้าหนี้ใช้สิทธิแทนได้', '#c85a8a')),
 ('shop-land-split-survey', 'lsplot', L, lambda: tree(116) + grassplot(130, 54) + grassplot(188, 54, '#a8d878') + stakes(140, 236, 146) + signpost(266, 'แบ่งแปลง', 'ยื่นคำขอพร้อมโฉนด', '#3a7a4a')),
 ('child-property-parents', 'cpgarden', L, lambda: woodhouse(160, 146, 80) + label(160, 92, 'จำนอง', bg='#c0392b', fg='#fff') + rain(16, 7) + signpost(248, 'ใช้ทรัพย์ลูกผิดทาง', 'ศาลถอนอำนาจได้', '#c0392b')),
 ('equal-pay-women-same-job', 'epclaim', R, lambda: box(112, 146, 30, 22) + box(116, 124, 26, 20) + label(127, 104, '310 กล่อง', fs=5.4) + box(166, 146, 30, 22) + box(170, 124, 26, 20) + label(181, 104, '310 กล่อง', fs=5.4) + signpost(236, 'งานเท่ากัน', 'ค่าจ้างต้องเท่ากัน', '#8a4abf')),
 ('land-possession-dispute-1year', 'n21fence', R, lambda: '<path d="M96 140q80-8 168 0" stroke="#8a6a3a" stroke-width="6" fill="none"/>' + tractor(150) + signpost(234, 'ถูกรบกวนการครอบครอง', 'ฟ้องภายใน 1 ปี', '#c8902a')),
 ('lure-weak-insurance-fraud', 'f8claim', R, lambda: usedcar(150, 146, '#5aa0d8') + ypost(196) + signpost(240, 'แกล้งทำเสียหาย', 'เคลม = ฉ้อโกง', '#c0392b')),
 ('sham-contract-hidden-intent', 'o12joke', L, lambda: motorbike(164) + label(170, 96, 'ขาย 5 บาท', fs=5.6, rot=-6) + signpost(250, 'คิดในใจไม่ผูกพัน', 'สัญญายังมีผล', '#3d7ea6')),
 ('rescission-deadline-notice', 'o9letter', L, lambda: pickup(166) + mailbox(234) + signpost(270, 'ไม่ตอบในเวลา', 'สิทธิเลิกระงับ', '#c0392b')),
 ('shop-missed-answer-default', 'dfpartner', R, lambda: teaktable(150, 146, 90) + balance(150, 116) + chairs3(196, 146) + signpost(244, 'หนี้แบ่งไม่ได้', 'รอตัดสินพร้อมกัน', '#c8902a')),
 ('landlocked-road-pipe-access', 'n12lane', L, lambda: grassplot(118, 60) + grassplot(184, 60, '#a8d878') + pipecut(100, 288, 150) + signpost(266, 'ไม่มีทางออก', 'ขอทางจำเป็นได้', '#3a7a4a')),
 ('home-extension-permit', 'bqnotice', R, lambda: woodhouse(150, 146, 80) + scaffold(112, 146, 40, 66) + label(150, 116, 'คำสั่งระงับ', bg='#c0392b', fg='#fff', fs=5.4) + signpost(236, 'ต่อเติมผิดกฎหมาย', 'สั่งระงับ/ห้ามใช้', '#c0392b')),
 ('rented-condo-airbnb-sublet', 'racancel', R, lambda: armchair(120, 146, '#e8a06a') + teaktable(182, 146, 58) + phonepost(170, 72, 'เลิกใน 15 วัน') + keyribbon(196, 112) + signpost(240, 'ฝ่าฝืนเช่าช่วง', 'เจ้าของเลิกได้', '#c0392b')),
 ('borrowed-item-damage', 'b1car', R, lambda: usedcar(150, 146, '#f2c832') + water(92, 264, 126) + rain(12, 9) + signpost(236, 'ให้คนอื่นใช้ต่อ', 'รับผิดแม้สุดวิสัย', '#3d7ea6')),
 ('marketplace-meetup-gang-robbery', 'mgpolice', R, lambda: counter(110, 120, '#d8e4f0', '#2e4a7a') + plate(132, 124, 76, 'สถานีตำรวจ', '#2e4a7a') + phonepost(132, 70, 'นัดซื้อขาย') + shield(190, 112, '#2e4a7a') + signpost(242, 'ไม่ไล่ตาม', 'แจ้งตำรวจทันที', '#2e4a7a')),
 ('parcel-lost', 'pcclaim', (98, 268), lambda: shelfwall(108, 76, 70, rows=2, items=('#cfe6f5', '#f2e8c0', '#d8f0d8')) + teaktable(196, 146, 70) + box(178, 116, 30, 20) + signpost(248, 'ของหาย/แตก/ช้า', 'ฟ้องผู้ขนส่งใน 1 ปี', '#c8743a')),
 ('mistaken-transfer', 'mxapp', (98, 260), lambda: window(108, 70, 56, 44) + teaktable(196, 146, 72) + phonepost(178, 72, 'เงินเข้า ฿5,000') + cup(216, 116)),
 ('used-house-hidden-defect-one-year', 'n47crack', R, lambda: crack(150, 70) + crack(170, 84) + counter(110, 110, '#d8f0e8', '#6a8a7a', y=120) + pot(140, 118) + signpost(240, 'เห็นแล้วยังรับ', 'ผู้ขายพ้นผิด', '#c0392b')),
 ('mutual-contract-withhold-impossible', 'o16fire', R, lambda: mural(110, 80) + burnt(176, 146, 46, 52) + rain(10, 11) + signpost(240, 'ไม่มีใครผิด', 'ไม่ต้องจ่ายตอบแทน', '#5a5f6a')),
 ('public-indecent-stunt-for-views', 'pscamera', R, lambda: tripodphone(116) + teaktable(170, 146, 80) + laptop(156, 116, w=40) + doc2(176, 78, 'อีเมลแบรนด์', '#c85a8a') + signpost(240, 'คนถือกล้อง', 'ก็เสี่ยง', '#c0392b')),
 ('subcontractor-wage-chain', 'w3site', L, lambda: crane(118) + scaffold(150, 146, 70, 76) + signpost(262, 'ผู้รับเหมาใหญ่', 'ร่วมรับผิดค่าจ้าง', '#c8902a')),
 ('spouse-gives-away-money', 'mpprenup', (98, 276), lambda: counter(116, 130, '#f2ecc8', '#4a7a3a') + plate(140, 124, 84, 'สำนักงานเขต', '#4a7a3a') + doc2(144, 74, 'สัญญาก่อนสมรส', '#c85a8a') + ringbox(200) + signpost(256, 'ทำพร้อม', 'จดทะเบียนสมรส', '#c85a8a')),
 ('sue-debtors-debtor', 'owscale', (98, 276), lambda: stringlights(70, '#f8d878', 100, 276, 18) + teaktable(180, 146, 90) + balance(170, 116) + cashstack(206, 116, '฿') + signpost(258, 'เรียกได้', 'ไม่เกินที่ค้างเรา', '#c8743a')),
 ('third-party-beneficiary', 'tbcafe', L, lambda: showcase(122, 140) + plate(156, 124, 74, 'ร้านเบเกอรี', '#c85a8a') + cake(152, 112) + cakebox(196) + signpost(262, 'ระบุชื่อผู้รับเงิน', 'ให้ชัดในสัญญา', '#c85a8a')),
 ('insurance-claim', 'isflood', (98, 260), lambda: watermark(98, 260, 112) + armchair(130, 146, '#8a9aa8') + teaktable(196, 146, 60) + doc2(182, 78, 'ใบเคลม', '#3d7ea6') + pail(240)),
 ('drainage-pipes-neighbor', 'dwpipe', R, lambda: pipecut(96, 262) + streetlamp(116) + fence(150, 262) + signpost(210, 'ไม่มีทางอื่น', 'ต้องยอม แต่ได้ค่าทดแทน', '#3d7ea6')),
 ('buyer-no-pickup', 'ucauction', (98, 276), lambda: bunting(66, 100, 276, ['#f2c832', '#3d7ea6', '#e8833a']) + podium(150) + wrappedsofa(212, 146, 'ประมูล') ),
 ('promissory-note', 'pnsign', (98, 262), lambda: counter(110, 120, '#cfeae6', '#2e7a7a') + plate(130, 124, 80, 'สำนักงานสินเชื่อ', '#2e7a7a') + doc2(140, 74, 'ตั๋วเงิน ฿10,000', '#2e7a7a') + signpost(244, 'เซ็นตั๋วเงิน', 'รับผิดตามข้อความ', '#c0392b')),
 ('spouse-support-alimony', 'hscalendar', (98, 276), lambda: hangplants(130, 2, 72) + railing(100, 276) + calendar6(150, 92) + signpost(250, 'รายได้เปลี่ยน', 'ขอลด/เพิ่มได้', '#3a8a5a')),
 ('company-debt-director', 'lcoffice', L, lambda: plant(118, 146, 1.2) + teaktable(184, 146, 90) + laptop(176, 116, w=46) + plate(150, 82, 60, 'บจก. ของเรา', '#c8743a') + signpost(262, 'บริษัทจดทะเบียน', 'แยกจากตัวเรา', '#c8743a')),
 ('tax-settle-fine-extend', 'tsagree', R, lambda: counter(110, 120, '#e8f0c8', '#5a7a2a') + plate(134, 124, 72, 'สรรพากร', '#5a7a2a') + doc2(136, 74, 'หนังสือยินยอม', '#5a7a2a') + stamp(188, 112) + signpost(244, 'ยอมจ่าย', 'คุ้มเงินเพิ่ม', '#5a7a2a')),
 ('share-circle', 'srhelp', (98, 268), lambda: teaktable(176, 146, 100) + book(148, 102, 30, 14, '#e8833a', 'กติกาวง') + cactus(206) + receipt(214, 90) + plant(250, 146, .55)),
 ('mistaken-transfer', 'mxcourt', (98, 268), lambda: govbuilding(110, 146, 96).replace('#e8c04a', '#3d7ea6') + signpost(240, 'คืนผ่านธนาคาร', 'ปลอดภัยทั้งสองฝ่าย', '#3d7ea6')),
 ('life-insurance-claim', 'lihospital', (98, 268), lambda: bench(140) + doc2(162, 90, 'แบบเคลม', '#2e7a7a') + signpost(244, 'บอกว่าปกปิดโรค', 'บริษัทต้องพิสูจน์', '#2e7a7a')),
 ('ss-benefits-plus-other-law', 'bbflood', R, lambda: shopclosed(108, 146, 80) + watermark(98, 262, 124) + crossedcal(198, 88) + signpost(244, 'น้ำท่วม', 'รัฐมนตรีเลื่อนได้', '#3d7ea6')),
 ('neighbor-land-limits', 'n7deal', L, lambda: woodhouse(130, 146, 54) + fence(160, 230) + woodhouse(236, 146, 40) + signpost(194, 'ยกเลิกภาระจำยอม', 'ทำหนังสือ+จดทะเบียน', '#3a7a4a')),
 ('public-reward-promise', 'rwcontest', (98, 260), lambda: curtains(100, 260) + beam(180, 62, 70) + stage(116, 128) + trophy(180, 136) + daydial(232, '30')),
 ('rainwater-roof-drainage-neighbor', 'n15slope', L, lambda: slope(100, 220) + rain(14, 5) + woodhouse(246, 146, 46)),
 ('making-a-will', 'wlnew', (98, 268), lambda: plant(112, 146, 1.1) + teaktable(184, 146, 90) + doc2(168, 78, 'พินัยกรรมใหม่', '#3a7a4a') + signpost(246, 'ทำฉบับใหม่', 'เพิกถอนได้ตลอด', '#3a7a4a')),
 ('usufruct-habitation', 'uhhouse', (98, 262), lambda: mangotree(124) + rattan(176) + signpost(234, 'สิทธิอาศัย', 'อยู่ได้ไม่เสียค่าเช่า', '#3a7a4a')),
 ('friend-loan-unpaid', 'fcplan', (98, 276), lambda: window(108, 70, 56, 44) + teaktable(192, 146, 80) + doc2(176, 78, 'จดหมายทวงถาม', '#c0392b') + signpost(258, 'ทวงเป็นหนังสือ', 'เก็บหลักฐานให้ครบ', '#c0392b')),
 ('estate-dispute-heirs', 'esclock', (98, 262), lambda: tree(118) + teaktable(184, 146, 60) + deskclock(184) + signpost(240, 'ฟ้องจัดการมรดก', 'ภายใน 5 ปี', '#3a7a4a')),
 ('divorce-property-split', 'dvsign', L, lambda: railing(104, 290) + teaktable(180, 146, 90) + doc2(166, 78, 'บันทึกแบ่งทรัพย์', '#3d7ea6') + cup(206, 116) + signpost(262, 'แบ่งทรัพย์', 'เขียนรายการให้ครบ', '#3d7ea6')),
 ('property-insurance-transfer', 'piassess', (98, 276), lambda: '<rect x="110" y="142" width="110" height="4" fill="#5a5f6a"/><path d="M118 146v-8M212 146v-8" stroke="#e8c04a" stroke-width="4"/>' + usedcar(164, 138, '#c0392b') + clipboard(214, 96) + signpost(254, 'ค่าตีราคาความเสียหาย', 'บริษัทจ่าย', '#5a8a3a')),
 ('rental-car', 'rcdesk', (98, 260), lambda: counter(110, 140, '#f6f2ea', '#e8b830') + plate(140, 124, 80, 'RENT A CAR', '#e8b830', '#2a2a32') + doc2(150, 74, 'สัญญาเช่า', '#e8833a') + keyribbon(200, 106) + bigphone(222, 80)),
 ('found-lost-property', 'flstreet', (98, 272), lambda: tree(120) + bench(178) + wallet(178, 146) + signpost(250, 'เก็บกระเป๋าได้', 'ต้องคืน/แจ้งตำรวจ', '#3a7a4a')),
 ('minor-contract', 'mnroom', (98, 270), lambda: stringlights(70, '#f8d878', 100, 270, 18) + teaktable(170, 146, 76) + phonepost(158, 72, 'กู้ง่าย') + signpost(244, 'อายุไม่ครบ 20', '= ผู้เยาว์', '#8a4abf')),
 ('sue-debtors-debtor', 'owwarehouse', L, lambda: crate(122, 146, w=40, h=26) + crate(164, 146, w=40, h=26) + crate(142, 120, w=40, h=26) + doc2(208, 96, 'ค้างชำระ 300,000', '#c0392b') + signpost(262, 'เงินที่คนอื่นค้าง', 'เป็นทรัพย์ลูกหนี้', '#5a6a7a')),
 ('wrongful-death-claim', 'wdfund', (98, 262), lambda: teaktable(170, 146, 80) + candles(170) + signpost(240, 'ค่าปลงศพ', 'เรียกได้', '#a0683a')),
 ('company-debt-director', 'lcbank', (98, 276), lambda: counter(116, 130, '#e0d8e8', '#5a3a6a') + plate(148, 124, 66, 'ธนาคาร', '#5a3a6a') + doc2(144, 74, 'สัญญาค้ำ', '#5a3a6a') + stamp(196, 112) + signpost(256, 'ค้ำส่วนตัว', 'หนี้ตามถึงตัว', '#c0392b')),
 ('leased-property-lost', 'lqroof', R, lambda: torebarn(110) + signpost(240, 'ใช้ได้ 50%', 'ขอลดค่าเช่าได้', '#c8902a')),
 ('landlocked-right-of-way', 'rosplit', R, lambda: armchair(124, 146, '#c88aa0') + teaktable(184, 146, 70) + landplot(166, 96) + signpost(244, 'ที่ตาบอดเพราะแบ่ง', 'ขอทางฟรีได้', '#3a7a4a')),
 ('borrow-relative-house-free', 'bhrepair', R, lambda: pump(140) + wrench(176, 128, 60) + signpost(236, 'ซ่อมบำรุงปกติ', 'ผู้อยู่จ่าย', '#3d7ea6')),
 ('divorce-property-split', 'dvoffice', L, lambda: counter(122, 150, '#d8eef0', '#2e7a8a') + plate(160, 124, 74, 'สำนักงานเขต', '#2e7a8a') + doc2(152, 74, 'ทะเบียนหย่า', '#2e7a8a') + stamp(206, 112) + signpost(262, 'หย่าโดยยินยอม', 'ต้องจดทะเบียน', '#2e7a8a')),
 ('tricked-or-threatened-contract', 'ttsales', (98, 270), lambda: balloons(118, 76) + booth(174, 146, '#e85a8a').replace('DOI MIST', 'คอร์สพิเศษ') + signpost(246, 'โฆษณาไม่จริง', 'บอกล้างได้', '#c0392b')),
 ('agent-conflict-kickback', 'zvcar', (98, 270), lambda: bunting(68, 100, 280, ['#3d7ea6', '#e8833a', '#f2c832']) + usedcar(160, 146, '#d9363e') + label(160, 116, 'ขาย', bg='#fff', fg='#c0392b') + cashenvelope(206, 124) + signpost(246, 'ตัวแทนซื้อเอง', 'ไม่ผูกพัน', '#c0392b')),
 ('friend-loan-unpaid', 'fcchat', (98, 272), lambda: bed(156) + nightstand(226) + phonepost(214, 74, 'อ่านแล้ว')),
 ('lost-cheque-crossing', 'xqbag', (98, 276), lambda: busstop(150) + handbag(206, 132, '#c85a8a') + signpost(256, 'เช็คขีดคร่อม', 'ปลอดภัยกว่า', '#3d7ea6')),
 ('ex-partner-money', 'exnote', (98, 268), lambda: plant(112, 146, 1.1) + teaktable(176, 146, 80) + doc2(160, 78, 'บันทึกตกลง', '#3d7ea6') + signpost(246, 'ห้ามขู่ ห้ามประจาน', 'ทวงตามกฎหมาย', '#c0392b')),
 ('neighbor-help', 'ngpipe', (98, 268), lambda: fence(100, 196) + woodhouse(150, 120, 70) + spray(198, 110) + signpost(250, 'ช่วยโดยไม่ได้ขอ', 'เพื่อประโยชน์เจ้าของ', '#3a7a4a')),
 ('spouse-gives-away-money', 'mpsafe', (98, 276), lambda: photoframe(130, 76) + safe(150) + nightstand(204) + signpost(254, 'ได้มาระหว่างสมรส', 'เป็นสินสมรส', '#c85a8a')),
 ('mistake-concealment', 'ewring', (98, 276), lambda: showcase(118, 120) + plate(130, 124, 96, 'ร้านเครื่องประดับ', '#5a3a7a') + ringbox(156) + magnifier(196, 98) + signpost(256, 'ปกปิดว่าเพชรปลอม', 'เป็นโมฆียะ', '#5a3a7a')),
 ('sham-contract-void', 'ubhouse', (98, 270), lambda: woodhouse(156, 146, 84) + signpost(240, 'สัญญาลวง', 'เป็นโมฆะ', '#c0392b')),
 ('house-on-others-land', 'olwreck', R, lambda: rope(100, 196) + tinshed(116) + signpost(240, 'สร้างไม่สุจริต', 'อาจต้องรื้อเอง', '#c0392b')),
 ('cheque-endorse-aval', 'ybdesk', L, lambda: teaktable(180, 146, 110) + chequebook(166) + stamp(208, 116) + signpost(262, 'เซ็นโดยไม่ระบุ', 'ว่าแทนใคร = รับผิดเอง', '#3a6a5a')),
 ('agent-rights-expenses', 'pqbus', (98, 268), lambda: busstop(150) + receipt(208, 104) + signpost(244, 'ค่าใช้จ่ายจำเป็น', 'เรียกคืนพร้อมดอกเบี้ย', '#3d7ea6')),
 ('landlocked-right-of-way', 'roroad', (98, 268), lambda: '<path d="M150 146l20-40h30l20 40z" fill="#d8d0c4"/>' + plant(124, 146, .7, '#8a6abf', '#5aa06a') + pail(220, 146, '#8a8f9a') + cone(132) + signpost(250, 'ซ่อมทางเอง', 'ให้เสียหายน้อยที่สุด', '#3a7a4a')),
 ('rental-repairs', 'rhpaint', L, lambda: paintset(150) + box(196, 146, 30, 20) + signpost(262, 'จะต่อเติม', 'ขออนุญาตก่อน', '#e8833a')),
 ('goods-destroyed-before-delivery', 'rkcounter', L, lambda: armchair(126, 146, '#c8a07a') + teaktable(196, 146, 80) + label(196, 110, 'ขายแล้ว', bg='#c0392b', fg='#fff') + signpost(264, 'ยังไม่ได้ของ', 'ยังไม่จ่ายได้', '#6a4a32')),
 ('wrongly-received-goods', 'qxparcel', (98, 268), lambda: door204(140, 146, '12/4', False) + box(176, 146, 34, 26, '#d8a86a') + label(193, 126, 'บ้านเลขที่ 12', fs=5) + signpost(248, 'รับไว้สุจริต', 'คืนตามสภาพที่มี', '#3d7ea6')),
 ('agent-rights-expenses', 'pqbox', R, lambda: lamp(170, 64, '#f2c94c', 8) + shelfwall(116, 84, 90, rows=2, items=('#c8945a', '#d8a86a', '#b8844a')) + box(150, 146, 34, 24) + signpost(236, 'ยังไม่ได้ค่าใช้จ่าย', 'ยึดหน่วงของไว้ได้', '#c8743a')),
 ('possessory-land-sale', 'mofence', L, lambda: '<path d="M110 132h60M110 124h60" stroke="#8a8f9a" stroke-width="1.2"/><path d="M112 146v-26M140 146v-26M168 146v-26" stroke="#8a6a4a" stroke-width="3"/><path d="M176 146l14-14M186 146l6-20" stroke="#8a6a4a" stroke-width="3"/><path d="M196 148q20-4 50-2M198 152q20-4 50-2" stroke="#6a5a4a" stroke-width="3" opacity=".35" fill="none"/>' + signpost(262, 'ถูกแย่งที่', 'ฟ้องภายใน 1 ปี', '#c0392b')),
 ('overdraft-account', 'odstatement', (98, 262), lambda: floorlamp(112) + armchair(140, 146, '#7ab8a0') + teaktable(200, 146, 56) + doc2(186, 78, 'ใบแจ้งยอด', '#3d7ea6') + signpost(244, 'ขอใบแจ้งยอด', 'ตรวจดอกเบี้ย', '#3d7ea6')),
 ('bought-stolen', 'sbcourt', (98, 260), lambda: floorlamp(112) + armchair(142, 146, '#5a6a9a') + teaktable(206, 146, 60) + phonepost(194, 72, 'ถูกผิดปกติ')),
 ('gift-transfer-burden', 'ykoffice', (98, 268), lambda: counter(118, 120, '#e8e0c8', '#5a6a3a') + plate(134, 124, 88, 'สำนักงานที่ดิน', '#5a6a3a') + landtitle(134, 90) + stamp(196, 112) + signpost(250, 'ให้ที่ดิน', 'ต้องจดทะเบียน', '#5a6a3a')),
 ('borrow-gold-goods', 'ygnote', (98, 272), lambda: mat(110, 120) + teaktable(170, 146, 70) + book(150, 102, 30, 14, '#c8a040', 'ยืมทอง 2 บาท') + goldchain(196) + plant(244, 146, .6)),
 ('buyer-no-pickup', 'ucshop', L, lambda: bridal(140) + fabricrack(196) + crossedcal(230, 82) + signpost(262, 'ลูกค้าไม่มารับ', 'บอกกล่าวก่อนขาย', '#c85a8a')),
 ('claim-other-insurer', 'cical', (98, 274), lambda: plant(112, 146, 1.1) + wallclock(150, 90, 11) + teaktable(196, 146, 70) + calendar6(176, 88) + signpost(252, 'ฟ้องภายใน 2 ปี', 'นับแต่วันเกิดเหตุ', '#3a7a4a')),
 ('debt-object-choice', 'kyexchange', R, lambda: ratesboard(124, 70) + counter(118, 120, '#d8f0e4', '#2e7a5a') + plate(136, 124, 84, 'ร้านแลกเงิน', '#2e7a5a') + cash(200, 108, -6) + signpost(240, 'หนี้ดอลลาร์', 'จ่ายเป็นบาทได้', '#2e7a5a')),
 ('co-owned-property', 'jocondo', (98, 276), lambda: window(110, 70, 60, 46, ('#9ac8f0', '#e0f0ff')) + armchair(136, 146, '#5a8ac8') + teaktable(200, 146, 60) + keyribbon(186, 112) + keyribbon(204, 113) + signpost(256, 'ไม่ได้ตกลงไว้', 'ถือว่าคนละครึ่ง', '#3d7ea6')),
 ('secured-insurance-subrogation', 'vfburn', (98, 276), lambda: woodhouse(150, 146, 80) + flames(150, 76) + flames(176, 82) + signpost(252, 'สิทธิจำนอง', 'ครอบถึงเงินประกัน', '#2e4a7a')),
 ('land-registration-priority', 'rgoffice', (98, 262), lambda: ticketmachine(118) + chairs3(150, 146, ('#3d6a9a', '#3d6a9a', '#3d6a9a')) + signpost(240, 'จดทะเบียนก่อน', 'ได้สิทธิก่อน', '#3d6a9a')),
 ('tenant-died-deposit-family', 'tdroom', L, lambda: door204(146, 146, '305', False) + box(176, 146, 30, 22) + bucket(222, 146, '#f6f2ec') + signpost(262, 'ผู้เช่าเสียชีวิต', 'สัญญาเช่าระงับ', '#5a6a7a')),
 ('destroy-will-loan-paper', 'ddwill', L, lambda: nightstand(128) + teaktable(196, 146, 70) + torndoc(176, 76) + signpost(262, 'ฉีกพินัยกรรม', 'ผิดอาญา', '#c0392b')),
 ('labour-case-missed-hearing-7days', 'lhfile', L, lambda: courtcounter(120, 146, 110) + plate(140, 120, 70, 'ศาลแรงงาน', '#3d6a9a') + doc2(160, 70, 'บันทึกคำฟ้อง', '#3d6a9a') + signpost(262, 'ขาดนัด', 'ขอใหม่ใน 7 วัน', '#c0392b')),
 ('defamation-post-court-remedies', 'dmpost', L, lambda: teaktable(184, 146, 110) + laptop(150, 116, w=44) + phonepost(178, 72, 'โพสต์ใส่ร้าย') + signpost(262, 'ชนะคดีแล้ว', 'ขอคำสั่งเพิ่มได้', '#3d6a9a')),
 ('engagement-misconduct-compensation', 'emdebt', L, lambda: armchair(128, 146, '#e8a0b0') + teaktable(196, 146, 70) + ringbox(180) + doc2(196, 78, 'ใบยืมเงิน', '#c0392b')),
 ('built-in-kitchen-late-defects', 'bicalendar', L, lambda: box(124, 146, 36, 26, '#c8945a') + box(130, 120, 28, 20, '#d8a86a') + box(164, 146, 30, 22, '#c8945a') + daydial(234, '40', 'จาก 45 วัน')),
 ('lr-staff-union-first-meeting', 'unsushi', L, lambda: counter(122, 130, '#f6efe2', '#c0392b') + plate(152, 124, 70, 'ร้านซูชิ', '#c0392b') + sushi(144) + flagpole_banner(268, 146, '#c0392b')),
 ('oral-will-emergency-witnesses', 'owhospital', L, lambda: monitor(122) + hospitalbed(176) + signpost(256, 'ใกล้ตาย', 'พูดเป็นพินัยกรรมได้', '#3d7ea6')),
 ('patent-license-blocking-cancel', 'lcfilter', L, lambda: tanks(116, 146, 2) + teaktable(222, 146, 70) + doc2(194, 78, 'ใบอนุญาต 1', '#3d7ea6') + doc2(226, 78, 'ใบอนุญาต 2', '#3a7a4a')),
 ('drunk-at-work-fired', 'ddwarehouse', L, lambda: pallets(116) + forklift(196) + cans(228) + signpost(264, 'เมาขณะทำงาน', 'เลิกจ้างได้', '#c0392b')),
 ('vat-pause-transfer-close', 'vcrepair', L, lambda: scaffold(116, 146, 84, 74) + plate(122, 116, 70, 'ปิดปรับปรุง', '#c0392b') + daydial(240, '30')),
 ('lay-judge-employee-workday', 'ljwarehouse', L, lambda: shelfwall(116, 78, 100, rows=3, items=('#c8945a', '#d8a86a', '#b8844a')) + handtruck(232) + signpost(264, 'ผู้พิพากษาสมทบ', 'อายุ 30 ปีขึ้นไป', '#3d6a9a')),
 ('dorm-money-fines-settle', 'fnwallet', L, lambda: copier(132) + teaktable(206, 146, 70) + moneybag(192, 116, '≤1') + moneybag(222, 116, '≤3') + signpost(266, 'เงินประกัน ≤ 1 เดือน', 'ล่วงหน้า ≤ 3 เดือน', '#3d7ea6')),
 ('bank-insider-loan-limits', 'bkfamily', L, lambda: counter(122, 150, '#e8e0cc', '#2e4a7a') + plate(160, 124, 74, 'สินเชื่อ', '#2e4a7a') + doc2(152, 74, 'คำขอกู้', '#2e4a7a') + stamp(206, 112) + signpost(262, 'ผู้บริหาร+ญาติ', 'ห้ามปล่อยกู้พิเศษ', '#c0392b')),
 ('landlord-enters-room-no-notice', 'lecctv', L, lambda: door204(152) + cctv(186, 72) + keyribbon(196, 120) + signpost(262, 'เข้าห้องไม่บอก', 'ทำไม่ได้', '#c0392b')),
 ('fake-card-courier-abroad', 'fcbag', L, lambda: xray(130) + suitcase(232) + signpost(266, 'หิ้วบัตรปลอม', 'คุก 3–10 ปี', '#c0392b')),
 ('sbt-lending-pawn-shop', 'sbgold', L, lambda: showcase(122, 150) + plate(160, 124, 74, 'ร้านทอง', '#7a2a22') + doc2(160, 74, 'ตั๋วจำนำ', '#c0392b') + signpost(262, 'รับจำนำ', 'เสียภาษีธุรกิจเฉพาะ', '#7a2a22')),
 ('public-indecent-stunt-for-views', 'psmarket', L, lambda: stall(156) + tripodphone(224) + signpost(262, 'ทำอนาจารกลางตลาด', 'ผิดลหุโทษ', '#c0392b')),
 ('relocation-welfare-order-appeal', 'rlfactory', L, lambda: box(118, 146, 34, 24, '#c8945a') + box(124, 122, 28, 20, '#d8a86a') + box(156, 146, 30, 22, '#c8945a') + handtruck(200) + daydial(244, '60')),
 ('lender-extends-time-guarantor-freed', 'egnote', L, lambda: counter(122, 150, '#d8e8d0', '#3a7a4a') + plate(150, 124, 96, 'สหกรณ์ออมทรัพย์', '#3a7a4a') + doc2(152, 74, 'ผ่อนเวลา 1 ปี', '#3a7a4a') + stamp(206, 112) + signpost(262, 'ผ่อนเวลาให้ลูกหนี้', 'ผู้ค้ำหลุดพ้น', '#3a7a4a')),
 ('scam-money-recovery-page', 'rrdm', L, lambda: armchair(128, 146, '#8a7ab8') + teaktable(192, 146, 60) + phonepost(180, 72, 'ทีมทนาย?') + signpost(262, 'ทักมาเอง', 'ระวังมิจฉาชีพ', '#c0392b')),
 ('line-message-not-a-will', 'lwphone', L, lambda: armchair(128, 146, '#7ab8c8') + teaktable(192, 146, 60) + phonepost(180, 72, 'ข้อความพ่อ') + signpost(262, 'แชตไลน์', 'ไม่ใช่พินัยกรรม', '#c0392b')),
 ('boundary-marker-move-permit', 'mkgarage', L, lambda: toolrack(122, 72) + plate(186, 74, 64, 'อู่ซ่อมรถ', '#5a6a7a') + tires(140) + stakes(188, 220, 146) + signpost(262, 'ย้ายหมุดเขต', 'ต้องขออนุญาต', '#c0392b')),
 ('pay-right-person', 'pwreceipt', (98, 276), lambda: counter(120, 140, '#e8b8a0', '#a0402a') + plate(156, 124, 70, 'ร้านค้าส่ง', '#a0402a') + sack(136, 112, '#e8dcc0') + doc2(170, 74, 'ใบรับเงิน', '#3a7a4a') + stamp(222, 112)),
 ('passenger-carrier', 'psclaim', (98, 268), lambda: plate(118, 76, 70, 'สาย 8 · 29', '#3d7ea6') + counter(118, 120, '#f6e8b8', '#3d7ea6') + plate(140, 124, 78, 'รับเรื่องร้องเรียน', '#3d7ea6') + doc2(156, 74, 'คำร้อง', '#c0392b') + bookstack(196, 112, 2)),
 ('execution-fees-who-pays', 'exyard', L, lambda: usedcar(160, 146, '#5a8ac8') + seizetag(150, 120) + signpost(250, 'ค่าบังคับคดี', 'ลูกหนี้รับผิด', '#c0392b')),
 ('foreigner-land-use-change-sell', 'furamen', L, lambda: lanterns(110, 230, 70) + shopclosed(118, 146, 86) + daydial(242, '30')),
 ('sbt-temporary-no-register', 'tpexchange', L, lambda: toolrack(118, 70) + booth(196, 146, '#3d7ea6').replace('DOI MIST', 'แลกเงิน') + signpost(262, 'ซุ้มชั่วคราว', 'อาจไม่ต้องจด', '#3d7ea6')),
 ('public-reward-promise', 'rwposter', (98, 262), lambda: fence(100, 262) + polposter(150, 'ตามหาแมว', '฿5,000') + cat(214, 152, '#e8a05a', .9)),
 ('joint-bank-account', 'japact', (98, 262), lambda: tree(122) + teaktable(196, 146, 70) + doc2(170, 78, 'บันทึกตกลง', '#3d7ea6') + cup(214, 116) + plant(248, 146, .5)),
 ('condo-officer-inspect-juristic', 'colocked', R, lambda: shopclosed(110, 146, 76) + padlock(150, 100) + signpost(234, 'ขัดขวางเจ้าหน้าที่', 'จำคุก ≤ 3 เดือน', '#c0392b')),
 ('ss-appeal-committee-who', 'bdlaundry', L, lambda: washers(118, 2) + signpost(250, 'คณะกรรมการ', 'นายจ้าง 3 · ลูกจ้าง 3', '#3d7ea6')),
 ('making-a-will', 'wldesk', (98, 268), lambda: bookshelf(108, 70, 70, 3) + teaktable(212, 146, 76) + doc2(196, 78, 'พินัยกรรม', '#3a7a4a') + nightstand(124)),
 ('tax-no-return-summons', 'tnboat', L, lambda: counter(122, 150, '#cfe0ea', '#6a4a32') + plate(160, 124, 74, 'ก๋วยเตี๋ยวเรือ', '#6a4a32') + bowls(140) + book(184, 100, 26, 12, '#3d7ea6', 'ยอดขาย') + signpost(262, 'ไม่ยื่นภาษี', 'ถูกเรียกไต่สวนได้', '#c0392b')),
 ('late-payment', 'ldcal', (98, 262), lambda: window(108, 70, 56, 44) + teaktable(196, 146, 80) + calendar6(176, 88) + signpost(244, 'ถึงวันในปฏิทิน', 'ผิดนัดทันที', '#c0392b')),
 ('vat-popup-booth-special-rate', 'vbfair', L, lambda: bunting(68, 100, 290, ['#e85a8a', '#3d7ea6', '#f2c832']) + booth(166, 146, '#e85a8a').replace('DOI MIST', 'บูธ 10 วัน') + signpost(256, 'บูธเฉพาะกิจ', 'ไม่ต้องแจ้งสาขา', '#3d7ea6')),
 ('illegal-contract-void-refund', 'o3cash', R, lambda: govbuilding(110) + cashenvelope(150, 120) + signpost(246, 'จ่ายเพื่อทำผิด', 'เรียกคืนไม่ได้', '#c0392b')),
 ('shop-threat-delete-review', 'stdm', L, lambda: armchair(128, 146, '#c88aa8') + teaktable(192, 146, 60) + phonepost(180, 72, 'รีวิว 1 ดาว') + signpost(262, 'ขู่ให้ลบรีวิว', 'อาจผิดอาญา', '#c0392b')),
 ('neighbor-tree-branches-fruit', 'n13fruit', R, lambda: fence(96, 264) + mangotree(214, 146, -1) + fruit(150, 144, '#f2b632', 4) + fruit(162, 145, '#f2b632', 4) + signpost(130, 'ผลไม้หล่นบ้านเรา', 'เป็นของเรา', '#3a7a4a')),
 ('deepfake-face-ad-harm', 'ffclip', L, lambda: armchair(128, 146, '#b88ac8') + teaktable(192, 146, 60) + phonepost(180, 72, 'รีวิวปลอม') + signpost(262, 'ตัดต่อหน้าคนอื่น', 'อาจหมิ่นประมาท', '#c0392b')),
 ('agent-conflict-kickback', 'zvtwo', R, lambda: photoframe(150, 80) + teaktable(170, 146, 80) + doc2(156, 78, 'หนังสือแต่งตั้ง', '#3a7a4a') + plant(220, 146, .7) + signpost(246, 'ตัวแทนหลายคน', 'ต้องทำร่วมกัน', '#3a7a4a')),
 ('personal-leave-child-doctor', 'plform', L, lambda: teaktable(190, 146, 128) + laptop(150, 116, w=44) + doc2(178, 78, 'ใบลากิจ', '#3d7ea6') + doc2(212, 78, 'ใบนัดแพทย์', '#c0392b')),
 ('minor-contract', 'mncrash', (98, 276), lambda: usedcar(192, 146, '#f6f6f2') + scooterdown(128) + signpost(258, 'เด็กทำละเมิด', 'พ่อแม่รับผิดร่วม', '#c0392b')),
 ('work-rules-late-fine-line', 'wrbook', L, lambda: timeclock(126, 76) + counter(122, 150, '#e8d8b8', '#3a7a4a') + plate(160, 124, 74, 'ร้านอาหาร', '#3a7a4a') + book(166, 98, 26, 14, '#c0392b', 'ข้อบังคับ') + pot(222) + signpost(262, 'ลูกจ้าง 10 คน', 'ต้องมีข้อบังคับ', '#3a7a4a')),
 ('fake-monk-online-donation', 'fmlive', L, lambda: armchair(128, 146, '#c8a07a') + teaktable(192, 146, 60) + phonepost(180, 72, 'LIVE บริจาค') + signpost(262, 'แต่งเป็นพระหลอก', 'ผิดทันที', '#c0392b')),
 ('insurance-claim', 'isclaim', (98, 262), lambda: bookshelf(112, 68, 70, 3) + teaktable(196, 146, 60) + folders(196, 116) + signpost(244, 'เรียกค่าสินไหม', 'ภายใน 2 ปี', '#3d7ea6')),
 ('spouse-support-alimony', 'hskitchen', L, lambda: counter(122, 150, '#cfeae6', '#3a8a8a') + pot(150) + unpaidbill(176, 82) + cup(222, 112) + signpost(262, 'สามีภริยา', 'ต้องอุปการะกัน', '#3a8a8a')),
 ('dorm-duty-fines-award-perks', 'awshield', L, lambda: counter(122, 150, '#d8b890', '#6a4a32') + plate(160, 124, 74, 'หอพัก', '#6a4a32') + shield(150) + finereceipt(176, 86) + signpost(262, 'ไม่ทำประกัน', 'ปรับ ≤ 300,000', '#c0392b')),
 ('state-allotted-land-baijong', 'saplot', L, lambda: grassplot(118, 110) + stakes(130, 222, 146) + signpost(250, 'ใบจอง', 'ยังไม่ใช่โฉนด', '#3a7a4a') + plant(116, 146, .5)),
 ('borrowed-item-damage', 'b1camera', (98, 276), lambda: beach(98, 276) + beachumbrella(150) + towelcam(196) + signpost(256, 'ยืมฟรี', 'ต้องดูแลอย่างดี', '#3d7ea6')),
 ('like-task-job-scam', 'ltphone', L, lambda: armchair(128, 146, '#e8a06a') + teaktable(192, 146, 60) + phonepost(180, 72, 'ค้าง 85,000') + signpost(262, 'ต้องโอนก่อน', 'คือกลโกง', '#c0392b')),
 ('ss-retired-staff-pension-pause', 'rtplant', L, lambda: potsbench(116, 108) + signpost(254, 'กลับเป็นผู้ประกันตน', 'งดบำนาญชั่วคราว', '#3d7ea6')),
 ('penalty-clause', 'pqlate', (98, 262), lambda: scaffold(108, 146, 80, 80) + crate(196, 146, w=30, h=20) + signpost(240, 'ส่งงานช้า', 'เบี้ยปรับตามสัญญา', '#c0392b')),
 ('neighbor-help', 'ngnote', (98, 268), lambda: fridge(122) + counter(150, 80, '#cfe6c8', '#5a8a5a') + envelope(170, 98) + receipt(204, 88) + signpost(250, 'แจ้งเจ้าของทันที', 'เก็บใบเสร็จ+รูป', '#3a7a4a')),
 ('tax-search-seize-books', 'tswarehouse', L, lambda: shutter(122, 84, 72, 62, 'โกดัง') + sealedbox(200) + sealedbox(206, 122, 26, 20) + signpost(262, 'สงสัยเลี่ยงภาษี', 'ค้นและยึดได้', '#c0392b')),
 ('mistake-wrong-item-contract', 'o4land', (98, 276), lambda: grassplot(104, 70, '#a8d878', True) + grassplot(184, 66, '#c8c870') + signpost(256, 'ผิดตัวทรัพย์', 'สัญญาเป็นโมฆะ', '#c0392b')),
 ('hide-assets-from-creditor', 'b6truck', R, lambda: barn(160) + tarptruck(126) + signpost(250, 'ย้ายซ่อนทรัพย์', 'หนีเจ้าหนี้ ผิด', '#c0392b')),
 ('boss-asks-false-testimony-confess', 'bfhr', L, lambda: teaktable(184, 146, 116) + laptop(148, 116, w=44) + phonepost(176, 72, 'ช่วยเป็นพยาน') + doc2(208, 78, 'หนังสือเตือน', '#c0392b')),
 ('shop-land-intrusion-markers', 'limarker', R, lambda: shopclosed(108, 146, 70) + stakes(194, 230, 146) + signpost(250, 'ย้ายหมุดเขต', 'โทษหนักกว่า', '#c0392b')),
 ('buyer-no-pickup', 'ucvault', R, lambda: wrappedsofa(170) + padlock(150, 112) + signpost(240, 'ยังไม่จ่าย', 'ยึดหน่วงของไว้ได้', '#c0392b')),
 ('factory-fire-no-75-pay', 'ffline', L, lambda: teaktable(160, 146, 86) + sewing(150) + sewing(182) + signpost(252, 'หยุดชั่วคราว', 'จ่ายไม่ต่ำกว่า 75%', '#3d7ea6')),
 ('pharmacist-tiktok-customer-meds', 'ptclip', L, lambda: armchair(130, 146, '#8a7ab8') + teaktable(194, 146, 58) + phonepost(182, 72, '300K views') + signpost(262, 'ความลับลูกค้า', 'ห้ามเปิดเผย', '#c0392b')),
 ('hotel-sign-not-responsible', 'hsdoor', L, lambda: hoteldoor(160) + suitcase(214) + signpost(262, 'ป้ายยกเว้น', 'มักเป็นโมฆะ', '#3d7ea6')),
 ('neighbor-illegal-build-victim', 'nbsite', R, lambda: scaffold(130) + hardhat(226) + daydial(244, '30')),
 ('bought-house-kitchen-encroaches', 'bksurvey', L, lambda: woodhouse(160) + stakes(196, 226) + signpost(262, 'ครัวล้ำ 1 ม.', 'สุจริต จ่ายค่าที่', '#3a7a4a')),
 ('land-tax-letter-delivery-extension', 'tldoor', R, lambda: shopclosed(120) + daydial(238, '7')),
 ('estate-dispute-heirs', 'eshold', (98, 252), lambda: armchair(128, 146, '#a0683a') + teaktable(196, 146, 60) + metalbox(196) + plant(240, 146, .6)),
 ('double-leased', 'dlcarpark', L, lambda: usedcar(170, 146, '#3d8ac8') + keyribbon(154, 112) + keyribbon(176, 112) + cone(120) + signpost(262, 'เช่าซ้อน', 'ใครได้รถก่อน สิทธิดีกว่า', '#3d7ea6')),
 ('tour-cancelled-full-refund', 'tcoffice', L, lambda: counter(124, 150, '#cfe6f5', '#3d7ea6') + plate(162, 124, 74, 'บริษัททัวร์', '#3d7ea6') + globe(150, 84) + receipt(190, 92) + signpost(262, 'ยกเลิกเอง', 'ต้องคืนเงินเต็ม', '#c0392b')),
 ('songkran-holiday-on-day-off', 'sgboard', L, lambda: machine(150) + pail(196, 146, '#5ab0e0') + signpost(254, 'วันหยุดประเพณี', 'ไม่น้อยกว่า 13 วัน', '#3d7ea6')),
 ('insurer-capital-rumor-check', 'crmonthly', L, lambda: armchair(128, 146, '#c8a07a') + teaktable(188, 146, 56) + phonepost(176, 72, 'ข่าวใกล้ล้ม') + daydial(256, '30')),
 ('two-friends-borrowed-one-vanished', 'tfpen', L, lambda: teaktable(184, 146, 110) + twosig(166, 78) + cup(212, 116) + cup(146, 116) + plant(256, 146, .6)),
 ('rented-condo-airbnb-sublet', 'raapp', L, lambda: armchair(130, 146, '#7ab8a0') + teaktable(192, 146, 58) + phonepost(180, 72, 'คืนละ 1,500') + signpost(262, 'เช่าช่วง', 'ต้องได้รับอนุญาต', '#3a7a4a')),
 ('deposit-item-lost', 'b2garage', L, lambda: garage(124) + chain(232)),
 ('monk-property-temple-or-heirs', 'mpsplit', L, lambda: temple(164) + signpost(250, 'ทรัพย์หลังบวช', 'ตกเป็นของวัด', '#c8902a')),
 ('disinherit-heir-by-will-or-letter', 'ditwo', L, lambda: teaktable(186, 146, 110) + doc2(150, 78, 'พินัยกรรม', '#3a7a4a') + doc2(190, 78, 'หนังสือมอบ', '#3d7ea6') + plant(258, 146, .6)),
 ('old-possessor-title-no-sk1', 'opcoconut', L, lambda: palm(118) + woodhouse(176, 146, 64) + palm(230) + signpost(266, 'ไม่มี ส.ค.1', 'ยังมีช่องทาง', '#3a7a4a')),
 ('property-insurance-transfer', 'pihandover', L, lambda: bunting(66, 100, 290, ['#3d7ea6', '#f2c832', '#e8833a']) + usedcar(168, 146, '#f6f6f2') + teaktable(244, 146, 40) + doc2(232, 86, 'กรมธรรม์', '#3d7ea6')),
 ('shop-which-court-to-sue', 'wcwarehouse', L, lambda: shutter(122, 84, 90, 62, 'โกดัง') + crate(220, 146, w=34, h=24) + signpost(262, 'คดีที่ดิน', 'ศาลที่ทรัพย์ตั้งอยู่', '#3a7a4a')),
 ('minister-order-end-strike', 'msplant', L, lambda: powerplant(150) + signpost(236, 'หยุดงาน', 'กระทบประชาชน', '#c0392b') + streetlamp(268)),
 ('condo-registered-land-locked', 'crdeed', L, lambda: counter(124, 150, '#d8e8d0', '#3a7a4a') + plate(160, 124, 78, 'สำนักงานที่ดิน', '#3a7a4a') + landtitle(140, 90) + magnifier(196, 98) + bookstack(222, 112, 3)),
 ('lr-employer-federation-join', 'fdcafe', L, lambda: counter(124, 110, '#d8b890', '#6a4a32') + plate(149, 124, 60, 'คาเฟ่', '#6a4a32') + espresso(150, 112) + cup(186, 112) + signpost(262, 'สมาคม 2 แห่งขึ้นไป', 'ตั้งสหพันธ์ได้', '#3d7ea6')),
 ('condo-neighbor-noise-night', 'cnwall', L, lambda: wallclock(140, 96, 12) + notes(216, 100) + bed(184) + nightstand(250)),
 ('group-fund-admin-misuse', 'gfchat', L, lambda: teaktable(176, 146, 100) + moneyjar(160) + phonepost(190, 72, 'กลุ่มไลน์') + signpost(262, 'เงินกองกลาง', 'เอาไปใช้ = ยักยอก', '#8a4abf')),
 ('guarantee-by-chat-signature', 'gcrule', L, lambda: teaktable(170, 146, 100) + laptop(150, 116, w=46) + paper(178, 90, 30, 26, 2, -4, head='#e8833a') + signpost(262, 'ค้ำประกัน', 'ต้องมีลายมือชื่อ', '#c8602a')),
 ('cancel-notice-cannot-withdraw', 'cnphone', L, lambda: bricks(140) + sack(186, 146, '#d8d0c0') + phonepost(144, 76, 'เลิกสัญญา') + signpost(262, 'บอกเลิกแล้ว', 'ถอนไม่ได้', '#c0392b')),
 ('elderly-dementia-scam-heavier', 'edcall', L, lambda: armchair(132, 146, '#c8a07a') + teaktable(190, 146, 56) + landline(190) + signpost(258, 'หลอกคนจิตอ่อนแอ', 'โทษหนักขึ้น', '#c0392b')),
 ('romance-scam-investment-transfer', 'rsapp', L, lambda: bed(150) + nightstand(214) + heartphone(200, 74) + signpost(262, 'หลอกเอาเงิน', 'เป็นฉ้อโกง', '#c0392b')),
 ('class-action-officer-help', 'cogym', L, lambda: plate(124, 74, 92, 'ฟิตเนส 24 ชม.', '#5a4a8a') + shutter(126, 96, 96, 50) + dumbbells(252) + signpost(238, 'คดีแบบกลุ่ม', 'มีผู้ช่วยศาล', '#5a4a8a')),
 ('building-rule-query-local', 'bqsouvenir', L, lambda: awning(116, 236, 88, '#e8833a', '#fff6e0') + counter(124, 108, '#e8c090', '#9a6a2a', y=118) + plate(140, 126, 76, 'ร้านของฝาก', '#c8602a') + bucket(146, 118, '#f2c832') + box(178, 118, 26, 18, '#e8a86a') + tape(240, 286, 144) + signpost(262, 'ต่อเติมกันสาด', 'ถามท้องถิ่นก่อน', '#3d7ea6')),
 ('marketplace-meetup-gang-robbery', 'mglot', L, lambda: streetlamp(120) + usedcar(160, 146, '#5a6a8a') + hooded(214) + hooded(238, 146, '#2e2e3a') + hooded(262, 146, '#40404e')),
 ('found-lost-property', 'flwarn', L, lambda: neon(156, 92, 'OPEN', '#f27ab8') + streetlamp(124) + cash(184, 140, -8) + cash(196, 142, 10) + signpost(250, 'เก็บได้ต้องคืน', 'เอาไว้เอง = ยักยอก', '#c0392b')),
 ('rental-repairs', 'rhleak', L, lambda: leakstain(196, 70) + bed(178) + pail(232) + signpost(266, 'หลังคารั่ว', 'เจ้าของต้องซ่อม', '#3d7ea6')),
 ('condo-upstairs-leak-who-pays', 'cuceiling', L, lambda: leakstain(170, 66) + armchair(128, 146, '#8ab0c8') + pail(166) + plant(200, 146, .7) + signpost(252, 'ท่อห้องบนรั่ว', 'ห้องบนรับผิด', '#3d7ea6')),
 ('closed-insurer-policy-online', 'cifeed', L, lambda: teaktable(176, 146, 96) + phonepost(150, 72) + cup(196, 116) + closedsignco(254)),
 ('ss-benefits-plus-other-law', 'bbbike', L, lambda: pegboard(118, 82, 74, 38) + counter(150, 120, '#e8c060', '#3d6a9a') + plate(166, 124, 88, 'ร้านอะไหล่จักรยาน', '#3d6a9a') + rightsenv(160, 86, 'ประกันสังคม', '#3d7ea6') + rightsenv(206, 88, 'ค่าชดเชย', '#e8833a') + bicycle(126, 146)),
 ('land-tax-records-hidden-assets', 'ltmove', (40, 290), lambda: pickup(178) + seizetag(160, 120) + hazardtape(100, 141, 186, -3) + signpost(254, 'ห้ามเคลื่อนย้าย', 'ของที่ยึด · คุก ≤ 1 ปี', '#c0392b') + cone(110, 146)),
 ('joint-creditors', 'nqtable', L, lambda: lamp(190, 66, '#f2c94c', 8) + teaktable(190, 146, 124) + cashstack(156) + cashstack(190) + cashstack(224) + plant(118, 146, .7)),
 ('agent-duties-money', 'fzwallet', R, lambda: doors(140, 3) + teaktable(170, 146, 70) + wallet(160) + cash(194, 108, -12) + signpost(116, 'ต้องส่งคืน', 'เจ้าของเงิน', '#2e7a4a')),
 ('borrow-relative-house-free', 'bhmove', L, lambda: woodhouse(196) + plant(130, 146, .8) + signpost(256, 'อยู่ฟรี', 'ซ่อมเล็กเราจ่าย', '#3a7a4a')),
 ('ss-small-shop-coverage-start', 'smdessert', L, lambda: counter(124, 150, '#f6d0dc', '#3a8a5a') + plate(162, 124, 74, 'ร้านขนมไทย', '#3a8a5a') + pastrytray(134, 104) + cake(214, 112) + signpost(258, 'ลูกจ้าง 6 คน', 'ต้องเข้าประกันสังคม', '#3d7ea6')),
 ('debtor-fault-impossible-rescind', 'dfsilk', L, lambda: plate(118, 82, 70, 'ร้านตัดชุด', '#7a4a9a') + mannequin(150) + fabricrack(206) + signpost(258, 'ผ้าหาย!', 'ตัดชุดไม่ได้', '#c0392b')),
 ('leased-property-lost', 'lqashes', (60, 290), lambda: burnt(128, 146, 70, 66) + box(206, 146, 30, 22) + box(224, 124, 24, 18) + signpost(262, 'บ้านไหม้ทั้งหลัง', 'สัญญาเช่าระงับ', '#c0392b')),
 ('impossible-performance', 'gtkiln', L, lambda: kiln(170) + brokenvase(224) + signpost(262, 'เหตุสุดวิสัย', 'ไม่ใช่ความผิด', '#7a4a9a')),
 ('tenant-renovation-fixtures', 'n11tree', R, lambda: fence(96, 262) + plate(110, 100, 74, 'ที่ดินเช่า', '#3a7a4a') + tree(222, 146) + bed(120, 70, 5) + plant(104, 146, .55)),
 ('vat-foreign-service-reverse', 'vfdesign', L, lambda: armchair(118, 146, '#c8a07a') + counter(150, 118) + plate(163, 124, 92, 'ร้านเฟอร์นิเจอร์', '#3d6a8a') + laptop(186, 111, w=54, scr='#d6ecfb') + globe(240, 84)),
 ('condo-manager-hire-fire', 'mhvet', L, lambda: shelfwall(126, 84, 92, rows=2) + counter(126, 92, '#b8a8d8', '#6a5a8a', y=126) + plate(132, 128, 80, 'ร้านยาสัตว์', '#6a4a9a') + sack(240, 146, '#d8c8a0') + dog(262, 152, '#e8b070', .8) + hazardtape(226, 140, 34, -8)),
 ('neighbor-illegal-build-victim', 'nbmango', L, lambda: crack(236, 76) + drips(246, 112, 3) + counter(126, 126, '#e0b060', '#9a6a2a') + plate(154, 128, 70, 'ร้านผลไม้', '#c8903a') + crate(134, 112, w=34, h=12) + ''.join(fruit(140+i*7, 99-(i % 2)*2, '#f2b632', 4.4) for i in range(4)) + crate(174, 112, w=34, h=12) + ''.join(fruit(180+i*7, 99-(i % 2)*2, '#7ab86a', 4.4) for i in range(4)) + bucket(232, 112, '#f2b632')),
 ('shops-joint-suit-lawyer', 'jsmarket', L, lambda: stringlights(84, '#f8d878', 100, 290, 20) + counter(110, 82, '#f2a65a', '#b8602a') + plate(121, 124, 60, 'ส้มตำ', '#c0502a') + counter(202, 82, '#5aa88a', '#2e6a5a') + plate(213, 124, 60, 'ข้าวมันไก่', '#2e6a5a') + pot(150) + bucket(130, 112, '#e8833a') + regmail(226, 90)),
 ('cafe-ride-architect-plan-rules', 'crfamily', L, lambda: plate(114, 82, 84, 'คาเฟ่ครอบครัว', '#3a8a5a') + slide(206, 146) + minitrain(110, 146) + plant(276, 146, .8)),
 ('band-performer-moral-rights', 'brcafe', L, lambda: neon(160, 84, 'LIVE MUSIC', '#f27ab8') + beam(200, 70, 70) + stage(112, 176) + drum(214, 136) + mic(160, 136) + plant(278, 146, .7)),
 ('foreigner-land-for-shop', 'flitalian', L, lambda: counter(124, 116, '#e8dcc8', '#c0392b') + plate(132, 124, 100, 'ร้านอาหารอิตาเลียน', '#2e7a4a') + pizzaoven(160) + globe(224, 84) + landtitle(238, 72)),
 ('shop-criminal-mediation-police', 'cmchicken', L, lambda: shopwindow(118, 70, 76, 48) + crack(146, 74) + crack(170, 80) + chickens(214, 72, 3) + plate(206, 98, 64, 'ข้าวมันไก่', '#c0392b') + counter(122, 156, '#f2d08a', '#9a6a2a', y=122) + pot(150, 120) + bigphone(236, 90)),
 ('issues-day-closing-statement', 'idbike', L, lambda: toolrack(122, 72) + plate(204, 84, 58, 'อู่ซ่อมรถ', '#5a6a7a') + motorbike(176) + tires(256) + clipboard(224, 104)),
 ('wht-staff-salary-annual', 'wsfloor', L, lambda: yearcal(124, 70) + counter(126, 150, '#e8b060', '#9a6a2a') + pot(150) + payslips(186, 112, 4) + calc(232, 112) + plate(196, 78, 70, 'ตามสั่ง', '#e8833a')),
 ('arbitration-award-typo-costs', 'ahfactory', L, lambda: toolrack(124, 70) + teaktable(196, 146, 110) + typodoc(160, 76) + courtenvelope(206, 98) + plank(212, 136) + plank(214, 128)),
 ('fire-zone-45-day-ban', 'fzsilk', L, lambda: burnt(112, 146, 60, 64) + burnt(176, 146, 56, 58) + crate(240, 146, w=40, h=22) + silk(243, 124, '#c83a7a') + silk(244, 115, '#e8b83a') + countdown(238, 76, '45 วัน', '#f2c832')),
 ('shop-documents-in-court', 'dcflower', L, lambda: counter(124, 156, '#f6d0dc', '#b85a7a') + plate(165, 124, 74, 'ร้านดอกไม้', '#c85a8a') + bucket(140, 112, '#f29ab8') + bucket(162, 112, '#f2c832') + wetdoc(186, 74) + phonephoto(240, 76)),
 ('land-tax-exempt-adjacent-plots', 'lxgrocery', L, lambda: plate(124, 70, 74, 'ร้านของชำ', '#e8833a') + shelfwall(122, 88, 86, rows=2) + counter(122, 86, '#e8c090', '#9a6a2a', y=128) + walkway(214, 290) + shrine(246)),
 ('condo-annual-accounts-check', 'cacafe', L, lambda: plate(124, 70, 60, 'คาเฟ่', '#6a4a32') + balancesheet(206, 64) + counter(126, 150, '#d8b890', '#6a4a32') + espresso(160, 112) + ''.join(cup(196+i*12, 112) for i in range(2)) + unpaidbill(232, 78)),
 ('fire-zone-redevelopment-plan', 'fpdessert', L, lambda: firemap(226, 84) + booth(160, 146, '#e85a8a').replace('DOI MIST', 'ขนมไทย') + pastrytray(132, 104) + cake(178, 104)),
 ('class-action-settle-replace', 'csfood', L, lambda: piechart(118, 70) + plate(196, 94, 80, 'ร้านอาหาร', '#e8833a') + tables(150, 146) + chairs3(206, 146) ),
 ('land-tax-letter-delivery-extension', 'tlplants', L, lambda: plate(124, 70, 74, 'ร้านต้นไม้', '#3a7a4a') + potsbench(116, 108) + mailbox(250, 146)),
 ('arbitration-award-refuse-enforce', 'aefruit', L, lambda: crate(124, 146, w=40, h=26) + crate(166, 146, w=40, h=26) + crate(144, 120, w=40, h=26) + plate(131, 99, 66, 'ผลไม้อบแห้ง', '#c8743a') + handtruck(222, 146) + summonsenv(150, 72)),
 ('wht-not-deducted-liable', 'wmgarage', L, lambda: toolrack(122, 70) + counter(124, 120, '#8a8f9a', '#4a4f5a') + plate(152, 124, 64, 'อู่ซ่อมรถ', '#5a6a7a') + wrench(150, 92) + cashenvelope(176, 96) + tires(262)),
 ('cosmetic-ad-warning-sample', 'adsoap', L, lambda: adscreen(196, 64) + plate(122, 72, 64, 'สบู่ทำมือ', '#3a8a7a') + counter(122, 150, '#d8f0e8', '#3a8a7a') + soaps(138, 112) + plant(256, 112, .55)),
 ('wht-foreign-company-pay', 'wftea', L, lambda: logobox(150, 80, 'BRAND', '#e85a8a') + counter(122, 150, '#f6d8e4', '#5a8ab8') + bubbletea(150) + bubbletea(170, 112, '#c8a0d8') + globe(222, 84) + receipt(196, 92)),
]

# ---- ชุด 5 ธ.ค. รอบ 2 (19 ฉากจืด · ฉากรุ่นเก่าที่พื้นหลังวาดด้วย JS ใส่ใน FRONT) ----
RECIPES += [
 ('loyalty-points-change', 'lpsalonapp', (20, 200), lambda: counter(52, 132, '#f6dcea', '#b85a8a') + plate(82, 124, 72, 'ร้านเสริมสวย', '#b85a8a') + soaps(150, 112) + doc2(84, 80, 'แต้ม 1,250', '#8a6abf')),
 ('wrongful-death-claim', 'wdclock', (98, 270), lambda: teaktable(184, 146, 100) + deskclock(160, 116) + doc2(150, 82, 'คำฟ้อง', '#2e4a7a') + daydial(240, '1', 'ปี', 146, '#c0392b')),
 ('shop-lease-takeover', 'szsold', (100, 140), lambda: signpost(118, 'เซ้งร้าน', 'สัญญา 3 ปี', '#c0392b')),
 ('prepaid-membership', 'fnclaim', (90, 270), lambda: shopclosed(158, 146, 96) + signpost(234, 'ร้องเรียน', 'สคบ.', '#3d7ea6')),
 ('booking-noshow-deposit', 'nsnailsalon', (40, 200), lambda: counter(50, 140, '#fde2ec', '#c85a8a') + plate(84, 124, 80, 'ร้านทำเล็บ', '#c85a8a') + bucket(150, 112, '#f29ab8') + doc2(84, 80, 'มัดจำ 30%', '#c85a8a')),
 ('wrongful-death-claim', 'wdshop', (30, 330), lambda: shutter(36, 84, 96, 62, 'ปิดร้าน') + teaktable(272, 146, 76) + calc(252, 116) + payslips(276, 116, 3) + doc2(258, 84, 'ขาดแรงงาน', '#c0392b')),
 ('child-support', 'kcpapa', (90, 270), lambda: teaktable(182, 146, 104) + familytree(140, 80) + doc2(210, 86, 'รับรองบุตร', '#3d7ea6') + deskclock(166, 116)),
 ('lost-cheque-crossing', 'xqchain', (30, 150), lambda: sidetable(84) + chequebook(84, 116) + crossplate(110, 82)),
 ('digital-records-scan', 'drbackoffice', (150, 232), lambda: teaktable(190, 146, 72) + monitor(190, 116)),
 ('cheque-endorse-aval', 'ybsign', (30, 160), lambda: counter(30, 120, '#e8eef6', '#2e4a7a') + plate(52, 124, 76, 'ธนาคาร', '#2e4a7a') + chequebook(116, 112)),
 ('broke-it-buy-it', 'bktoyaisle', (30, 120), lambda: shelfwall(34, 70, 86, 2) + brokenvase(100)),
 ('ai-shop-images', 'aiproductshoot', (30, 150), lambda: ringlight(56) + teaktable(116, 146, 56) + cakebox(116, 116)),
 ('agent-rights-expenses', 'pqhall', (220, 340), lambda: teaktable(276, 146, 84) + calc(256, 116) + payslips(282, 116, 2) + doc2(262, 84, 'ตั้งตัวแทน', '#3d7ea6')),
 ('vat-abbrev-invoice-agent', 'vsrepair', (90, 290), lambda: counter(104, 176, '#e8eef6', '#3a5a7a') + plate(152, 124, 80, 'ร้านซ่อมแอร์', '#3a5a7a') + register(236, 112) + wrench(136, 108)),
 ('counterfeit-cash-shop', 'cfnightcounter', (90, 140), lambda: signpost(112, 'ตรวจแบงก์', 'ก่อนรับ', '#c0392b')),
 ('gift-transfer-burden', 'ykenvelope', (230, 340), lambda: teaktable(282, 146, 70) + ringbox(270, 116) + doc2(266, 84, 'หนังสือยกให้', '#c85a8a')),
 ('wrongly-received-goods', 'qxbarn', (0, 0), lambda: barn(232, 146, 72)),
 ('business-partners', 'ptdebt', (190, 268), lambda: cementbags(206) + handtruck(254)),
 ('usufruct-habitation', 'uhoffice', (30, 120), lambda: teaktable(70, 146, 70) + landtitle(70, 104)),
 ('trade-credit-unpaid', 'tcstoreroom', (230, 260), lambda: pallets(246, 146, 1)),
]

# ชุด 5 ธ.ค. 69 (เย็น) v3 ตามภาพที่ผู้ใช้ชอบ: พื้นเรียบ · ของหลักชิ้นเดียวใหญ่ชัด · ป้ายขาตั้งตัวใหญ่อ่านง่าย · ไม่ทับคน/บับเบิล
# layout left (น้องม้วนซ้าย คนขวา): ของ x≈152 ป้าย x≈226 · layout right (คนซ้าย น้องม้วนขวา): ของ x≈196 ป้าย x≈124
def big(svg, cx, k, y=146):
    return f'<g transform="translate({cx} {y}) scale({k}) translate({-cx} {-y})">{svg}</g>'
def sign2(x, t1, t2, c, y=160):
    w = max(len(t1)*5.0, len(t2)*4.4) + 14
    return (shadow(x, y, 9, .16) + f'<rect x="{x-2}" y="{y-24}" width="4" height="24" rx="1" fill="#8a8f9a"/><g filter="{SH}"><rect x="{x-w/2:.0f}" y="{y-50}" width="{w:.0f}" height="28" rx="4" fill="#fff"/></g>'
            f'<rect x="{x-w/2:.0f}" y="{y-50}" width="{w:.0f}" height="5" rx="2" fill="{c}"/>'
            f'<text x="{x}" y="{y-35}" font-size="7.6" text-anchor="middle" fill="{c}" font-weight="900" font-family="sans-serif">{t1}</text>'
            f'<text x="{x}" y="{y-26}" font-size="6.6" text-anchor="middle" fill="#3a4659" font-weight="700" font-family="sans-serif">{t2}</text>')
def BOTTLES(x):
    cs = ['#e85a5a', '#f2b84a', '#5aa06a']
    return ''.join(f'<g filter="{SH}"><rect x="{x-20+i*14}" y="98" width="10" height="18" rx="2.5" fill="{c}"/></g><rect x="{x-17+i*14}" y="93" width="4" height="6" fill="#8a8f9a"/><rect x="{x-19+i*14}" y="104" width="8" height="5" fill="#fff" opacity=".85"/>' for i, c in enumerate(cs))

# พื้นหลังตามสถานที่ (ชั้นหลังสุด จางลงเล็กน้อย ให้ของหลักยังเด่น) · ผู้ใช้ขอ 5 ธ.ค. 69
def _blinds(x, y, w, h):
    return (f'<rect x="{x-3}" y="{y-3}" width="{w+6}" height="{h+6}" rx="2" fill="#fff"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#cfe9f7"/>'
            f'<path d="M{x} {y+h*.62:.0f}q{w*.3:.0f}-10 {w*.55:.0f}-4t{w*.45:.0f}-6v{h*.38+6:.0f}h-{w}z" fill="#a8d4a0"/>'
            + ''.join(f'<rect x="{x}" y="{y+i*6}" width="{w}" height="2.6" fill="#f4f1ea" opacity=".9"/>' for i in range(int(h*.45/6)+1))
            + f'<rect x="{x-5}" y="{y+h+2}" width="{w+10}" height="4" rx="1" fill="#e9e1d2"/>')
def _wain(c='#000', o=.05):
    return f'<rect x="0" y="112" width="360" height="34" fill="{c}" opacity="{o}"/><rect x="0" y="110" width="360" height="2.4" fill="#fff" opacity=".55"/>'
def _tiles(y0=80):
    return ''.join(f'<path d="M0 {y}h360" stroke="#fff" stroke-width="1.2" opacity=".7"/>' for y in range(y0, 146, 11)) + ''.join(f'<path d="M{x} {y0}v66" stroke="#fff" stroke-width="1.2" opacity=".7"/>' for x in range(0, 360, 16)) + f'<rect x="0" y="{y0}" width="360" height="{146-y0}" fill="#fff" opacity=".18"/>'
def _racks(x, w, rows=3):
    s = ''
    for r in range(rows):
        y = 64 + r*26
        s += f'<rect x="{x}" y="{y+22}" width="{w}" height="3" fill="#8a96a8"/>'
        for i in range(int(w/22)):
            hh = 14 + (i+r) % 3*3
            s += f'<rect x="{x+4+i*22}" y="{y+22-hh}" width="18" height="{hh}" rx="1" fill="#d2a36a"/><path d="M{x+4+i*22} {y+22-hh+5}h18" stroke="#b8864a" stroke-width="1"/>'
    return s + f'<rect x="{x-2}" y="60" width="3" height="86" fill="#6a768a"/><rect x="{x+w-1}" y="60" width="3" height="86" fill="#6a768a"/>'
def _panel_wood():
    return ''.join(f'<rect x="{x}" y="58" width="44" height="88" rx="2" fill="#8a5a3a" opacity=".16"/>' for x in range(4, 360, 50)) + '<rect x="0" y="52" width="360" height="5" fill="#6a4426" opacity=".25"/>'
def _seal(x, y, c='#c8a040'):
    return f'<circle cx="{x}" cy="{y}" r="15" fill="#fff" opacity=".85"/><circle cx="{x}" cy="{y}" r="12" fill="none" stroke="{c}" stroke-width="2"/><path d="M{x} {y-7}v14M{x-8} {y-3}h16M{x-8} {y-3}l-3 7h6zM{x+8} {y-3}l-3 7h6z" stroke="{c}" stroke-width="1.4" fill="none"/>'
def _doors(xs):
    return ''.join(f'<rect x="{x}" y="74" width="34" height="72" rx="1.5" fill="#c9a27a"/><rect x="{x+4}" y="78" width="26" height="30" rx="1" fill="#000" opacity=".06"/><circle cx="{x+28}" cy="112" r="1.8" fill="#8a6a3a"/><rect x="{x+10}" y="66" width="14" height="6" rx="1" fill="#fff"/>' for x in xs)
def _city():
    s = '<rect x="0" y="0" width="360" height="146" fill="#dff0fb" opacity=".55"/><circle cx="300" cy="40" r="14" fill="#fff4c4" opacity=".9"/>'
    for i, (x, w, h) in enumerate([(0, 40, 70), (44, 30, 92), (78, 46, 60), (232, 36, 84), (272, 44, 64), (320, 40, 96)]):
        s += f'<rect x="{x}" y="{146-h}" width="{w}" height="{h}" fill="#b8c8d8" opacity=".75"/>' + ''.join(f'<rect x="{x+5+(j%3)*(w-10)/3:.0f}" y="{146-h+6+(j//3)*12}" width="5" height="6" fill="#fff" opacity=".7"/>' for j in range(int(h/12)*3))
    return s + tree(128, 146) + tree(214, 146)
def _goldcase(x, w=76):
    s = f'<rect x="{x-w/2}" y="96" width="{w}" height="50" rx="2" fill="#7a1e1e"/><rect x="{x-w/2+4}" y="72" width="{w-8}" height="26" rx="2" fill="#fff7dc" opacity=".55" stroke="#e8c870" stroke-width="1.6"/>'
    for i in range(int((w-14)/12)):
        cx = x-w/2+11+i*12
        s += f'<path d="M{cx-4} 78q4 10 8 0" stroke="#e8b830" stroke-width="2" fill="none"/><circle cx="{cx}" cy="90" r="2.6" fill="#f2c94c"/>'
    return s + f'<rect x="{x-w/2+6}" y="104" width="{w-12}" height="3" fill="#e8c870" opacity=".8"/>'
def _goldbanner(x):
    return f'<rect x="{x-36}" y="56" width="72" height="14" rx="2" fill="#c0392b"/><rect x="{x-34}" y="58" width="68" height="10" rx="1.5" fill="none" stroke="#f2c94c" stroke-width=".9"/><text x="{x}" y="66.5" font-size="8" text-anchor="middle" fill="#f8d878" font-weight="900" font-family="sans-serif">ห้างทอง</text>'
def _breadshelf(x, w=78):
    s = ''
    for r in range(2):
        y = 92 + r*22
        s += f'<rect x="{x-w/2}" y="{y+12}" width="{w}" height="3.4" fill="#a8784a"/>'
        for i in range(int(w/16)):
            bx = x-w/2+4+i*16
            s += (f'<ellipse cx="{bx+6}" cy="{y+7}" rx="7" ry="5" fill="#d89a52"/><path d="M{bx+2} {y+5}l3 3M{bx+6} {y+4}l3 3" stroke="#f6d7a0" stroke-width="1"/>' if (i+r) % 2 == 0
                  else f'<path d="M{bx} {y+12}q6-14 12 0z" fill="#c8843e"/><path d="M{bx+4} {y+7}h4" stroke="#f6d7a0"/>')
    return s
def _awning(c1, c2, y=58):
    return ''.join(f'<path d="M{x} {y}h18v8q-4 5-9 0q-5 5-9 0z" fill="{c1 if (x//18) % 2 == 0 else c2}" opacity=".8"/>' for x in range(0, 360, 18))
def _menuboard(x, t, c='#2e5a4a'):
    return (f'<path d="M{x-24} 62l24-8 24 8" stroke="#6a5a4a" stroke-width="1"/><rect x="{x-32}" y="62" width="64" height="36" rx="3" fill="{c}"/><text x="{x}" y="74" font-size="8" text-anchor="middle" fill="#fff6dc" font-weight="900" font-family="sans-serif">{t}</text>'
            + ''.join(f'<rect x="{x-24}" y="{80+i*5}" width="{30-i*4}" height="1.8" fill="#fff6dc" opacity=".7"/><rect x="{x+14}" y="{80+i*5}" width="8" height="1.8" fill="#f2c94c"/>' for i in range(3)))
def _bigpot(x):
    return f'<rect x="{x-14}" y="100" width="28" height="22" rx="3" fill="#b8bcc4"/><rect x="{x-17}" y="98" width="34" height="4" rx="2" fill="#8a8f9a"/>' + steam(x, 94)
def _mirror(x):
    return (f'<rect x="{x-20}" y="66" width="40" height="44" rx="20" fill="#fbe4ee" stroke="#e8a8c0" stroke-width="2.4"/><rect x="{x-14}" y="72" width="28" height="32" rx="14" fill="#fff" opacity=".7"/>'
            + ''.join(f'<circle cx="{x-24+i*8}" cy="64" r="2" fill="#fff6c4"/>' for i in range(7)))
def _bottleshelf(x, w=70):
    cs = ['#f29ab8', '#c8a0e8', '#f8d0a0', '#a0d8d0', '#f2b8c8']
    s = ''
    for r in range(2):
        y = 94 + r*20
        s += f'<rect x="{x-w/2}" y="{y+12}" width="{w}" height="3" fill="#e8c8d4"/>'
        for i in range(int(w/11)):
            s += f'<rect x="{x-w/2+3+i*11}" y="{y+2+(i%2)*2}" width="7" height="{10-(i%2)*2}" rx="2" fill="{cs[(i+r)%5]}"/><rect x="{x-w/2+4.5+i*11}" y="{y-1+(i%2)*2}" width="4" height="3" fill="#8a8f9a"/>'
    return s
def _pegboard(x, w=80):
    s = f'<rect x="{x-w/2}" y="66" width="{w}" height="46" rx="2" fill="#d8b888"/>' + ''.join(f'<circle cx="{x-w/2+6+i*8}" cy="{70+j*8}" r=".8" fill="#a8885a"/>' for i in range(int(w/8)) for j in range(5))
    s += f'<path d="M{x-28} 72v22M{x-30} 72h4" stroke="#5a6a7a" stroke-width="2.4"/><path d="M{x-12} 72l2 24" stroke="#c0392b" stroke-width="3"/><circle cx="{x+8}" cy="84" r="9" fill="none" stroke="#3a3a42" stroke-width="3.4"/><path d="M{x+24} 74v18M{x+20} 74h8" stroke="#8a8f9a" stroke-width="2.4"/>'
    return s
def _tires(x):
    return ''.join(f'<ellipse cx="{x}" cy="{140-i*9}" rx="14" ry="5" fill="#2e2e36"/><ellipse cx="{x}" cy="{139-i*9}" rx="6" ry="2" fill="#5a5a62"/>' for i in range(4))
CUR = ('', '')
import hashlib as _hl
def _pick(n, salt=''):
    return int(_hl.md5((CUR[0] + ':' + CUR[1] + salt).encode()).hexdigest(), 16) % n
WALLS = ['#f6c89a', '#bfe0f2', '#cfe8c8', '#f2d0dc', '#e2d6f2', '#f6e6a8', '#c8ece6', '#f2dcc8']
def _tint(c, o=.16):
    return f'<rect x="0" y="0" width="360" height="146" fill="{c}" opacity="{o}"/>'
def _artframe(x, y, w=40, h=30, v=0):
    arts = [f'<rect x="{x+3}" y="{y+3}" width="{w-6}" height="{h-6}" fill="#cfe6f5"/><path d="M{x+4} {y+h-4}l{w*.3:.0f}-{h*.45:.0f} {w*.2:.0f} {h*.25:.0f} {w*.3:.0f}-{h*.3:.0f} 0 {h*.5:.0f}z" fill="#5a9e6f"/><circle cx="{x+w-10}" cy="{y+9}" r="3.4" fill="#f2c832"/>',
            f'<rect x="{x+3}" y="{y+3}" width="{w-6}" height="{h-6}" fill="#fde2ec"/><circle cx="{x+w*.35:.0f}" cy="{y+h*.5:.0f}" r="{h*.22:.0f}" fill="#e85a8a"/><rect x="{x+w*.5:.0f}" y="{y+h*.3:.0f}" width="{w*.3:.0f}" height="{h*.4:.0f}" fill="#3d7ea6"/>',
            f'<rect x="{x+3}" y="{y+3}" width="{w-6}" height="{h-6}" fill="#f6efe2"/><path d="M{x+6} {y+h-8}q{w*.2:.0f}-{h*.5:.0f} {w*.4:.0f} 0t{w*.4:.0f} 0" stroke="#e8833a" stroke-width="2.4" fill="none"/><circle cx="{x+w*.7:.0f}" cy="{y+10}" r="3" fill="#e8833a"/>']
    return f'<g filter="{SH}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1.5" fill="#fff"/></g>' + arts[v % 3]
def _clock(x, y, r=11):
    return f'<g filter="{SH}"><circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/></g><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#3a4a5a" stroke-width="2"/><path d="M{x} {y}v-{r*.6:.1f}M{x} {y}l{r*.45:.1f} {r*.2:.1f}" stroke="#3a4a5a" stroke-width="1.6" stroke-linecap="round"/>'
def _pendants(x, n=3, c='#f2c832'):
    return ''.join(f'<path d="M{x-24+i*24} 0v{40+(i%2)*8}" stroke="#5a5f6a"/><path d="M{x-31+i*24} {40+(i%2)*8}h14l-3-8h-8z" fill="{c}"/><circle cx="{x-24+i*24}" cy="{44+(i%2)*8}" r="9" fill="#fff6c8" opacity=".35"/>' for i in range(n))
def _wallshelf(x, y):
    return f'<rect x="{x-26}" y="{y}" width="52" height="3" fill="#a0683a"/>' + plant(x-14, y, .5) + f'<rect x="{x}" y="{y-14}" width="5" height="14" fill="#3d7ea6"/><rect x="{x+6}" y="{y-12}" width="5" height="12" fill="#e8833a"/><rect x="{x+12}" y="{y-15}" width="5" height="15" fill="#2e8a6a"/>'
def _poster(x, y, c='#3d7ea6'):
    return f'<g transform="rotate(-2 {x} {y+20})"><g filter="{SH}"><rect x="{x-16}" y="{y}" width="32" height="40" fill="#fff"/></g><rect x="{x-16}" y="{y}" width="32" height="12" fill="{c}"/><rect x="{x-11}" y="{y+17}" width="22" height="2" fill="#c8bfae"/><rect x="{x-11}" y="{y+22}" width="16" height="2" fill="#c8bfae"/><rect x="{x-11}" y="{y+27}" width="20" height="2" fill="#c8bfae"/><circle cx="{x}" cy="{y-1}" r="1.6" fill="#d9363e"/></g>'
def _hangplants(x):
    return ''.join(f'<path d="M{x-16+i*32} 0v{56+i*6}" stroke="#8a8f9a"/><path d="M{x-24+i*32} {56+i*6}h16l-3 9h-10z" fill="#c8744a"/><path d="M{x-21+i*32} {64+i*6}q-4 12-2 20M{x-12+i*32} {64+i*6}q4 10 2 16" stroke="#5aa06a" stroke-width="2.4" fill="none"/>' for i in range(2))
def _arch_window(x, y):
    return f'<path d="M{x-18} {y+40}v-26a18 18 0 0 1 36 0v26z" fill="#cfe6f5"/><path d="M{x-18} {y+40}v-26a18 18 0 0 1 36 0v26z M{x} {y-4}v44M{x-18} {y+20}h36" stroke="#fff" stroke-width="2.4" fill="none"/>'
def _sunset():
    return '<rect x="0" y="0" width="360" height="146" fill="#f6b88a" opacity=".35"/><circle cx="280" cy="64" r="18" fill="#ffd27a" opacity=".85"/>'
def _hills():
    return '<path d="M0 120q60-40 120-14t120-20t120 10v50h-360z" fill="#a8d0a0" opacity=".6"/><path d="M0 132q80-24 180-6t180-10v30h-360z" fill="#8ac48a" opacity=".5"/>'
def _clouds():
    return ''.join(f'<g fill="#fff" opacity=".85"><ellipse cx="{x}" cy="{y}" rx="16" ry="6"/><ellipse cx="{x+10}" cy="{y-4}" rx="10" ry="6"/></g>' for x, y in ((70, 34), (220, 26), (300, 46)))
def _street_awnings():
    return ''.join(f'<rect x="{x}" y="66" width="56" height="80" fill="{c}" opacity=".55"/><path d="M{x-2} 66h60l-4 10h-52z" fill="{d}" opacity=".7"/>' for x, c, d in ((0, '#f2e2c8', '#c0392b'), (60, '#e2ecf2', '#2e6a8a'), (240, '#f6e6c8', '#2e8a4a'), (300, '#f2d8e0', '#c85a8a')))
def _flag(x):
    return f'<path d="M{x} 146V58" stroke="#8a8f9a" stroke-width="2"/><path d="M{x} 60h26v6h-26zM{x} 66h26v6h-26zM{x} 72h26v6h-26zM{x} 78h26v6h-26zM{x} 84h26v6h-26z" fill="#fff"/><path d="M{x} 60h26v6h-26zM{x} 84h26v6h-26z" fill="#d9363e"/><path d="M{x} 72h26v6h-26z" fill="#2e4a7a"/><path d="M{x} 66h26v6h-26zM{x} 78h26v6h-26z" fill="#fff"/>'
def _rolldoor(x, w=70):
    return f'<rect x="{x}" y="70" width="{w}" height="76" fill="#a8aeb8"/>' + ''.join(f'<path d="M{x} {74+i*6}h{w}" stroke="#8a929c"/>' for i in range(12)) + f'<rect x="{x-4}" y="64" width="{w+8}" height="7" fill="#6a707a"/>'
def _highwin(n=4):
    return ''.join(f'<rect x="{20+i*90}" y="22" width="50" height="18" fill="#cfe6f5" opacity=".8"/><path d="M{45+i*90} 22v18" stroke="#fff" stroke-width="2"/>' for i in range(n))
def _neon(x, t, c='#f27ab8'):
    return f'<rect x="{x-26}" y="68" width="52" height="18" rx="9" fill="#2a2a38" opacity=".85"/><text x="{x}" y="81" font-size="9" text-anchor="middle" fill="{c}" font-weight="900" font-family="sans-serif">{t}</text>'
def _chalkprice(x):
    return f'<rect x="{x-24}" y="64" width="48" height="34" rx="2" fill="#2e3a34"/><rect x="{x-24}" y="64" width="48" height="34" rx="2" fill="none" stroke="#a0683a" stroke-width="2"/>' + ''.join(f'<rect x="{x-18}" y="{70+i*7}" width="{22-i*3}" height="1.8" fill="#fff" opacity=".8"/><rect x="{x+8}" y="{70+i*7}" width="8" height="1.8" fill="#f2c832"/>' for i in range(4))
def _utensils(x):
    return f'<rect x="{x-30}" y="72" width="60" height="3" fill="#8a8f9a"/>' + ''.join(f'<path d="M{x-24+i*12} 75v{14+(i%2)*6}" stroke="#8a8f9a" stroke-width="1.6"/><circle cx="{x-24+i*12}" cy="{91+(i%2)*6}" r="3" fill="#a8aeb8"/>' for i in range(5))
def _jars(x):
    return f'<rect x="{x-30}" y="96" width="60" height="3" fill="#a0683a"/>' + ''.join(f'<rect x="{x-26+i*13}" y="{82+(i%2)*2}" width="10" height="{14-(i%2)*2}" rx="2" fill="{c}" opacity=".85"/><rect x="{x-27+i*13}" y="{80+(i%2)*2}" width="12" height="3" rx="1" fill="#c0392b"/>' for i, c in enumerate(['#f2c832', '#e8833a', '#7ab86a', '#e8e0d0']))
def _curtain_drape(x0, x1):
    return f'<path d="M{x0} 52h{x1-x0}v10q-{(x1-x0)/4:.0f} 10-{(x1-x0)/2:.0f} 0q-{(x1-x0)/4:.0f} 10-{(x1-x0)/2:.0f} 0z" fill="#8a2a2a" opacity=".6"/>'
def _noticeb(x, y):
    return f'<g filter="{SH}"><rect x="{x-24}" y="{y}" width="48" height="32" rx="2" fill="#c8945a"/></g><rect x="{x-21}" y="{y+3}" width="42" height="26" fill="#e8c896"/><rect x="{x-17}" y="{y+6}" width="14" height="10" fill="#fff"/><rect x="{x+1}" y="{y+8}" width="14" height="12" fill="#fde2ec"/><rect x="{x-12}" y="{y+18}" width="12" height="8" fill="#e8f4ec"/>'
def _pat(kind, c):
    if kind == 0: return ''.join(f'<rect x="{x}" y="0" width="12" height="112" fill="{c}" opacity=".07"/>' for x in range(0, 360, 24))
    if kind == 1: return ''.join(f'<circle cx="{x+(y//14%2)*7}" cy="{y}" r="1.4" fill="{c}" opacity=".18"/>' for x in range(4, 360, 14) for y in range(6, 110, 14))
    if kind == 2: return ''.join(f'<path d="M0 {y}h360" stroke="{c}" stroke-opacity=".1"/>' for y in range(8, 112, 10)) + ''.join(f'<path d="M{x+(y//10%2)*12} {y-10}v10" stroke="{c}" stroke-opacity=".1"/>' for x in range(0, 360, 24) for y in range(18, 112, 10))
    if kind == 3: return f'<rect x="0" y="84" width="360" height="28" fill="{c}" opacity=".1"/><path d="M0 84h360" stroke="{c}" stroke-opacity=".25" stroke-width="2"/>' + ''.join(f'<path d="M{x} 86v26" stroke="{c}" stroke-opacity=".12"/>' for x in range(10, 360, 20))
    if kind == 4: return ''.join(f'<path d="M{x} 0l14 14-14 14-14-14z" fill="none" stroke="{c}" stroke-opacity=".08"/>' for x in range(0, 380, 28))
    return ''
def _bookshelf2(x):
    cs = ['#c0392b', '#3d7ea6', '#2e8a6a', '#e8c04a', '#8a6abf', '#e8833a']
    s_ = f'<rect x="{x-30}" y="62" width="60" height="50" fill="#8a5a32" opacity=".85"/>'
    for r in range(2):
        s_ += f'<rect x="{x-27}" y="{66+r*23}" width="54" height="20" fill="#5a3a24" opacity=".5"/>' + ''.join(f'<rect x="{x-25+i*7}" y="{70+r*23+(i%3)}" width="6" height="{16-(i%3)}" fill="{cs[(i+r)%6]}"/>' for i in range(7))
    return s_
def _whiteboard(x):
    return f'<rect x="{x-30}" y="64" width="60" height="38" rx="2" fill="#fff" stroke="#a8b0b8" stroke-width="2"/><path d="M{x-22} 76h22M{x-22} 84h34M{x-22} 92h16" stroke="#3d7ea6" stroke-width="2"/><path d="M{x+8} 74l8 8 10-12" stroke="#2e8a6a" stroke-width="2" fill="none"/><rect x="{x-20}" y="102" width="40" height="3" fill="#a8b0b8"/>'
def _citywin(x):
    return f'<rect x="{x-30}" y="62" width="60" height="44" fill="#cfe6f5"/>' + ''.join(f'<rect x="{x-28+i*12}" y="{106-h}" width="10" height="{h}" fill="#a8c0d8"/>' for i, h in enumerate((22, 34, 18, 28, 14))) + f'<path d="M{x-30} 62h60v44h-60zM{x} 62v44" stroke="#fff" stroke-width="3" fill="none"/>'
def _wallmap(x):
    return f'<rect x="{x-28}" y="64" width="56" height="38" fill="#f6efdc" stroke="#a0683a" stroke-width="2"/><path d="M{x-20} 72q10-4 16 4t18 0q6 6 0 14t-20 4q-12 2-14-8z" fill="#9ad08a"/><path d="M{x-26} 96q20-6 52 0" stroke="#8ab8e0" stroke-width="2" fill="none"/>'
def _tv(x):
    return f'<rect x="{x-24}" y="70" width="48" height="30" rx="2" fill="#2a2a32"/><rect x="{x-21}" y="73" width="42" height="24" fill="#4a6a8a"/><path d="M{x-14} 92l8-10 6 6 8-12 8 16z" fill="#7ab8a0" opacity=".7"/>'
def _stringlights(x0, x1, y=58):
    return f'<path d="M{x0} {y}q{(x1-x0)/2} 14 {x1-x0} 0" stroke="#5a5f6a" fill="none"/>' + ''.join(f'<circle cx="{x0+i*(x1-x0)/10:.0f}" cy="{y+4+(5 if 2<i<8 else 2)}" r="2.4" fill="{("#f8d878","#f2a0c0","#9ae0f0")[i%3]}"/>' for i in range(11))
def _lanternrow(x0, x1):
    return ''.join(f'<path d="M{x} 50v8" stroke="#5a5f6a"/><ellipse cx="{x}" cy="66" rx="7" ry="9" fill="{("#d9363e","#e8833a")[i%2]}"/><path d="M{x-7} 66h14" stroke="#f2c832"/>' for i, x in enumerate(range(int(x0), int(x1), 30)))
def _goodswall(x):
    return shelfwall(x-38, 66, 76, 2, ('#e85a5a', '#f2c832', '#7ab86a', '#3d7ea6', '#e8833a', '#c8a0e8'))
def _thaiframe(x):
    return f'<rect x="{x-26}" y="62" width="52" height="36" rx="2" fill="#c8902a"/><rect x="{x-22}" y="66" width="44" height="28" fill="#fff6dc"/><path d="M{x-14} 88l14-16 14 16z" fill="#c0392b"/><path d="M{x} 72v-4" stroke="#c8902a" stroke-width="2"/>'
def _numboard(x):
    return f'<rect x="{x-28}" y="64" width="56" height="22" rx="3" fill="#1e2a3a"/><text x="{x-12}" y="80" font-size="10" text-anchor="middle" fill="#ff7a5a" font-weight="900" font-family="sans-serif">A12</text><text x="{x+14}" y="80" font-size="8" text-anchor="middle" fill="#7af0a0" font-weight="900" font-family="sans-serif">→3</text>'
def _night():
    return '<rect x="0" y="0" width="360" height="146" fill="#2a3a6a" opacity=".35"/><circle cx="290" cy="40" r="10" fill="#fff6c8"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="1" fill="#fff"/>' for x, y in ((40, 20), (90, 40), (150, 18), (220, 30), (330, 22), (60, 56)))
def _dawn():
    return '<rect x="0" y="0" width="360" height="146" fill="#ffd8b0" opacity=".4"/><circle cx="60" cy="90" r="20" fill="#ffb870" opacity=".7"/>'
def _river():
    return '<path d="M0 128q90-8 180 0t180 0v18h-360z" fill="#8ac8e8" opacity=".6"/><path d="M20 134h30M120 132h40M260 134h30" stroke="#fff" opacity=".7"/>'
def _treerow():
    return ''.join(f'<circle cx="{x}" cy="{112-(i%2)*6}" r="{14+(i%3)*3}" fill="{("#7ab86a","#5aa06a","#8ac47a")[i%3]}" opacity=".7"/><rect x="{x-2}" y="{118-(i%2)*6}" width="4" height="26" fill="#8a5a32" opacity=".6"/>' for i, x in enumerate(range(10, 360, 46)))
def _mountains2():
    return '<path d="M0 118l50-40 40 26 50-46 60 50 50-30 60 28 50-20v80h-360z" fill="#9ab8c8" opacity=".55"/>'
# ---- BG v3: ผนังสองโทนสีชัด + พื้นหลายแบบ (ไม้/กระเบื้อง/หินขัด/พรม/หญ้า/ถนน) ไม่รก ----
WALL3 = [('#fde2c8', '#f0a868'), ('#cfe6f6', '#4f8fc8'), ('#d8efcf', '#6aac5a'), ('#fbd6e2', '#de7a9e'), ('#e3d8f6', '#8a72c8'),
         ('#fbecb4', '#d8a830'), ('#c8eee6', '#3aa596'), ('#f4dcc8', '#b87a50'), ('#dfe5f0', '#5f72a0'), ('#ffe2d6', '#e06a4a'),
         ('#eaf4d0', '#94b440'), ('#efe2d6', '#8a6448'), ('#2f4a6a', '#1e3450'), ('#3a6a5a', '#244a3e'), ('#f6f0e6', '#c8b8a0'), ('#ffd8a8', '#c8603a')]
def _sidx():   # ลำดับฉากในเรื่องเดียวกัน → 3 ฉากในเรื่องเดียวไม่ซ้ำสี/พื้น
    ks = [rr[1] for rr in RECIPES if rr[0] == CUR[0]]
    seen = []
    for k in ks:
        if k not in seen: seen.append(k)
    return seen.index(CUR[1]) if CUR[1] in seen else 0
def _spick(n, salt=''):
    return (int(_hl.md5((CUR[0] + salt).encode()).hexdigest(), 16) + _sidx() * (5 if n > 6 else 1)) % n
def _fl(kind, salt='f'):
    r = lambda n, sl='': _pick(n, salt + sl)
    if kind == 'wood':
        c = [('#e0b07a', '#c8925a'), ('#c08458', '#9a6440'), ('#ead2a8', '#c8a878'), ('#b07850', '#8a5a3a')][r(4, 'c')]
        g = f'<rect y="146" width="360" height="34" fill="{c[0]}"/>' + ''.join(f'<path d="M0 {y}h360" stroke="{c[1]}" stroke-width=".9"/>' for y in (153, 161, 170))
        g += ''.join(f'<path d="M{(x + i * 37) % 360} {y0}v{h}" stroke="{c[1]}" stroke-width=".9"/>' for i, (y0, h) in enumerate([(146, 7), (153, 8), (161, 9), (170, 10)]) for x in range(0, 360, 74))
        return g
    if kind == 'checker':
        c = [('#f6f2ea', '#3a4a5a'), ('#fbf6ee', '#c0563a'), ('#f6f2ea', '#5a8a6a'), ('#fff8f0', '#d89a3a')][r(4, 'c')]
        return f'<rect y="146" width="360" height="34" fill="{c[0]}"/>' + ''.join(f'<rect x="{x}" y="{y}" width="{18 if y < 158 else 20}" height="{12 if y < 158 else 22}" fill="{c[1]}" opacity=".42"/>' for y in (146, 158) for x in range((0 if y == 146 else 18), 380, 36 if y == 146 else 40))
    if kind == 'tiles':
        c = [('#e8e4dc', '#fff'), ('#d8e6ee', '#fff'), ('#eadccc', '#fff'), ('#dfe6d8', '#fff')][r(4, 'c')]
        return f'<rect y="146" width="360" height="34" fill="{c[0]}"/>' + ''.join(f'<path d="M0 {y}h360" stroke="{c[1]}" stroke-width="1.6"/>' for y in (156, 168)) + ''.join(f'<path d="M{x} 146l{(x - 180) * .12:.1f} 34" stroke="{c[1]}" stroke-width="1.6"/>' for x in range(10, 360, 30))
    if kind == 'terrazzo':
        b = ['#ece6da', '#e2e6ea', '#f0e2d8'][r(3, 'c')]
        cs = ('#c8a070', '#8aa0b8', '#d08a7a', '#9ab88a', '#5a5f6a')
        return f'<rect y="146" width="360" height="34" fill="{b}"/>' + ''.join(f'<circle cx="{(i * 47) % 360}" cy="{149 + (i * 13) % 29}" r="{.8 + (i % 3) * .5}" fill="{cs[i % 5]}" opacity=".7"/>' for i in range(70)) + '<rect y="146" width="360" height="5" fill="#fff" opacity=".35"/>'
    if kind == 'carpet':
        c = [('#7a9ac8', '#5a7aa8'), ('#c85a5a', '#a03a3a'), ('#7ab08a', '#5a8a6a'), ('#b8a0d0', '#9078b0'), ('#d8b06a', '#b08a4a')][r(5, 'c')]
        return f'<rect y="146" width="360" height="34" fill="{c[0]}"/><rect x="-4" y="150" width="368" height="26" fill="none" stroke="{c[1]}" stroke-width="2.4"/>' + ''.join(f'<circle cx="{x}" cy="{163}" r="1.6" fill="{c[1]}"/>' for x in range(12, 360, 24))
    if kind == 'concrete':
        return '<rect y="146" width="360" height="34" fill="#b8bcc2"/><rect y="146" width="360" height="6" fill="#fff" opacity=".25"/>' + ''.join(f'<path d="M{x} 146l{(x - 180) * .1:.1f} 34" stroke="#9aa0a8" stroke-width=".8"/>' for x in range(0, 360, 90)) + '<rect y="172" width="360" height="3" fill="#f2c832"/>'
    if kind == 'grass':
        g = ['#8cc86a', '#7ab85a', '#9ad078'][r(3, 'c')]
        return f'<rect y="146" width="360" height="34" fill="{g}"/>' + ''.join(f'<path d="M{x} {y}l-1.6-4M{x} {y}l1.4-4.4" stroke="#5a9a4a" stroke-width="1"/>' for x, y in ((i * 29 % 360, 152 + i * 7 % 26) for i in range(40))) + ''.join(f'<circle cx="{(i * 83) % 360}" cy="{156 + (i * 11) % 20}" r="1.6" fill="{("#fff", "#f2c832", "#f29ab8")[i % 3]}"/>' for i in range(9))
    if kind == 'paving':
        c = [('#d8b89a', '#b8987a'), ('#c8ccd4', '#a0a6b0'), ('#e0c8a8', '#c0a07a')][r(3, 'c')]
        return f'<rect y="146" width="360" height="34" fill="{c[0]}"/>' + ''.join(f'<path d="M0 {y}h360" stroke="{c[1]}"/>' for y in (152, 159, 167, 175)) + ''.join(f'<path d="M{x + (k % 2) * 9} {y}v{h}" stroke="{c[1]}"/>' for k, (y, h) in enumerate(((146, 6), (152, 7), (159, 8), (167, 8), (175, 5))) for x in range(0, 360, 18))
    if kind == 'herring':
        c = [('#d8a86a', '#b8884a'), ('#c89060', '#9a6a40'), ('#e8c898', '#c8a070')][r(3, 'c')]
        g = f'<rect y="146" width="360" height="34" fill="{c[0]}"/>'
        g += ''.join(f'<path d="M{x} {y}l9 5l9-5" stroke="{c[1]}" stroke-width="1.1" fill="none"/>' for x in range(-9, 360, 18) for y in (150, 158, 166, 174))
        return g
    if kind == 'hex':
        c = [('#f2f6f8', '#b8c8d4'), ('#f6efe6', '#d8b898'), ('#eef6ee', '#a8c8a8')][r(3, 'c')]
        g = f'<rect y="146" width="360" height="34" fill="{c[0]}"/>'
        g += ''.join(f'<path d="M{x+(k%2)*8} {146+k*8}l4-3h8l4 3l-4 3h-8z" stroke="{c[1]}" stroke-width="1" fill="none"/>' for k in range(5) for x in range(0, 360, 16))
        return g
    if kind == 'marble':
        b = ['#f4f2ee', '#eae6e2', '#f2eee8'][r(3, 'c')]
        g = f'<rect y="146" width="360" height="34" fill="{b}"/>' + ''.join(f'<path d="M{x} 146l{(x - 180) * .12:.1f} 34" stroke="#d8d2ca" stroke-width="1.2"/>' for x in range(0, 380, 60))
        g += ''.join(f'<path d="M{(i*71)%360} {150+(i*11)%24}q12-4 22 2t20-2" stroke="#c8c0b8" stroke-width=".7" fill="none"/>' for i in range(9))
        return g + '<rect y="146" width="360" height="4" fill="#fff" opacity=".5"/>'
    if kind == 'rug':
        base = _fl('wood', salt + 'rw')
        c = [('#c85a5a', '#f2c8a8'), ('#3d7ea6', '#c8e0f0'), ('#7a5ab0', '#e2d6f2'), ('#2e8a6a', '#cfe8c8')][r(4, 'c')]
        return base + f'<path d="M30 152h300l12 24H18z" fill="{c[0]}" opacity=".85"/><path d="M42 156h276l8 16H34z" fill="none" stroke="{c[1]}" stroke-width="1.6"/>'
    if kind == 'deck':
        c = [('#b8865a', '#8a5a32'), ('#a8a098', '#7a726a')][r(2, 'c')]
        return f'<rect y="146" width="360" height="34" fill="{c[0]}"/>' + ''.join(f'<path d="M0 {y}h360" stroke="{c[1]}" stroke-width="1.2"/>' for y in (152, 158, 165, 172)) + ''.join(f'<circle cx="{x}" cy="{y}" r=".8" fill="{c[1]}"/>' for x in range(20, 360, 60) for y in (149, 155, 161, 168))
    if kind == 'brickpave':
        c = [('#c8785a', '#a05a3e'), ('#b8a088', '#8a7460')][r(2, 'c')]
        return f'<rect y="146" width="360" height="34" fill="{c[0]}"/>' + ''.join(f'<path d="M0 {y}h360" stroke="{c[1]}"/>' for y in (152, 158, 165, 172)) + ''.join(f'<path d="M{x + (k % 2) * 12} {y}v{h}" stroke="{c[1]}"/>' for k, (y, h) in enumerate(((146, 6), (152, 6), (158, 7), (165, 7), (172, 8))) for x in range(0, 360, 24))
    if kind == 'road':
        return '<rect y="146" width="360" height="10" fill="#d8d2c6"/><rect y="155" width="360" height="2" fill="#a8a296"/><rect y="157" width="360" height="23" fill="#6a6f78"/>' + ''.join(f'<rect x="{x}" y="167" width="20" height="2.4" fill="#f6f2e6"/>' for x in range(6, 360, 40))
    return ''
_FL = {'office': ['wood', 'carpet', 'tiles', 'terrazzo', 'concrete'], 'home': ['wood', 'wood', 'tiles', 'checker', 'carpet'],
       'shop': ['checker', 'tiles', 'terrazzo', 'wood'], 'kitchen': ['checker', 'tiles'], 'gov': ['terrazzo', 'carpet', 'tiles', 'wood'],
       'court': ['wood', 'carpet', 'terrazzo'], 'warehouse': ['concrete'], 'condo': ['tiles', 'wood', 'terrazzo'],
       'outdoor': ['grass', 'paving', 'road', 'grass', 'paving'], 'gold': ['carpet', 'terrazzo', 'checker'],
       'bakery': ['checker', 'wood', 'tiles'], 'noodle': ['tiles', 'checker', 'paving'], 'cosmetic': ['terrazzo', 'checker', 'wood'], 'parts': ['concrete', 'tiles'], 'menu': ['tiles', 'checker', 'paving']}
_FLX = {'office': ['herring', 'marble', 'rug', 'hex'], 'home': ['herring', 'rug', 'hex', 'deck'], 'shop': ['hex', 'marble', 'brickpave'], 'kitchen': ['hex', 'terrazzo', 'herring'],
        'gov': ['marble', 'hex'], 'court': ['marble', 'herring', 'rug'], 'warehouse': ['deck', 'brickpave'], 'condo': ['marble', 'herring', 'rug', 'deck'], 'outdoor': ['brickpave', 'deck']}
_FLROT = {}
_FULLZ = None
def _fullzone():
    global _FULLZ
    if _FULLZ is None:
        _FULLZ = {}
        for rr in RECIPES:
            _FULLZ.setdefault((rr[0], rr[1]), rr[2][0] <= -20 and rr[2][1] >= 380)
    return _FULLZ.get(tuple(CUR), False)
WALLMAT = None
def _wall3(theme):
    global WALLMAT
    WALLMAT = None
    if theme in ('outdoor', 'warehouse'):
        return ''
    up, lo = WALL3[_spick(len(WALL3), 'w3')]
    dark = up.startswith(('#2', '#3'))
    split = (104, 112, 120)[_pick(3, 'sp')]
    m = _spick(7, 'wm') if theme not in ('court',) else 0
    if theme == 'kitchen' and m == 4:
        m = 3
    if m == 2:   # ผนังไม้ระแนง
        c = [('#e2c49c', '#c8a070'), ('#c8986a', '#a87848'), ('#efe0c8', '#d8c0a0'), ('#b8c8b0', '#98a890')][_pick(4, 'wd')]
        WALLMAT = 'wood'
        return (f'<rect width="360" height="146" fill="{c[0]}"/>' + ''.join(f'<path d="M{x} 0v146" stroke="{c[1]}" stroke-width="1.2"/>' for x in range(0, 360, 20))
                + ''.join(f'<path d="M{x+6} {20+(x*7)%90}v6" stroke="{c[1]}" stroke-width=".8"/>' for x in range(0, 360, 20)) + '<rect y="138" width="360" height="8" fill="#000" opacity=".06"/>')
    if m == 3:   # อิฐ
        c = [('#e8c4a8', '#f6e6d8'), ('#efe6dc', '#ffffff'), ('#d8a888', '#f0d4c0'), ('#e0d0c4', '#f6eee6')][_pick(4, 'bk')]
        WALLMAT = 'brick'
        g = f'<rect width="360" height="146" fill="{c[0]}"/>'
        for r in range(0, 16):
            y = r * 9.4
            g += f'<path d="M0 {y:.1f}h360" stroke="{c[1]}" stroke-width="1.4"/>' + ''.join(f'<path d="M{x + (r % 2) * 14} {y:.1f}v9.4" stroke="{c[1]}" stroke-width="1.4"/>' for x in range(0, 360, 28))
        return g
    if m == 4:   # กระเบื้องซับเวย์
        c = [('#f4f6f2', '#d8dcd6'), ('#dcefe8', '#b8d8cc'), ('#e2ecf6', '#bccde0'), ('#f6eadc', '#dccab4')][_pick(4, 'sw')]
        WALLMAT = 'tile'
        g = f'<rect width="360" height="146" fill="{c[0]}"/>'
        for r in range(0, 17):
            y = r * 9
            g += f'<path d="M0 {y}h360" stroke="{c[1]}" stroke-width=".9"/>' + ''.join(f'<path d="M{x + (r % 2) * 9} {y}v9" stroke="{c[1]}" stroke-width=".9"/>' for x in range(0, 360, 18))
        return g + f'<rect y="{split}" width="360" height="{146 - split}" fill="{lo}" opacity=".35"/>'
    if m == 5:   # หน้าต่างบานยาวเห็นวิว
        WALLMAT = 'window'
        sky = [('#cfe8f8', '#f6fbff'), ('#ffd8b0', '#fff2e0'), ('#2a3a6a', '#5a6aa0')][_pick(3, 'sk')]
        g = f'<rect width="360" height="146" fill="{up}" opacity=".9"/><defs><linearGradient id="skw{K}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/><stop offset="1" stop-color="{sky[1]}"/></linearGradient></defs>'
        g += '<rect x="14" y="22" width="332" height="84" fill="url(#skw' + K + ')"/>'
        bl = '#9ab0c8' if sky[0] != '#2a3a6a' else '#1e2a4a'
        g += ''.join(f'<rect x="{14+i*24}" y="{106-h}" width="20" height="{h}" fill="{bl}" opacity=".7"/>' for i, h in enumerate((30, 46, 22, 54, 34, 40, 26, 50, 30, 44, 24, 38, 48, 28)))
        if sky[0] == '#2a3a6a':
            g += ''.join(f'<rect x="{18+i*24+(i%3)*4}" y="{80-(i%4)*8}" width="3" height="3" fill="#ffe08a"/>' for i in range(13))
        g += ''.join(f'<rect x="{14+i*83}" y="22" width="4" height="84" fill="#f6f6f2"/>' for i in range(5)) + '<rect x="10" y="18" width="340" height="6" fill="#f6f6f2"/><rect x="10" y="104" width="340" height="7" fill="#e8e4dc"/>'
        return g + f'<rect y="{max(split, 116)}" width="360" height="{146 - max(split, 116)}" fill="{lo}" opacity=".5"/>'
    g = (f'<rect width="360" height="146" fill="{up}" opacity="{".75" if dark else ".9"}"/><rect y="{split}" width="360" height="{146 - split}" fill="{lo}" opacity=".55"/>'
         f'<rect y="{split - 2}" width="360" height="3" fill="#fff" opacity="{".35" if dark else ".7"}"/>')
    v = _pick(4, 'lt')
    if v == 0:   # มุมห้อง: ผนังข้างซ้ายเข้มกว่า
        g += f'<path d="M0 0L30 14V146L0 160z" fill="{lo}" opacity=".5"/><path d="M30 14V146" stroke="#fff" stroke-opacity=".4"/>'
    elif v == 1:   # แสงแดดส่องเฉียง
        g += '<path d="M250 0h46L210 146h-46z" fill="#fff" opacity=".16"/><path d="M310 0h22L250 146h-24z" fill="#fff" opacity=".12"/>'
    elif v == 2:   # แสงเย็นอุ่น
        g += '<rect width="360" height="146" fill="#ffb060" opacity=".1"/>'
    return g

# ---- ฉากสถานที่ (v5): ฉากหลังเล่าว่าอยู่ที่ไหน ไม่ใช่แค่ผนัง+ของแต่งชิ้นเดียว ----
def _pl_office(v):
    if v == 0:   # ออฟฟิศพาร์ทิชัน + หน้าต่างมู่ลี่
        g = '<rect x="20" y="26" width="320" height="56" fill="#dfeef8"/>' + ''.join(f'<path d="M20 {y}h320" stroke="#c8d8e4" stroke-width="2"/>' for y in range(30, 82, 6)) + ''.join(f'<rect x="{20+i*80}" y="26" width="3" height="56" fill="#f2f2ee"/>' for i in range(5))
        for i in range(6):
            x = 8 + i * 60
            g += f'<rect x="{x}" y="104" width="54" height="42" rx="2" fill="#a8b8c8"/><rect x="{x+16}" y="92" width="22" height="13" rx="1" fill="#2a3040"/><rect x="{x+18}" y="94" width="18" height="9" fill="#6aa6d6"/>'
        return g
    g = ''.join(f'<rect x="{10+i*58}" y="22" width="54" height="124" fill="#d8ecf6" opacity=".8"/><rect x="{10+i*58}" y="80" width="54" height="12" fill="#fff" opacity=".6"/>' for i in range(6))
    g += ''.join(f'<path d="M{10+i*58} 22v124" stroke="#a8b4c0" stroke-width="2"/>' for i in range(7)) + '<path d="M10 22h348" stroke="#a8b4c0" stroke-width="3"/>'
    return g + plant(40, 146, 1.1) + plant(320, 146, .9) + '<rect x="120" y="96" width="120" height="6" fill="#8a6a4a" opacity=".5"/>'
def _pl_gov(v):
    if v == 0:   # เคาน์เตอร์บริการหลายช่อง + ป้ายคิว
        g = '<rect x="0" y="108" width="360" height="38" fill="#c8b090"/><rect x="0" y="104" width="360" height="6" fill="#e8dcc8"/>'
        for i in range(5):
            x = 14 + i * 70
            g += f'<rect x="{x}" y="50" width="58" height="54" fill="#e6f0f6" stroke="#8a9aaa" stroke-width="2"/><circle cx="{x+29}" cy="44" r="7" fill="#2e4a7a"/><text x="{x+29}" y="47" font-size="8" text-anchor="middle" fill="#fff" font-weight="700">{i+1}</text>'
        return g + '<rect x="146" y="14" width="68" height="20" rx="3" fill="#1e2430"/><text x="180" y="29" font-size="12" text-anchor="middle" fill="#ff8a3a" font-family="monospace" font-weight="900">A 12</text>'
    g = ''.join(f'<rect x="{18+i*84}" y="24" width="16" height="122" fill="#f2ece2"/><rect x="{14+i*84}" y="20" width="24" height="8" fill="#e0d6c6"/><rect x="{14+i*84}" y="138" width="24" height="8" fill="#e0d6c6"/>' for i in range(5))
    return g + '<rect x="0" y="16" width="360" height="6" fill="#d8ccb8"/>' + _thaiframe(180) + _flag(110)
def _pl_court(v):
    if v == 0:   # บัลลังก์ศาล + ตราครุฑ (วงกลม)
        return ('<rect x="0" y="0" width="360" height="146" fill="#a07048" opacity=".35"/><rect x="40" y="88" width="280" height="58" fill="#6a4426"/><rect x="40" y="82" width="280" height="8" fill="#8a5a32"/>'
                + ''.join(f'<rect x="{56+i*70}" y="96" width="50" height="42" rx="2" fill="#7a5030"/>' for i in range(4))
                + '<circle cx="180" cy="48" r="20" fill="#e0b84a"/><circle cx="180" cy="48" r="14" fill="#c8982a"/><path d="M168 52q12-16 24 0" fill="#e0b84a"/>' + _flag(120) + _flag(232))
    return ('<rect x="0" y="0" width="360" height="146" fill="#8a5a32" opacity=".3"/>' + ''.join(f'<rect x="{6+i*44}" y="16" width="38" height="96" rx="2" fill="#a87a50" opacity=".55"/>' for i in range(8))
            + ''.join(f'<rect x="{10+i*90}" y="120" width="80" height="8" rx="2" fill="#6a4426"/><rect x="{10+i*90}" y="128" width="80" height="18" fill="#7a5232"/>' for i in range(4)))
def _pl_shop(v):
    cs = ('#e85a5a', '#f2c832', '#3d7ea6', '#5aa06a', '#e07f1f', '#a87ad8', '#5ac0c8')
    if v == 0:   # ชั้นสินค้าเต็มผนัง
        g = '<rect x="6" y="30" width="348" height="116" fill="#c89a6a" opacity=".55"/>'
        for r in range(3):
            y = 36 + r * 36
            g += f'<rect x="6" y="{y+28}" width="348" height="4" fill="#9a6a3a"/>' + ''.join(f'<rect x="{10+j*13}" y="{y+8+(j%3)*3}" width="10" height="{20-(j%3)*3}" rx="1" fill="{cs[(j+r)%7]}"/>' for j in range(26))
        return g
    return (''.join(f'<path d="M{60+i*120} 0v26" stroke="#5a5f6a"/><path d="M{50+i*120} 26h20l-4 10h-12z" fill="#2a2e38"/><circle cx="{60+i*120}" cy="38" r="3" fill="#ffe08a"/>' for i in range(3))
            + '<rect x="110" y="34" width="140" height="56" rx="3" fill="#2e3a34"/>' + ''.join(f'<path d="M122 {48+i*10}h{60+(i%2)*30}M{220} {48+i*10}h18" stroke="#f6f2e6" stroke-width="1.6"/>' for i in range(4))
            + '<rect x="0" y="112" width="360" height="34" fill="#a87a50" opacity=".6"/><rect x="0" y="108" width="360" height="5" fill="#e8dcc8"/>')
def _pl_home(v):
    if v == 0:   # โซฟา + โคมไฟ + หน้าต่างผ้าม่าน
        return ('<rect x="230" y="30" width="90" height="70" fill="#cfe8f8"/><path d="M275 30v70M230 65h90" stroke="#f6f6f2" stroke-width="3"/><path d="M222 26q14 40 4 80h-8zM328 26q-14 40-4 80h8z" fill="#e8a0a0"/>'
                + '<rect x="40" y="104" width="130" height="42" rx="8" fill="#7a9ac8"/><rect x="34" y="96" width="142" height="18" rx="8" fill="#8aaad8"/><rect x="46" y="88" width="36" height="20" rx="4" fill="#f2c832"/>'
                + '<path d="M200 146v-70" stroke="#5a5f6a" stroke-width="2"/><path d="M190 76h20l-4-16h-12z" fill="#f6e0b0"/>')
    return ('<rect x="30" y="60" width="300" height="86" fill="#a07a50" opacity=".65"/><rect x="30" y="56" width="300" height="6" fill="#c8a070"/><rect x="130" y="70" width="100" height="56" rx="2" fill="#1e2430"/><rect x="134" y="74" width="92" height="48" fill="#3a5a7a"/>'
            + ''.join(f'<rect x="{40+i*14}" y="{100-(i%3)*4}" width="10" height="{24+(i%3)*4}" fill="{("#e85a5a", "#3d7ea6", "#f2c832", "#5aa06a")[i%4]}"/>' for i in range(5)) + plant(300, 126, .8))
def _pl_kitchen(v):
    return ('<rect x="0" y="104" width="360" height="42" fill="#d8dcd6"/><rect x="0" y="100" width="360" height="5" fill="#a8b0b8"/><path d="M150 0h60l20 40h-100z" fill="#c8ccd2"/><rect x="130" y="40" width="100" height="6" fill="#a8b0b8"/>'
            + ''.join(f'<rect x="{20+i*70}" y="112" width="56" height="30" rx="2" fill="#eceee8" stroke="#c8ccc6"/><circle cx="{48+i*70}" cy="127" r="2" fill="#8a94a0"/>' for i in range(5)) + _utensils(60))
def _pl_warehouse(v):
    g = ''
    for i in range(4):
        x = 4 + i * 90
        g += f'<path d="M{x} 30v116M{x+84} 30v116" stroke="#3d6a9a" stroke-width="4"/>' + ''.join(f'<rect x="{x}" y="{y}" width="84" height="4" fill="#e07f1f"/>' for y in (60, 96, 132))
        for y in (36, 72, 108):
            g += ''.join(box(x + 14 + j * 28, y + 24, 22, 18 + (j % 2) * 4) for j in range(3))
    return g
def _pl_condo(v):
    g = '<rect x="0" y="0" width="360" height="146" fill="#efe6dc" opacity=".5"/>'
    for i in range(4):
        x = 20 + i * 90
        g += f'<rect x="{x}" y="50" width="44" height="96" fill="#a8784a"/><circle cx="{x+36}" cy="100" r="2" fill="#e0c080"/><rect x="{x+10}" y="38" width="24" height="9" rx="2" fill="#5a6470"/><text x="{x+22}" y="45" font-size="6" text-anchor="middle" fill="#fff">{301+i}</text>'
    return g + ''.join(f'<circle cx="{65+i*90}" cy="12" r="5" fill="#fff6d8"/>' for i in range(4))
def _pl_outdoor(v):
    if v == 0:   # ตึกแถวไทย
        cs = (('#f2d8b0', '#e07f1f'), ('#d8e6ee', '#3d7ea6'), ('#f6d0d0', '#c0392b'), ('#e0ecd0', '#2e8a6a'), ('#efe0f2', '#7a5ab0'))
        g = '<rect width="360" height="146" fill="#cfe8f8" opacity=".8"/>'
        for i, (b, a) in enumerate(cs):
            x = i * 72
            g += f'<rect x="{x}" y="34" width="72" height="112" fill="{b}" stroke="#fff" stroke-width="2"/>' + ''.join(f'<rect x="{x+10+j*20}" y="{44+r*26}" width="12" height="16" fill="#9ab8d0"/>' for j in range(3) for r in range(2))
            g += f'<path d="M{x} 96h72l-6 12h-60z" fill="{a}"/><rect x="{x+8}" y="108" width="56" height="38" fill="#7a8a9a"/>' + ''.join(f'<path d="M{x+8} {110+k*5}h56" stroke="#9aa8b4" stroke-width=".8"/>' for k in range(7))
        return g
    g = '<rect width="360" height="146" fill="#dff0fb" opacity=".8"/>' + _clouds()
    for i in range(5):
        x = 6 + i * 72
        c = ('#e85a5a', '#3d7ea6', '#f2c832', '#2e8a6a', '#e07f1f')[i]
        g += f'<path d="M{x} 86l30-20l30 20z" fill="{c}"/><path d="M{x+4} 86v60M{x+56} 86v60" stroke="#5a5f6a" stroke-width="2"/><rect x="{x+4}" y="112" width="52" height="8" fill="#c89a6a"/>' + ''.join(f'<circle cx="{x+12+k*9}" cy="108" r="3.6" fill="{("#f29a2a", "#5aa06a", "#e85a5a")[k%3]}"/>' for k in range(5))
    return g
_PL = {'office': _pl_office, 'gov': _pl_gov, 'court': _pl_court, 'shop': _pl_shop, 'home': _pl_home, 'kitchen': _pl_kitchen, 'warehouse': _pl_warehouse, 'condo': _pl_condo, 'outdoor': _pl_outdoor}

# ---- ฉากสถานที่เพิ่ม (v6): ธีมละ +2 แบบ ----
def _x_office_open():
    g = '<rect x="10" y="20" width="150" height="80" rx="3" fill="#fff" stroke="#c8ccd2" stroke-width="3"/>' + ''.join(f'<path d="M24 {36+i*14}h{60+(i%2)*50}" stroke="{("#3d7ea6", "#c0392b", "#2e8a6a", "#e07f1f", "#7a5ab0")[i]}" stroke-width="2.4"/>' for i in range(5))
    g += '<rect x="200" y="16" width="150" height="90" fill="#d8ecf6"/><path d="M275 16v90M200 61h150" stroke="#f2f2ee" stroke-width="4"/><rect x="196" y="12" width="158" height="98" fill="none" stroke="#a8b4c0" stroke-width="3"/>'
    return g + '<rect x="0" y="118" width="360" height="28" fill="#c8b8a0" opacity=".5"/>' + plant(184, 146, 1.0)
def _x_office_lounge():
    return ('<rect x="0" y="0" width="360" height="146" fill="#2e3a4a" opacity=".12"/>' + ''.join(f'<circle cx="{40+i*70}" cy="20" r="10" fill="#fff6d8"/><path d="M{40+i*70} 0v10" stroke="#5a5f6a"/>' for i in range(5))
            + '<rect x="20" y="96" width="120" height="50" rx="10" fill="#e07f1f"/><rect x="14" y="86" width="132" height="20" rx="10" fill="#f29a3a"/><rect x="220" y="40" width="110" height="64" rx="3" fill="#1e2430"/><rect x="226" y="46" width="98" height="52" fill="#3a6a9a"/>' + plant(180, 146, 1.2))
def _x_gov_wait():
    g = '<rect x="20" y="30" width="110" height="70" rx="2" fill="#c8a070"/>' + ''.join(f'<rect x="{28+(i%3)*34}" y="{38+(i//3)*30}" width="28" height="24" fill="{("#fff", "#fff6c8", "#e8f4ff")[i%3]}"/>' for i in range(6))
    g += '<rect x="160" y="112" width="190" height="8" rx="2" fill="#3d7ea6"/>' + ''.join(f'<rect x="{164+i*36}" y="94" width="30" height="20" rx="4" fill="#5a8ac8"/><path d="M{170+i*36} 120v26M{188+i*36} 120v26" stroke="#5a5f6a" stroke-width="2"/>' for i in range(5))
    return g + '<rect x="200" y="20" width="110" height="40" rx="3" fill="#1e2430"/><text x="255" y="46" font-size="14" text-anchor="middle" fill="#7ae0a0" font-family="monospace" font-weight="900">B 07</text>'
def _x_gov_hall():
    return ('<path d="M0 0h360v40H0z" fill="#e8dcc8"/>' + ''.join(f'<rect x="{10+i*72}" y="40" width="52" height="106" fill="#efe6d8"/><path d="M{10+i*72} 40h52v14h-52z" fill="#d8ccb8"/><rect x="{20+i*72}" y="70" width="32" height="40" fill="#c8dcec"/>' for i in range(5))
            + _flag(100) + _flag(270))
def _x_court_hall():
    return ('<rect width="360" height="146" fill="#e8dcc8" opacity=".6"/>' + ''.join(f'<rect x="{20+i*90}" y="40" width="50" height="106" fill="#7a5030"/><rect x="{26+i*90}" y="46" width="38" height="44" fill="#8a603c"/><circle cx="{62+i*90}" cy="100" r="2" fill="#e0c080"/><rect x="{24+i*90}" y="26" width="42" height="10" rx="2" fill="#2e4a7a"/><text x="{45+i*90}" y="34" font-size="6" text-anchor="middle" fill="#fff">ห้อง {i+1}</text>' for i in range(4))
            + '<rect x="0" y="136" width="360" height="10" fill="#b8a080"/>')
def _x_court_steps():
    return ('<rect width="360" height="146" fill="#dff0fb" opacity=".8"/>' + ''.join(f'<rect x="{60+i*44}" y="30" width="18" height="90" fill="#f6f2ea"/>' for i in range(6))
            + '<path d="M40 30L180 4L320 30z" fill="#e8e2d6"/><rect x="40" y="28" width="280" height="6" fill="#d8ccb8"/>' + ''.join(f'<rect x="{20-i*6}" y="{120+i*8}" width="{320+i*12}" height="8" fill="{("#e8e2d6", "#ddd6c8", "#d0c8b8")[i]}"/>' for i in range(3)))
def _x_shop_window():
    g = '<rect x="0" y="16" width="360" height="100" fill="#cfe8f8"/>'
    g += ''.join(f'<rect x="{i*60}" y="{40+(i%3)*10}" width="56" height="{76-(i%3)*10}" fill="{("#f2d8b0", "#d8e6ee", "#f6d0d0", "#e0ecd0", "#efe0f2", "#f2e6c8")[i]}"/>' for i in range(6))
    g += ''.join(f'<rect x="{i*90}" y="16" width="5" height="100" fill="#5a5f6a"/>' for i in range(5)) + '<rect x="0" y="12" width="360" height="6" fill="#5a5f6a"/><rect x="0" y="114" width="360" height="6" fill="#5a5f6a"/>'
    return g + '<path d="M0 0h360v14H0z" fill="#e85a5a"/>' + ''.join(f'<path d="M{i*30} 14l15 10l15-10" fill="#e85a5a"/>' for i in range(12))
def _x_shop_market():
    g = '<rect width="360" height="146" fill="#2a2e38" opacity=".18"/>' + ''.join(f'<path d="M{i*24} {10+(i%2)*6}q12 8 24 0" stroke="#5a5f6a" fill="none"/><circle cx="{i*24+12}" cy="{16+(i%2)*3}" r="3" fill="{("#ffe08a", "#f2a0c8", "#8ad0f0")[i%3]}"/>' for i in range(15))
    for i in range(4):
        x = 10 + i * 88
        g += f'<rect x="{x}" y="60" width="78" height="86" fill="#c89a6a" opacity=".7"/><rect x="{x}" y="50" width="78" height="12" fill="{("#e85a5a", "#3d7ea6", "#2e8a6a", "#e07f1f")[i]}"/>' + ''.join(f'<circle cx="{x+10+k*12}" cy="96" r="5" fill="{("#f29a2a", "#e8c040", "#e85a3a", "#7ac08a")[k%4]}"/>' for k in range(6))
    return g
def _x_home_dining():
    return (''.join(f'<path d="M{110+i*70} 0v30" stroke="#5a5f6a"/><path d="M{98+i*70} 30h24l-4 12h-16z" fill="#e8a040"/>' for i in range(3))
            + '<rect x="70" y="96" width="220" height="8" rx="2" fill="#a07048"/><path d="M80 104v42M280 104v42" stroke="#7a5030" stroke-width="5"/>' + ''.join(f'<rect x="{90+i*60}" y="80" width="26" height="40" rx="3" fill="#c89a6a"/>' for i in range(4))
            + '<rect x="10" y="30" width="50" height="70" fill="#cfe8f8"/><path d="M35 30v70" stroke="#fff" stroke-width="3"/>')
def _x_home_bedroom():
    return ('<rect x="80" y="70" width="200" height="76" rx="6" fill="#f6f0e6"/><rect x="80" y="50" width="200" height="30" rx="6" fill="#a87a50"/><rect x="100" y="76" width="60" height="18" rx="6" fill="#fff"/><rect x="200" y="76" width="60" height="18" rx="6" fill="#fff"/><rect x="80" y="100" width="200" height="46" fill="#8ab0d8"/>'
            + '<rect x="20" y="96" width="44" height="50" fill="#c89a6a"/><path d="M42 96v-24" stroke="#5a5f6a" stroke-width="2"/><path d="M32 72h20l-4-14h-12z" fill="#f6e0b0"/><rect x="300" y="24" width="50" height="60" fill="#cfe8f8"/>')
def _x_outdoor_park():
    g = '<rect width="360" height="146" fill="#cfeef8" opacity=".8"/>' + _clouds() + _hills()
    g += ''.join(tree(30 + i * 100, 146, '#5aa06a') for i in range(4))
    return g + ''.join(f'<rect x="{70+i*100}" y="120" width="40" height="5" fill="#a07048"/><path d="M{74+i*100} 125v12M{106+i*100} 125v12" stroke="#5a5f6a" stroke-width="2"/>' for i in range(3))
def _x_outdoor_canal():
    g = '<rect width="360" height="146" fill="#ffe8c8" opacity=".8"/>' + ''.join(f'<rect x="{i*60}" y="{40+(i%2)*14}" width="54" height="{70-(i%2)*14}" fill="{("#c8a070", "#d8b890", "#b88a5a")[i%3]}"/><path d="M{i*60-4} {40+(i%2)*14}l31-16l31 16z" fill="#8a5a32"/>' for i in range(6))
    return g + '<rect x="0" y="110" width="360" height="36" fill="#6aa6d6"/>' + ''.join(f'<path d="M{i*40} {120+(i%2)*8}q10-4 20 0" stroke="#fff" stroke-opacity=".6" fill="none"/>' for i in range(9)) + '<path d="M120 124h60l-8 8h-44z" fill="#a0683a"/>'
def _x_condo_lobby():
    return ('<rect width="360" height="146" fill="#f2ece2" opacity=".6"/><rect x="20" y="40" width="110" height="70" fill="#c8ccd2"/>' + ''.join(f'<rect x="{24+(i%5)*21}" y="{44+(i//5)*21}" width="18" height="18" fill="#e8eaee" stroke="#a8b0ba"/>' for i in range(15))
            + '<rect x="200" y="96" width="150" height="50" fill="#a07048"/><rect x="196" y="90" width="158" height="8" fill="#c8a070"/><rect x="240" y="20" width="70" height="20" rx="3" fill="#3a3f4a"/><text x="275" y="34" font-size="9" text-anchor="middle" fill="#ffe08a">LOBBY</text>' + plant(170, 146, 1.1))
def _x_condo_pool():
    return ('<rect width="360" height="146" fill="#dff0fb" opacity=".8"/>' + _clouds() + ''.join(f'<rect x="{20+i*80}" y="{20+(i%2)*10}" width="60" height="{100-(i%2)*10}" fill="#e8eef4"/>' + ''.join(f'<rect x="{26+i*80+k*18}" y="{30+(i%2)*10+r*16}" width="12" height="10" fill="#9ab8d0"/>' for k in range(3) for r in range(5)) for i in range(4))
            + '<rect x="0" y="118" width="360" height="28" fill="#5ac0d8"/>' + ''.join(f'<path d="M{i*36} 126q9-4 18 0" stroke="#fff" fill="none"/>' for i in range(10)))
def _x_wh_dock():
    return (''.join(f'<rect x="{10+i*118}" y="30" width="100" height="100" fill="#a8b0ba"/>' + ''.join(f'<path d="M{10+i*118} {34+k*8}h100" stroke="#8a94a0"/>' for k in range(12)) for i in range(3))
            + '<rect x="0" y="130" width="360" height="16" fill="#e0b040"/>' + ''.join(f'<path d="M{i*24} 130l12 16" stroke="#2a2e38" stroke-width="6"/>' for i in range(16)))
def _x_wh_crates():
    g = ''
    for i in range(6):
        x = 6 + i * 60
        h = 2 + (i % 3)
        g += ''.join(box(x + 26, 146 - k * 26, 46, 24) for k in range(h))
    return g
def _x_kitchen_shelf():
    return ('<rect x="0" y="40" width="360" height="5" fill="#a07048"/><rect x="0" y="76" width="360" height="5" fill="#a07048"/>'
            + ''.join(f'<rect x="{14+i*30}" y="{22+(i%2)*2}" width="20" height="{18-(i%2)*2}" rx="3" fill="{("#e85a5a", "#f2c832", "#5aa06a", "#3d7ea6", "#e07f1f")[i%5]}"/>' for i in range(12))
            + ''.join(f'<ellipse cx="{30+i*50}" cy="70" rx="16" ry="6" fill="#8a94a0"/><rect x="{14+i*50}" y="60" width="32" height="10" fill="#a8b0ba"/>' for i in range(7))
            + '<rect x="0" y="104" width="360" height="42" fill="#d8dcd6"/><rect x="0" y="100" width="360" height="5" fill="#a8b0ba"/>')
_PLX = {'office': [_x_office_open, _x_office_lounge], 'gov': [_x_gov_wait, _x_gov_hall], 'court': [_x_court_hall, _x_court_steps],
        'shop': [_x_shop_window, _x_shop_market], 'home': [_x_home_dining, _x_home_bedroom], 'outdoor': [_x_outdoor_park, _x_outdoor_canal],
        'condo': [_x_condo_lobby, _x_condo_pool], 'warehouse': [_x_wh_dock, _x_wh_crates], 'kitchen': [_x_kitchen_shelf]}

# ---- ฉากสถานที่ v7: เพิ่มอีกธีมละ 2–3 แบบ + บรรยากาศ (ฝน/พลบค่ำ/กลางคืน) ----
def _y_bank():
    g = '<rect x="0" y="100" width="360" height="46" fill="#2e4a7a" opacity=".85"/><rect x="0" y="96" width="360" height="6" fill="#e0b84a"/>'
    g += ''.join(f'<rect x="{20+i*85}" y="40" width="64" height="56" fill="#dfeef8" stroke="#2e4a7a" stroke-width="2"/><rect x="{30+i*85}" y="30" width="44" height="10" rx="2" fill="#2e4a7a"/><text x="{52+i*85}" y="38" font-size="6" text-anchor="middle" fill="#fff">ช่อง {i+1}</text>' for i in range(4))
    return g + '<rect x="130" y="6" width="100" height="18" rx="3" fill="#e0b84a"/><text x="180" y="19" font-size="9" text-anchor="middle" fill="#2e4a7a" font-weight="900">ธนาคาร</text>'
def _y_library():
    cs = ('#e85a5a', '#f2c832', '#5aa06a', '#3d7ea6', '#e07f1f', '#a87ad8', '#5ac0c8')
    g = ''
    for i in range(3):
        x = 10 + i * 120
        g += f'<rect x="{x}" y="20" width="100" height="110" fill="#e8d8c0"/>' + ''.join(f'<rect x="{x+4+(k%12)*8}" y="{26+(k//12)*27+(k%3)*2}" width="6" height="{22-(k%3)*2}" fill="{cs[k%7]}" opacity=".35"/>' for k in range(48)) + ''.join(f'<rect x="{x}" y="{48+r*27}" width="100" height="3" fill="#a87a50"/>' for r in range(4))
    return g
def _y_cowork():
    return ('<rect x="0" y="0" width="360" height="110" fill="#e6f2ea"/>' + ''.join(f'<rect x="{14+i*86}" y="14" width="74" height="70" fill="#cfe8f8"/><path d="M{51+i*86} 14v70" stroke="#fff" stroke-width="2"/>' for i in range(4))
            + ''.join(f'<path d="M{50+i*86} 0v18" stroke="#5a5f6a"/><path d="M{40+i*86} 18h20l-4 10h-12z" fill="#f2c832"/>' for i in range(4)) + plant(26, 146, 1.3) + plant(334, 146, 1.1) + '<path d="M0 6q20 10 40 0t40 0" stroke="#5aa06a" stroke-width="3" fill="none"/>')
def _y_cafe():
    return ('<rect x="0" y="0" width="360" height="146" fill="#4a3a2e" opacity=".22"/><rect x="40" y="20" width="130" height="66" rx="3" fill="#2e3a34"/>' + ''.join(f'<path d="M52 {34+i*12}h{70-(i%2)*20}M140 {34+i*12}h18" stroke="#f6f2e6" stroke-width="1.6"/>' for i in range(4))
            + '<rect x="200" y="96" width="160" height="50" fill="#8a5a32"/><rect x="196" y="90" width="168" height="8" fill="#c8a070"/>' + ''.join(f'<path d="M{220+i*44} 0v30" stroke="#5a5f6a"/><circle cx="{220+i*44}" cy="34" r="6" fill="#ffe08a"/>' for i in range(3))
            + ''.join(f'<rect x="{214+i*24}" y="{74-(i%2)*4}" width="10" height="{16+(i%2)*4}" rx="2" fill="{("#e8dcc8", "#c8a070", "#f6f2e6")[i%3]}"/>' for i in range(6)))
def _y_mall():
    g = '<rect width="360" height="146" fill="#f2f2ee"/><path d="M0 0h360v14H0z" fill="#d8dcd6"/>' + ''.join(f'<circle cx="{30+i*60}" cy="8" r="4" fill="#fff6d8"/>' for i in range(6))
    for i in range(4):
        x = 6 + i * 90
        c = ('#e85a8a', '#3d7ea6', '#2e8a6a', '#e07f1f')[i]
        g += f'<rect x="{x}" y="30" width="80" height="116" fill="#fff"/><rect x="{x}" y="30" width="80" height="14" fill="{c}"/><rect x="{x+6}" y="52" width="68" height="70" fill="#dff0fb" opacity=".8"/>' + ''.join(f'<rect x="{x+14+k*18}" y="{96-(k%2)*10}" width="12" height="{26+(k%2)*10}" fill="{c}" opacity=".5"/>' for k in range(3))
    return g
def _y_balcony():
    return ('<rect width="360" height="146" fill="#ffd8b0" opacity=".7"/>' + ''.join(f'<rect x="{i*44}" y="{36+(i*17)%30}" width="38" height="{110-(i*17)%30}" fill="#c8a8b8" opacity=".6"/>' for i in range(9))
            + '<circle cx="300" cy="40" r="18" fill="#ffb060"/><rect x="0" y="104" width="360" height="5" fill="#5a5f6a"/>' + ''.join(f'<path d="M{i*20} 108v38" stroke="#5a5f6a" stroke-width="2"/>' for i in range(19)) + plant(30, 104, 1.0) + plant(330, 104, .9))
def _y_terrace():
    return ('<rect width="360" height="146" fill="#dff0fb" opacity=".8"/>' + _clouds() + '<path d="M0 50h360" stroke="#a0683a" stroke-width="5"/>' + ''.join(f'<path d="M{i*40} 50v96" stroke="#a0683a" stroke-width="4"/>' for i in range(10))
            + ''.join(f'<path d="M{i*40+10} 50q10 16 20 0" stroke="#5aa06a" stroke-width="3" fill="none"/><circle cx="{i*40+20}" cy="60" r="3" fill="#e85a8a"/>' for i in range(9)))
def _y_gov_front():
    return ('<rect width="360" height="146" fill="#dff0fb" opacity=".8"/>' + _clouds() + '<rect x="40" y="40" width="280" height="106" fill="#f6f2ea"/><path d="M30 40l150-30l150 30z" fill="#c0392b"/><path d="M60 40l120-22l120 22z" fill="#e0b84a"/>'
            + ''.join(f'<rect x="{60+i*42}" y="60" width="22" height="86" fill="#e8e2d6"/>' for i in range(6)) + _flag(20) + _flag(332))
def _y_gov_counter2():
    return ('<rect x="0" y="0" width="360" height="30" fill="#c8a070"/>' + ''.join(f'<path d="M{i*24} 30l12-14l12 14z" fill="#e0b84a"/>' for i in range(15))
            + '<rect x="0" y="100" width="360" height="46" fill="#c8b090"/><rect x="0" y="96" width="360" height="5" fill="#e8dcc8"/>' + ''.join(f'<rect x="{30+i*110}" y="52" width="80" height="44" fill="#e6f0f6" stroke="#8a9aaa" stroke-width="2"/><rect x="{44+i*110}" y="104" width="52" height="8" rx="2" fill="#fff"/>' for i in range(3)))
def _y_court_lib():
    cs = ('#7a1e2e', '#2e4a7a', '#3a5a3a', '#6a4426')
    g = '<rect width="360" height="146" fill="#6a4426" opacity=".25"/>'
    for i in range(4):
        x = 6 + i * 90
        g += f'<rect x="{x}" y="14" width="80" height="120" fill="#8a5a32" opacity=".7"/>' + ''.join(f'<rect x="{x+4+(k%9)*8}" y="{20+(k//9)*30}" width="7" height="24" fill="{cs[k%4]}"/><rect x="{x+4+(k%9)*8}" y="{28+(k//9)*30}" width="7" height="2" fill="#e0b84a"/>' for k in range(36))
    return g
def _y_rain():
    g = '<rect width="360" height="146" fill="#8a9aaa" opacity=".6"/>' + ''.join(f'<rect x="{i*60}" y="{30+(i%2)*14}" width="54" height="{116-(i%2)*14}" fill="#a8b4c0"/>' + ''.join(f'<rect x="{i*60+8+k*16}" y="{44+(i%2)*14+r*18}" width="10" height="10" fill="#ffe08a" opacity=".7"/>' for k in range(3) for r in range(3)) for i in range(6))
    return g + ''.join(f'<path d="M{(i*37)%360} {(i*23)%140}l-4 10" stroke="#fff" stroke-opacity=".6"/>' for i in range(60))
def _y_nightmarket():
    g = '<rect width="360" height="146" fill="#1e2440"/>' + ''.join(f'<circle cx="{(i*53)%360}" cy="{(i*17)%40+4}" r="1" fill="#fff"/>' for i in range(20))
    g += ''.join(f'<path d="M{i*30} {20+(i%2)*6}q15 8 30 0" stroke="#5a5f6a" fill="none"/><ellipse cx="{i*30+15}" cy="{30+(i%2)*3}" rx="5" ry="6" fill="#e85a3a"/>' for i in range(12))
    for i in range(4):
        x = 8 + i * 88
        g += f'<rect x="{x}" y="70" width="78" height="76" fill="#3a3040"/><rect x="{x}" y="60" width="78" height="12" fill="{("#e85a5a", "#f2c832", "#5aa06a", "#e07f1f")[i]}"/><rect x="{x+6}" y="80" width="66" height="20" fill="#ffe08a" opacity=".6"/>'
    return g
def _y_beach():
    return ('<rect width="360" height="100" fill="#bfe6fb"/><rect y="70" width="360" height="40" fill="#5ac0d8"/>' + ''.join(f'<path d="M{i*40} {84+(i%2)*6}q10-4 20 0" stroke="#fff" fill="none"/>' for i in range(9))
            + '<rect y="108" width="360" height="38" fill="#f2dca8"/><circle cx="300" cy="30" r="16" fill="#ffe08a"/><path d="M40 108q4-40 10-60" stroke="#8a5a32" stroke-width="4" fill="none"/><path d="M50 48q-20 0-30 10M50 48q20-4 30 6M50 48q-6-14-20-16M50 48q10-14 24-12" stroke="#5aa06a" stroke-width="5" fill="none"/>')
def _y_rooftop():
    return ('<rect width="360" height="146" fill="#2a3a6a"/>' + ''.join(f'<rect x="{i*40}" y="{60+(i*13)%40}" width="34" height="{86-(i*13)%40}" fill="#1e2a4a"/>' + ''.join(f'<rect x="{i*40+6+k*10}" y="{70+(i*13)%40+r*12}" width="5" height="5" fill="#ffe08a" opacity=".8"/>' for k in range(3) for r in range(3)) for i in range(9))
            + '<circle cx="60" cy="30" r="12" fill="#f6f2d8"/>' + '<path d="M0 110q90-12 180 0t180 0" stroke="#ffe08a" stroke-opacity=".7" fill="none"/>' + ''.join(f'<circle cx="{i*30+15}" cy="{108-(i%3)}" r="2.6" fill="#ffe08a"/>' for i in range(12)))
def _y_cold():
    return ('<rect width="360" height="146" fill="#cfe8f8" opacity=".8"/>' + ''.join(f'<rect x="{10+i*88}" y="20" width="78" height="126" fill="#e8f4fb" stroke="#8aaac8" stroke-width="2"/><rect x="{70+i*88}" y="70" width="6" height="22" rx="2" fill="#8aaac8"/>' for i in range(4))
            + ''.join(f'<path d="M{(i*41)%360} {(i*29)%100+10}l2 2l-2 2l-2-2z" fill="#fff"/>' for i in range(20)))
def _y_prokitchen():
    return ('<rect width="360" height="146" fill="#d8dcd6" opacity=".6"/><rect x="0" y="96" width="360" height="50" fill="#c8ccd2"/><rect x="0" y="92" width="360" height="5" fill="#e8eaee"/>'
            + ''.join(f'<circle cx="{40+i*56}" cy="88" r="10" fill="#3a3f4a"/><ellipse cx="{40+i*56}" cy="80" rx="14" ry="4" fill="#8a94a0"/>' for i in range(6)) + '<path d="M60 0h240l-20 40H80z" fill="#a8b0ba"/>' + ''.join(f'<path d="M{20+i*40} 50v30" stroke="#5a5f6a"/><path d="M{14+i*40} 80h12" stroke="#5a5f6a" stroke-width="3"/>' for i in range(9)))
_PLY = {'office': [_y_bank, _y_library, _y_cowork], 'shop': [_y_cafe, _y_mall, _y_nightmarket], 'home': [_y_balcony, _y_terrace],
        'gov': [_y_gov_front, _y_gov_counter2], 'court': [_y_court_lib, _y_gov_front], 'outdoor': [_y_rain, _y_nightmarket, _y_beach, _y_rooftop],
        'condo': [_y_rooftop, _y_balcony], 'warehouse': [_y_cold], 'kitchen': [_y_prokitchen, _y_cafe]}

# ---- ฉากสถานที่ v8: เพิ่ม 10 สถานที่ใหม่ + หมุนไม่ซ้ำในรอบเดียว (PVROT) ----
def _z_temple():
    return ('<rect width="360" height="146" fill="#f6e2b8" opacity=".55"/><rect y="118" width="360" height="28" fill="#e8d8b8"/>'
            '<path d="M120 60l60-44 60 44z" fill="#c0392b"/><path d="M134 60l46-30 46 30z" fill="#e8833a"/><path d="M180 6v12" stroke="#e8b83a" stroke-width="3"/>'
            '<rect x="128" y="60" width="104" height="58" fill="#f6efe2"/>' + ''.join(f'<rect x="{136+i*24}" y="66" width="6" height="52" fill="#e8b83a"/>' for i in range(5))
            + '<rect x="166" y="84" width="28" height="34" fill="#8a3a1e"/>' + ''.join(f'<path d="M{20+i*300} 118v-50" stroke="#8a5a32" stroke-width="5"/><circle cx="{20+i*300}" cy="58" r="20" fill="#5aa06a"/>' for i in range(2)))
def _z_hospital():
    return ('<rect width="360" height="146" fill="#e8f4f2"/><rect y="104" width="360" height="42" fill="#cfe6e2"/><rect y="100" width="360" height="5" fill="#5ab8a8"/>'
            + ''.join(f'<rect x="{20+i*90}" y="30" width="54" height="70" rx="2" fill="#f6fbfa" stroke="#9ac8c0" stroke-width="2"/><rect x="{40+i*90}" y="20" width="14" height="6" rx="1" fill="#5ab8a8"/>' for i in range(4))
            + '<rect x="160" y="6" width="40" height="16" rx="3" fill="#2e8a6a"/><path d="M176 10h8v3h3v8h-3v3h-8v-3h-3v-8h3z" fill="#fff" transform="translate(0 -1) scale(1 .7) translate(0 4)"/>' + ''.join(f'<rect x="{30+i*80}" y="88" width="30" height="8" rx="2" fill="#5a8ac8"/>' for i in range(4)))
def _z_classroom():
    return ('<rect width="360" height="146" fill="#fbf2dc"/><rect x="60" y="22" width="240" height="70" rx="3" fill="#2e5a44"/><rect x="56" y="18" width="248" height="78" rx="4" fill="none" stroke="#a87a4a" stroke-width="5"/>'
            '<path d="M80 44h70M80 58h110M200 40l20 20M220 40l-20 20" stroke="#f6f2e6" stroke-width="2"/><path d="M240 70q10-14 22 0" stroke="#f2c832" stroke-width="2" fill="none"/>'
            + ''.join(f'<rect x="{10+i*70}" y="104" width="40" height="5" fill="#c8945a"/><path d="M{14+i*70} 109v20M{46+i*70} 109v20" stroke="#8a5a32" stroke-width="2"/>' for i in range(6)))
def _z_station():
    return ('<rect width="360" height="146" fill="#cfe2f2" opacity=".8"/><rect y="0" width="360" height="14" fill="#5a6a8a"/>' + ''.join(f'<path d="M{i*60} 14v86" stroke="#5a6a8a" stroke-width="4"/>' for i in range(7))
            + '<rect x="20" y="48" width="320" height="44" rx="10" fill="#f6f6f2"/><rect x="20" y="78" width="320" height="6" fill="#2e8ad8"/>' + ''.join(f'<rect x="{36+i*50}" y="56" width="34" height="16" rx="2" fill="#9ac8e8"/>' for i in range(6))
            + '<rect y="100" width="360" height="8" fill="#f2c832"/><rect x="150" y="20" width="60" height="14" rx="2" fill="#1e2a3a"/><text x="180" y="30.5" font-size="8" text-anchor="middle" fill="#ffcf5a" font-family="sans-serif" font-weight="800">BTS</text>')
def _z_gas():
    return ('<rect width="360" height="146" fill="#bfe6fb" opacity=".7"/><rect x="40" y="18" width="280" height="16" fill="#c0392b"/><rect x="40" y="34" width="280" height="6" fill="#f2f2ec"/>'
            + ''.join(f'<rect x="{80+i*140}" y="40" width="8" height="106" fill="#d8dce2"/>' for i in range(2)) + ''.join(f'<rect x="{110+i*120}" y="76" width="30" height="70" rx="3" fill="#f6f6f2" stroke="#c0392b" stroke-width="2"/><rect x="{116+i*120}" y="84" width="18" height="12" fill="#1e2a3a"/>' for i in range(2))
            + '<rect x="0" y="120" width="360" height="26" fill="#a8b0ba" opacity=".5"/>')
def _z_parking():
    return ('<rect width="360" height="146" fill="#8a929e" opacity=".55"/><rect y="0" width="360" height="22" fill="#5a626e"/>' + ''.join(f'<rect x="{30+i*110}" y="22" width="16" height="124" fill="#a8b0ba"/><rect x="{30+i*110}" y="60" width="16" height="10" fill="#f2c832"/>' for i in range(4))
            + ''.join(f'<circle cx="{80+i*110}" cy="12" r="5" fill="#ffe08a"/>' for i in range(3)) + '<rect y="126" width="360" height="20" fill="#5a626e" opacity=".5"/>' + ''.join(f'<path d="M{10+i*60} 136h30" stroke="#f6f6f2" stroke-width="3"/>' for i in range(6)))
def _z_village():
    return ('<rect width="360" height="90" fill="#cfeaf8"/><path d="M0 90q90-30 180-6t180-10v26H0z" fill="#8ac07a"/><rect y="96" width="360" height="50" fill="#a8d080"/>'
            + ''.join(f'<path d="M{(i*23)%360} {104+(i*7)%36}l-3-7M{(i*23)%360} {104+(i*7)%36}v-9M{(i*23)%360} {104+(i*7)%36}l3-7" stroke="#5a9a4a" stroke-width="1.6"/>' for i in range(40))
            + '<path d="M250 64l30-22 30 22z" fill="#8a5a32"/><rect x="256" y="64" width="48" height="30" fill="#c8945a"/><path d="M256 94v18M304 94v18" stroke="#8a5a32" stroke-width="3"/><circle cx="60" cy="26" r="14" fill="#ffe08a"/>')
def _z_minimart():
    return ('<rect width="360" height="146" fill="#f6fbff"/><rect y="0" width="360" height="16" fill="#2e8a6a"/><rect y="16" width="360" height="5" fill="#e8833a"/>'
            + ''.join(f'<rect x="{14+i*86}" y="32" width="72" height="80" rx="2" fill="#e8eef4"/>' + ''.join(f'<rect x="{18+i*86+k*14}" y="{38+r*20}" width="10" height="14" rx="1" fill="{("#e85a5a","#3d7ea6","#f2c832","#2e8a6a","#a87ad8")[(i+k+r)%5]}"/>' for k in range(5) for r in range(4)) for i in range(4)))
def _z_laundry():
    return ('<rect width="360" height="146" fill="#e2eef8"/><rect y="104" width="360" height="42" fill="#c8d8e8"/>' + ''.join(f'<rect x="{16+i*58}" y="52" width="48" height="52" rx="4" fill="#f6f8fa" stroke="#9aaac0" stroke-width="2"/><circle cx="{40+i*58}" cy="80" r="15" fill="#5a8ac8" opacity=".55"/><circle cx="{40+i*58}" cy="80" r="15" fill="none" stroke="#8a9aa8" stroke-width="3"/><rect x="{22+i*58}" y="56" width="20" height="5" rx="1" fill="#5ab8a8"/>' for i in range(6))
            + '<rect x="130" y="14" width="100" height="22" rx="4" fill="#3d7ea6"/><text x="180" y="29" font-size="10" text-anchor="middle" fill="#fff" font-family="sans-serif" font-weight="800">WASH</text>')
def _z_meeting():
    return ('<rect width="360" height="146" fill="#f2ece2"/><rect x="110" y="16" width="140" height="70" rx="2" fill="#f8f8f6" stroke="#8a8f9a" stroke-width="3"/><rect x="124" y="30" width="50" height="34" fill="#9ac8e8"/>'
            '<path d="M186 34h50M186 46h40M186 58h46" stroke="#5a6a8a" stroke-width="3"/><path d="M180 86v8" stroke="#8a8f9a" stroke-width="3"/>'
            + ''.join(f'<rect x="{12+i*60}" y="96" width="34" height="22" rx="6" fill="{("#3d7ea6","#e07f1f","#2e8a6a","#7a5ab0","#c0392b","#5a6a8a")[i]}" opacity=".75"/>' for i in range(6)))
_PLZ = {'gov': [_z_temple, _z_hospital], 'office': [_z_hospital, _z_classroom, _z_meeting], 'home': [_z_classroom, _z_village, _z_laundry],
        'outdoor': [_z_temple, _z_station, _z_gas, _z_village], 'warehouse': [_z_station, _z_parking], 'shop': [_z_gas, _z_minimart], 'kitchen': [_z_minimart],
        'condo': [_z_parking, _z_laundry], 'court': [_z_meeting]}
_PVROT = {}

def BG(theme, lay='L'):
    M = 118 if lay == 'L' else 134          # ช่องว่างใต้บับเบิล ระหว่างน้องม้วน/คนกับของหลัก (ไม่ทับของหลัก)
    P = 268 if lay == 'L' else 96           # ข้างคน (ของเล็กวางพื้น)
    q = (f'<rect x="{M+34}" y="66" width="40" height="18" rx="2" fill="#1e2a3a"/><text x="{M+54}" y="79" font-size="9" text-anchor="middle" fill="#ffcf5a" font-weight="800" font-family="sans-serif">A15</text>') if lay == 'L' else ''
    if theme.startswith('menu:'):
        return '<g opacity=".8">' + _awning('#c0392b', '#fff4e0') + _menuboard(M, theme[5:]) + _bigpot(M + (44 if lay == 'L' else -44)) + '</g>'
    t = {
     'office': _wain() + _blinds(M-22, 66, 44, 36) + plant(P, 146, .7),
     'home': _wain('#a0603a', .06) + window(M-20, 68, 40, 34) + curtains(M-28, M+28, 64) + plant(P, 146, .8),
     'shop': '<rect x="0" y="62" width="360" height="8" fill="#e8833a" opacity=".5"/>' + shelfwall(M-38, 76, 76, 2),
     'kitchen': _tiles(70) + f'<path d="M{M-22} 66h44l8 16h-60z" fill="#c8ccd4"/><rect x="{M-16}" y="82" width="32" height="3" fill="#9aa0aa"/>' + steam(M, 104),
     'gov': _wain('#2e4a7a', .05) + _seal(M, 82) + plant(P, 146, .7),
     'court': _panel_wood() + _seal(M, 84, '#b8902a'),
     'warehouse': '<rect x="0" y="0" width="360" height="146" fill="#8a96a8" opacity=".12"/>' + _racks(10, 340),
     'condo': _wain('#5a6a8a', .05) + _doors([M-36, M+4]) + porchlamp(M-16, 70),
     'outdoor': _city(),
     'gold': '<rect x="0" y="0" width="360" height="146" fill="#c0392b" opacity=".10"/>' + _wain('#7a1e1e', .08) + _goldbanner(M) + _goldcase(M, 80) + plant(P, 146, .7),
     'bakery': _awning('#a8603a', '#fff4e0') + _breadshelf(M, 80),
     'noodle': _awning('#c0392b', '#fff4e0') + _menuboard(M, 'ก๋วยเตี๋ยว') + _bigpot(M + (44 if lay == 'L' else -44)),
     'cosmetic': '<rect x="0" y="0" width="360" height="146" fill="#f29ab8" opacity=".10"/>' + (_mirror(M - 18) + _bottleshelf(M + 30, 56) if lay == 'L' else _bottleshelf(176, 60)),
     'parts': _wain('#3a4a5a', .07) + _pegboard(M, 80) + _tires(P),
    }[theme]
    v = _pick(5); w = WALLS[_pick(len(WALLS), 'w')]
    X = {
     'office': [_tint(w) + _wain() + _clock(M, 82) + plant(P, 146, .7),
                _tint(w) + _wain() + _artframe(M-20, 68, 40, 30, _pick(3, 'a')) + plant(P, 146, .9),
                _tint(w) + _pendants(M+30) + _wain() + plant(P, 146, .6),
                _tint(w) + _wain() + _wallshelf(M, 96),
                _tint(w) + _wain() + _poster(M, 66, ['#3d7ea6', '#2e8a6a', '#e07f1f'][_pick(3, 'p')]) + plant(P, 146, .7)],
     'home': [_tint(w) + _wain('#a0603a', .06) + _artframe(M-20, 68, 40, 30, _pick(3, 'a')) + plant(P, 146, .8),
              _tint(w) + _hangplants(M) + _wain('#a0603a', .06),
              _tint(w) + _wain('#a0603a', .06) + _arch_window(M, 66) + plant(P, 146, .8),
              _tint(w) + _wain('#a0603a', .06) + _clock(M, 80) + _wallshelf(M, 104),
              _tint(w) + _pendants(M+20, 2, '#e8833a') + _wain('#a0603a', .06) + plant(P, 146, .9)],
     'gov': [_tint(w, .12) + _wain('#2e4a7a', .05) + _flag(M-14) + plant(P, 146, .7),
             _tint(w, .12) + _wain('#2e4a7a', .05) + _noticeb(M, 68),
             _tint(w, .12) + _wain('#2e4a7a', .05) + _clock(M, 80) + plant(P, 146, .8),
             _tint(w, .12) + _wain('#2e4a7a', .05) + _poster(M, 66, '#2e4a7a')],
     'shop': [_tint(w) + _neon(M, 'OPEN', ['#f27ab8', '#5ae0f0', '#f2c832'][_pick(3, 'n')]) + _wain('#8a5a32', .05),
              _tint(w) + _chalkprice(M) + _wain('#8a5a32', .05),
              _tint(w) + _awning(['#e85a5a', '#3d7ea6', '#2e8a6a', '#e8833a'][_pick(4, 'aw')], '#fff4e0') + _wain('#8a5a32', .05),
              _tint(w) + _pendants(M+30, 3, '#e8833a') + _wain('#8a5a32', .05)],
     'kitchen': [_tiles(70) + _utensils(M), _tint(w, .12) + _tiles(70) + _jars(M), _tint(w, .12) + _tiles(84) + _clock(M, 72)],
     'court': [_curtain_drape(0, 360) + _panel_wood() + _seal(M, 84, '#b8902a'), _panel_wood() + _clock(M, 82), _tint('#c8a060', .14) + _seal(M, 84, '#b8902a') + _wain('#6a4426', .08)],
     'warehouse': [_tint('#8a96a8', .12) + _rolldoor(M-35, 70), _tint('#a8b4c4', .14) + _highwin(), _tint('#c8b8a0', .12) + _highwin(3) + _rolldoor(M-30, 60)],
     'outdoor': [_sunset() + _hills() + tree(M, 146), _tint('#bfe6fb', .45) + _clouds() + _hills() + tree(M+4, 146, '#5aa06a'), _tint('#dff0fb', .4) + _clouds() + _street_awnings(), _city()],
    }
    X['office'] += [_tint(w) + _wain() + _bookshelf2(M), _tint(w) + _wain() + _whiteboard(M), _tint(w) + _wain() + _citywin(M), _tint(w) + _wain() + _wallmap(M) + plant(P, 146, .7)]
    X['home'] += [_tint(w) + _wain('#a0603a', .06) + _tv(M), _tint(w) + _wain('#a0603a', .06) + _bookshelf2(M), _tint(w) + _stringlights(0, 360) + _wain('#a0603a', .06), _tint(w) + _wain('#a0603a', .06) + _citywin(M)]
    X['gov'] += [_tint(w, .12) + _wain('#2e4a7a', .05) + _thaiframe(M), _tint(w, .12) + _wain('#2e4a7a', .05) + _numboard(M) + plant(P, 146, .7), _tint(w, .12) + _wain('#2e4a7a', .05) + _wallmap(M), _tint(w, .12) + _wain('#2e4a7a', .05) + _bookshelf2(M)]
    X['shop'] += [_tint(w) + _goodswall(M) + _wain('#8a5a32', .05), _tint(w) + _stringlights(0, 360) + _wain('#8a5a32', .05), _tint(w) + _lanternrow(20, 360) + _wain('#8a5a32', .05), _tint(w) + _citywin(M) + _wain('#8a5a32', .05)]
    X['outdoor'] += [_night() + _treerow(), _dawn() + _mountains2() + _clouds(), _tint('#bfe6fb', .4) + _river() + _treerow(), _tint('#dff0fb', .4) + _mountains2() + _hills()]
    X['kitchen'] += [_tint(w, .12) + _tiles(70) + _stringlights(0, 360, 54), _tint(w, .12) + _tiles(70) + _citywin(M)]
    X['court'] += [_panel_wood() + _thaiframe(M), _tint('#c8a060', .14) + _bookshelf2(M) + _wain('#6a4426', .08)]
    X['warehouse'] += [_tint('#c8d8e0', .14) + _highwin() + _stringlights(0, 360, 50), _tint('#d8c8b0', .14) + _rolldoor(M-35, 70) + _highwin(2)]
    if theme in X and not __import__('os').environ.get('BGOLD'):
        opts = X[theme]; t = opts[_pick(len(opts), 'v2') ]
        t = _pat(_pick(6, 'pat'), WALLS[_pick(len(WALLS), 'pc')].replace('#f', '#8').replace('#e', '#7').replace('#c', '#5')) + t
    if __import__('os').environ.get('BGOLD') or __import__('os').environ.get('BGV2') or not _fullzone():   # โซนไม่เต็ม = ทับของเดิม ใช้ v2
        return '<g opacity=".8">' + t + '</g>'
    th = 'menu' if theme.startswith('menu:') else theme
    if th in X:   # v3: ตัดลายผนัง (รก) ออก เหลือของตกแต่งชิ้นเดียว · v4: ไม่เอาชั้นหนังสือ (บังของ)
        _bk = _bookshelf2(M)
        opts = [o for o in X[th] if _bk not in o] or X[th]
        t = opts[_spick(len(opts), 'v2')]
    if th not in ('outdoor', 'warehouse'):
        import re as _re
        t = _re.sub(r'<rect x="0" y="0" width="360" height="146" fill="#[0-9a-f]+" opacity="\.1[0-9]?"/>', '', t)
        t = _re.sub(r'<rect x="0" y="112" width="360" height="34" fill="[^"]+" opacity="[^"]+"/><rect x="0" y="110" width="360" height="2.4" fill="#fff" opacity=".55"/>', '', t)
    if __import__('os').environ.get('PVROT') and _fullzone():   # v8: หมุนพื้นไม่ซ้ำ
        kinds = list(dict.fromkeys(_FL.get(th, ['tiles']) + _FLX.get(th, [])))
        r0 = _FLROT.setdefault(th, [_spick(len(kinds), 'fk'), 0]); fk = kinds[(r0[0] + r0[1]) % len(kinds)]; r0[1] += 1
        if fk == _FLROT.get('_last') and len(kinds) > 1:
            fk = kinds[(r0[0] + r0[1]) % len(kinds)]; r0[1] += 1
        _FLROT['_last'] = fk
        fl = _fl(fk)
    else:
        fl = _fl(_FL.get(th, ['tiles'])[_spick(len(_FL.get(th, ['tiles'])), 'fk')]) if _fullzone() else ''
    wl = _wall3(th)
    if WALLMAT == 'window':
        t = ''
    elif th in _PL and not __import__('os').environ.get('NOPL') and (__import__('os').environ.get('PVROT') or _spick(6, 'pl') != 0):   # v7: 5 ใน 6 ฉากเป็นฉากสถานที่ (6–8 แบบ/ธีม)
        opts = [lambda: _PL[th](0), lambda: _PL[th](1)] + _PLX.get(th, []) + _PLY.get(th, [])
        if __import__('os').environ.get('PVROT'):   # v8: หมุนครบทุกแบบในธีมก่อนซ้ำ (ภายในรอบเดียว)
            opts = opts + _PLZ.get(th, [])
            r0 = _PVROT.setdefault(th, [_spick(len(opts), 'pv'), 0])
            for _ in range(len(opts)):
                pi = (r0[0] + r0[1]) % len(opts); r0[1] += 1
                nm = getattr(opts[pi], '__name__', '') + str(pi if getattr(opts[pi], '__name__', '') == '<lambda>' else '')
                if nm not in _PVROT.get('_recent', [])[-6:]:
                    break
            _PVROT.setdefault('_recent', []).append(nm)
            t = '<g opacity=".95">' + opts[pi]() + '</g>'
        else:
            t = '<g opacity=".95">' + opts[_spick(len(opts), 'pv')]() + '</g>'
        if th == 'outdoor':
            wl = ''
    return wl + fl + '<rect y="146" width="360" height="2.4" fill="#fff" opacity=".45"/><g opacity=".85">' + t + '</g>'
RECIPES[:0] = [
 ('condo-shop-zone-renovate', 'znfront', (40, 296), lambda: BG('outdoor', 'R') + big(scaffold(190, 146, 56, 72) + hardhat(228), 196, 1.1) + sign2(124, 'กระทบส่วนกลาง', 'ต้องได้มติ ½', '#c0392b')),
 ('lr-union-records-audit', 'rcstore', (96, 300), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + ledger(134, 98) + cup(176, 116), 152, 1.22) + sign2(226, 'สมาชิก', 'ขอดูบัญชีได้', '#2e8a6a')),
 ('lr-union-records-audit', 'rcbooks', (40, 296), lambda: BG('office', 'R') + big(teaktable(196, 146, 64) + calc(176, 116) + filestack(196, 116), 196, 1.08) + sign2(124, 'สอบบัญชี', 'ทุกปี', '#c0392b')),
 ('lr-union-records-audit', 'rcinspect', (96, 300), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + filestack(134, 116) + magnifier(172, 110, 6, 80), 152, 1.22) + sign2(226, 'นายทะเบียน', 'เข้าตรวจได้', '#3d7ea6')),
 ('lr-unfair-complaint-90days', 'frrepair', (96, 300), lambda: BG('gov', 'L') + big(daydial(134, '90', 'วัน', 146, '#5a4ab0'), 134, 1.55) + sign2(226, 'ชี้ขาด', 'ภายใน 90 วัน', '#5a4ab0')),
 ('lr-unfair-complaint-90days', 'frorder', (40, 296), lambda: BG('court', 'R') + big(teaktable(218, 146, 60) + cashstack(218, 116, '40,000'), 218, 1.08) + sign2(124, 'ไม่ทำตามคำสั่ง', 'คุก/ปรับ 4 หมื่น', '#c0392b')),
 ('lr-unfair-complaint-90days', 'frgift', (96, 300), lambda: BG('office', 'L') + big(teaktable(152, 146, 60) + cashstack(150, 116, '฿'), 152, 1.22) + sign2(226, 'ห้ามให้เงิน', 'กรรมการลูกจ้าง', '#c0392b')),
 ('ss-child-allowance-staff', 'chnoodle', (96, 300), lambda: BG('home', 'L') + big(chairs3(152, 146, ('#f29ab8','#8ac8e8','#f2c84a')), 152, 1.22) + sign2(226, 'บุตรไม่เกิน 3 คน', 'อายุไม่เกิน 15', '#c85a8a')),
 ('ss-child-allowance-staff', 'chcouple', (40, 296), lambda: BG('home', 'R') + big(teaktable(196, 146, 60) + ringbox(196, 116), 196, 1.08) + sign2(124, 'ทั้งคู่ประกันตน', 'เบิกได้ฝ่ายเดียว', '#3d7ea6')),
 ('ss-child-allowance-staff', 'chfamily', (96, 300), lambda: BG('home', 'L') + big(sofa2(152, 146, '#e0a07a', 70), 152, 1.22) + sign2(226, 'ทุพพลภาพ', 'ยังได้เงินลูก', '#c85a8a')),
 ('ss-retired-staff-pension-pause', 'rtjobless', (40, 296), lambda: BG('gov', 'R') + big(teaktable(196, 146, 60) + moneyjar(196, 116, 'บำเหน็จ'), 196, 1.08) + sign2(124, 'ว่างงาน+บำนาญ', 'ได้บำเหน็จแทน', '#2e8a6a')),
 ('ss-retired-staff-pension-pause', 'rtcontract', (96, 300), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + doc2(132, 82, 'สัญญาจ้าง', '#c85a8a') + stamp(176, 116), 152, 1.22) + sign2(226, 'คุยก่อนจ้าง', 'แจ้งตามจริง', '#c85a8a')),
 ('ss-benefits-plus-other-law', 'bbcheck', (96, 300), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + payslips(140, 116, 3), 152, 1.22) + sign2(226, 'เลิกจ้าง', 'จ่ายตามกม.แรงงาน', '#2e8a6a')),
 ('ss-appeal-committee-who', 'bdcommittee', (40, 296), lambda: BG('gov', 'R') + big(chairs3(196, 146, ('#7a5ab0','#7a5ab0','#7a5ab0')), 196, 1.08) + sign2(124, 'วาระละ 2 ปี', 'ไม่เกิน 2 วาระติด', '#7a5ab0')),
 ('ss-appeal-committee-who', 'bdprepare', (96, 300), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + filestack(134, 116) + stamp(176, 116, '#c85a8a'), 152, 1.22) + sign2(226, 'เขียนให้', 'ทุกฝ่ายเข้าใจ', '#c85a8a')),
 ('ss-small-shop-coverage-start', 'smcontrib', (40, 296), lambda: BG('office', 'R') + big(teaktable(196, 146, 60) + moneyjar(196, 116, 'ชราภาพ'), 196, 1.08) + sign2(124, 'บุตร+ชราภาพ', 'เก็บทีหลัง', '#2e8a6a')),
 ('ss-small-shop-coverage-start', 'smcheck', (96, 300), lambda: BG('shop', 'L') + big(counter(112, 80, '#e8c89a', '#a8784a') + register(132, 112), 152, 1.22) + sign2(226, 'ร้านเล็ก', 'เช็กก่อนจ้าง', '#2e8a6a')),
 ('food-additive-color-rules', 'adsauce', (96, 300), lambda: BG('kitchen', 'L') + big(teaktable(152, 146, 64) + BOTTLES(150), 152, 1.22) + sign2(226, 'สัดส่วนสี-กลิ่น', 'ตามประกาศ', '#2e8a6a')),
 ('food-additive-color-rules', 'adfine', (40, 296), lambda: BG('gov', 'R') + big(teaktable(196, 146, 60) + cashstack(196, 116, '20,000'), 196, 1.08) + sign2(124, 'ใส่เกินประกาศ', 'ปรับ 2 หมื่น', '#c0392b')),
 ('food-additive-color-rules', 'adcheck', (96, 300), lambda: BG('kitchen', 'L') + big(counter(112, 80, '#f2e2c8', '#8a6a4a') + bowls(140, 112, 2), 152, 1.22) + sign2(226, 'เช็กประกาศ', 'ก่อนผสม', '#c0392b')),
 ('food-container-seized-destroy', 'bxlunch', (96, 300), lambda: BG('kitchen', 'L') + big(teaktable(152, 146, 64) + foodbox(136, 116) + foodbox(168, 116, '#f2f0ea', '#5aa06a'), 152, 1.22) + sign2(226, 'ภาชนะ', 'ต้องตามประกาศ', '#3d7ea6')),
 ('food-container-seized-destroy', 'bxseize', (40, 296), lambda: BG('warehouse', 'R') + big(sealedbox(186, 146, 40, 28) + sealedbox(210, 146, 30, 22) + seizetag(176, 122), 196, 1.08) + sign2(124, 'ไม่ฟ้องคดี', 'อาจสั่งทำลาย', '#c0392b')),
 ('food-container-seized-destroy', 'bxcard', (96, 300), lambda: BG('warehouse', 'L') + big(counter(112, 80, '#e8eef6', '#3a5a7a') + idcard(150, 107, -3), 152, 1.22) + sign2(226, 'ขอดูบัตร', 'เจ้าหน้าที่ได้', '#3a5a7a')),
 ('food-banned-storage-penalty', 'bnnaem', (96, 300), lambda: BG('kitchen', 'L') + big(teaktable(152, 146, 64) + foodbox(140, 116) + padlock(170, 109), 152, 1.22) + sign2(226, 'ประกาศห้าม', 'ฝ่าฝืนคุก 5 ปี', '#c0392b')),
 ('food-banned-storage-penalty', 'bnfridge', (40, 296), lambda: BG('kitchen', 'R') + big(fridge(196), 196, 1.08) + sign2(124, 'เก็บผิดวิธี', 'ปรับ 1 หมื่น', '#c0392b')),
 ('food-banned-storage-penalty', 'bnsummon', (96, 300), lambda: BG('condo', 'L') + big(mailbox(152), 152, 1.22) + sign2(226, 'ได้หนังสือเรียก', 'ไปให้ถ้อยคำ', '#c0392b')),
 ('cosmetic-banned-ingredient-sell', 'cbserum', (96, 300), lambda: BG('cosmetic', 'L') + big(counter(112, 80, '#fde2ec', '#b85a8a') + soaps(140, 112), 152, 1.22) + sign2(226, 'มีประกาศ', 'ห้ามขายได้', '#b85a8a')),
 ('cosmetic-banned-ingredient-sell', 'cbpenalty', (40, 296), lambda: BG('gov', 'R') + big(teaktable(196, 146, 64) + cashstack(182, 116, '2 แสน') + cashstack(212, 116, '5 หมื่น'), 196, 1.08) + sign2(124, 'ผู้ผลิต 2 แสน', 'ผู้ขาย 5 หมื่น', '#c0392b')),
 ('cosmetic-banned-ingredient-sell', 'cbstock', (96, 300), lambda: BG('warehouse', 'L') + big(crate(144, 146, w=40, h=26) + crate(150, 120, w=30, h=22), 152, 1.22) + sign2(226, 'ถูกห้าม', 'หยุดขายทันที', '#c0392b')),
 ('cosmetic-ad-warning-sample', 'adsample', (40, 296), lambda: BG('cosmetic', 'R') + big(teaktable(196, 146, 64) + soaps(196, 116), 196, 1.08) + sign2(124, 'ตัวอย่างแจก', 'ยกเว้นจดแจ้ง', '#8a5ab0')),
 ('cosmetic-ad-warning-sample', 'adauction', (96, 300), lambda: BG('court', 'L') + big(podium(152), 152, 1.22) + sign2(226, 'ของยึดใกล้หมดอายุ', 'ขายทอดตลาด', '#c0392b')),
 ('patent-pending-copy-damages', 'pdcamp', (96, 300), lambda: BG('outdoor', 'L') + big(teaktable(152, 146, 64) + sealedbox(152, 116, 34, 24), 152, 1.22) + sign2(226, 'ก่อนออกสิทธิบัตร', 'ยังไม่ละเมิด', '#2e8a6a')),
 ('patent-pending-copy-damages', 'pdclaim', (40, 296), lambda: BG('office', 'R') + big(teaktable(196, 146, 64) + doc2(184, 82, 'ข้อถือสิทธิ', '#5a4ab0') + magnifier(214, 110, 6, 80), 196, 1.08) + sign2(124, 'ต่างนิดหน่อย', 'อาจยังอยู่ในขอบเขต', '#5a4ab0')),
 ('patent-pending-copy-damages', 'pdreply', (96, 300), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + laptop(150, 116, 38), 152, 1.22) + sign2(226, 'ได้จดหมาย', 'ตอบเป็นหนังสือ', '#3d7ea6')),
 ('patent-same-invention-90days', 'smholder', (96, 300), lambda: BG('office', 'L') + big(daydial(118, '90', 'วัน', 146, '#3d7ea6'), 118, 1.4) + sign2(226, 'ซ้ำกับของเรา', 'ขอตรวจใน 90 วัน', '#3d7ea6')),
 ('patent-same-invention-90days', 'smvoid', (40, 296), lambda: BG('gov', 'R') + big(teaktable(196, 146, 64) + certframe(174, 82) + stamp(212, 116), 196, 1.08) + sign2(124, 'ออกโดยไม่ชอบ', 'ไม่สมบูรณ์', '#c0392b')),
 ('patent-same-invention-90days', 'smforms', (96, 300), lambda: BG('gov', 'L') + big(courtcounter(112, 146, 80) + stamp(150, 108), 152, 1.22) + sign2(226, 'ใช้แบบพิมพ์', 'ของกรม', '#2e8a6a')),
 ('patent-license-blocking-cancel', 'lccancel', (40, 296), lambda: BG('office', 'R') + big(teaktable(196, 146, 64) + torndoc(180, 84), 196, 1.08) + sign2(124, 'เหตุหมดไป', 'ยกเลิกได้', '#c0392b')),
 ('patent-license-blocking-cancel', 'lcappeal', (96, 300), lambda: BG('gov', 'L') + big(teaktable(152, 146, 64) + filestack(134, 116) + stamp(176, 116), 152, 1.22) + sign2(226, 'ไม่เห็นด้วย', 'อุทธรณ์ได้', '#c0392b')),
 ('condo-shop-zone-renovate', 'znvote', (96, 300), lambda: BG('office', 'L') + big(teaktable(152, 146, 60) + ballotbox2(136, 116), 152, 1.22) + sign2(226, 'ยื่นแบบ', 'ก่อนประชุมใหญ่', '#2e8a6a')),
 ('condo-unit-debtfree-ad-copy', 'dfbakery', (96, 300), lambda: BG('bakery', 'L') + big(teaktable(152, 146, 64) + landtitle(132, 88, 'ปลอดหนี้'), 152, 1.22) + sign2(226, 'โอนห้อง', 'ต้องปลอดหนี้', '#2e5a8a')),
 ('condo-unit-debtfree-ad-copy', 'dfaccount', (40, 296), lambda: BG('office', 'R') + big(teaktable(196, 146, 64) + calendar6(176, 84).replace('6 เดือน', 'ครบกำหนด') + cashstack(214, 116, '+500'), 196, 1.08) + sign2(124, 'ไม่ออกตามเวลา', 'ปรับรายวัน', '#c0392b')),
 ('condo-unit-debtfree-ad-copy', 'dfbrochure', (96, 300), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + landtitle(132, 88, 'ปลอดภาระ'), 152, 1.22) + sign2(226, 'โฆษณา', 'เป็นส่วนของสัญญา', '#2e5a8a')),
 ('relocation-welfare-order-appeal', 'rlpay', (40, 296), lambda: BG('gov', 'R') + big(daydial(204, '30', 'วัน', 146, '#2e8a6a'), 204, 1.55) + sign2(124, 'สั่งให้จ่าย', 'ภายใน 30 วัน', '#2e8a6a')),
 ('relocation-welfare-order-appeal', 'rlcourt', (96, 300), lambda: BG('court', 'L') + big(judgebench(116, 146, 72), 152, 1.22) + sign2(226, 'ทำตามศาลแล้ว', 'คดีอาญาระงับ', '#5a3a8a')),
]

# ชุด v4 (เรื่อง 690–696) แบบเดียวกับ v3: BG + ของหลักชิ้นใหญ่ + sign2
RECIPES[:0] = [
 ('cit-related-transfer', 'crnoodle', (96, 300), lambda: BG('noodle', 'L') + big(teaktable(152, 146, 64) + bowls(140, 116, 2), 152, 1.22) + sign2(226, 'ราคาต่างจากปกติ', 'สรรพากรปรับได้', '#c0392b')),
 ('cit-related-transfer', 'crreport', (40, 296), lambda: BG('office', 'R') + big(teaktable(196, 146, 64) + filestack(180, 116) + calc(214, 116), 196, 1.08) + sign2(124, 'ไม่มีธุรกรรม', 'ก็ต้องรายงาน', '#3d7ea6')),
 ('cit-related-transfer', 'crprice', (96, 300), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + ledger(126, 98) + calc(172, 116), 152, 1.22) + sign2(226, 'ราคาภายในกลุ่ม', 'ต้องอธิบายได้', '#5a4ab0')),
 ('cit-dissolve-merge-notice', 'ccwatch', (96, 300), lambda: BG('office', 'L') + big(daydial(134, '15', 'วัน', 146, '#3d7ea6'), 134, 1.5) + sign2(226, 'เลิกบริษัท', 'แจ้งใน 15 วัน', '#3d7ea6')),
 ('cit-dissolve-merge-notice', 'ccmerge', (40, 296), lambda: BG('office', 'R') + big(teaktable(196, 146, 66) + filestack(178, 116) + filestack(204, 116), 196, 1.08) + sign2(124, 'ควบรวม', 'บริษัทใหม่รับภาระ', '#7a5ab0')),
 ('cit-dissolve-merge-notice', 'ccstock', (96, 300), lambda: BG('warehouse', 'L') + big(crate(144, 146, w=40, h=26) + crate(150, 120, w=30, h=22), 152, 1.22) + sign2(226, 'เลิกกิจการ', 'ตีราคาตลาดวันเลิก', '#c0392b')),
 ('sbt-sell-shophouse-gross', 'shcurtain', (96, 300), lambda: BG('outdoor', 'L') + big(shophouse(152), 152, 1.0) + sign2(226, 'ขายตึกแถว', 'อาจเสีย SBT', '#c85a8a')),
 ('sbt-sell-shophouse-gross', 'shprice', (40, 296), lambda: BG('office', 'R') + big(teaktable(196, 146, 64) + cashstack(196, 116, '6 ล้าน'), 196, 1.08) + sign2(124, 'คิดภาษีจาก', 'ราคาขายทั้งก้อน', '#c0392b')),
 ('sbt-sell-shophouse-gross', 'shland', (96, 300), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + landtitle(132, 88), 152, 1.22) + sign2(226, 'ขายตึก', 'ยื่นแยกจากรายเดือน', '#2e8a6a')),
 ('sbt-coop-exempt-vat-split', 'cpcoop', (96, 300), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + moneyjar(152, 116, 'เงินกู้'), 152, 1.22) + sign2(226, 'สหกรณ์ให้สมาชิกกู้', 'ได้ยกเว้น', '#2e8a6a')),
 ('sbt-coop-exempt-vat-split', 'cpcart', (40, 296), lambda: BG('outdoor', 'R') + big(stall(196), 196, 1.0) + sign2(124, 'งานไม่เกี่ยวเนื่อง', 'ไปเสีย VAT', '#e07f1f')),
 ('sbt-coop-exempt-vat-split', 'cpledger', (96, 300), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + ledger(126, 98) + calc(172, 116), 152, 1.22) + sign2(226, 'แยกบัญชี', 'ดอกเบี้ย/ค่าเช่า', '#7a5ab0')),
 ('sbt-refund-3years-method', 'rfgold', (96, 300), lambda: BG('gold', 'L') + big(teaktable(152, 146, 64) + goldchain(152, 116), 152, 1.22) + sign2(226, 'ขอคืนภาษี', 'ภายใน 3 ปี', '#c98410')),
 ('sbt-refund-3years-method', 'rfmethod', (40, 296), lambda: BG('gov', 'R') + big(teaktable(196, 146, 64) + doc2(176, 82, 'วิธีคำนวณ', '#3d7ea6') + padlock(216, 109), 196, 1.08) + sign2(124, 'เลือกวิธีแล้ว', 'เปลี่ยนเองไม่ได้', '#3d7ea6')),
 ('sbt-refund-3years-method', 'rfappeal', (96, 300), lambda: BG('gov', 'L') + big(teaktable(152, 146, 64) + filestack(134, 116) + stamp(176, 116), 152, 1.22) + sign2(226, 'ไม่เห็นด้วย', 'อุทธรณ์ได้', '#c0392b')),
 ('sbt-temporary-no-register', 'tpexchange', (96, 300), lambda: BG('outdoor', 'L') + big(stall(152, 146, '#2e8a6a'), 152, 1.0) + sign2(226, 'ทำชั่วคราว', 'อาจไม่ต้องจด', '#2e8a6a')),
 ('sbt-temporary-no-register', 'tplending', (40, 296), lambda: BG('shop', 'R') + big(daydial(204, '30', 'วัน', 146, '#7a5ab0'), 204, 1.5) + sign2(124, 'เปิดร้าน', 'จดใน 30 วัน', '#7a5ab0')),
 ('sbt-temporary-no-register', 'tppenalty', (96, 300), lambda: BG('gov', 'L') + big(teaktable(152, 146, 64) + cashstack(152, 116, '5,000'), 152, 1.22) + sign2(226, 'ไม่จดทะเบียน', 'คุก 1 ด./ปรับ 5,000', '#c0392b')),
 ('sbt-assessment-report-3days', 'asexchange', (96, 300), lambda: BG('gov', 'L') + big(teaktable(152, 146, 64) + doc2(132, 80, 'หมายเรียก', '#c0392b') + stamp(176, 116), 152, 1.22) + sign2(226, 'ไม่ยื่น/ไม่ตอบ', 'ถูกประเมิน', '#c0392b')),
 ('sbt-assessment-report-3days', 'asmarket', (40, 296), lambda: BG('office', 'R') + big(teaktable(196, 146, 64) + laptop(190, 116, 36) + magnifier(222, 110, 6, 80), 196, 1.08) + sign2(124, 'กำไรแลกเงิน', 'เทียบราคาตลาด', '#e07f1f')),
 ('sbt-assessment-report-3days', 'asreport', (96, 300), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + ledger(126, 98) + calc(172, 116), 152, 1.22) + sign2(226, 'ลงรายงาน', 'ใน 3 วันทำการ', '#3d7ea6')),
]

# ชุด v5 (เรื่อง 682–689) แบบเดียวกับ v3/v4 · ข้ามฉากที่สวยอยู่แล้ว (tswarehouse tsagree sbgold)
RECIPES[:0] = [
 ('tax-arrears-seizure', 'tafix', (96, 360), lambda: BG('gov', 'L') + big(teaktable(152, 146, 64) + seizetag(128, 111) + padlock(172, 109), 152, 1.22) + sign2(226, 'ค้างภาษี', 'ยึดได้ไม่ต้องขอศาล', '#c0392b')),
 ('tax-arrears-seizure', 'tatruck', (40, 296), lambda: BG('outdoor', 'R') + big(pickup(200), 196, 1.0) + sign2(124, 'ถูกยึดแล้ว', 'ห้ามย้ายห้ามโอน', '#c0392b')),
 ('tax-arrears-seizure', 'tareceipt', (96, 360), lambda: BG('gov', 'L') + big(teaktable(152, 146, 64) + receipt(132, 98) + stamp(176, 116), 152, 1.22) + sign2(226, 'จ่ายภาษีแล้ว', 'เก็บใบเสร็จไว้', '#2e8a6a')),
 ('tax-search-seize-books', 'tsdoor', (40, 296), lambda: BG('office', 'R') + big(door204(200, 146, 'ห้อง 3', False), 196, 1.0) + sign2(124, 'ขัดขวางการค้น', 'จำคุก ≤1 เดือน', '#c0392b')),
 ('tax-search-seize-books', 'tstranslate', (96, 360), lambda: BG('office', 'L') + big(teaktable(152, 146, 66) + doc2(124, 80, 'CONTRACT', '#3d7ea6') + doc2(158, 84, 'ฉบับแปล', '#2e8a6a'), 152, 1.22) + sign2(226, 'เอกสารอังกฤษ', 'อาจถูกสั่งแปล', '#3d7ea6')),
 ('tax-settle-fine-extend', 'tscafe', (96, 360), lambda: BG('gov', 'L') + big(teaktable(152, 146, 64) + cashstack(152, 116, 'ค่าปรับ'), 152, 1.22) + sign2(226, 'ไม่ควรติดคุก', 'เปรียบเทียบปรับได้', '#2e8a6a')),
 ('tax-settle-fine-extend', 'tsabroad', (96, 360), lambda: BG('home', 'L') + big(suitcase(144, 146, '#c85a8a') + suitcase(170, 146, '#4a8ac8'), 152, 1.22) + sign2(226, 'อยู่ต่างประเทศ', 'ขอขยายเวลาได้', '#c85a8a')),
 ('tax-secrecy-special-books', 'scjewel', (96, 360), lambda: BG('gold', 'L') + big(teaktable(152, 146, 64) + ringbox(138, 116) + padlock(172, 109), 152, 1.22) + sign2(226, 'เจ้าหน้าที่', 'ห้ามเปิดเผยข้อมูล', '#7a5ab0')),
 ('tax-secrecy-special-books', 'scpublic', (40, 296), lambda: BG('gov', 'R') + big(teaktable(196, 146, 64) + doc2(180, 82, 'ประกาศ', '#c0392b') + stamp(216, 116), 196, 1.08) + sign2(124, 'อธิบดี', 'เปิดเผยบางเรื่องได้', '#c0392b')),
 ('tax-secrecy-special-books', 'scbook', (96, 360), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + ledger(126, 98) + stamp(176, 116), 152, 1.22) + sign2(226, 'สั่งทำบัญชีพิเศษ', 'ต้องทำตาม', '#7a5ab0')),
 ('sbt-lending-pawn-shop', 'sbcounter', (40, 296), lambda: BG('gold', 'R') + big(_goldcase(196, 92), 196, 1.0) + sign2(124, 'ยื่นทุกเดือน', 'แม้ไม่มีรายรับ', '#c98410')),
 ('sbt-lending-pawn-shop', 'sbledger', (96, 360), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + ledger(126, 98) + calc(172, 116), 152, 1.22) + sign2(226, 'รายงาน', 'แยกทุกสาขา', '#c98410')),
 ('cit-net-profit-period', 'cpbakeshop', (96, 360), lambda: BG('bakery', 'L') + big(teaktable(152, 146, 64) + cakebox(152, 116), 152, 1.22) + sign2(226, 'ภาษีคิดจาก', 'กำไรสุทธิ', '#c85a8a')),
 ('cit-net-profit-period', 'cpcalendar', (40, 296), lambda: BG('office', 'R') + big(teaktable(196, 146, 64) + calendar6(178, 82).replace('6 เดือน', 'รอบบัญชี'), 196, 1.08) + sign2(124, 'ตั้งบริษัทใหม่', 'รอบแรกสั้นได้', '#3d7ea6')),
 ('cit-net-profit-period', 'cpoven', (96, 360), lambda: BG('kitchen', 'L') + big(teaktable(152, 146, 66) + oven(132, 116), 152, 1.22) + sign2(226, 'เตาอบ', 'หักค่าเสื่อมได้', '#e07f1f')),
 ('cit-half-year-150days', 'chshop', (96, 360), lambda: BG('shop', 'L') + big(daydial(134, '2', 'เดือน', 146, '#c98410'), 134, 1.5) + sign2(226, 'ภาษีครึ่งปี', 'ยื่นใน 2 เดือน', '#c98410')),
 ('cit-half-year-150days', 'chestimate', (40, 296), lambda: BG('gov', 'R') + big(teaktable(196, 146, 64) + cashstack(196, 116, '+20%'), 196, 1.08) + sign2(124, 'ประมาณขาดเกิน 25%', 'เงินเพิ่ม 20%', '#c0392b')),
 ('cit-half-year-150days', 'chaudit', (96, 360), lambda: BG('office', 'L') + big(daydial(134, '150', 'วัน', 146, '#2e8a6a'), 134, 1.5) + sign2(226, 'ยื่นทั้งปี', 'ภายใน 150 วัน', '#2e8a6a')),
 ('cit-no-books-5pct', 'cnparts', (96, 360), lambda: BG('parts', 'L') + big(teaktable(152, 146, 64) + cashstack(172, 116, '5%'), 152, 1.22) + sign2(226, 'ไม่ทำบัญชี', 'เสีย 5% ของยอดขาย', '#c0392b')),
 ('cit-no-books-5pct', 'cnauditor', (40, 296), lambda: BG('office', 'R') + big(teaktable(196, 146, 64) + certframe(174, 82) + stamp(214, 116), 196, 1.08) + sign2(124, 'ผู้สอบบัญชี', 'ต้องมีใบอนุญาต', '#7a5ab0')),
 ('cit-no-books-5pct', 'cnfix', (96, 360), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + ledger(126, 98) + calc(172, 116), 152, 1.22) + sign2(226, 'ทำบัญชีให้ครบ', 'ไม่ต้องเสีย 5%', '#2e8a6a')),
]

# ฉากที่สวยอยู่แล้ว: ไม่ลบของ แค่เติมพื้นหลังให้ตรงร้าน
RECIPES[:0] = [
 ('sbt-lending-pawn-shop', 'sbgold', L, lambda: BG('gold', 'L') + showcase(122, 150) + plate(160, 124, 74, 'ร้านทอง', '#7a2a22') + doc2(160, 74, 'ตั๋วจำนำ', '#c0392b') + signpost(262, 'รับจำนำ', 'เสียภาษีธุรกิจเฉพาะ', '#7a2a22')),
 ('tax-settle-fine-extend', 'tsagree', R, lambda: BG('gov', 'R') + counter(110, 120, '#e8f0c8', '#5a7a2a') + plate(134, 124, 72, 'สรรพากร', '#5a7a2a') + doc2(136, 74, 'หนังสือยินยอม', '#5a7a2a') + stamp(188, 112) + signpost(244, 'ยอมจ่าย', 'คุ้มเงินเพิ่ม', '#5a7a2a')),
 ('tax-search-seize-books', 'tswarehouse', L, lambda: BG('warehouse', 'L') + shutter(122, 84, 72, 62, 'โกดัง') + sealedbox(200) + sealedbox(206, 122, 26, 20) + signpost(262, 'สงสัยเลี่ยงภาษี', 'ค้นและยึดได้', '#c0392b')),
]

# ชุด v6 (เรื่อง 678–681 + 697–699)
RECIPES[:0] = [
 ('lr-employer-federation-join', 'fdboard', (40, 296), lambda: BG('office', 'R') + big(chairs3(196, 146, ('#7a5ab0','#7a5ab0','#7a5ab0')), 196, 1.08) + sign2(124, 'กรรมการ', 'เลือกจากผู้แทน', '#7a5ab0')),
 ('lr-employer-federation-join', 'fdcouncil', (96, 360), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + ballotbox2(136, 116), 152, 1.22) + sign2(226, '5 แห่งขึ้นไป', 'ตั้งสภาองค์การได้', '#2e8a6a')),
 ('lr-staff-union-first-meeting', 'unmeeting', (40, 296), lambda: BG('office', 'R') + big(daydial(204, '120', 'วัน', 146, '#3d7ea6'), 204, 1.5) + sign2(124, 'ประชุมใหญ่', 'ภายใน 120 วัน', '#3d7ea6')),
 ('lr-staff-union-first-meeting', 'unrules', (96, 360), lambda: BG('gov', 'L') + big(daydial(134, '14', 'วัน', 146, '#c85a8a'), 134, 1.5) + sign2(226, 'แก้ข้อบังคับ', 'จดใน 14 วัน', '#c85a8a')),
 ('lr-union-rep-leave-immune', 'lvbakery', (96, 360), lambda: BG('bakery', 'L') + big(teaktable(152, 146, 64) + calendar6(134, 82).replace('6 เดือน', 'วันลา'), 152, 1.22) + sign2(226, 'ลาไปเจรจา', 'นับเป็นวันทำงาน', '#2e8a6a')),
 ('lr-union-rep-leave-immune', 'lvposter', (40, 296), lambda: BG('office', 'R') + big(teaktable(196, 146, 64) + shield(196, 112, '#7a5ab0'), 196, 1.08) + sign2(124, 'ชี้แจงข้อพิพาท', 'ฟ้องไม่ได้', '#7a5ab0')),
 ('lr-union-rep-leave-immune', 'lvboard', (96, 360), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + idcard(150, 107, -3), 152, 1.22) + sign2(226, 'กรรมการ', 'อายุ 20 ปีขึ้นไป', '#3d7ea6')),
 ('tax-no-return-summons', 'tnabsent', (40, 296), lambda: BG('gov', 'R') + big(teaktable(196, 146, 64) + doc2(180, 80, 'หมายเรียก', '#c0392b') + stamp(216, 116), 196, 1.08) + sign2(124, 'ไม่ไปตามหมาย', 'ห้ามอุทธรณ์', '#c0392b')),
 ('tax-no-return-summons', 'tnfine', (96, 360), lambda: BG('gov', 'L') + big(teaktable(152, 146, 64) + cashstack(152, 116, '×2'), 152, 1.22) + sign2(226, 'ไม่ยื่นภาษี', 'เบี้ยปรับ 2 เท่า', '#c0392b')),
 ('tax-surcharge-penalty-relief', 'tlflower', (96, 360), lambda: BG('shop', 'L') + big(teaktable(152, 146, 64) + plant(136, 116, .7, '#e8a0b8', '#e85a8a') + cashstack(172, 116, '1.5%'), 152, 1.22) + sign2(226, 'จ่ายช้า', 'เงินเพิ่ม 1.5%/เดือน', '#c0392b')),
 ('tax-surcharge-penalty-relief', 'tlrelief', (40, 296), lambda: BG('gov', 'R') + big(teaktable(196, 146, 64) + calendar6(178, 82).replace('6 เดือน', 'ขยายเวลา'), 196, 1.08) + sign2(124, 'ได้ขยายเวลา', 'เหลือ 0.75%', '#2e8a6a')),
 ('tax-surcharge-penalty-relief', 'tlearly', (96, 360), lambda: BG('gov', 'L') + big(daydial(134, '7', 'วัน', 146, '#7a5ab0'), 134, 1.5) + sign2(226, 'ประเมินก่อน', 'จ่ายใน 7 วัน', '#7a5ab0')),
 ('tax-appeal-30-days', 'tafish', (96, 360), lambda: BG('outdoor', 'L') + big(daydial(134, '30', 'วัน', 146, '#3d7ea6'), 134, 1.5) + sign2(226, 'อุทธรณ์', 'ภายใน 30 วัน', '#3d7ea6')),
 ('tax-appeal-30-days', 'taban', (40, 296), lambda: BG('gov', 'R') + big(teaktable(196, 146, 64) + doc2(180, 80, 'หมายเรียก', '#c0392b') + padlock(216, 109), 196, 1.08) + sign2(124, 'ไม่ไปตามหมาย', 'อุทธรณ์ไม่ได้', '#c0392b')),
 ('tax-appeal-30-days', 'tapay', (96, 360), lambda: BG('gov', 'L') + big(teaktable(152, 146, 64) + cashstack(152, 116, 'ภาษี'), 152, 1.22) + sign2(226, 'อุทธรณ์อยู่', 'ยังต้องจ่ายภาษี', '#e07f1f')),
 ('shop-owner-pit-filing', 'tpshop', (96, 360), lambda: BG('shop', 'L') + big(teaktable(152, 146, 64) + calendar6(134, 82).replace('6 เดือน', 'มีนาคม'), 152, 1.22) + sign2(226, 'ยื่นประจำปี', 'ภายในมีนาคม', '#2e8a6a')),
 ('shop-owner-pit-filing', 'tphalf', (40, 296), lambda: BG('outdoor', 'R') + big(shophouse(200), 196, 1.0) + sign2(124, 'ค้าขาย/ค่าเช่า', 'ยื่นครึ่งปี ก.ย.', '#3d7ea6')),
 ('shop-owner-pit-filing', 'tpinstall', (96, 360), lambda: BG('gov', 'L') + big(teaktable(152, 146, 66) + cashstack(130, 116, 'งวด1') + cashstack(152, 116, 'งวด2') + cashstack(174, 116, 'งวด3'), 152, 1.22) + sign2(226, 'ภาษี ≥3,000', 'ผ่อนได้ 3 งวด', '#2e8a6a')),
 ('lr-staff-union-first-meeting', 'unsushi', L, lambda: BG('menu:ซูชิ', 'L') + counter(122, 130, '#f6efe2', '#c0392b') + plate(152, 124, 70, 'ร้านซูชิ', '#c0392b') + sushi(144) + flagpole_banner(268, 146, '#c0392b')),
 ('tax-no-return-summons', 'tnboat', L, lambda: BG('menu:ก๋วยเตี๋ยว', 'L') + counter(122, 150, '#cfe0ea', '#6a4a32') + plate(160, 124, 74, 'ก๋วยเตี๋ยวเรือ', '#6a4a32') + bowls(140) + book(184, 100, 26, 12, '#3d7ea6', 'ยอดขาย') + signpost(262, 'ไม่ยื่นภาษี', 'ถูกเรียกไต่สวนได้', '#c0392b')),
 ('lr-employer-federation-join', 'fdcafe', L, lambda: BG('menu:คาเฟ่', 'L') + counter(124, 110, '#d8b890', '#6a4a32') + plate(149, 124, 60, 'คาเฟ่', '#6a4a32') + espresso(150, 112) + cup(186, 112) + signpost(262, 'สมาคม 2 แห่งขึ้นไป', 'ตั้งสหพันธ์ได้', '#3d7ea6')),
]

# ชุด v7 (เรื่อง 671–677) · เก็บของเดิม 4 ฉาก + เติมพื้นหลัง
RECIPES[:0] = [
 ('stamp-foreign-bill-refund-fines', 'sfmilan', (96, 360), lambda: BG('office', 'L') + big(teaktable(152, 146, 66) + globe(132, 100) + doc2(158, 80, 'สัญญา', '#2e8a6a'), 152, 1.22) + sign2(226, 'ทำนอกประเทศ', 'ติดอากรใน 30 วัน', '#2e8a6a')),
 ('stamp-foreign-bill-refund-fines', 'sfbill', (40, 296), lambda: BG('gov', 'R') + big(teaktable(196, 146, 64) + cashstack(196, 116, 'คืนอากร'), 196, 1.08) + sign2(124, 'เสียอากรเกิน', 'ขอคืนใน 6 เดือน', '#3d7ea6')),
 ('stamp-foreign-bill-refund-fines', 'sffines', (96, 360), lambda: BG('gov', 'L') + big(teaktable(152, 146, 66) + receipt(128, 96, -8) + receipt(150, 94) + receipt(172, 96, 8), 152, 1.22) + sign2(226, 'แบ่งบิลเลี่ยงอากร', 'ปรับไม่เกิน 200', '#c0392b')),
 ('wht-freelance-rent-cert', 'wfphoto', (96, 360), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + camera(150, 116), 152, 1.22) + sign2(226, 'อธิบดีสั่ง', 'ต้องหัก ณ ที่จ่าย', '#c85a8a')),
 ('wht-freelance-rent-cert', 'wfdesk', (40, 296), lambda: BG('gov', 'R') + big(daydial(212, '7', 'วัน', 146, '#2e8a6a'), 212, 1.35) + sign2(124, 'นำส่งภาษี', 'ภายใน 7 วัน', '#2e8a6a')),
 ('wht-freelance-rent-cert', 'wfcert', (96, 360), lambda: BG('office', 'L') + big(teaktable(152, 146, 66) + doc2(124, 80, '50 ทวิ', '#2e8a6a') + doc2(158, 84, '50 ทวิ', '#2e8a6a'), 152, 1.22) + sign2(226, 'หนังสือรับรอง', 'ออก 2 ฉบับทันที', '#2e8a6a')),
 ('wht-not-deducted-liable', 'wmdrawer', (40, 296), lambda: BG('shop', 'R') + big(teaktable(222, 146, 60) + cashstack(222, 116, 'ภาษีที่หัก'), 222, 1.15) + sign2(124, 'หักแล้วไม่ส่ง', 'ร้านรับผิดคนเดียว', '#c0392b')),
 ('wht-not-deducted-liable', 'wmoffice', (96, 360), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + filestack(134, 116) + calc(172, 116), 152, 1.22) + sign2(226, 'หัก ณ ที่จ่าย', 'ไม่ตัดวิธีอื่น', '#3d7ea6')),
 ('wht-staff-salary-annual', 'wscert', (40, 296), lambda: BG('office', 'R') + big(teaktable(196, 146, 64) + payslips(184, 116, 3), 196, 1.08) + sign2(124, 'ให้ 50 ทวิ', 'ภายใน 15 ก.พ.', '#7a5ab0')),
 ('wht-staff-salary-annual', 'wsconsult', (96, 360), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + laptop(140, 116, 36) + globe(178, 100, 11), 152, 1.22) + sign2(226, 'ไม่อยู่ในไทย', 'หักภาษี 15%', '#3d7ea6')),
 ('wht-foreign-company-pay', 'wfbank', (40, 296), lambda: BG('gov', 'R') + big(daydial(218, '7', 'วัน', 146, '#3d7ea6'), 218, 1.15) + sign2(124, 'นำส่งภาษี', '7 วันหลังสิ้นเดือน', '#3d7ea6')),
 ('wht-foreign-company-pay', 'wfprofit', (96, 360), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + globe(134, 100) + cashstack(172, 116, 'กำไร'), 152, 1.22) + sign2(226, 'ส่งกำไรออกนอก', 'นำส่งใน 7 วัน', '#e07f1f')),
 ('wht-government-buyer-1pct', 'wgland', (40, 296), lambda: BG('outdoor', 'R') + big(teaktable(214, 146, 64) + landdeed(194, 88), 214, 1.08) + sign2(124, 'ขายที่ดินให้รัฐ', 'หัก 1% ตอนโอน', '#2e8a6a')),
 ('wht-government-buyer-1pct', 'wgdesk', (96, 360), lambda: BG('gov', 'L') + big(teaktable(130, 146, 56) + calendar6(112, 84).replace('6 เดือน', 'มกราคม') + stamp(152, 116), 130, 1.15) + sign2(226, 'หน่วยงานรัฐ', 'ยื่นภายในมกราคม', '#c0392b')),
 ('tax-summons-wrong-return', 'tssummon', (96, 360), lambda: BG('gov', 'L') + big(daydial(134, '7', 'วัน', 146, '#c0392b'), 134, 1.5) + sign2(226, 'หมายเรียก', 'ล่วงหน้า ≥7 วัน', '#c0392b')),
 ('tax-summons-wrong-return', 'tsabsent', (40, 296), lambda: BG('gov', 'R') + big(teaktable(196, 146, 64) + doc2(180, 80, 'หมายเรียก', '#c0392b') + padlock(216, 109), 196, 1.08) + sign2(124, 'ไม่ไปตามหมาย', 'อุทธรณ์ไม่ได้', '#c0392b')),
 ('tax-summons-wrong-return', 'tsresult', (96, 360), lambda: BG('gov', 'L') + big(teaktable(152, 146, 64) + cashstack(152, 116, '+1 เท่า'), 152, 1.22) + sign2(226, 'ประเมินเพิ่ม', 'เบี้ยปรับ 1 เท่า', '#c0392b')),
 ('wht-government-buyer-1pct', 'wgschool', L, lambda: BG('outdoor', 'L') + govbuilding(112, 146, 92).replace('#e8c04a', '#3d7ea6') + stationery(214) + signpost(266, 'รัฐจ่ายบริษัท', 'หัก 1%', '#3d7ea6')),
 ('wht-staff-salary-annual', 'wsfloor', L, lambda: BG('office', 'L') + yearcal(124, 70) + counter(126, 150, '#e8b060', '#9a6a2a') + pot(150) + payslips(186, 112, 4) + calc(232, 112) + plate(196, 78, 70, 'ตามสั่ง', '#e8833a')),
 ('wht-not-deducted-liable', 'wmgarage', L, lambda: BG('parts', 'L') + toolrack(122, 70) + counter(124, 120, '#8a8f9a', '#4a4f5a') + plate(152, 124, 64, 'อู่ซ่อมรถ', '#5a6a7a') + wrench(150, 92) + cashenvelope(176, 96) + tires(262)),
 ('wht-foreign-company-pay', 'wftea', L, lambda: BG('menu:ชานม', 'L') + logobox(150, 80, 'BRAND', '#e85a8a') + counter(122, 150, '#f6d8e4', '#5a8ab8') + bubbletea(150) + bubbletea(170, 112, '#c8a0d8') + globe(222, 84) + receipt(196, 92)),
]

# ชุด v8 (เรื่อง 664–670)
RECIPES[:0] = [
 ('vat-foreign-service-reverse', 'vfcraft', (40, 296), lambda: BG('shop', 'R') + big(suitcase(206, 146, '#3a8a5a') + suitcase(232, 146, '#c0503a'), 220, 1.35) + sign2(124, 'ช่างต่างชาติมาชั่วคราว', 'ร้านนำส่ง VAT', '#e07f1f')),
 ('vat-foreign-service-reverse', 'vfdesk', (96, 360), lambda: BG('gov', 'L') + big(teaktable(152, 146, 64) + doc2(132, 80, 'ภ.พ.36', '#7a5ab0') + stamp(176, 116), 152, 1.22) + sign2(226, 'ยื่นแบบ', 'เหมือนผู้จดทะเบียน', '#7a5ab0')),
 ('vat-import-customs-bonded', 'vicustoms', (96, 360), lambda: BG('warehouse', 'L') + big(crate(140, 146, w=44, h=28) + crate(150, 118, w=34, h=24), 152, 1.22) + sign2(226, 'VAT นำเข้า', 'จ่ายที่ศุลกากร', '#3d7ea6')),
 ('vat-import-customs-bonded', 'vibonded', (40, 296), lambda: BG('warehouse', 'R') + big(sealedbox(186, 146, 40, 28) + sealedbox(212, 146, 30, 22) + padlock(196, 109), 196, 1.08) + sign2(124, 'ออกจากคลังทัณฑ์บน', 'ต้องจ่าย VAT', '#c0392b')),
 ('vat-import-customs-bonded', 'viresale', (96, 360), lambda: BG('home', 'L') + big(teaktable(152, 146, 64) + sealedbox(152, 116, 34, 24), 152, 1.22) + sign2(226, 'ซื้อต่อของยกเว้น', 'ผู้รับโอนเสีย', '#c85a8a')),
 ('vat-popup-booth-special-rate', 'vbrate', (40, 296), lambda: BG('outdoor', 'R') + big(shadow(222, 146, 22, .16) + cashstack(222, 146, '2.5%'), 222, 1.7) + sign2(124, 'อัตรา 2.5%', 'ห้ามออกใบกำกับ', '#c0392b')),
 ('vat-popup-booth-special-rate', 'vbscale', (96, 360), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + certframe(130, 82) + stamp(176, 116), 152, 1.22) + sign2(226, 'เกณฑ์ขึ้น', 'ทะเบียนยังอยู่', '#2e8a6a')),
 ('stamp-receipt-must-issue', 'srtill', (96, 360), lambda: BG('shop', 'L') + big(counter(112, 80, '#f2e2c8', '#8a5a32') + register(132, 112), 152, 1.22) + sign2(226, 'ออกใบรับทันที', 'ไม่ต้องรอขอ', '#2e8a6a')),
 ('stamp-receipt-must-issue', 'srbook', (40, 296), lambda: BG('office', 'R') + big(teaktable(196, 146, 64) + regbook(174, 88), 196, 1.08) + sign2(124, 'ไม่มีต้นขั้ว', 'ถือว่าไม่ได้ออก', '#c0392b')),
 ('stamp-receipt-must-issue', 'srask', (96, 360), lambda: BG('shop', 'L') + big(teaktable(152, 146, 64) + receipt(140, 96) + cashstack(172, 116, '500'), 152, 1.22) + sign2(226, 'ขอแล้วไม่ออก', 'ปรับไม่เกิน 500', '#c0392b')),
 ('stamp-lease-hire-contract', 'slshop', (96, 360), lambda: BG('outdoor', 'L') + big(shophouse(152), 152, 1.0) + sign2(226, 'สัญญาเช่า', '1 บาททุกพัน', '#2e8a6a')),
 ('stamp-lease-hire-contract', 'slsign', (40, 296), lambda: BG('office', 'R') + big(teaktable(196, 146, 66) + doc2(176, 80, 'จ้างทำของ', '#e07f1f') + doc2(204, 84, 'กู้ยืม', '#3d7ea6'), 196, 1.08) + sign2(124, 'สัญญาหลายเรื่อง', 'ติดอากรครบทุกเรื่อง', '#e07f1f')),
 ('stamp-lease-hire-contract', 'slmail', (96, 360), lambda: BG('office', 'L') + big(teaktable(152, 146, 66) + doc2(124, 80, 'ต้นฉบับ', '#3d7ea6') + doc2(158, 84, 'คู่ฉบับ', '#8a93a2'), 152, 1.22) + sign2(226, 'คู่ฉบับ', 'ต้องดูต้นฉบับ', '#3d7ea6')),
 ('stamp-late-pay-evidence', 'slcourt', (96, 360), lambda: BG('court', 'L') + big(judgebench(116, 146, 72), 152, 1.22) + sign2(226, 'ไม่ติดอากร', 'ใช้เป็นพยานไม่ได้', '#c0392b')),
 ('stamp-late-pay-evidence', 'slcounter', (40, 296), lambda: BG('gov', 'R') + big(daydial(212, '15', 'วัน', 146, '#2e8a6a'), 212, 1.3) + sign2(124, 'ยื่นใน 15 วัน', 'ไม่มีเงินเพิ่ม', '#2e8a6a')),
 ('stamp-late-pay-evidence', 'slstamp', (96, 360), lambda: BG('gov', 'L') + big(teaktable(152, 146, 64) + doc2(132, 80, 'สัญญา', '#7a5ab0') + stamp(176, 116, '#7a5ab0'), 152, 1.22) + sign2(226, 'สลักหลังแล้ว', 'ถือว่าบริบูรณ์', '#7a5ab0')),
 ('stamp-inspector-surcharge', 'sistore', (96, 360), lambda: BG('shop', 'L') + big(teaktable(152, 146, 64) + regbook(126, 88) + magnifier(178, 110, 6, 80), 152, 1.22) + sign2(226, 'ตรวจได้', 'ในเวลาเปิดร้าน', '#3d7ea6')),
 ('stamp-inspector-surcharge', 'sifine', (40, 296), lambda: BG('gov', 'R') + big(teaktable(218, 146, 60) + cashstack(218, 116, '×6'), 218, 1.3) + sign2(124, 'ตรวจพบ', 'เงินเพิ่ม 6 เท่า', '#c0392b')),
 ('stamp-inspector-surcharge', 'siappeal', (96, 360), lambda: BG('gov', 'L') + big(teaktable(152, 146, 64) + doc2(132, 80, 'หนังสือเรียก', '#2e8a6a') + stamp(176, 116), 152, 1.22) + sign2(226, 'เรียกผู้มีหน้าที่', 'ก่อนเรียกคนอื่น', '#2e8a6a')),
 ('vat-popup-booth-special-rate', 'vbfair', L, lambda: BG('outdoor', 'L') + bunting(68, 100, 290, ['#e85a8a', '#3d7ea6', '#f2c832']) + booth(166, 146, '#e85a8a').replace('DOI MIST', 'บูธ 10 วัน') + signpost(256, 'บูธเฉพาะกิจ', 'ไม่ต้องแจ้งสาขา', '#3d7ea6')),
 ('vat-foreign-service-reverse', 'vfdesign', L, lambda: BG('home', 'L') + armchair(118, 146, '#c8a07a') + counter(150, 118) + plate(163, 124, 92, 'ร้านเฟอร์นิเจอร์', '#3d6a8a') + laptop(186, 111, w=54, scr='#d6ecfb') + globe(240, 84)),
]

# ชุด v9 (เรื่อง 657–663)
RECIPES[:0] = [
 ('vat-branch-move-change', 'vbsign', (96, 360), lambda: BG('shop', 'L') + big(teaktable(152, 146, 64) + doc2(130, 80, 'ชื่อร้านใหม่', '#c85a8a') + stamp(176, 116), 152, 1.22) + sign2(226, 'เปลี่ยนชื่อร้าน', 'แจ้งใน 15 วัน', '#c85a8a')),
 ('vat-branch-move-change', 'vbmall', (40, 296), lambda: BG('outdoor', 'R') + big(shophouse(200), 196, 1.0) + sign2(124, 'เปิดสาขาใหม่', 'แจ้งก่อน 15 วัน', '#3d7ea6')),
 ('vat-branch-move-change', 'vbmove', (96, 360), lambda: BG('home', 'L') + big(crate(140, 146, w=40, h=26) + crate(166, 146, w=30, h=22) + crate(150, 120, w=32, h=22), 152, 1.22) + sign2(226, 'ย้ายร้าน', 'แจ้งทั้งสองที่', '#2e8a6a')),
 ('vat-pause-transfer-close', 'vchandover', (40, 296), lambda: BG('shop', 'R') + big(teaktable(222, 146, 62) + keyribbon(206, 113) + doc2(222, 82, 'โอนกิจการ', '#e07f1f'), 222, 1.2) + sign2(124, 'โอนกิจการ', 'แจ้งก่อน 15 วัน', '#e07f1f')),
 ('vat-pause-transfer-close', 'vcclosed', (96, 360), lambda: BG('shop', 'L') + big(teaktable(152, 146, 64) + certframe(130, 82) + stamp(176, 116), 152, 1.22) + sign2(226, 'เลิกกิจการ', 'คืนใบทะเบียน', '#c0392b')),
 ('vat-owner-dies-deregister', 'vhshop', (96, 360), lambda: BG('shop', 'L') + big(daydial(134, '60', 'วัน', 146, '#2e8a6a'), 134, 1.5) + sign2(226, 'ทายาททำต่อ', 'ได้ 60 วัน', '#2e8a6a')),
 ('vat-owner-dies-deregister', 'vhrevoke', (40, 296), lambda: BG('gov', 'R') + big(daydial(212, '7', 'วัน', 146, '#c0392b'), 212, 1.3) + sign2(124, 'ถูกเพิกถอน', 'คืนใบใน 7 วัน', '#c0392b')),
 ('vat-owner-dies-deregister', 'vhquiet', (96, 360), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + ledger(126, 98) + calc(172, 116), 152, 1.22) + sign2(226, 'ยอดขายต่ำ 3 ปี', 'ขอถอนทะเบียนได้', '#7a5ab0')),
 ('vat-abbrev-invoice-agent', 'vsagent', (40, 296), lambda: BG('office', 'R') + big(teaktable(222, 146, 60) + receipt(210, 98) + stamp(238, 116), 222, 1.2) + sign2(124, 'ตัวแทนออกแทน', 'ต้องขออนุมัติ', '#3d7ea6')),
 ('vat-abbrev-invoice-agent', 'vsauction', (96, 360), lambda: BG('court', 'L') + big(podium(152), 152, 1.22) + sign2(226, 'ผู้ทอดตลาด', 'ออกใบกำกับแทนได้', '#e07f1f')),
 ('vat-audit-assessment-appeal', 'vaoffice', (96, 360), lambda: BG('gov', 'L') + big(teaktable(152, 146, 64) + filestack(134, 116) + magnifier(172, 110, 6, 80), 152, 1.22) + sign2(226, 'เหตุประเมิน', 'มี 6 ข้อ', '#3d7ea6')),
 ('vat-audit-assessment-appeal', 'vaappeal', (96, 360), lambda: BG('gov', 'L') + big(teaktable(152, 146, 64) + calendar6(134, 82).replace('6 เดือน', '2 ปี'), 152, 1.22) + sign2(226, 'ยื่นทันเวลา', 'ประเมินได้ใน 2 ปี', '#2e8a6a')),
 ('vat-price-mixed-baddebt', 'vpshelf', (96, 360), lambda: BG('shop', 'L') + big(teaktable(152, 146, 64) + pricetag(150, 109, '฿107'), 152, 1.22) + sign2(226, 'ติดราคา', 'รวม VAT ได้', '#c0392b')),
 ('vat-price-mixed-baddebt', 'vpveg', (40, 296), lambda: BG('shop', 'R') + big(vegcrates(204), 196, 1.1) + sign2(124, 'ขายสองแบบ', 'ต้องเฉลี่ยภาษีซื้อ', '#2e8a6a')),
 ('vat-price-mixed-baddebt', 'vpbad', (96, 360), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + doc2(132, 80, 'หนี้สูญ', '#c0392b') + calc(176, 116), 152, 1.22) + sign2(226, 'หนี้สูญ', 'หักภาษีขายได้', '#7a5ab0')),
 ('vat-amend-return-filer', 'vacount', (96, 360), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + doc2(130, 80, 'ภ.พ.30', '#3d7ea6') + doc2(160, 84, 'ฉบับเพิ่ม', '#2e8a6a'), 152, 1.22) + sign2(226, 'ยื่นผิด', 'ยื่นเพิ่มเติมได้', '#3d7ea6')),
 ('vat-amend-return-filer', 'vaguard', (40, 296), lambda: BG('home', 'R') + big(teaktable(222, 146, 60) + doc2(204, 82, 'ผู้อนุบาล', '#c85a8a') + cup(238, 116), 222, 1.2) + sign2(124, 'เจ้าของป่วย', 'ผู้อนุบาลยื่นแทน', '#c85a8a')),
 ('vat-amend-return-filer', 'vaquarter', (96, 360), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + calendar6(134, 82).replace('6 เดือน', 'ไตรมาส'), 152, 1.22) + sign2(226, 'บางกิจการ', 'ยื่นไม่เกิน 3 เดือน', '#7a5ab0')),
 ('vat-audit-assessment-appeal', 'vasearch', (92, 288), lambda: BG('gov', 'L') + archive_shelf(110, 72, 90, 3) + sealedbox(214) + daydial(262, '7')),
 ('vat-pause-transfer-close', 'vcrepair', L, lambda: BG('outdoor', 'L') + scaffold(116, 146, 84, 74) + plate(122, 116, 70, 'ปิดปรับปรุง', '#c0392b') + daydial(240, '30')),
 ('vat-abbrev-invoice-agent', 'vsrepair', (60, 330), lambda: BG('parts', 'L') + big(counter(112, 80, '#e8eef6', '#3a5a7a') + register(132, 112), 152, 1.22) + sign2(226, 'ไม่ใช่ค้าปลีก', 'ขออนุมัติก่อน', '#3a5a7a')),
]

# ชุด v10 (เรื่อง 650–656)
RECIPES[:0] = [
 ('accounts-inspector-visit', 'aiwho', (-20, 380), lambda: BG('office', 'R') + big(teaktable(218, 146, 60) + idcard(218, 107, -3), 218, 1.08) + sign2(124, 'ขอดูบัตรเจ้าหน้าที่', 'ก่อนเปิดตู้', '#3d7ea6')),
 ('accounts-inspector-visit', 'aisummon', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(152, 146, 64) + doc2(132, 80, 'หนังสือแจ้ง', '#2e8a6a') + stamp(176, 116), 152, 1.22) + sign2(226, 'ส่งถึงที่ร้าน', 'ถือว่าได้รับแล้ว', '#2e8a6a')),
 ('accounts-inspector-visit', 'aiblock', (-20, 380), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + archive_shelf(124, 84, 56, 1) + padlock(176, 109), 152, 1.22) + sign2(226, 'ขัดขวางการตรวจ', 'คุกไม่เกิน 1 ปี', '#c0392b')),
 ('accounts-secrecy-directors', 'asleak', (-20, 380), lambda: BG('office', 'R') + big(teaktable(218, 146, 60) + laptop(212, 116, 34) + padlock(238, 109), 218, 1.08) + sign2(124, 'เปิดเผยข้อมูลตรวจ', 'คุกไม่เกิน 6 เดือน', '#c0392b')),
 ('accounts-secrecy-directors', 'asdirector', (-20, 380), lambda: BG('office', 'L') + big(chairs3(152, 146, ('#2e4a7a','#2e4a7a','#c0392b')), 152, 1.22) + sign2(226, 'กรรมการสั่ง', 'ต้องรับโทษด้วย', '#c0392b')),
 ('accounts-secrecy-directors', 'asprotect', (-20, 380), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + doc2(132, 80, 'หนังสือทักท้วง', '#2e8a6a') + stamp(176, 116), 152, 1.22) + sign2(226, 'ทักท้วง', 'เป็นลายลักษณ์อักษร', '#2e8a6a')),
 ('vat-register-small-shop', 'vrwhen', (-20, 380), lambda: BG('shop', 'R') + big(daydial(212, '30', 'วัน', 146, '#c85a8a'), 212, 1.3) + sign2(124, 'ยอดขายเกินเกณฑ์', 'จดใน 30 วัน', '#c85a8a')),
 ('vat-register-small-shop', 'vrvolunteer', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(152, 146, 64) + certframe(130, 82) + stamp(176, 116), 152, 1.22) + sign2(226, 'ไม่ถึงเกณฑ์', 'ขอจด VAT เองได้', '#2e8a6a')),
 ('vat-register-small-shop', 'vrpenalty', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(152, 146, 64) + cashstack(152, 116, '×2'), 152, 1.22) + sign2(226, 'ไม่จด VAT', 'เบี้ยปรับ 2 เท่า', '#c0392b')),
 ('vat-tax-invoice-items', 'vitime', (-20, 380), lambda: BG('shop', 'R') + big(counter(190, 70, '#f2e2c8', '#8a5a32') + register(206, 112), 222, 1.08) + sign2(124, 'ขายทุกครั้ง', 'ออกใบกำกับทันที', '#e07f1f')),
 ('vat-tax-invoice-items', 'viitems', (-20, 380), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + doc2(124, 80, 'ใบกำกับภาษี', '#3d7ea6') + receipt(160, 94), 152, 1.22) + sign2(226, 'ใบกำกับภาษี', 'ต้องมี 8 รายการ', '#3d7ea6')),
 ('vat-tax-invoice-items', 'vishort', (-20, 380), lambda: BG('shop', 'L') + big(counter(112, 80, '#f2e2c8', '#8a5a32') + register(132, 112), 152, 1.22) + sign2(226, 'ร้านค้าปลีก', 'ออกแบบย่อได้', '#2e8a6a')),
 ('vat-credit-debit-note', 'vncredit', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(218, 146, 60) + crate(218, 116, 30, 22) + doc2(236, 80, 'ใบลดหนี้', '#2e8a6a'), 218, 1.08) + sign2(124, 'ลูกค้าคืนของ', 'ออกใบลดหนี้', '#2e8a6a')),
 ('vat-credit-debit-note', 'vnreplace', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(152, 146, 64) + doc2(132, 80, 'ใบเพิ่มหนี้', '#c0392b') + padlock(176, 109), 152, 1.22) + sign2(226, 'ไม่ออกเพื่อหลบภาษี', 'คุกไม่เกิน 7 ปี', '#c0392b')),
 ('vat-monthly-file-input', 'vfcalc', (-20, 380), lambda: BG('office', 'R') + big(teaktable(218, 146, 60) + calc(206, 116) + ledger(222, 98), 218, 1.08) + sign2(124, 'จ่าย = ภาษีขาย', 'ลบ ภาษีซื้อ', '#2e8a6a')),
 ('vat-monthly-file-input', 'vfinput', (-20, 380), lambda: BG('noodle', 'L') + big(teaktable(152, 146, 64) + bowls(140, 116, 2) + receipt(170, 94), 152, 1.22) + sign2(226, 'ค่าเลี้ยงลูกค้า', 'หักภาษีซื้อไม่ได้', '#c0392b')),
 ('vat-monthly-file-input', 'vfpenalty', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(152, 146, 64) + calendar6(134, 82).replace('6 เดือน', 'วันที่ 15'), 152, 1.22) + sign2(226, 'ไม่มียอดขาย', 'ก็ต้องยื่นแบบ', '#7a5ab0')),
 ('vat-fake-invoice-reports', 'vxwho', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(218, 146, 60) + receipt(206, 94) + padlock(236, 109), 218, 1.08) + sign2(124, 'ไม่ได้จด VAT', 'ห้ามออกใบกำกับ', '#c0392b')),
 ('vat-fake-invoice-reports', 'vxfake', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(152, 146, 64) + receipt(132, 94, -6) + seizetag(166, 111), 152, 1.22) + sign2(226, 'ใช้ใบกำกับปลอม', 'คุกไม่เกิน 7 ปี', '#c0392b')),
 ('vat-fake-invoice-reports', 'vxreport', (-20, 380), lambda: BG('office', 'L') + big(archive_shelf(118, 80, 70, 3), 152, 1.22) + sign2(226, 'เก็บเอกสาร VAT', 'อย่างน้อย 5 ปี', '#3d7ea6')),
 ('vat-credit-debit-note', 'vndebit', (0, 290), lambda: BG('shop', 'R') + pricescreen(104, 84) + counter(120, 150, '#f2e8d8', '#8a5a32') + plate(162, 124, 66, 'ร้านค้า', '#8a5a32') + doc2(170, 74, 'ใบเพิ่มหนี้', '#e8833a') + calc(226, 112) + box(132, 112, 26, 16)),
 ('vat-credit-debit-note', 'vndebit', L, lambda: BG('shop', 'L') + pricescreen(124, 72) + teaktable(194, 146, 100) + doc2(176, 78, 'ใบเพิ่มหนี้', '#e8833a') + calc(220, 116)),
]

# ชุด v11 (เรื่อง 643–649)
RECIPES[:0] = [
 ('food-factory-move-display', 'fwstore', (-20, 380), lambda: BG('warehouse', 'R') + big(sealedbox(204, 146, 40, 28) + sealedbox(232, 146, 30, 22), 218, 1.08) + sign2(124, 'เก็บนอกสถานที่', 'ในใบอนุญาตไม่ได้', '#c0392b')),
 ('food-factory-move-display', 'fwlost', (-20, 380), lambda: BG('kitchen', 'L') + big(daydial(134, '15', 'วัน', 146, '#2e8a6a'), 134, 1.5) + sign2(226, 'ใบอนุญาตหาย', 'ขอใบแทนใน 15 วัน', '#2e8a6a')),
 ('food-factory-move-display', 'fwappeal', (-20, 380), lambda: BG('gov', 'L') + big(daydial(134, '30', 'วัน', 146, '#3d7ea6'), 134, 1.5) + sign2(226, 'ไม่ให้ย้าย', 'อุทธรณ์ใน 30 วัน', '#3d7ea6')),
 ('food-registration-control', 'fxreg', (-20, 380), lambda: BG('kitchen', 'R') + big(teaktable(218, 146, 60) + certframe(198, 82) + foodbox(238, 116), 218, 1.08) + sign2(124, 'ได้ใบสำคัญ', 'ก่อนผลิต', '#2e8a6a')),
 ('food-registration-control', 'fxbefore', (-20, 380), lambda: BG('warehouse', 'L') + big(daydial(134, '60', 'วัน', 146, '#e07f1f'), 134, 1.5) + sign2(226, 'นำเข้าอยู่ก่อน', 'ยื่นใน 60 วัน', '#e07f1f')),
 ('food-registration-control', 'fxshop', (-20, 380), lambda: BG('shop', 'L') + big(counter(112, 80, '#f2e2c8', '#8a5a32') + foodbox(130, 112) + foodbox(158, 112, '#f2f0ea', '#5aa06a'), 152, 1.22) + sign2(226, 'ร้านขายก็ผิด', 'ปรับตั้งแต่ 1,000', '#c0392b')),
 ('food-recipe-change-revoke', 'fzsame', (-20, 380), lambda: BG('kitchen', 'R') + big(teaktable(218, 146, 60) + bowls(208, 116, 2) + doc2(234, 80, 'สูตร', '#c85a8a'), 218, 1.08) + sign2(124, 'สูตรต้อง', 'ตรงกับทะเบียน', '#c85a8a')),
 ('food-recipe-change-revoke', 'fzorder', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(126, 146, 64) + cashstack(126, 116, '500/วัน'), 126, 1.15) + sign2(226, 'ไม่แก้ตามคำสั่ง', 'ปรับวันละ 500', '#c0392b')),
 ('food-recipe-change-revoke', 'fzrevoke', (-20, 380), lambda: BG('shop', 'L') + big(counter(112, 80, '#f2e2c8', '#8a5a32') + foodbox(132, 112) + seizetag(156, 108), 152, 1.22) + sign2(226, 'ขายของถูกเพิกถอน', 'คุกไม่เกิน 3 ปี', '#c0392b')),
 ('food-fda-orders-suspend', 'fyorder', (-20, 380), lambda: BG('kitchen', 'R') + big(teaktable(218, 146, 60) + doc2(204, 80, 'คำสั่งงดผลิต', '#c0392b') + cashstack(238, 116, '500'), 218, 1.08) + sign2(124, 'ไม่งดผลิต', 'ปรับวันละ 500', '#c0392b')),
 ('food-fda-orders-suspend', 'fysuspend', (-20, 380), lambda: BG('kitchen', 'L') + big(daydial(134, '120', 'วัน', 146, '#c0392b'), 134, 1.5) + sign2(226, 'พักใช้ใบอนุญาต', 'ครั้งละไม่เกิน 120 วัน', '#c0392b')),
 ('food-fda-orders-suspend', 'fyexport', (-20, 380), lambda: BG('warehouse', 'L') + big(crate(140, 146, w=44, h=28) + crate(150, 118, w=34, h=24), 152, 1.22) + sign2(226, 'ของส่งออก', 'เอามาขายในไทย คุก ≤3 ปี', '#c0392b')),
 ('accounts-close-file-statements', 'abclose', (-20, 380), lambda: BG('office', 'R') + big(teaktable(218, 146, 60) + calendar6(196, 82).replace('6 เดือน', '12 เดือน'), 218, 1.08) + sign2(124, 'ปิดบัญชี', 'ทุก 12 เดือน', '#3d7ea6')),
 ('accounts-close-file-statements', 'abfile', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(126, 146, 64) + filestack(108, 116) + stamp(150, 116), 126, 1.15) + sign2(226, 'บริษัทยื่นงบ', 'ใน 1 เดือนหลังประชุม', '#2e8a6a')),
 ('accounts-close-file-statements', 'abaudit', (-20, 380), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + certframe(130, 82) + ledger(162, 98), 152, 1.22) + sign2(226, 'งบการเงิน', 'ต้องผ่านผู้สอบบัญชี', '#7a5ab0')),
 ('accounts-entries-thai-standard', 'aethai', (-20, 380), lambda: BG('office', 'R') + big(teaktable(218, 146, 60) + ledger(196, 98) + laptop(242, 116, 26), 218, 1.08) + sign2(124, 'ลงภาษาอังกฤษได้', 'ต้องมีไทยกำกับ', '#3d7ea6')),
 ('accounts-entries-thai-standard', 'aereal', (-20, 380), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + ledger(126, 98) + calc(172, 116), 152, 1.22) + sign2(226, 'บัญชีต้อง', 'ตรงความจริง', '#2e8a6a')),
 ('accounts-entries-thai-standard', 'aerule', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(126, 146, 64) + cashstack(126, 116, '500/วัน'), 126, 1.15) + sign2(226, 'ฝ่าฝืนประกาศ', 'ปรับวันละ 500', '#c0392b')),
 ('accounts-lost-books-presumption', 'alkeep', (-20, 380), lambda: BG('office', 'R') + big(daydial(212, '15', 'วัน', 146, '#3d7ea6'), 212, 1.3) + sign2(124, 'สมุดบัญชีหาย', 'แจ้งใน 15 วัน', '#3d7ea6')),
 ('accounts-lost-books-presumption', 'alpresume', (-20, 380), lambda: BG('office', 'L') + big(archive_shelf(118, 80, 70, 3), 152, 1.22) + sign2(226, 'เก็บไม่ปลอดภัย', 'ถูกสันนิษฐานว่าผิด', '#c0392b')),
 ('accounts-lost-books-presumption', 'alpublic', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(152, 146, 64) + filestack(134, 116) + magnifier(174, 110, 6, 80), 152, 1.22) + sign2(226, 'งบที่ยื่นแล้ว', 'คนนอกขอดูได้', '#2e8a6a')),
]

# ชุด v12 (เรื่อง 636–642)
RECIPES[:0] = [
 ('cosmetic-advert-claims', 'kaclaim', (-20, 380), lambda: BG('cosmetic', 'R') + big(teaktable(218, 146, 60) + soaps(218, 116), 218, 1.08) + sign2(124, 'อ้างรักษาสิว', 'ห้ามโฆษณา', '#c0392b')),
 ('cosmetic-advert-claims', 'kaprove', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(126, 146, 60) + cashstack(126, 116, 'รายวัน'), 126, 1.15) + sign2(226, 'ไม่ทำตามคำสั่ง', 'ถูกปรับรายวัน', '#c0392b')),
 ('cosmetic-advert-claims', 'kastop', (-20, 380), lambda: BG('office', 'L') + big(daydial(134, '60', 'วัน', 146, '#2e8a6a'), 134, 1.5) + sign2(226, 'ยื่นขอแล้วไม่ตอบ', '60 วัน = ผ่าน', '#2e8a6a')),
 ('cosmetic-notify-refused-appeal', 'kdname', (-20, 380), lambda: BG('cosmetic', 'R') + big(teaktable(218, 146, 60) + soaps(206, 116) + doc2(234, 80, 'ชื่อสินค้า', '#c0392b'), 218, 1.08) + sign2(124, 'ชื่อโอ้อวด', 'ไม่รับจดแจ้ง', '#c0392b')),
 ('cosmetic-notify-refused-appeal', 'kdlost', (-20, 380), lambda: BG('gov', 'L') + big(daydial(134, '15', 'วัน', 146, '#3d7ea6'), 134, 1.5) + sign2(226, 'ใบจดแจ้งหาย', 'ขอใบแทนใน 15 วัน', '#3d7ea6')),
 ('cosmetic-notify-refused-appeal', 'kdappeal', (-20, 380), lambda: BG('gov', 'L') + big(daydial(134, '30', 'วัน', 146, '#7a5ab0'), 134, 1.5) + sign2(226, 'ไม่เห็นด้วย', 'อุทธรณ์ใน 30 วัน', '#7a5ab0')),
 ('cosmetic-produce-as-notified', 'kpsame', (-20, 380), lambda: BG('cosmetic', 'R') + big(teaktable(218, 146, 60) + bowls(208, 116, 2) + doc2(234, 80, 'สูตร', '#c85a8a'), 218, 1.08) + sign2(124, 'สูตรต้อง', 'ตรงที่จดแจ้ง', '#c85a8a')),
 ('cosmetic-produce-as-notified', 'kporder', (-20, 380), lambda: BG('outdoor', 'L') + big(factorywall(150, 146, 96), 152, 1.0) + sign2(226, 'สั่งแก้ไข', 'ประกาศชื่อได้', '#c0392b')),
 ('cosmetic-produce-as-notified', 'kprevoke', (-20, 380), lambda: BG('warehouse', 'L') + big(crate(140, 146, w=44, h=28) + crate(150, 118, w=34, h=24) + seizetag(150, 112), 152, 1.22) + sign2(226, 'ผลิตหลังเพิกถอน', 'คุกไม่เกิน 1 ปี', '#c0392b')),
 ('cosmetic-revoked-drug-claim', 'kvwhy', (-20, 380), lambda: BG('cosmetic', 'R') + big(teaktable(218, 146, 60) + soaps(206, 116) + stamp(242, 116), 218, 1.08) + sign2(124, 'อ้างว่าเป็นยา', 'ถูกเพิกถอนได้', '#c0392b')),
 ('cosmetic-revoked-drug-claim', 'kvmail', (-20, 380), lambda: BG('condo', 'L') + big(mailbox(152), 152, 1.22) + sign2(226, 'ส่งไปรษณีย์', 'ครบ 7 วัน = ได้รับ', '#3d7ea6')),
 ('cosmetic-revoked-drug-claim', 'kvappeal', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(126, 146, 60) + doc2(108, 80, 'คำสั่ง', '#c0392b') + stamp(146, 116), 126, 1.15) + sign2(226, 'อุทธรณ์แล้ว', 'คำสั่งยังบังคับ', '#c0392b')),
 ('cosmetic-inspector-recall', 'kiwho', (-20, 380), lambda: BG('cosmetic', 'R') + big(teaktable(218, 146, 60) + idcard(218, 107, -3), 218, 1.08) + sign2(124, 'ขอดูบัตร', 'ก่อนให้ตรวจ', '#3d7ea6')),
 ('cosmetic-inspector-recall', 'kirecall', (-20, 380), lambda: BG('warehouse', 'L') + big(sealedbox(140, 146, 40, 28) + sealedbox(166, 146, 30, 22), 152, 1.22) + sign2(226, 'ฝ่าฝืนคำสั่งเรียกคืน', 'คุกไม่เกิน 6 เดือน', '#c0392b')),
 ('cosmetic-inspector-recall', 'kiback', (-20, 380), lambda: BG('gov', 'L') + big(daydial(134, '90', 'วัน', 146, '#2e8a6a'), 134, 1.5) + sign2(226, 'ขอของคืน', 'อย่าเกิน 90 วัน', '#2e8a6a')),
 ('cosmetic-export-import-check', 'keexport', (-20, 380), lambda: BG('warehouse', 'R') + big(crate(206, 146, w=40, h=26) + crate(214, 120, w=30, h=22) + globe(240, 110, 11), 218, 1.08) + sign2(124, 'ของส่งออก', 'ก็ต้องจดแจ้ง', '#3d7ea6')),
 ('cosmetic-export-import-check', 'keleft', (-20, 380), lambda: BG('shop', 'L') + big(counter(112, 80, '#fde2ec', '#b85a8a') + soaps(140, 112), 152, 1.22) + sign2(226, 'ของส่งออก', 'ห้ามขายในไทย', '#c0392b')),
 ('cosmetic-export-import-check', 'kereport', (-20, 380), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + doc2(130, 80, 'รายงาน', '#7a5ab0') + calendar6(160, 82).replace('6 เดือน', '30 วัน'), 152, 1.22) + sign2(226, 'ไม่ส่งรายงาน', 'คุกไม่เกิน 2 เดือน', '#7a5ab0')),
 ('food-factory-license-3yr', 'fqneed', (-20, 380), lambda: BG('kitchen', 'R') + big(teaktable(218, 146, 60) + certframe(196, 82) + foodbox(240, 116), 218, 1.08) + sign2(124, 'โรงงานอาหาร', 'ต้องมีใบอนุญาต', '#2e8a6a')),
 ('food-factory-license-3yr', 'fqexpire', (-20, 380), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + calendar6(126, 82).replace('6 เดือน', '31 ธ.ค.') + certframe(164, 82), 152, 1.22) + sign2(226, 'ใบอนุญาตใช้ได้', 'ถึง 31 ธ.ค. ปีที่ 3', '#3d7ea6')),
 ('food-factory-license-3yr', 'fqstaff', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(152, 146, 64) + bowls(140, 116, 2) + idcard(174, 107, -3), 152, 1.22) + sign2(226, 'ลูกจ้างทำผิด', 'เจ้าของรับผิดด้วย', '#c0392b')),
]

# ชุด v13 (เรื่อง 629–635)
RECIPES[:0] = [
 ('food-impure-fake-shop', 'fdimpure', (-20, 380), lambda: BG('kitchen', 'R') + big(teaktable(218, 146, 60) + foodbox(206, 116) + bowls(236, 116, 1), 218, 1.08) + sign2(124, 'เก็บไม่สะอาด', '= อาหารไม่บริสุทธิ์', '#c0392b')),
 ('food-impure-fake-shop', 'fdfake', (-20, 380), lambda: BG('shop', 'L') + big(counter(112, 80, '#f2e2c8', '#8a5a32') + foodbox(130, 112) + seizetag(160, 108), 152, 1.22) + sign2(226, 'ผสมแล้วขายเป็นของแท้', '= อาหารปลอม', '#c0392b')),
 ('food-impure-fake-shop', 'fdstandard', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(152, 146, 64) + cashstack(152, 116, '50,000'), 152, 1.22) + sign2(226, 'ผิดมาตรฐาน', 'ปรับไม่เกิน 5 หมื่น', '#c0392b')),
 ('food-advert-claims-shop', 'faclaim', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(218, 146, 60) + foodbox(206, 116) + doc2(232, 80, 'โฆษณา', '#c0392b'), 218, 1.08) + sign2(124, 'โฆษณาเกินจริง', 'คุกไม่เกิน 3 ปี', '#c0392b')),
 ('food-advert-claims-shop', 'faapprove', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(126, 146, 60) + doc2(106, 80, 'ขออนุญาต', '#2e8a6a') + stamp(146, 116), 126, 1.15) + sign2(226, 'โฆษณาสรรพคุณ', 'ส่ง อย. ตรวจก่อน', '#2e8a6a')),
 ('food-advert-claims-shop', 'fainspect', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(124, 146, 64) + idcard(122, 107, -3), 124, 1.12) + sign2(226, 'ขัดขวางเจ้าหน้าที่', 'คุกไม่เกิน 1 เดือน', '#c0392b')),
 ('accounting-books-shop-company', 'acduty', (-20, 380), lambda: BG('office', 'R') + big(teaktable(218, 146, 60) + ledger(196, 98) + certframe(236, 82), 218, 1.08) + sign2(124, 'ห้าง / บริษัท', 'ทำบัญชีตั้งแต่วันจด', '#3d7ea6')),
 ('accounting-books-shop-company', 'ackeep', (-20, 380), lambda: BG('office', 'L') + big(daydial(134, '15', 'วัน', 146, '#3d7ea6'), 134, 1.5) + sign2(226, 'เอกสารบัญชีหาย', 'แจ้งใน 15 วัน', '#3d7ea6')),
 ('accounting-books-shop-company', 'acfalse', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(152, 146, 64) + ledger(126, 98) + seizetag(176, 111), 152, 1.22) + sign2(226, 'ลงบัญชีเท็จ', 'คุกไม่เกิน 3 ปี', '#c0392b')),
 ('cosmetic-notify-handmade', 'knnotify', (-20, 380), lambda: BG('cosmetic', 'R') + big(teaktable(218, 146, 60) + bowls(206, 116, 1) + soaps(236, 116), 218, 1.08) + sign2(124, 'แบ่งใส่ตลับขาย', 'ถือว่าผลิต', '#c85a8a')),
 ('cosmetic-notify-handmade', 'knexpire', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 64) + certframe(98, 82) + calendar6(122, 82).replace('6 เดือน', '3 ปี'), 124, 1.12) + sign2(226, 'ใบรับจดแจ้ง', 'มีอายุ 3 ปี', '#7a5ab0')),
 ('cosmetic-notify-handmade', 'knsample', (-20, 380), lambda: BG('cosmetic', 'L') + big(teaktable(152, 146, 64) + soaps(140, 116) + doc2(162, 80, 'จดแจ้ง', '#c85a8a'), 152, 1.22) + sign2(226, 'รับจ้างผลิต', 'ก็ต้องจดแจ้ง', '#c85a8a')),
 ('cosmetic-label-rules', 'klthai', (-20, 380), lambda: BG('cosmetic', 'R') + big(teaktable(218, 146, 60) + soaps(206, 116) + doc2(236, 80, 'ฉลากไทย', '#2e8a6a'), 218, 1.08) + sign2(124, 'ฉลากต้องภาษาไทย', 'และมีครบทุกข้อ', '#2e8a6a')),
 ('cosmetic-label-rules', 'klmust', (-20, 380), lambda: BG('warehouse', 'L') + big(crate(140, 146, w=44, h=28) + crate(150, 118, w=34, h=24), 152, 1.22) + sign2(226, 'สินค้านำเข้า', 'ติดฉลากไทยก่อนขาย', '#3d7ea6')),
 ('cosmetic-label-rules', 'klfix', (-20, 380), lambda: BG('cosmetic', 'L') + big(counter(112, 80, '#fde2ec', '#b85a8a') + soaps(140, 112), 152, 1.22) + sign2(226, 'ร้านขายก็ผิด', 'แต่โทษเบากว่า', '#e07f1f')),
 ('cosmetic-unsafe-fake', 'kfunsafe', (-20, 380), lambda: BG('cosmetic', 'R') + big(teaktable(218, 146, 60) + soaps(208, 116) + seizetag(240, 111), 218, 1.08) + sign2(124, 'ใส่สารห้ามใช้', 'คุกไม่เกิน 5 ปี', '#c0392b')),
 ('cosmetic-unsafe-fake', 'kffake', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 64) + soaps(112, 116) + magnifier(148, 110, 6, 80), 124, 1.12) + sign2(226, 'สารสำคัญขาด >20%', '= เครื่องสำอางปลอม', '#c0392b')),
 ('cosmetic-unsafe-fake', 'kfstandard', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(152, 146, 64) + cashstack(152, 116, '40,000'), 152, 1.22) + sign2(226, 'ผิดมาตรฐาน', 'ปรับไม่เกิน 4 หมื่น', '#c0392b')),
 ('cosmetic-reseller-rules', 'krsell', (-20, 380), lambda: BG('cosmetic', 'R') + big(counter(186, 72, '#fde2ec', '#b85a8a') + soaps(222, 112), 222, 1.08) + sign2(124, 'แค่ขายก็ผิด', 'ถ้าไม่ได้จดแจ้ง', '#c0392b')),
 ('cosmetic-reseller-rules', 'krexpired', (-20, 380), lambda: BG('cosmetic', 'L') + big(teaktable(124, 146, 64) + soaps(112, 116) + calendar6(128, 82).replace('6 เดือน', 'หมดอายุ'), 124, 1.12) + sign2(226, 'ขายของหมดอายุ', 'ปรับไม่เกิน 1 หมื่น', '#c0392b')),
 ('cosmetic-reseller-rules', 'krfine', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(152, 146, 64) + soaps(140, 116) + padlock(176, 109), 152, 1.22) + sign2(226, 'ขายครีมสารห้ามใช้', 'คุกไม่เกิน 3 ปี', '#c0392b')),
]

# ชุด v14 (เรื่อง 622–628)
def ballotbox(x, y=116):
    return (f'<g filter="{SH}"><rect x="{x-14}" y="{y-22}" width="28" height="22" rx="2" fill="#e8eef6"/></g><rect x="{x-14}" y="{y-22}" width="28" height="5" fill="#3d7ea6"/><rect x="{x-6}" y="{y-21}" width="12" height="2" rx="1" fill="#1e2a3a"/>'
            f'<rect x="{x-4}" y="{y-30}" width="9" height="11" fill="#fff" transform="rotate(8 {x} {y-25})"/><path d="M{x-2} {y-26}l2 2 3-4" stroke="#2e8a6a" stroke-width="1.2" fill="none" transform="rotate(8 {x} {y-25})"/><text x="{x}" y="{y-6}" font-size="5" text-anchor="middle" fill="#3d7ea6" font-weight="900" font-family="sans-serif">เลือกตั้ง</text>')
def cornbasket(x, y=146):
    return (shadow(x, y, 15, .15) + f'<path d="M{x-14} {y}l-3-18h34l-3 18z" fill="#c8945a"/>' + ''.join(f'<path d="M{x-14+i*7} {y-2}l-1-14" stroke="#a87a4a"/>' for i in range(5))
            + ''.join(f'<ellipse cx="{x-9+i*6}" cy="{y-21-(i%2)*3}" rx="3.2" ry="7" fill="#f2c832" transform="rotate({(i-2)*12} {x-9+i*6} {y-21})"/><path d="M{x-9+i*6} {y-14}q-3-6 1-12" stroke="#7ab86a" stroke-width="1.6" fill="none"/>' for i in range(4)))
RECIPES[:0] = [
 ('welfare-committee-50-staff', 'wcform', (-20, 380), lambda: BG('office', 'R') + big(teaktable(218, 146, 60) + ballotbox(218, 116), 218, 1.08) + sign2(124, 'ครบ 50 คน', 'ต้องตั้งกรรมการ ≥ 5', '#3d7ea6')),
 ('welfare-committee-50-staff', 'wcmeet', (-20, 380), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + calendar6(128, 82).replace('6 เดือน', 'ทุก 3 เดือน') + doc2(160, 80, 'รายงานประชุม', '#2e8a6a'), 152, 1.22) + sign2(226, 'ประชุมกรรมการ', 'อย่างน้อยทุก 3 เดือน', '#2e8a6a')),
 ('welfare-committee-50-staff', 'wcfine', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(152, 146, 64) + cashstack(152, 116, '50,000'), 152, 1.22) + sign2(226, 'ไม่ตั้งกรรมการ', 'ปรับไม่เกิน 5 หมื่น', '#c0392b')),
 ('employer-10k-fine-duties', 'sfpay', (-20, 380), lambda: BG('bakery', 'R') + big(counter(186, 72, '#f6e8d8', '#8a5a32') + payslips(208, 112, 3), 222, 1.08) + sign2(124, 'จ่ายนอกที่ทำงาน', 'ต้องลูกจ้างยอม', '#3d7ea6')),
 ('employer-10k-fine-duties', 'sfclose', (-20, 380), lambda: BG('shop', 'L') + big(shutter(112, 92, 80, 54, 'หยุดชั่วคราว'), 152, 1.0) + sign2(226, 'หยุดกิจการ', 'แจ้ง ≥ 3 วันทำการ', '#e07f1f')),
 ('employer-10k-fine-duties', 'sfsuspend', (-20, 380), lambda: BG('office', 'L') + big(daydial(134, '7', 'วัน', 146, '#7a5ab0'), 134, 1.5) + sign2(226, 'พักงานระหว่างสอบ', '≤ 7 วัน จ่าย ≥ 50%', '#7a5ab0')),
 ('wage-committee-visit-shop', 'wgvisit', (-20, 380), lambda: BG('kitchen', 'R') + big(conveyor(184), 224, 1.0) + sign2(124, 'เข้าสำรวจได้', 'ในเวลาทำการ', '#3d7ea6')),
 ('wage-committee-visit-shop', 'wgcard', (-20, 380), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + idcard(136, 107, -3) + doc2(158, 80, 'หนังสือมอบ', '#3d7ea6'), 152, 1.22) + sign2(226, 'ขอดูบัตร', 'หรือหนังสือมอบหมาย', '#3d7ea6')),
 ('wage-committee-visit-shop', 'wgsue', (-20, 380), lambda: BG('court', 'L') + big(judgebench(108, 146, 90), 152, 1.0) + sign2(226, 'รัฐฟ้องแทน', 'ลูกจ้างได้', '#2e4a7a')),
 ('welfare-fund-employer-register', 'efjoin', (-20, 380), lambda: BG('parts', 'R') + big(teaktable(218, 146, 60) + moneyjar(218, 116, 'กองทุน'), 218, 1.08) + sign2(124, 'ลูกจ้าง ≥ 10 คน', 'ต้องเข้ากองทุน', '#2e8a6a')),
 ('welfare-fund-employer-register', 'effile', (-20, 380), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + doc2(124, 80, 'รายชื่อลูกจ้าง', '#c0392b') + certframe(160, 82), 152, 1.22) + sign2(226, 'ไม่ยื่น / กรอกเท็จ', 'คุกไม่เกิน 6 เดือน', '#c0392b')),
 ('welfare-fund-employer-register', 'efprotect', (-20, 380), lambda: BG('office', 'L') + big(safe(146) + '<path d="M140 132l6 2v4q0 4-6 6q-6-2-6-6v-4z" fill="#2e8a6a"/>', 146, 1.3) + sign2(226, 'เงินกองทุน', 'ยึดไม่ได้', '#2e8a6a')),
 ('seed-fertilizer-preferential-right', 'sdseed', (-20, 380), lambda: BG('shop', 'R') + big(cementbags(186), 222, 1.08) + sign2(124, 'ค่าปุ๋ย ค่าเมล็ด', 'ได้ก่อนจากผลผลิต', '#2e8a6a')),
 ('seed-fertilizer-preferential-right', 'sdwage', (-20, 380), lambda: BG('outdoor', 'L') + big(cornbasket(136) + cornbasket(170), 152, 1.22) + sign2(226, 'คนงานเก็บเกี่ยว', 'ได้ค่าแรงก่อน', '#e07f1f')),
 ('seed-fertilizer-preferential-right', 'sdorder', (-20, 380), lambda: BG('parts', 'L') + big(tractor(150) + chain(168, 146), 152, 1.22) + sign2(226, 'ยึดรถไว้ได้ดอกผล', 'หักดอกเบี้ยก่อน', '#3d7ea6')),
 ('commercial-registration-who', 'crwho', (-20, 380), lambda: BG('shop', 'R') + big(counter(186, 72, '#f6d0dc', '#3a8a5a') + pastrytray(206, 104), 222, 1.08) + sign2(124, 'ขายของเป็นประจำ', 'ต้องจดพาณิชย์', '#3d7ea6')),
 ('commercial-registration-who', 'crexempt', (-20, 380), lambda: BG('outdoor', 'L') + big(stall(152), 152, 1.1) + sign2(226, 'แผงลอย', 'ได้รับยกเว้น', '#2e8a6a')),
 ('commercial-registration-who', 'crfine', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(152, 146, 64) + cashstack(140, 116, '2,000') + doc2(160, 80, 'ใบปรับ', '#c0392b'), 152, 1.22) + sign2(226, 'ไม่จดใน 30 วัน', 'ปรับ + ปรับรายวัน', '#c0392b')),
 ('commercial-registration-sign-change', 'rschange', (-20, 380), lambda: BG('outdoor', 'R') + big(cafefront(176, 146, 90), 222, 1.0) + sign2(124, 'ป้ายร้าน', 'ต้องมีอักษรไทย', '#3d7ea6')),
 ('commercial-registration-sign-change', 'rssign', (-20, 380), lambda: BG('office', 'L') + big(box(120, 146, 30, 22) + box(126, 124, 24, 18) + box(156, 146, 28, 20), 152, 1.22) + sign2(226, 'ย้าย / เปลี่ยน / เลิก', 'แจ้งใน 30 วัน', '#3d7ea6')),
 ('commercial-registration-sign-change', 'rsrevoke', (-20, 380), lambda: BG('warehouse', 'L') + big(sealedbox(112, 146, 40, 28) + sealedbox(138, 146, 30, 22), 128, 1.15) + sign2(226, 'ขายของปลอม', 'ถูกถอนทะเบียนได้', '#c0392b')),
]

# ชุด v15 (เรื่อง 615–621)
def photoframe_bw(x, y):
    return (f'<g filter="{SH}"><rect x="{x-14}" y="{y}" width="28" height="34" rx="1.5" fill="#3a2a20"/></g><rect x="{x-11}" y="{y+3}" width="22" height="28" fill="#d8d4cc"/>'
            f'<circle cx="{x}" cy="{y+13}" r="5" fill="#8a8580"/><path d="M{x-8} {y+31}q8-14 16 0z" fill="#8a8580"/><path d="M{x-14} {y+2}l8 6M{x+14} {y+2}l-8 6" stroke="#1e1e24" stroke-width="2"/>')
def newspaper(x, y=116, t='คำพิพากษา'):
    return (f'<g transform="rotate(-4 {x} {y-14})"><g filter="{SH}"><rect x="{x-18}" y="{y-28}" width="36" height="28" fill="#f6f2e8"/></g><rect x="{x-15}" y="{y-25}" width="30" height="6" fill="#2a2a32"/>'
            f'<text x="{x}" y="{y-20.6}" font-size="4.4" text-anchor="middle" fill="#fff" font-weight="900" font-family="sans-serif">{t}</text>'
            + ''.join(f'<rect x="{x-15}" y="{y-16+i*4}" width="{13 if i<3 else 30}" height="1.6" fill="#a8a49a"/>' for i in range(4)) + f'<rect x="{x+1}" y="{y-16}" width="14" height="9" fill="#c8c4ba"/></g>')
def stampsheet(x, y=116):
    return (f'<g filter="{SH}"><rect x="{x-16}" y="{y-20}" width="32" height="20" fill="#fff"/></g>' + ''.join(f'<rect x="{x-14+(i%4)*7.4:.1f}" y="{y-18+(i//4)*9}" width="6" height="7.6" fill="{("#e85a5a","#3d7ea6")[(i+i//4)%2]}" stroke="#fff" stroke-dasharray="1 .6" stroke-width=".8"/>' for i in range(8))
            + f'<path d="M{x-14} {y-18}l26 16" stroke="#2a2a32" stroke-width="1.2"/>')
def tweezers(x, y=116):
    return f'<path d="M{x} {y-2}l16-6M{x} {y-2}l16-3" stroke="#8a8f9a" stroke-width="1.6" stroke-linecap="round"/>'
def showcase_phones(x0, w=120):
    return counter(x0, w, '#3a4a5a', '#2a3440', y=118) + f'<rect x="{x0+6}" y="122" width="{w-12}" height="14" rx="1" fill="#cfe6f5" opacity=".6"/>' + ''.join(f'<rect x="{x0+12+i*15}" y="124" width="8" height="11" rx="1.5" fill="#2a2a32"/><rect x="{x0+13+i*15}" y="125.4" width="6" height="8" fill="{("#5ab0e0","#f2a03a","#7ab86a")[i%3]}"/>' for i in range(int((w-20)/15)))
def gardenshears(x, y=116):
    return f'<path d="M{x-12} {y-2}l14-10M{x-12} {y-10}l14 6" stroke="#8a8f9a" stroke-width="2.4" stroke-linecap="round"/><path d="M{x+2} {y-12}l12 6M{x+2} {y-4}l12-2" stroke="#e85a3a" stroke-width="4" stroke-linecap="round"/>'
def drone(x, y=116):
    return (f'<path d="M{x-20} {y-12}h40" stroke="#5a5f6a" stroke-width="2"/><ellipse cx="{x-20}" cy="{y-14}" rx="8" ry="1.6" fill="#8a8f9a"/><ellipse cx="{x+20}" cy="{y-14}" rx="8" ry="1.6" fill="#8a8f9a"/>'
            f'<g filter="{SH}"><rect x="{x-9}" y="{y-12}" width="18" height="9" rx="3" fill="#e8eef2"/></g><circle cx="{x}" cy="{y-7}" r="2.4" fill="#2a2a32"/><path d="M{x-6} {y-3}l-3 3M{x+6} {y-3}l3 3" stroke="#5a5f6a" stroke-width="1.6"/>')
def coldroom(x, y=146):
    return (f'<rect x="{x-30}" y="{y-80}" width="60" height="80" fill="#d8e0e8"/><g filter="{SH}"><rect x="{x-24}" y="{y-74}" width="48" height="74" rx="2" fill="#c8d0d8"/></g>'
            f'<rect x="{x+14}" y="{y-44}" width="6" height="16" rx="2" fill="#8a8f9a"/><path d="M{x-24} {y-74}l8 6M{x-8} {y-74}l4 5M{x+10} {y-74}l6 5" stroke="#fff" stroke-width="2"/>'
            f'<rect x="{x-12}" y="{y-66}" width="24" height="12" rx="1" fill="#2a3a4a"/><text x="{x}" y="{y-57.6}" font-size="7" text-anchor="middle" fill="#5ae0f0" font-weight="900" font-family="sans-serif">-18°</text>')
def glassdoor_chain(x, y=146):
    return f'<rect x="{x-26}" y="{y-74}" width="52" height="74" fill="#5a6a7a"/><rect x="{x-23}" y="{y-71}" width="22" height="71" fill="#9ac8e0" opacity=".7"/><rect x="{x+1}" y="{y-71}" width="22" height="71" fill="#9ac8e0" opacity=".7"/>' + chain(x-16, y-36) + padlock(x, y-26)
RECIPES[:0] = [
 ('defamation-founder-court-notice', 'dddead', (-20, 380), lambda: BG('bakery', 'R') + photoframe_bw(232, 70) + big(teaktable(218, 146, 60) + pastrytray(218, 104), 218, 1.08) + sign2(124, 'ใส่ความคนตาย', 'ลูกหลานฟ้องได้', '#c0392b')),
 ('defamation-founder-court-notice', 'ddcourt', (-20, 380), lambda: BG('court', 'L') + big(podium(150), 150, 1.3) + sign2(226, 'พูดในศาลเพื่อคดี', 'ไม่ผิดหมิ่นประมาท', '#2e4a7a')),
 ('defamation-founder-court-notice', 'ddpublish', (-20, 380), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + newspaper(152), 152, 1.22) + sign2(226, 'ศาลสั่งได้', 'ลงประกาศคำพิพากษา', '#3d7ea6')),
 ('foreign-notes-used-stamps', 'fsdollar', (-20, 380), lambda: BG('shop', 'R') + ratesboard(196, 70) + big(counter(186, 72, '#d8f0e4', '#2e7a5a') + cash(222, 106, -6) + cash(232, 108, 8, '#9ab8d8'), 222, 1.08) + sign2(124, 'แบงก์ต่างประเทศปลอม', 'โทษกึ่งหนึ่ง', '#c0392b')),
 ('foreign-notes-used-stamps', 'fsstamp', (-20, 380), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + doc2(124, 80, 'สัญญาเก่า', '#5a6a7a') + stampsheet(162) + tweezers(170, 116), 152, 1.22) + sign2(226, 'ลอกแสตมป์ใช้ซ้ำ', 'คุกไม่เกิน 3 ปี', '#c0392b')),
 ('foreign-notes-used-stamps', 'fsimport', (-20, 380), lambda: BG('warehouse', 'L') + big(suitcase(108) + teaktable(146, 146, 40) + stampsheet(146), 128, 1.15) + sign2(226, 'ขาย / ใช้แสตมป์ปลอม', 'คุกไม่เกิน 3 ปี', '#c0392b')),
 ('consumer-no-written-contract', 'cnnowrite', (-20, 380), lambda: BG('outdoor', 'R') + big(scaffold(180, 146, 70, 70) + hardhat(262), 216, 1.0) + sign2(124, 'ไม่มีสัญญากระดาษ', 'แชต+สลิปก็ฟ้องได้', '#3d7ea6')),
 ('consumer-no-written-contract', 'cngood', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(152, 146, 64) + balance(152, 116), 152, 1.22) + sign2(226, 'ร้านต้องสุจริต', 'ตามมาตรฐานการค้า', '#2e8a6a')),
 ('consumer-no-written-contract', 'cnofficer', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(152, 146, 64) + folders(140, 116) + doc2(166, 80, 'หมายเรียก', '#3d7ea6'), 152, 1.22) + sign2(226, 'เจ้าพนักงานคดี', 'เรียกเอกสารได้', '#3d7ea6')),
 ('bribe-investigator-prosecutor', 'bjoffer', (-20, 380), lambda: BG('shop', 'R') + big(showcase_phones(182, 84) + cashenvelope(212, 108), 224, 1.06) + sign2(124, 'จ่ายสินบนคดี', 'คุกไม่เกิน 7 ปี', '#c0392b')),
 ('bribe-investigator-prosecutor', 'bjbroker', (-20, 380), lambda: BG('menu:คาเฟ่', 'L') + big(teaktable(152, 146, 64) + cup(138, 116) + phonepost(150, 76, 'รู้จักนาย'), 152, 1.22) + sign2(226, 'คนกลางเรียกเงิน', 'คุกไม่เกิน 5 ปี', '#c0392b')),
 ('bribe-investigator-prosecutor', 'bjreport', (-20, 380), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + phonepost(130, 76, '● อัดเสียง') + folders(170, 116), 152, 1.22) + sign2(226, 'ถูกเรียกเงิน', 'อัดเสียง เก็บหลักฐาน', '#2e8a6a')),
 ('patent-inventive-step-shop', 'pvnew', (-20, 380), lambda: BG('parts', 'R') + big(teaktable(218, 146, 60) + gardenshears(206, 116) + gardenshears(236, 116), 218, 1.08) + sign2(124, 'ต้องใหม่', 'และไม่ง่ายสำหรับช่าง', '#3d7ea6')),
 ('patent-inventive-step-shop', 'pvstep', (-20, 380), lambda: BG('office', 'L') + big(teaktable(152, 146, 64) + drone(140) + doc2(166, 80, 'ลับ', '#c0392b'), 152, 1.22) + sign2(226, 'ถูกสั่งปกปิด', 'เปิดเผย คุก ≤ 1 ปี', '#c0392b')),
 ('patent-inventive-step-shop', 'pvsecret', (-20, 380), lambda: BG('warehouse', 'L') + big(pallets(104) + box(152, 146, 26, 18), 128, 1.15) + sign2(226, 'มีสิทธิบัตรแล้ว', 'ต้องผลิตใช้จริง', '#e07f1f')),
 ('ip-board-summons-shop', 'ibappeal', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(218, 146, 70) + doc2(200, 80, 'อุทธรณ์', '#3d7ea6') + stamp(240, 116), 218, 1.08) + sign2(124, 'ไม่เห็นด้วย', 'อุทธรณ์ต่อกรรมการ', '#3d7ea6')),
 ('ip-board-summons-shop', 'ibsummon', (-20, 380), lambda: BG('shop', 'L') + big(shirtrack(122), 122, 1.1) + sign2(226, 'ถูกเรียกเอกสาร', 'ส่งให้ครบ ช่วยร้าน', '#2e8a6a')),
 ('ip-board-summons-shop', 'ibfine', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(152, 146, 64) + idcard(138, 107, -3) + doc2(162, 80, 'หมายเรียก', '#c0392b'), 152, 1.22) + sign2(226, 'ลิขสิทธิ์เรียกแล้วไม่ไป', 'คุกไม่เกิน 3 เดือน', '#c0392b')),
 ('customer-locked-in-shop', 'lkcold', (-20, 380), lambda: BG('shop', 'R') + big(glassdoor_chain(214), 214, 1.0) + sign2(124, 'ล็อกร้านขังคนไว้', 'ประมาท คุก ≤ 1 ปี', '#c0392b')),
 ('customer-locked-in-shop', 'lkclose', (-20, 380), lambda: BG('warehouse', 'L') + big(coldroom(130), 130, 1.0) + sign2(226, 'ติดจนบาดเจ็บสาหัส', 'โทษหนักขึ้น', '#c0392b')),
 ('customer-locked-in-shop', 'lkharm', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(152, 146, 64) + clipboard(140, 82) + padlock(172, 109), 152, 1.22) + sign2(226, 'ก่อนปิดร้าน', 'เดินตรวจทุกห้อง', '#2e8a6a')),
]

# ชุด v16 (เรื่อง 608–614)
def copier2(x, y=146):
    return (shadow(x, y, 20, .15) + f'<g filter="{SH}"><rect x="{x-20}" y="{y-40}" width="40" height="40" rx="2" fill="#e8eef2"/></g><rect x="{x-22}" y="{y-46}" width="44" height="7" rx="1.5" fill="#c8d0d8"/>'
            f'<rect x="{x-16}" y="{y-30}" width="32" height="6" fill="#5a6a7a"/><rect x="{x-12}" y="{y-18}" width="24" height="10" fill="#fff" stroke="#c8d0d8"/><circle cx="{x+14}" cy="{y-36}" r="1.6" fill="#5ae08a"/>'
            + ''.join(f'<rect x="{x+24}" y="{y-6-i*3}" width="18" height="3" fill="#fff" stroke="#d8dee4" stroke-width=".6"/>' for i in range(4)))
def ribbonenv(x, y=116):
    return f'<g filter="{SH}"><rect x="{x-16}" y="{y-14}" width="32" height="14" rx="1.5" fill="#f6efdc"/></g><path d="M{x-16} {y-7}h32M{x} {y-14}v14" stroke="#c0392b" stroke-width="2"/><circle cx="{x}" cy="{y-7}" r="3" fill="#c0392b"/>'
def witnessbench(x, y=146):
    return shadow(x, y, 30, .14) + f'<rect x="{x-30}" y="{y-22}" width="60" height="5" rx="1.5" fill="#8a5a32"/><rect x="{x-30}" y="{y-36}" width="60" height="4" rx="1.5" fill="#8a5a32"/><path d="M{x-26} {y}v-36M{x+26} {y}v-36" stroke="#6a4426" stroke-width="3"/>'
def witnessbox(x, y=146, c='#8a5a32'):
    return shadow(x, y, 16, .14) + f'<g filter="{SH}"><rect x="{x-16}" y="{y-34}" width="32" height="34" rx="1.5" fill="{c}"/></g><rect x="{x-18}" y="{y-38}" width="36" height="5" rx="1.5" fill="#6a4426"/><rect x="{x-11}" y="{y-28}" width="22" height="20" rx="1" fill="#000" opacity=".1"/>'
def fabricrolls(x, y=146):
    cs = ['#c83a7a', '#3d9a8a', '#e8b83a', '#5a6abf', '#e8833a']
    return shadow(x+20, y, 30, .14) + ''.join(f'<rect x="{x+i*10-4}" y="{y-44+(i%2)*6}" width="9" height="{44-(i%2)*6}" rx="4" fill="{c}"/><ellipse cx="{x+i*10+0.5}" cy="{y-44+(i%2)*6}" rx="4.5" ry="1.6" fill="#fff" opacity=".5"/>' for i, c in enumerate(cs))
def hoesrack(x, y):
    return f'<rect x="{x}" y="{y}" width="44" height="4" rx="1" fill="#8a6a4a"/>' + ''.join(f'<path d="M{x+6+i*14} {y+4}v34" stroke="#a87a4a" stroke-width="2.4"/><path d="M{x+i*14} {y+36}h12l-2 6h-8z" fill="#8a8f9a"/>' for i in range(3))
def nameplate(x, y=116, t='กรรมการ'):
    return f'<path d="M{x-14} {y}l3-8h22l3 8z" fill="#3a3a48"/><rect x="{x-11}" y="{y-8}" width="22" height="6" fill="#e8c04a"/><text x="{x}" y="{y-3.6}" font-size="4" text-anchor="middle" fill="#2a2a32" font-weight="900" font-family="sans-serif">{t}</text>'
def raft(x, y=146):
    return (f'<rect x="{x-46}" y="{y-6}" width="92" height="8" rx="2" fill="#a07a4a"/>' + ''.join(f'<ellipse cx="{x-36+i*24}" cy="{y+4}" rx="10" ry="4" fill="#5a7a9a"/>' for i in range(4))
            + f'<path d="M{x-40} {y-6}v-40M{x+40} {y-6}v-40" stroke="#8a5a32" stroke-width="3"/><path d="M{x-48} {y-46}L{x} {y-62}L{x+48} {y-46}z" fill="#c0603a"/>'
            + ''.join(f'<circle cx="{x-24+i*16}" cy="{y-40}" r="3" fill="#f8d878"/><path d="M{x-24+i*16} {y-46}v3" stroke="#5a5f6a"/>' for i in range(4)) + teaktable(x, y-6, 40))
def coffeeseedlings(x, y=146, n=6):
    return ''.join(f'<path d="M{x+i*13-5} {y}l-1-10h12l-1 10z" fill="#2a2a30"/><path d="M{x+i*13} {y-10}v-8" stroke="#4a8a3a" stroke-width="1.4"/><path d="M{x+i*13} {y-14}q-6-2-7-7q6 0 7 7zM{x+i*13} {y-16}q6-2 6-7q-6 1-6 7z" fill="#6ab84a"/>' for i in range(n)) + shadow(x+n*6, y, n*8, .12)
def dryingrack(x, y=146):
    return shadow(x, y, 34, .14) + f'<rect x="{x-34}" y="{y-24}" width="68" height="5" fill="#a87a4a"/><path d="M{x-30} {y}v-19M{x+30} {y}v-19" stroke="#8a5a32" stroke-width="3"/>' + ''.join(f'<circle cx="{x-30+(i%17)*3.7:.1f}" cy="{y-26-(i//17)*2}" r="1.6" fill="{("#c0392b","#a02a22")[i%2]}"/>' for i in range(34))
RECIPES[:0] = [
 ('court-arbitration-award', 'awhear', (-20, 380), lambda: BG('office', 'R') + big(teaktable(218, 146, 76) + nameplate(198) + nameplate(222, 116, 'อนุญาโตฯ') + nameplate(246), 218, 1.06) + sign2(124, 'อนุญาโตตุลาการ', 'ต้องฟังทุกฝ่าย', '#3d7ea6')),
 ('court-arbitration-award', 'awvote', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 60) + ribbonenv(132), 132, 1.2) + sign2(226, 'ศาลพิพากษา', 'ตามคำชี้ขาด', '#2e4a7a')),
 ('court-arbitration-award', 'awappeal', (-20, 380), lambda: BG('court', 'L') + big(daydial(132, '3', 'เหตุ', 146, '#c0392b'), 132, 1.5) + sign2(226, 'อุทธรณ์ได้', 'แค่ 3 เหตุ', '#c0392b')),
 ('shop-staff-witness-court', 'wtroom', (-20, 380), lambda: BG('court', 'R') + big(witnessbench(216), 216, 1.15) + sign2(124, 'พยานรอนอกห้อง', 'ห้ามฟังคนอื่นเบิกความ', '#2e4a7a')),
 ('shop-staff-witness-court', 'wtask', (-20, 380), lambda: BG('court', 'L') + big(witnessbox(112) + witnessbox(152), 132, 1.15) + sign2(226, 'คำให้การขัดกัน', 'ศาลถามพร้อมกันได้', '#2e4a7a')),
 ('shop-staff-witness-court', 'wtsign', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 60) + doc2(118, 80, 'คำเบิกความ', '#2e4a7a') + '<path d="M144 116l12-8" stroke="#2a2a32" stroke-width="2.2" stroke-linecap="round"/>', 132, 1.2) + sign2(226, 'พยานพูดไม่ได้', 'ตอบด้วยการเขียน', '#2e8a6a')),
 ('court-papers-copies-delivery', 'cpcopies', (-20, 380), lambda: BG('cosmetic', 'R') + big(copier2(206), 214, 1.1) + sign2(124, 'ฟ้อง 3 คน', 'ทำสำเนา 3 ชุด', '#3d7ea6')),
 ('court-papers-copies-delivery', 'cplawyer', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 60) + envelope(122, 104) + nameplate(150, 116, 'ทนายความ'), 132, 1.2) + sign2(226, 'ส่งให้ทนายเขา', 'ถือว่าส่งชอบ', '#2e8a6a')),
 ('court-papers-copies-delivery', 'cpdeadline', (-20, 380), lambda: BG('gov', 'L') + wallclock(118, 84, 12) + big(counter(102, 64, '#e8eef6', '#2e4a7a', y=122) + doc2(120, 86, 'คำร้อง', '#2e4a7a'), 134, 1.1) + sign2(226, 'ยื่นเจ้าหน้าที่ทัน', '= ทันเวลา', '#2e8a6a')),
 ('court-costs-after-payment', 'pcdeposit', (-20, 380), lambda: BG('warehouse', 'R') + big(fabricrolls(196), 216, 1.15) + sign2(124, 'วางเงินแล้ว', 'ค่าหลังนั้นไม่ต้องรับ', '#2e8a6a')),
 ('court-costs-after-payment', 'pcaccept', (-20, 380), lambda: BG('home', 'L') + big(van(128) , 128, 1.0) + sign2(226, 'โจทก์ไม่ยอมรับของ', 'โจทก์จ่ายค่าฤชาเอง', '#e07f1f')),
 ('court-costs-after-payment', 'pcappeal', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 60) + moneyjar(132, 116, 'วางเพิ่ม'), 132, 1.2) + sign2(226, 'จะอุทธรณ์', 'อาจต้องวางเงินเพิ่ม', '#c0392b')),
 ('land-tax-records-hidden-assets', 'ltcall', (-20, 380), lambda: BG('shop', 'R') + hoesrack(196, 72) + big(cementbags(190), 214, 1.1) + sign2(124, 'เรียกส่งเอกสาร', 'ต้องให้เวลา ≥ 7 วัน', '#3d7ea6')),
 ('land-tax-records-hidden-assets', 'ltfine', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 64) + nameplate(116) + nameplate(148) + doc2(130, 80, 'ใบปรับ', '#c0392b'), 132, 1.2) + sign2(226, 'กรรมการสั่งเอง', 'กรรมการโดนด้วย', '#c0392b')),
 ('land-tax-who-pays-where', 'lwwho', (-20, 380), lambda: BG('outdoor', 'R') + water(92, 300, 132) + big(raft(212), 212, 1.0) + sign2(124, 'เช่าที่รัฐ', 'ก็ต้องเสียภาษี', '#3d7ea6')),
 ('land-tax-who-pays-where', 'lwpay', (-20, 380), lambda: BG('gov', 'L') + big(counter(102, 64, '#e8eef6', '#2e4a7a', y=122) + receipt(126, 84) + stamp(150, 120), 134, 1.1) + sign2(226, 'วันลงชื่อในใบเสร็จ', '= วันที่จ่าย', '#2e8a6a')),
 ('land-tax-who-pays-where', 'lwboard', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 70) + nameplate(132, 116, 'ผู้ว่าฯ'), 132, 1.2) + sign2(226, 'คณะกรรมการอุทธรณ์', 'ผู้ว่าฯ เป็นประธาน', '#2e4a7a')),
 ('contract-farming-register-notify', 'cfscope', (-20, 380), lambda: BG('outdoor', 'R') + big(coffeeseedlings(184, 146, 5), 210, 1.45) + sign2(124, 'เกษตรกร ≥ 10 ราย', '+ ให้พันธุ์ = เข้าข่าย', '#2e8a6a')),
 ('contract-farming-register-notify', 'cfnotify', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 64) + laptop(118, 116, w=36) + doc2(144, 80, 'แบบแจ้ง', '#2e8a6a'), 132, 1.2) + sign2(226, 'ไม่แจ้งธุรกิจ', 'ปรับไม่เกิน 3 แสน', '#c0392b')),
 ('contract-farming-register-notify', 'cfold', (-20, 380), lambda: BG('warehouse', 'L') + big(dryingrack(132), 132, 1.2) + sign2(226, 'ทำอยู่แล้ว', 'แจ้งภายใน 30 วัน', '#e07f1f')),
]

# ชุด v17 (เรื่อง 601–607)
def emptyrack(x, y=146):
    return shadow(x, y, 26, .14) + f'<path d="M{x-26} {y}v-60h52v60M{x-32} {y}h12M{x+20} {y}h12" stroke="#8a8f9a" stroke-width="2.4" fill="none"/>' + ''.join(f'<path d="M{x-16+i*12} {y-60}v3l-5 4h10l-5-4" stroke="#5a5f6a" stroke-width="1" fill="none"/>' for i in range(3)) + box(x-30, y, 24, 16, '#d8b080') + f'<path d="M{x-24} {y-14}h4M{x-16} {y-10}h3" stroke="#fff" stroke-width="1" opacity=".5"/>'
def bigregister(x, y=116):
    return (f'<g filter="{SH}"><rect x="{x-24}" y="{y-8}" width="48" height="8" rx="1.5" fill="#3a2a20"/></g><path d="M{x-22} {y-8}q11-6 22 0q11-6 22 0v-2q-11-6-22 0q-11-6-22 0z" fill="#f6f2e8"/>'
            + ''.join(f'<path d="M{x-20} {y-10+i*0}h{18}" stroke="#c8bfae" stroke-width=".8" transform="translate(0 {-i*0})"/>' for i in range(1))
            + f'<path d="M{x+3} {y-11}h17" stroke="#c0392b" stroke-width="1.6"/><path d="M{x-20} {y-12}h16M{x+3} {y-14}h15" stroke="#c8bfae" stroke-width=".8"/>')
def tentfold(x, y=146):
    return shadow(x+10, y, 30, .14) + ''.join(f'<rect x="{x-20}" y="{y-6-i*6}" width="50" height="5" rx="1" fill="{("#e8e0d0","#c8c0b0")[i%2]}"/>' for i in range(5)) + f'<rect x="{x+34}" y="{y-40}" width="10" height="40" rx="3" fill="#3d7ea6"/><rect x="{x+46}" y="{y-36}" width="10" height="36" rx="3" fill="#e8833a"/>'
def coinstacks(x, y=116):
    return ''.join(''.join(f'<ellipse cx="{x-14+i*14}" cy="{y-2-j*3}" rx="5" ry="1.8" fill="{("#e8c04a","#d8b03a")[j%2]}" stroke="#b8902a" stroke-width=".5"/>' for j in range(h)) for i, h in enumerate((5, 2, 5)))
def hourglass(x, y=116):
    return f'<path d="M{x-6} {y-20}h12M{x-6} {y}h12" stroke="#8a5a32" stroke-width="2.4"/><path d="M{x-5} {y-19}q0 8 5 9q5-1 5-9zM{x-5} {y-1}q0-8 5-9q5 1 5 9z" fill="#cfe6f5" stroke="#8a8f9a" stroke-width=".8"/><path d="M{x-3} {y-1}q3-4 6 0z" fill="#e8c04a"/>'
def easel(x, y=146):
    return f'<path d="M{x} {y-50}l-12 50M{x} {y-50}l12 50M{x} {y-40}v40" stroke="#a87a4a" stroke-width="2.4"/><g filter="{SH}"><rect x="{x-16}" y="{y-56}" width="32" height="26" fill="#fff"/></g><circle cx="{x-6}" cy="{y-46}" r="4" fill="#f2a03a"/><path d="M{x-14} {y-34}q8-10 14-4t14-6" stroke="#3d7ea6" stroke-width="2.4" fill="none"/><rect x="{x-18}" y="{y-30}" width="36" height="3" fill="#8a5a32"/>'
def paintsplash(x, y=150):
    return f'<path d="M{x-12} {y}q4-6 10-2q6-6 10 0q8 0 6 4q-12 3-26-2z" fill="#e85a8a" opacity=".85"/><circle cx="{x+16}" cy="{y-3}" r="1.6" fill="#e85a8a"/><circle cx="{x-16}" cy="{y-2}" r="1.2" fill="#e85a8a"/>'
def crackedtv(x, y=116):
    return f'<g filter="{SH}"><rect x="{x-22}" y="{y-30}" width="44" height="28" rx="2" fill="#2a2a32"/></g><rect x="{x-19}" y="{y-27}" width="38" height="22" fill="#3d5a7a"/><path d="M{x-4} {y-26}l3 7-6 4 7 4-3 6M{x-1} {y-19}l9-3" stroke="#e8eef6" stroke-width="1.2" fill="none"/><path d="M{x-6} {y-2}h12v2h-12z" fill="#2a2a32"/>'
def cctvcam(x, y):
    return cctv(x, y)
def birthdaycake(x, y=116, n='20'):
    return f'<g filter="{SH}"><rect x="{x-16}" y="{y-14}" width="32" height="14" rx="3" fill="#f6d0dc"/></g><path d="M{x-16} {y-10}q4 4 8 0t8 0t8 0t8 0" stroke="#fff" stroke-width="2.4" fill="none"/><text x="{x}" y="{y-3}" font-size="6" text-anchor="middle" fill="#c0392b" font-weight="900" font-family="sans-serif">{n}</text><path d="M{x-5} {y-14}v-8M{x+5} {y-14}v-8" stroke="#3d7ea6" stroke-width="2.4"/><path d="M{x-5} {y-24}q-2-3 0-5q2 2 0 5zM{x+5} {y-24}q-2-3 0-5q2 2 0 5z" fill="#f2a03a"/>'
def camerashelf(x0, w=84):
    return counter(x0, w, '#2a3440', '#1e2630', y=118) + f'<rect x="{x0+6}" y="122" width="{w-12}" height="14" rx="1" fill="#cfe6f5" opacity=".5"/>' + ''.join(f'<rect x="{x0+12+i*18}" y="125" width="12" height="9" rx="2" fill="#2a2a32"/><circle cx="{x0+18+i*18}" cy="129.5" r="3" fill="#5a6a7a" stroke="#a8b0b8" stroke-width=".8"/>' for i in range(int((w-16)/18)))
def twoshops(x, y=146):
    return ''.join(f'<rect x="{x+i*48}" y="{y-60}" width="44" height="60" fill="{c}"/>' + awning(x+i*48-2, x+i*48+46, y-66, d, '#fff4e0') + f'<rect x="{x+i*48+14}" y="{y-36}" width="16" height="36" fill="#6a4426"/><rect x="{x+i*48+6}" y="{y-56}" width="32" height="8" rx="1" fill="#fff"/><text x="{x+i*48+22}" y="{y-50}" font-size="5" text-anchor="middle" fill="{d}" font-weight="900" font-family="sans-serif">สาขา {i+1}</text>' for i, (c, d) in enumerate((('#f2e2c8', '#c0392b'), ('#e2ecf2', '#2e6a8a'))))
RECIPES[:0] = [
 ('company-struck-off-dormant', 'soletter', (-20, 380), lambda: BG('shop', 'R') + big(emptyrack(214), 214, 1.15) + sign2(124, 'ไม่ตอบใน 30 วัน', 'เข้าขั้นขีดชื่อ', '#c0392b')),
 ('company-struck-off-dormant', 'sostruck', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 64) + bigregister(132) + chain(146, 116), 132, 1.2) + sign2(226, 'ขีดชื่อแล้ว', 'ความรับผิดยังอยู่', '#c0392b')),
 ('company-struck-off-dormant', 'soresign', (-20, 380), lambda: BG('gov', 'L') + big(counter(102, 64, '#f6e8e0', '#d9363e', y=122) + regmail(118, 96), 134, 1.1) + sign2(226, 'ใบลาออก', 'มีผลเมื่อไปถึง', '#3d7ea6')),
 ('joint-buyers-shop-debt', 'jdorder', (-20, 380), lambda: BG('office', 'R') + big(tentfold(196), 214, 1.15) + sign2(124, 'ร่วมกันสั่งของ', 'เป็นลูกหนี้ร่วม', '#3d7ea6')),
 ('joint-buyers-shop-debt', 'jdpay', (-20, 380), lambda: BG('shop', 'L') + big(counter(100, 64, '#f2e2c8', '#8a5a32', y=122) + coinstacks(132, 118), 132, 1.15) + sign2(226, 'ยกหนี้ให้คนหนึ่ง', 'ลดแค่ส่วนของเขา', '#e07f1f')),
 ('joint-buyers-shop-debt', 'jdfree', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 64) + envelope(112, 104) + envelope(136, 104) + hourglass(156), 132, 1.2) + sign2(226, 'ทวงคนเดียว', 'มีผลแค่คนนั้น', '#3d7ea6')),
 ('customer-refuses-goods-deposit', 'dprefuse', (-20, 380), lambda: BG('bakery', 'R') + big(counter(186, 72, '#f6d0dc', '#c85a8a') + cakebox(212, 118) + cakebox(232, 118), 222, 1.08) + sign2(124, 'ลูกค้าไม่ยอมรับ', 'วางทรัพย์แล้วหลุดพ้น', '#2e8a6a')),
 ('customer-refuses-goods-deposit', 'dpoffice', (-20, 380), lambda: BG('gov', 'L') + big(counter(100, 64, '#e8eef6', '#2e4a7a', y=122) + receipt(120, 86) + stamp(146, 120), 132, 1.1) + sign2(226, 'วางทรัพย์แล้ว', 'แจ้งลูกค้าทันที', '#2e4a7a')),
 ('customer-refuses-goods-deposit', 'dpauction', (-20, 380), lambda: BG('gov', 'L') + big(podium(118) + teaktable(160, 146, 40) + cake(160, 116), 136, 1.1) + sign2(226, 'ของเสียง่าย', 'ขอศาลขายทอดตลาด', '#e07f1f')),
 ('minor-purchase-ratify', 'mrbuy', (-20, 380), lambda: BG('shop', 'R') + big(camerashelf(184, 80) + camera(222, 118), 224, 1.06) + sign2(124, 'เด็กซื้อผ่อน', 'พ่อแม่บอกล้างได้', '#c0392b')),
 ('minor-purchase-ratify', 'mrcancel', (-20, 380), lambda: BG('home', 'L') + big(sofa2(132, 146, '#7ab8a0', 70), 132, 1.1) + sign2(226, 'พ่อแม่ยอมรับแล้ว', 'สัญญาสมบูรณ์แต่แรก', '#2e8a6a')),
 ('minor-purchase-ratify', 'mrratify', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 60) + birthdaycake(132), 132, 1.25) + sign2(226, 'บอกล้างได้ภายใน', '1 ปี / 10 ปี', '#7a5ab0')),
 ('kids-class-damage-liability', 'kcclass', (-20, 380), lambda: BG('home', 'R') + big(easel(196) + easel(232) + paintsplash(214), 214, 1.15) + sign2(124, 'เด็กทำของเขาเสีย', 'ร้านต้องรับผิดด้วย', '#c0392b')),
 ('kids-class-damage-liability', 'kcbreak', (-20, 380), lambda: BG('home', 'L') + cctv(176, 70) + big(teaktable(132, 146, 60) + clipboard(118, 82), 132, 1.2) + sign2(226, 'ดูแลดีแล้ว', 'ร้านพ้นผิดได้', '#2e8a6a')),
 ('kids-class-damage-liability', 'kcrecourse', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 60) + crackedtv(126) + receipt(150, 88), 132, 1.2) + sign2(226, 'จ่ายแทนแล้ว', 'ไล่เบี้ยคืนได้', '#3d7ea6')),
 ('manager-change-unregistered', 'mgold', (-20, 380), lambda: BG('outdoor', 'R') + big(twoshops(166), 214, 1.0) + sign2(124, 'เปลี่ยนผู้จัดการ', 'จดใน 14 วัน', '#3d7ea6')),
 ('manager-change-unregistered', 'mgsign', (-20, 380), lambda: BG('warehouse', 'L') + big(vegcrates(92), 128, 1.15) + sign2(226, 'ซัพสุจริต', 'ห้างอ้างไม่มีอำนาจไม่ได้', '#e07f1f')),
 ('manager-change-unregistered', 'mgregister', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 64) + doc2(114, 80, 'จดเปลี่ยน', '#2e4a7a') + stamp(150, 116), 132, 1.2) + sign2(226, 'แจ้งคู่ค้า', 'เป็นหนังสือด้วย', '#2e4a7a')),
 ('court-arbitration-midcase', 'cainvite', (-20, 380), lambda: BG('court', 'R') + big(judgebench(160, 146, 110), 214, 1.0) + sign2(124, 'คดีในศาล', 'ส่งให้คนกลางชี้ได้', '#2e4a7a')),
 ('court-arbitration-midcase', 'caappoint', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 70) + nameplate(112) + nameplate(132, 116, 'อนุญาโตฯ') + nameplate(152), 132, 1.15) + sign2(226, 'ตั้งแล้ว', 'ถอนเองไม่ได้', '#c0392b')),
 ('court-arbitration-midcase', 'cafee', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 64) + moneyjar(118, 116, 'ค่าตอบแทน') + doc2(140, 80, 'ใบแจ้งหนี้', '#c0392b'), 132, 1.2) + sign2(226, 'ไม่ได้ตกลงค่าตอบแทน', 'ศาลกำหนดให้', '#3d7ea6')),
]

# ชุด v18 (เรื่อง 594–600)
def tablebox(x, y=146):
    return box(x-24, y, 48, 22, '#d8b080', '#c8a070') + box(x-18, y-22, 36, 18, '#e0bc8c', '#d0ac7c') + f'<path d="M{x-14} {y-34}h28" stroke="#fff" stroke-width="1" opacity=".5"/><rect x="{x-6}" y="{y-14}" width="12" height="6" fill="#fff"/><text x="{x}" y="{y-9.6}" font-size="3.6" text-anchor="middle" fill="#c0392b" font-weight="900" font-family="sans-serif">โต๊ะ</text>'
def roundtable2(x, y=146):
    return shadow(x, y, 26, .14) + f'<ellipse cx="{x}" cy="{y-30}" rx="28" ry="5" fill="#a0683a"/><path d="M{x} {y-28}v28M{x-10} {y}h20" stroke="#7a4a2a" stroke-width="3"/>'
def teacup(x, y):
    return f'<path d="M{x-4} {y-6}h8l-1 6h-6z" fill="#fff" stroke="#c8bfae" stroke-width=".6"/><path d="M{x+4} {y-4}q3 0 2 3" stroke="#c8bfae" fill="none"/>'
def powerstrip(x, y=116):
    return f'<g filter="{SH}"><rect x="{x-20}" y="{y-7}" width="40" height="7" rx="2" fill="#f6f6f2"/></g>' + ''.join(f'<rect x="{x-16+i*9}" y="{y-5}" width="5" height="3" rx="1" fill="#5a5f6a"/>' for i in range(4)) + f'<path d="M{x+20} {y-3}q10 0 10 6" stroke="#5a5f6a" stroke-width="1.6" fill="none"/><path d="M{x-6} {y-10}l2-4 2 3 2-5" stroke="#e85a3a" stroke-width="1.4" fill="none"/>'
def tester(x, y=116):
    return f'<g filter="{SH}"><rect x="{x-11}" y="{y-20}" width="22" height="20" rx="2" fill="#f2c832"/></g><rect x="{x-8}" y="{y-17}" width="16" height="8" rx="1" fill="#1e2a2a"/><text x="{x}" y="{y-11}" font-size="5" text-anchor="middle" fill="#ff7a5a" font-weight="900" font-family="sans-serif">98°</text><circle cx="{x}" cy="{y-4}" r="2.4" fill="#5a5f6a"/>'
def freesign(x, y=146):
    return (shadow(x, y, 26, .14) + f'<g filter="{SH}"><rect x="{x-28}" y="{y-34}" width="56" height="34" rx="3" fill="#fde2ec"/></g><rect x="{x-28}" y="{y-34}" width="56" height="8" rx="2" fill="#e85a8a"/>'
            f'<text x="{x}" y="{y-27.6}" font-size="6" text-anchor="middle" fill="#fff" font-weight="900" font-family="sans-serif">FREE</text>' + ''.join(f'<rect x="{x-22+i*11}" y="{y-20}" width="8" height="10" rx="1.4" fill="#fff" stroke="#e8a0b8" stroke-width=".8"/>' for i in range(4)))
def lawbooks(x, y=116):
    return ''.join(f'<rect x="{x-22+i*9}" y="{y-24+(i%2)*2}" width="8" height="{24-(i%2)*2}" rx="1" fill="{c}"/><path d="M{x-21+i*9} {y-18}h6" stroke="#e8c04a" stroke-width="1"/>' for i, c in enumerate(['#7a2a2a', '#2e4a7a', '#2e6a4a', '#7a2a2a', '#5a3a7a']))
def rebars(x, y=146):
    return ''.join(f'<path d="M{x+i*4} {y}l6-56" stroke="#7a5a4a" stroke-width="2"/>' for i in range(6))
def appliances(x, y=146):
    return fridge(x, y, False) + f'<g transform="translate({x+30} 0)">' + shadow(0, y, 9, .14) + f'<path d="M0 {y}v-34M-7 {y}h14" stroke="#8a8f9a" stroke-width="2"/><circle cx="0" cy="{y-42}" r="11" fill="#cfe6f5" stroke="#8a8f9a" stroke-width="1.6"/><path d="M0 {y-42}l-6-4M0 {y-42}l6-3M0 {y-42}l1 7" stroke="#5a6a7a" stroke-width="2.4" stroke-linecap="round"/></g>'
def vinylrolls(x, y=146):
    cs = ['#e85a3a', '#3d7ea6', '#f2c832']
    return shadow(x+12, y, 24, .14) + ''.join(f'<rect x="{x-6+i*12}" y="{y-48}" width="10" height="48" rx="5" fill="{c}"/><ellipse cx="{x-1+i*12}" cy="{y-48}" rx="5" ry="1.8" fill="#fff" opacity=".5"/>' for i, c in enumerate(cs))
def bigcal(x, y, mon='ก.พ.', mark=('28',)):
    s_ = f'<g filter="{SH}"><rect x="{x}" y="{y}" width="50" height="44" rx="2" fill="#fff"/></g><rect x="{x}" y="{y}" width="50" height="9" rx="2" fill="#c0392b"/><text x="{x+25}" y="{y+7}" font-size="6" text-anchor="middle" fill="#fff" font-weight="900" font-family="sans-serif">{mon}</text>'
    for i in range(28):
        cx = x+5+(i%7)*6.6; cy = y+15+(i//7)*7.4
        s_ += f'<rect x="{cx:.1f}" y="{cy:.1f}" width="5" height="5" rx=".8" fill="{"#f2c832" if str(i+1) in mark else "#e8eef2"}"/>'
    return s_
def ruler2(x, y=116):
    return f'<rect x="{x-26}" y="{y-5}" width="34" height="5" fill="#f2c832"/><rect x="{x+9}" y="{y-5}" width="18" height="5" fill="#7ab86a"/>' + ''.join(f'<path d="M{x-24+i*4} {y-5}v2" stroke="#6a5a2a" stroke-width=".6"/>' for i in range(13))
def roaster(x, y=146):
    return shadow(x, y, 18, .15) + f'<g filter="{SH}"><rect x="{x-16}" y="{y-30}" width="32" height="30" rx="3" fill="#5a5f6a"/></g><circle cx="{x}" cy="{y-36}" r="12" fill="#8a8f9a"/><circle cx="{x}" cy="{y-36}" r="7" fill="#3a2a20"/><path d="M{x+12} {y-50}v-16h8" stroke="#8a8f9a" stroke-width="3" fill="none"/>' + steam(x+20, y-70) + cementbags(x+22, y, 1).replace('#3d7ea6', '#6a4426')
def sharecerts(x, y=116):
    return ''.join(f'<g transform="rotate({(-8,0,8)[i]} {x-14+i*14} {y-8})"><g filter="{SH}"><rect x="{x-24+i*14}" y="{y-18}" width="20" height="16" rx="1" fill="#fffaf0"/></g><rect x="{x-22+i*14}" y="{y-16}" width="16" height="12" fill="none" stroke="#c8a040" stroke-width=".8"/><text x="{x-14+i*14}" y="{y-8}" font-size="4" text-anchor="middle" fill="#8a6a2a" font-weight="900" font-family="sans-serif">หุ้น</text></g>' for i in range(3))
def signswap(x, y=146):
    return (f'<rect x="{x-2}" y="{y-60}" width="4" height="60" fill="#8a8f9a"/><rect x="{x-40}" y="{y-62}" width="80" height="18" rx="2" fill="#2e6a8a"/><text x="{x}" y="{y-50}" font-size="7" text-anchor="middle" fill="#fff" font-weight="900" font-family="sans-serif">บริษัท จำกัด</text>'
            f'<g transform="rotate(-14 {x-10} {y-20})"><rect x="{x-44}" y="{y-30}" width="64" height="14" rx="2" fill="#a0683a"/><text x="{x-12}" y="{y-20.6}" font-size="5.6" text-anchor="middle" fill="#fff" font-weight="900" font-family="sans-serif">ห้างหุ้นส่วนจำกัด</text></g>' + shadow(x, y, 30, .14))
RECIPES[:0] = [
 ('ocpb-complaint-mediation-shop', 'cmfile', (-20, 380), lambda: BG('office', 'R') + big(tablebox(214), 214, 1.2) + sign2(124, 'สคบ. รับเรื่อง', 'เสนอคณะกรรมการ', '#3d7ea6')),
 ('ocpb-complaint-mediation-shop', 'cmmediate', (-20, 380), lambda: BG('gov', 'L') + big(roundtable2(132) + teacup(120, 116) + teacup(146, 116) + doc2(118, 80, 'ข้อตกลง', '#2e8a6a'), 132, 1.2) + sign2(226, 'ไกล่เกลี่ย', 'ต้องยอมทั้งสองฝ่าย', '#2e8a6a')),
 ('ocpb-complaint-mediation-shop', 'cmsettle', (-20, 380), lambda: BG('outdoor', 'L') + big(govbuilding(104, 146, 60), 134, 1.0) + sign2(226, 'ตกลงไม่ได้', 'สคบ. อาจฟ้องแทน', '#c0392b')),
 ('ocpb-public-warning-shop', 'nwnamed', (-20, 380), lambda: BG('office', 'R') + big(teaktable(218, 146, 70) + laptop(204, 116, w=36) + powerstrip(240), 218, 1.08) + sign2(124, 'ประกาศชื่อร้าน', 'กฎหมายให้ทำได้', '#c0392b')),
 ('ocpb-public-warning-shop', 'nwtest', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 64) + powerstrip(122) + tester(150), 132, 1.2) + sign2(226, 'เก็บตัวอย่างไปทดสอบ', 'ไม่ต้องจ่ายเงิน', '#e07f1f')),
 ('ocpb-public-warning-shop', 'nwreply', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 64) + clipboard(116, 82) + doc2(142, 80, 'คำชี้แจง', '#2e8a6a'), 132, 1.2) + sign2(226, 'ร้านมีสิทธิ์', 'ชี้แจงข้อเท็จจริง', '#2e8a6a')),
 ('consumer-free-user-special-law', 'csfree', (-20, 380), lambda: BG('cosmetic', 'R') + big(freesign(214), 214, 1.2) + sign2(124, 'ได้ของฟรี', 'ก็เป็นผู้บริโภค', '#c85a8a')),
 ('consumer-free-user-special-law', 'csadvert', (-20, 380), lambda: BG('home', 'L') + big(ringlight(110) + teaktable(150, 146, 40) + soaps(146, 116), 132, 1.1) + sign2(226, 'รับจ้างรีวิว', 'ก็เป็นผู้ประกอบธุรกิจ', '#c85a8a')),
 ('consumer-free-user-special-law', 'csspecial', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 64) + lawbooks(132), 132, 1.2) + sign2(226, 'มีกฎหมายเฉพาะ', 'ใช้กฎหมายนั้นก่อน', '#2e4a7a')),
 ('shop-old-debt-prescribed', 'pdold', (-20, 380), lambda: BG('shop', 'R') + big(cementbags(186) + rebars(248), 220, 1.08) + sign2(124, 'ค่าของร้าน', 'อายุความ 2 ปี', '#e07f1f')),
 ('shop-old-debt-prescribed', 'pdpaid', (-20, 380), lambda: BG('shop', 'L') + big(counter(100, 64, '#f2e2c8', '#8a5a32', y=122) + phonepost(118, 78, 'เงินเข้า') + receipt(146, 88), 132, 1.1) + sign2(226, 'จ่ายมาเองแล้ว', 'เรียกคืนไม่ได้', '#2e8a6a')),
 ('shop-old-debt-prescribed', 'pdinterest', (-20, 380), lambda: BG('parts', 'L') + big(teaktable(132, 146, 64) + metalbox(132) + padlock(132, 104), 132, 1.2) + sign2(226, 'ต้นเงินขาดอายุความ', 'ดอกเบี้ยขาดด้วย', '#3d7ea6')),
 ('debt-prescription-interrupt', 'itack', (-20, 380), lambda: BG('shop', 'R') + big(appliances(200), 214, 1.08) + sign2(124, 'ลูกค้าจ่ายบางส่วน', 'อายุความสะดุด', '#2e8a6a')),
 ('debt-prescription-interrupt', 'itwithdraw', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 64) + folders(132, 116), 132, 1.2) + sign2(226, 'ถอนฟ้อง', 'เหมือนไม่เคยสะดุด', '#c0392b')),
 ('debt-prescription-interrupt', 'itflood', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 60) + candles(132), 132, 1.2) + sign2(226, 'ลูกหนี้เสียชีวิต', 'ขยายได้ถึง 1 ปี', '#5a6a7a')),
 ('contract-deadline-counting', 'dcmonth', (-20, 380), lambda: BG('shop', 'R') + bigcal(196, 66, 'ม.ค.', ('1', '8')) + big(vinylrolls(214), 220, 1.1) + sign2(124, 'นับเป็นวัน', 'ไม่นับวันแรก', '#3d7ea6')),
 ('contract-deadline-counting', 'dcholiday', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 64) + bigcal(108, 72, 'ก.พ.', ('28',)), 132, 1.15) + sign2(226, 'ไม่มีวันตรงกัน', 'ใช้วันสิ้นเดือน', '#e07f1f')),
 ('contract-deadline-counting', 'dcextend', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 64) + bigcal(106, 72, 'มี.ค.', ('7', '14')) + ruler2(150), 132, 1.15) + sign2(226, 'ขยายเวลา', 'นับต่อจากวันเดิม', '#3d7ea6')),
 ('partnership-convert-company', 'cvconsent', (-20, 380), lambda: BG('menu:คาเฟ่', 'R') + big(roaster(200), 214, 1.1) + sign2(124, 'แปลงเป็นบริษัท', 'หุ้นส่วนต้องยอมทุกคน', '#6a4426')),
 ('partnership-convert-company', 'cvshares', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 64) + sharecerts(132), 132, 1.2) + sign2(226, 'ชำระค่าหุ้น', 'อย่างน้อย 25%', '#2e8a6a')),
 ('partnership-convert-company', 'cvhandover', (-20, 380), lambda: BG('shop', 'L') + big(signswap(132), 132, 1.05) + sign2(226, 'หนี้ของห้างเดิม', 'บริษัทรับไปด้วย', '#3d7ea6')),
]

# ชุด v19 (เรื่อง 587–593)
def salonchair(x, y=146):
    return (shadow(x, y, 16, .15) + f'<path d="M{x} {y}v-16M{x-12} {y}h24" stroke="#8a8f9a" stroke-width="3"/><g filter="{SH}"><rect x="{x-14}" y="{y-30}" width="28" height="14" rx="4" fill="#c0392b"/></g>'
            f'<rect x="{x-12}" y="{y-54}" width="24" height="26" rx="6" fill="#c0392b"/><path d="M{x-16} {y-28}h6M{x+10} {y-28}h6" stroke="#8a8f9a" stroke-width="3" stroke-linecap="round"/>')
def mirror(x, y):
    return f'<g filter="{SH}"><rect x="{x-16}" y="{y}" width="32" height="40" rx="14" fill="#c8a040"/></g><rect x="{x-13}" y="{y+3}" width="26" height="34" rx="12" fill="#d8eef8"/><path d="M{x-6} {y+8}l-4 8M{x} {y+8}l-6 12" stroke="#fff" stroke-width="1.6" opacity=".8"/>'
def brochure(x, y=116, t='10%'):
    return f'<g transform="rotate(-8 {x} {y-12})"><g filter="{SH}"><path d="M{x-14} {y}v-24l9 2v24zM{x-5} {y+2}v-24l9-2v24zM{x+4} {y}v-24l9 2v24z" fill="#fff"/></g><rect x="{x-12}" y="{y-20}" width="6" height="8" fill="#2e8a6a"/><text x="{x+8}" y="{y-10}" font-size="5" text-anchor="middle" fill="#c0392b" font-weight="900" font-family="sans-serif">{t}</text></g>'
def filecabinet(x, y=146, t='5 ปี'):
    return shadow(x, y, 16, .15) + f'<g filter="{SH}"><rect x="{x-16}" y="{y-62}" width="32" height="62" rx="2" fill="#8a96a8"/></g>' + ''.join(f'<rect x="{x-13}" y="{y-58+i*19}" width="26" height="16" rx="1" fill="#a8b4c4"/><rect x="{x-5}" y="{y-52+i*19}" width="10" height="3" rx="1" fill="#5a6a7a"/>' for i in range(3)) + f'<rect x="{x-8}" y="{y-56}" width="16" height="6" fill="#fff"/><text x="{x}" y="{y-51.6}" font-size="4.4" text-anchor="middle" fill="#c0392b" font-weight="900" font-family="sans-serif">{t}</text>'
def stopsign(x, y=116):
    return f'<path d="M{x} {y}v-12" stroke="#8a8f9a" stroke-width="1.6"/><path d="M{x-4} {y-22}h8l4 4v8l-4 4h-8l-4-4v-8z" fill="#d9363e"/><path d="M{x-3} {y-15}h6" stroke="#fff" stroke-width="1.6"/>'
def creamshelf(x, y):
    return shelfwall(x, y, 76, rows=2, items=('#fde2ec', '#f6e8d0', '#e8f4ec', '#fff', '#f2d0dc', '#e8eef8'))
def crackedphones(x, y=116):
    return ''.join(f'<g transform="rotate({(-6,4,-2)[i]} {x-14+i*14} {y-8})"><rect x="{x-19+i*14}" y="{y-18}" width="10" height="18" rx="2" fill="#2a2a32"/><rect x="{x-18+i*14}" y="{y-16}" width="8" height="13" fill="#3d5a7a"/><path d="M{x-16+i*14} {y-15}l3 5-2 4 3 3" stroke="#e8eef6" stroke-width=".7" fill="none"/></g>' for i in range(3))
def govenvelope(x, y=116):
    return f'<g transform="rotate(-5 {x} {y-10})"><g filter="{SH}"><rect x="{x-18}" y="{y-20}" width="36" height="20" rx="1.5" fill="#f6efdc"/></g><path d="M{x-18} {y-20}l18 12 18-12" stroke="#e6dccb" fill="none"/><circle cx="{x+10}" cy="{y-7}" r="4" fill="#2e4a7a"/><path d="M{x+8} {y-7}h4M{x+10} {y-9}v4" stroke="#e8c04a" stroke-width=".8"/></g>'
RECIPES[:0] = [
 ('shop-sell-life-insurance-side', 'laneed', (-20, 380), lambda: BG('shop', 'R') + big(showcase_phones(182, 84) + label(224, 142, 'ประกันชีวิต?', bg='#fff', fg='#c0392b', fs=5.4), 224, 1.06) + sign2(124, 'ขายประกันชีวิต', 'ต้องมีใบอนุญาต', '#c0392b')),
 ('shop-sell-life-insurance-side', 'larenew', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 64) + certframe(110, 82) + calendar6(150, 82).replace('6 เดือน', '2 เดือน'), 132, 1.15) + sign2(226, 'ใบอนุญาตมีอายุ 1 ปี', 'ต่อก่อนหมด 2 เดือน', '#3d7ea6')),
 ('shop-sell-life-insurance-side', 'laname', (-20, 380), lambda: BG('shop', 'L') + big(shopclosed(104, 146, 62) + ladder(170), 136, 1.0) + sign2(226, 'ใช้ชื่อ "ประกันชีวิต"', 'ต้องได้รับอนุญาต', '#c0392b')),
 ('insurance-agent-collect-premium', 'prmissing', (-20, 380), lambda: BG('cosmetic', 'R') + mirror(232, 66) + big(salonchair(222), 222, 1.15) + sign2(124, 'จ่ายเบี้ยผ่านตัวแทน', 'บริษัทร่วมรับผิด', '#2e8a6a')),
 ('insurance-agent-collect-premium', 'prpolicy', (-20, 380), lambda: BG('condo', 'L') + big(mailbox(126) + teaktable(170, 146, 30) + regmail(156, 98), 140, 1.1) + sign2(226, 'ได้กรมธรรม์แล้ว', '= ถือว่าจ่ายแล้ว', '#2e8a6a')),
 ('insurance-agent-collect-premium', 'prwho', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 64) + doc2(118, 80, 'หนังสือมอบอำนาจ', '#c0392b') + stopsign(152), 132, 1.15) + sign2(226, 'ไม่มีหนังสือมอบ', 'ห้ามรับเบี้ย', '#c0392b')),
 ('life-policy-advert-favor', 'brfavor', (-20, 380), lambda: BG('outdoor', 'R') + big(teaktable(218, 146, 70) + brochure(200) + doc2(222, 80, 'กรมธรรม์', '#2e4a7a') + crate(246, 146, w=28, h=18), 218, 1.06) + sign2(124, 'โฆษณาขัดกรมธรรม์', 'ตีความเป็นคุณผู้ซื้อ', '#2e8a6a')),
 ('life-policy-advert-favor', 'brform', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 64) + doc2(110, 80, 'แบบที่อนุมัติ', '#2e8a6a') + doc2(146, 80, 'ฉบับที่ได้', '#c0392b'), 132, 1.15) + sign2(226, 'กรมธรรม์ผิดแบบ', 'เลือกได้ / เลิกได้', '#e07f1f')),
 ('life-policy-advert-favor', 'brdelay', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 64) + folders(118, 116) + folders(146, 116), 132, 1.2) + sign2(226, 'ประวิงการจ่ายเงิน', 'ปรับไม่เกิน 5 แสน', '#c0392b')),
 ('shop-insurance-broker-company', 'bkwho', (-20, 380), lambda: BG('office', 'R') + big(teaktable(218, 146, 70) + folders(210, 116) + nameplate(240, 116, 'นายหน้า'), 218, 1.08) + sign2(124, 'นายหน้า', 'ไม่ใช่ตัวแทน', '#3d7ea6')),
 ('shop-insurance-broker-company', 'bkstaff', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 64) + stopsign(118) + idcard(146, 107, -3), 132, 1.2) + sign2(226, 'ไม่มีใบอนุญาต', 'ห้ามชี้ช่องขาย', '#c0392b')),
 ('shop-insurance-broker-company', 'bkledger', (-20, 380), lambda: BG('office', 'L') + big(filecabinet(118) + filecabinet(152), 136, 1.15) + sign2(226, 'เก็บสมุดบัญชี', 'อย่างน้อย 5 ปี', '#3d7ea6')),
 ('foreign-insurance-solicit-name', 'fiforeign', (-20, 380), lambda: BG('shop', 'R') + ratesboard(196, 70) + big(counter(186, 72, '#d8f0e4', '#2e7a5a') + brochure(222, 118, 'USD'), 222, 1.08) + sign2(124, 'ชวนซื้อประกันนอก', 'คุกไม่เกิน 6 เดือน', '#c0392b')),
 ('foreign-insurance-solicit-name', 'fibrochure', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 64) + brochure(120, 116, '?') + stamp(152, 116), 132, 1.2) + sign2(226, 'โบรชัวร์ไม่ผ่านบริษัท', 'ห้ามใช้', '#c0392b')),
 ('foreign-insurance-solicit-name', 'fiprotect', (-20, 380), lambda: BG('shop', 'L') + big(counter(100, 64, '#f2e2c8', '#8a5a32', y=122) + label(132, 112, 'ไม่ได้ขายประกัน', bg='#fff', fg='#2e8a6a', fs=5.4), 132, 1.15) + sign2(226, 'ร้านทั่วไป', 'ห้ามใช้คำว่าประกันชีวิต', '#e07f1f')),
 ('ocpb-inspector-visit-shop', 'oivisit', (-20, 380), lambda: BG('cosmetic', 'R') + big(counter(186, 72, '#fde2ec', '#b85a8a') + soaps(206, 112) + idcard(244, 107, -3), 222, 1.08) + sign2(124, 'เก็บตัวอย่าง', 'ไม่ต้องจ่ายเงิน', '#c85a8a')),
 ('ocpb-inspector-visit-shop', 'oiid', (-20, 380), lambda: BG('shop', 'L') + big(door204(132, 146, 'ร้าน', False) + teaktable(170, 146, 30) + idcard(170, 107, -3), 146, 1.05) + sign2(226, 'ขอดูบัตร', 'เจ้าหน้าที่ต้องแสดง', '#3d7ea6')),
 ('ocpb-inspector-visit-shop', 'oisearch', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 64) + ledger(112, 98) + doc2(146, 80, 'หนังสือเรียก', '#c0392b'), 132, 1.15) + sign2(226, 'ขัดขวางเจ้าหน้าที่', 'คุกไม่เกิน 1 เดือน', '#c0392b')),
 ('ocpb-order-documents-shop', 'odletter', (-20, 380), lambda: BG('parts', 'R') + big(teaktable(218, 146, 70) + crackedphones(204) + govenvelope(238), 218, 1.08) + sign2(124, 'ไม่ส่งเอกสาร', 'คุกไม่เกิน 1 เดือน', '#c0392b')),
 ('ocpb-order-documents-shop', 'odexplain', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 70) + folders(118, 116) + balance(152, 116), 132, 1.15) + sign2(226, 'ร้านมีสิทธิ์', 'ชี้แจงก่อนถูกสั่ง', '#2e8a6a')),
 ('ocpb-order-documents-shop', 'odignore', (-20, 380), lambda: BG('office', 'L') + big(daydial(132, '10', 'วัน', 146, '#7a5ab0'), 132, 1.5) + sign2(226, 'ไม่เห็นด้วยคำสั่ง', 'อุทธรณ์ใน 10 วัน', '#7a5ab0')),
]

# ชุด v20 (เรื่อง 580–586)
def zonemap(x, y, w=60, h=44):
    return (f'<g filter="{SH}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="#fff"/></g><rect x="{x+3}" y="{y+3}" width="{w*.45:.0f}" height="{h*.5:.0f}" fill="#f2c832" opacity=".8"/><rect x="{x+3+w*.45:.0f}" y="{y+3}" width="{w*.5:.0f}" height="{h*.5:.0f}" fill="#e85a5a" opacity=".7"/>'
            f'<rect x="{x+3}" y="{y+3+h*.5:.0f}" width="{w-6}" height="{h*.42:.0f}" fill="#7ab86a" opacity=".8"/><path d="M{x+3} {y+h*.5+3:.0f}H{x+w-3}M{x+w*.48:.0f} {y+3}V{y+h-3}" stroke="#fff" stroke-width="2"/><circle cx="{x+w*.7:.0f}" cy="{y+h*.3:.0f}" r="3" fill="#2e4a7a"/>')
def concretefence(x0, x1, y=146):
    return f'<rect x="{x0}" y="{y-26}" width="{x1-x0}" height="26" fill="#c8c4bc"/>' + ''.join(f'<rect x="{x}" y="{y-30}" width="7" height="30" fill="#b0aca4"/>' for x in range(int(x0), int(x1), 24)) + f'<path d="M{x0} {y-14}H{x1}" stroke="#a8a49c"/>'
def parkinglot(x0, x1, y=146):
    return f'<path d="M{x0} {y+4}l10-14h{x1-x0-20}l10 14z" fill="#8a8a92"/>' + ''.join(f'<path d="M{x} {y+2}l5-10" stroke="#fff" stroke-width="1.6"/>' for x in range(int(x0)+16, int(x1)-8, 26))
def brickwall(x0, x1, y=146, h=40):
    s_ = f'<rect x="{x0}" y="{y-h}" width="{x1-x0}" height="{h}" fill="#c8744a"/>'
    for r in range(int(h/8)):
        off = 0 if r % 2 else 8
        s_ += f'<path d="M{x0} {y-h+r*8}H{x1}" stroke="#a8582e"/>' + ''.join(f'<path d="M{x} {y-h+r*8}v8" stroke="#a8582e"/>' for x in range(int(x0)+off, int(x1), 16))
    return s_
def roller(x, y=146):
    return shadow(x, y, 24, .16) + f'<rect x="{x-24}" y="{y-14}" width="20" height="14" rx="7" fill="#5a5f6a"/><g filter="{SH}"><rect x="{x-6}" y="{y-28}" width="30" height="20" rx="2" fill="#f2c832"/></g><rect x="{x+4}" y="{y-38}" width="16" height="12" fill="#cfe6f5" stroke="#3a3a42" stroke-width="1.4"/><circle cx="{x+16}" cy="{y-6}" r="6" fill="#2a2a30"/>'
def halfroad(x0, x1, y=150):
    return f'<path d="M{x0} {y}l12-14h{(x1-x0)*.55:.0f}v14z" fill="#4a4a52"/><path d="M{x0+(x1-x0)*.55+12:.0f} {y-14}h{(x1-x0)*.45-12:.0f}l0 14h-{(x1-x0)*.45-12:.0f}z" fill="#b89870"/><path d="M{x0+20} {y-7}h{(x1-x0)*.4:.0f}" stroke="#f6f2ea" stroke-width="1.6" stroke-dasharray="6 4"/>'
def billboard(x, y=146):
    return (f'<path d="M{x-20} {y}v-46M{x+20} {y}v-46" stroke="#5a5f6a" stroke-width="3"/><g filter="{SH}"><rect x="{x-38}" y="{y-80}" width="76" height="38" rx="2" fill="#fff"/></g><rect x="{x-35}" y="{y-77}" width="70" height="32" fill="#9ad0f0"/>'
            f'<path d="M{x-35} {y-56}h70v11h-70z" fill="#5ab8e0"/><path d="M{x-28} {y-52}q10-3 20 0t20 0" stroke="#fff" fill="none"/><path d="M{x+10} {y-74}l10 12h-20z" fill="#5a9e6f"/><text x="{x-14}" y="{y-64}" font-size="6" text-anchor="middle" fill="#fff" font-weight="900" font-family="sans-serif">สระว่ายน้ำ!</text>')
def meshfence(x0, x1, y=146):
    return f'<rect x="{x0}" y="{y-40}" width="{x1-x0}" height="40" fill="none" stroke="#8a8f9a" stroke-width="1"/>' + ''.join(f'<path d="M{x} {y-40}l12 40M{x+12} {y-40}l-12 40" stroke="#a8aeb8" stroke-width=".6"/>' for x in range(int(x0), int(x1), 8)) + ''.join(f'<path d="M{x} {y}v-42" stroke="#6a6f7a" stroke-width="2.4"/>' for x in (x0, x1))
def swing(x, y=146):
    return shadow(x, y, 20, .12) + f'<path d="M{x-20} {y}l8-44h24l8 44" stroke="#c0392b" stroke-width="3" fill="none"/><path d="M{x-4} {y-44}v30M{x+4} {y-44}v30" stroke="#8a8f9a"/><rect x="{x-7}" y="{y-14}" width="14" height="3" rx="1" fill="#f2c832"/>'
def receiptprinter(x, y=116):
    return f'<g filter="{SH}"><rect x="{x-12}" y="{y-12}" width="24" height="12" rx="2" fill="#3a3a48"/></g><path d="M{x-7} {y-12}v-14h14v14" fill="#fff" stroke="#d8dee4"/><path d="M{x-4} {y-22}h8M{x-4} {y-19}h6M{x-4} {y-16}h8" stroke="#c8bfae"/>'
def torndoc2(x, y, t='ใบอนุญาต'):
    return (f'<g transform="rotate(-8 {x+10} {y+18})"><g filter="{SH}"><path d="M{x} {y}h18l-3 10 4 8-3 10 2 10h-18z" fill="#fffdf6"/></g><rect x="{x}" y="{y}" width="17" height="6" fill="#2e8a6a"/></g>'
            f'<g transform="rotate(10 {x+30} {y+20})"><g filter="{SH}"><path d="M{x+22} {y+2}h16v38h-16l2-10-4-8 3-10z" fill="#fffdf6"/></g><rect x="{x+23}" y="{y+2}" width="15" height="6" fill="#2e8a6a"/></g>')
RECIPES[:0] = [
 ('shop-local-rules-vs-ministry', 'lrlayers', (-20, 380), lambda: BG('outdoor', 'R') + big(grassplot(170, 90) + stakes(182, 258, 146) + cone(272), 218, 1.1) + sign2(124, 'กฎกระทรวง', '= มาตรฐานกลาง', '#2e4a7a')),
 ('shop-local-rules-vs-ministry', 'lrlocal', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 70) + doc2(112, 80, 'ข้อบัญญัติ', '#2e4a7a') + stamp(152, 116), 132, 1.15) + sign2(226, 'ข้อบัญญัติท้องถิ่น', 'ต้องผ่านการเห็นชอบ', '#2e4a7a')),
 ('shop-local-rules-vs-ministry', 'lrfreeze', (-20, 380), lambda: BG('office', 'L') + big(easel(132).replace('#9ac8e8', '#fff') + zonemap(104, 70, 56, 40), 132, 1.0) + sign2(226, 'ขัดผังเมือง', 'ใช้ผังเมืองเป็นหลัก', '#e07f1f')),
 ('shop-fence-parking-is-building', 'fpfence', (-20, 380), lambda: BG('shop', 'R') + big(concretefence(172, 262), 218, 1.1) + sign2(124, 'รั้วติดที่สาธารณะ', '= อาคาร', '#c0392b')),
 ('shop-fence-parking-is-building', 'fpparking', (-20, 380), lambda: BG('shop', 'L') + big(parkinglot(92, 190) + pickup(140), 140, 1.0) + sign2(226, 'ลานจอดรถ', 'อาจนับเป็นอาคาร', '#e07f1f')),
 ('shop-fence-parking-is-building', 'fpdemolish', (-20, 380), lambda: BG('outdoor', 'L') + big(brickwall(98, 176) + tape(110, 164, 150, '1.5 ม.'), 136, 1.0) + sign2(226, 'รื้อห่างถนน < 2 ม.', 'ต้องขอ / แจ้งก่อน', '#c0392b')),
 ('land-split-ten-plots-permit', 'spcount', (-20, 380), lambda: BG('outdoor', 'R') + big(grassplot(166, 46) + grassplot(216, 46, '#a8d878') + stakes(176, 256, 146), 214, 1.05) + sign2(124, 'แบ่งขาย ≥ 10 แปลง', '= ต้องขอจัดสรร', '#3a7a4a')),
 ('land-split-ten-plots-permit', 'spfreeze', (-20, 380), lambda: BG('gov', 'L') + big(counter(100, 64, '#e8e0c8', '#5a6a3a', y=122) + landtitle(108, 88) + stamp(150, 120), 132, 1.1) + sign2(226, 'ไม่เห็นด้วยคำสั่ง', 'อุทธรณ์ใน 30 วัน', '#7a5ab0')),
 ('land-split-ten-plots-permit', 'sppenalty', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 64) + cashstack(118, 116, 'ปรับ') + doc2(142, 80, 'ใบปรับ', '#c0392b'), 132, 1.15) + sign2(226, 'จัดสรรโดยไม่ขอ', 'คุก ≤ 2 ปี + ปรับ', '#c0392b')),
 ('land-allot-permit-steps', 'apdocs', (-20, 380), lambda: BG('gov', 'R') + big(counter(184, 76, '#e8e0c8', '#5a6a3a') + folders(206, 118) + landtitle(226, 90), 222, 1.06) + sign2(124, 'ยื่นขอจัดสรร', 'ที่สำนักงานที่ดินจังหวัด', '#5a6a3a')),
 ('land-allot-permit-steps', 'apguarantee', (-20, 380), lambda: BG('outdoor', 'L') + big(halfroad(92, 196) + roller(152, 140) + cone(108), 140, 1.0) + sign2(226, 'สาธารณูปโภคยังไม่เสร็จ', 'ให้ธนาคารค้ำประกัน', '#2e4a7a')),
 ('land-allot-permit-steps', 'apappeal', (-20, 380), lambda: BG('gov', 'L') + big(daydial(132, '45', 'วัน', 146, '#2e8a6a'), 132, 1.5) + sign2(226, 'กรรมการไม่ตอบใน 45 วัน', 'ถือว่าเห็นชอบ', '#2e8a6a')),
 ('land-allot-advert-truth', 'adclaim', (-20, 380), lambda: BG('outdoor', 'R') + big(billboard(214), 214, 1.0) + sign2(124, 'โฆษณาไม่ตรงจริง', 'ปรับไม่เกิน 1 แสน', '#c0392b')),
 ('land-allot-advert-truth', 'adcontract', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 64) + doc2(110, 80, 'แบบมาตรฐาน', '#2e8a6a') + doc2(146, 80, 'ร่างเอง', '#c0392b'), 132, 1.15) + sign2(226, 'ไม่ตามแบบ + ไม่เป็นคุณ', 'ข้อนั้นไม่มีผล', '#c0392b')),
 ('land-allot-advert-truth', 'adreceipt', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 64) + receiptprinter(118) + cashstack(150, 116, 'จอง'), 132, 1.2) + sign2(226, 'รับเงินจอง', 'ออกใบเสร็จลงชื่อ', '#2e8a6a')),
 ('land-allot-off-plan-order', 'opblock', (-20, 380), lambda: BG('outdoor', 'R') + big(halfroad(170, 270) + meshfence(196, 246), 218, 1.0) + sign2(124, 'ถนนส่วนกลาง', '= ภาระจำยอม ห้ามปิด', '#c0392b')),
 ('land-allot-off-plan-order', 'optransfer', (-20, 380), lambda: BG('outdoor', 'L') + big(swing(116) + bench(162), 140, 1.0) + sign2(226, 'สวน / ถนนส่วนกลาง', 'ห้ามโอนขาย', '#c0392b')),
 ('land-allot-off-plan-order', 'opdissolve', (-20, 380), lambda: BG('office', 'L') + big(shutter(100, 88, 70, 58, 'ปิดทำการ') + box(176, 146, 26, 18), 136, 1.0) + sign2(226, 'บริษัทเลิกกิจการ', 'ใช้ ม.40 โดยอนุโลม', '#5a6a7a')),
 ('land-allot-cancel-project', 'cnfile', (-20, 380), lambda: BG('outdoor', 'R') + big(grassplot(166, 90, '#a8c070') + daydial(232, '60', 'วัน', 146, '#e07f1f'), 214, 1.05) + sign2(124, 'ขอยกเลิกโครงการ', 'ปิดประกาศ 60 วัน', '#e07f1f')),
 ('land-allot-cancel-project', 'cnobject', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 70) + doc2(110, 80, 'คัดค้าน', '#c0392b') + doc2(146, 80, 'คัดค้าน', '#c0392b'), 132, 1.15) + sign2(226, 'ผู้ซื้อคัดค้าน', 'คำขอถูกยกเลิก', '#2e8a6a')),
 ('land-allot-cancel-project', 'cndone', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 64) + torndoc2(114, 76), 132, 1.2) + sign2(226, 'สั่งยกเลิกแล้ว', 'ใบอนุญาตสิ้นผล', '#5a6a7a')),
]

# ชุด v21 (เรื่อง 573–579)
def sootwall(x, y=146, w=80):
    return f'<rect x="{x}" y="{y-70}" width="{w}" height="70" fill="#d8ccb8"/><path d="M{x+10} {y-30}q10-40 30-36q20 4 30-10" fill="#3a3a40" opacity=".35"/><path d="M{x+20} {y-20}q6-26 22-28" fill="#2a2a30" opacity=".3"/>' + stove(x+w/2, y)
def bell(x, y=116):
    return f'<path d="M{x-7} {y}q0-10 7-10t7 10z" fill="#e8c04a"/><rect x="{x-9}" y="{y-1}" width="18" height="2" rx="1" fill="#c8a03a"/><circle cx="{x}" cy="{y-11}" r="1.6" fill="#c8a03a"/>'
def keyrack(x, y):
    return f'<rect x="{x}" y="{y}" width="40" height="26" rx="2" fill="#a0683a"/>' + ''.join(f'<circle cx="{x+7+(i%4)*9}" cy="{y+6+(i//4)*12}" r="1.4" fill="#e8c04a"/><path d="M{x+7+(i%4)*9} {y+7+(i//4)*12}v5" stroke="#c8a03a" stroke-width="1.6"/>' for i in range(8))
def gel(x, y=116):
    return f'<rect x="{x-5}" y="{y-14}" width="10" height="14" rx="2" fill="#bfe8f0"/><rect x="{x-3}" y="{y-20}" width="6" height="6" fill="#3d7ea6"/><path d="M{x+3} {y-19}h5" stroke="#3d7ea6" stroke-width="2"/>'
def mask(x, y=116):
    return f'<path d="M{x-9} {y-2}q9 4 18 0v-8q-9-3-18 0z" fill="#cfe6f5"/><path d="M{x-9} {y-6}q-4 0-4-3M{x+9} {y-6}q4 0 4-3" stroke="#8ab0c8" fill="none"/><path d="M{x-6} {y-7}h12M{x-6} {y-4}h12" stroke="#a8c8dc" stroke-width=".6"/>'
def flashlight(x, y=116):
    return f'<rect x="{x-12}" y="{y-6}" width="16" height="6" rx="2" fill="#3a3a42"/><path d="M{x+4} {y-7}h4v8h-4z" fill="#5a5f6a"/><path d="M{x+8} {y-7}l20-6v18l-20-4z" fill="#fff6c8" opacity=".5"/>'
def woodsign(x, y=146, t='เกสต์เฮาส์'):
    return shadow(x, y, 20, .14) + f'<path d="M{x-16} {y}v-40M{x+16} {y}v-40" stroke="#6a4426" stroke-width="3"/><g filter="{SH}"><rect x="{x-30}" y="{y-56}" width="60" height="20" rx="3" fill="#a0683a"/></g><rect x="{x-27}" y="{y-53}" width="54" height="14" rx="2" fill="none" stroke="#e8c890" stroke-width=".8"/><text x="{x}" y="{y-43}" font-size="7" text-anchor="middle" fill="#fff6dc" font-weight="900" font-family="sans-serif">{t}</text>'
def firemap2(x, y, w=40, h=30):
    return f'<g filter="{SH}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1.5" fill="#fff"/></g><rect x="{x}" y="{y}" width="{w}" height="6" fill="#c0392b"/><path d="M{x+4} {y+12}h{w-8}v{h-16}h-{w-8}z M{x+w/2} {y+12}v{h-16}" stroke="#8a8f9a" fill="none"/><path d="M{x+8} {y+20}h{w/2}l-4-3M{x+8+w/2} {y+20}l-4 3" stroke="#2e8a4a" stroke-width="1.6" fill="none"/><circle cx="{x+9}" cy="{y+22}" r="1.6" fill="#c0392b"/>'
def boxsign(x, y=146):
    return f'<path d="M{x-40} {y-80}h40" stroke="#5a5f6a" stroke-width="3"/><g filter="{SH}"><rect x="{x-6}" y="{y-96}" width="54" height="32" rx="3" fill="#f2c832"/></g><rect x="{x-3}" y="{y-93}" width="48" height="26" rx="2" fill="#fff6c8"/><text x="{x+21}" y="{y-77}" font-size="7" text-anchor="middle" fill="#c0392b" font-weight="900" font-family="sans-serif">ก๋วยเตี๋ยว</text><path d="M{x} {y-64}l-6 14M{x+40} {y-64}l6 14" stroke="#5a5f6a" stroke-width="1.6"/>'
def sidewalk(x0, x1, y=150):
    return f'<rect x="{x0}" y="{y-6}" width="{x1-x0}" height="6" fill="#c8c4bc"/>' + ''.join(f'<path d="M{x} {y-6}v6" stroke="#a8a49c"/>' for x in range(int(x0), int(x1), 16))
def holewall(x, y=146, w=90):
    return f'<rect x="{x}" y="{y-80}" width="{w}" height="80" fill="#e8dcc8"/><path d="M{x+w*.25:.0f} {y}v-50l8-8 6 4 10-6 8 6 6-2v56z" fill="#5a4a3a" opacity=".55"/>' + ''.join(f'<rect x="{x+w*.2+i*7:.0f}" y="{y-6-(i%2)*4}" width="6" height="5" fill="#a8a49c"/>' for i in range(6))
def foldtable(x, y=146):
    return shadow(x, y, 18, .14) + f'<rect x="{x-18}" y="{y-24}" width="36" height="3" rx="1" fill="#e8e0d0"/><path d="M{x-14} {y}l20-21M{x+14} {y}l-20-21" stroke="#8a8f9a" stroke-width="1.6"/>'
def ropebarrier(x0, x1, y=146):
    return ''.join(f'<rect x="{x-2}" y="{y-34}" width="4" height="34" fill="#c8a040"/><circle cx="{x}" cy="{y-35}" r="3" fill="#e8c04a"/><ellipse cx="{x}" cy="{y}" rx="7" ry="2" fill="#a8802a"/>' for x in (x0, x1)) + f'<path d="M{x0} {y-30}q{(x1-x0)/2} 12 {x1-x0} 0" stroke="#c0392b" stroke-width="3" fill="none"/>'
def mezzanine(x, y=146):
    return f'<rect x="{x-40}" y="{y-60}" width="80" height="5" fill="#8a5a32"/><path d="M{x+30} {y-55}v55" stroke="#6a4426" stroke-width="3"/>' + ''.join(f'<path d="M{x-36+i*7} {y-6-i*7}h10" stroke="#a87a4a" stroke-width="3"/>' for i in range(8))
def wetwall(x, y=146, w=60):
    return f'<rect x="{x}" y="{y-80}" width="{w}" height="80" fill="#e0d8cc"/><path d="M{x+w/2} {y-80}v80" stroke="#b8b0a4" stroke-width="3"/><path d="M{x+w/2-14} {y-40}q6 20 14 30q8-14 12-34" fill="#8a9aa8" opacity=".35"/>' + drips(x+w/2-4, y-14, 2)
RECIPES[:0] = [
 ('guesthouse-close-fire-fee', 'clfire', (-20, 380), lambda: BG('kitchen', 'R') + big(sootwall(178, 146, 82), 218, 1.05) + sign2(124, 'ที่พักไฟไหม้', 'แจ้งภายใน 15 วัน', '#c0392b')),
 ('guesthouse-close-fire-fee', 'clquit', (-20, 380), lambda: BG('home', 'L') + big(suitcase(108) + suitcase(132, 146, '#e8833a') + calendar6(150, 82).replace('6 เดือน', '15 วัน') + teaktable(166, 146, 30), 136, 1.1) + sign2(226, 'จะเลิกกิจการ', 'แจ้งล่วงหน้า ≥ 15 วัน', '#e07f1f')),
 ('guesthouse-close-fire-fee', 'clannual', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 64) + unpaidbill(112, 82) + moneyjar(152, 116, '+5%'), 132, 1.15) + sign2(226, 'ค้างค่าธรรมเนียมรายปี', 'เพิ่ม 5% ต่อเดือน', '#c0392b')),
 ('hotel-guest-register-fines', 'rgcheckin', (-20, 380), lambda: BG('home', 'R') + keyrack(204, 70) + big(counter(184, 76, '#e8d8b8', '#8a5a32') + bell(204, 118) + doc2(226, 86, 'บัตรผู้พัก', '#3d7ea6'), 222, 1.05) + sign2(124, 'ลงทะเบียนผู้พัก', 'ทันทีที่เข้าพัก', '#3d7ea6')),
 ('hotel-guest-register-fines', 'rgsend', (-20, 380), lambda: BG('condo', 'L') + big(postbox(118) + teaktable(160, 146, 40) + regmail(146, 98), 136, 1.1) + sign2(226, 'ส่งสำเนาทะเบียน', 'ให้นายทะเบียนทุกสัปดาห์', '#3d7ea6')),
 ('hotel-guest-register-fines', 'rgfake', (-20, 380), lambda: BG('home', 'L') + big(counter(100, 64, '#e8d8b8', '#8a5a32', y=122) + idcard(124, 113, -3) + magnifier(150, 112, 6, 80), 132, 1.1) + sign2(226, 'แขกแจ้งเท็จในบัตร', 'คุกไม่เกิน 1 เดือน', '#c0392b')),
 ('guesthouse-refuse-guest', 'rfwhy', (-20, 380), lambda: BG('outdoor', 'R') + big(woodsign(214, 146, 'รีสอร์ต') + streetlamp(256), 222, 1.0) + sign2(124, 'ปฏิเสธแขกได้', 'ตาม 4 เหตุในกฎหมาย', '#3d7ea6')),
 ('guesthouse-refuse-guest', 'rfsick', (-20, 380), lambda: BG('home', 'L') + big(counter(100, 64, '#eef6fa', '#3aa86a', y=122) + gel(116, 122) + mask(136, 122) + landline(156, 122), 132, 1.1) + sign2(226, 'รับแขกป่วยไว้', 'ต้องแจ้งสาธารณสุข', '#3aa86a')),
 ('guesthouse-refuse-guest', 'rfpolice', (-20, 380), lambda: BG('condo', 'L') + big(roomdoors(98, 2), 134, 1.0) + sign2(226, 'สงสัยมั่วสุม', 'แจ้งตำรวจทันที', '#c0392b')),
 ('hotel-signs-fire-map-fines', 'sglist', (-20, 380), lambda: BG('home', 'R') + big(woodsign(200) + certframe(228, 70), 220, 1.05) + sign2(124, 'ชื่อ ใบอนุญาต ราคา', 'ต้องติดให้เห็นชัด', '#3d7ea6')),
 ('hotel-signs-fire-map-fines', 'sgfire', (-20, 380), lambda: BG('home', 'L') + exitsign(166, 74) + big(door204(132, 146, '201', False) + firemap2(118, 90, 28, 22), 132, 1.05) + sign2(226, 'แผนผังหนีไฟ', 'ต้องติดทุกห้อง', '#c0392b')),
 ('hotel-signs-fire-map-fines', 'sgcover', (-20, 380), lambda: BG('office', 'L') + big(suitcase(100) + daydial(138, '90', 'วัน', 146, '#7a5ab0'), 124, 1.0) + sign2(226, 'ให้คนทำแทน ≤ 90 วัน', 'แจ้งภายใน 3 วัน', '#7a5ab0')),
 ('shop-sign-is-building', 'sbsize', (-20, 380), lambda: BG('noodle', 'R') + sidewalk(170, 290) + big(boxsign(196), 214, 1.0) + sign2(124, 'ป้ายเกิน 1 ตร.ม.', 'หรือหนักเกิน 10 กก.', '#e07f1f')),
 ('shop-sign-is-building', 'sbpermit', (-20, 380), lambda: BG('gov', 'L') + big(counter(100, 64, '#e8eef6', '#2e4a7a', y=122) + blueprint(112, 88, 36, 28) + stamp(154, 120), 132, 1.1) + sign2(226, 'ป้ายที่เป็นอาคาร', 'ต้องขอ / แจ้งก่อน', '#2e4a7a')),
 ('shop-sign-is-building', 'sbdouble', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 64) + calc(116, 116) + label(150, 104, '× 2', bg='#c0392b', fg='#fff', fs=8), 132, 1.2) + sign2(226, 'อาคารพาณิชย์ผิด', 'โทษเพิ่มเป็น 2 เท่า', '#c0392b')),
 ('shop-contractor-who-liable', 'ctwho', (-20, 380), lambda: BG('outdoor', 'R') + big(holewall(178, 146, 86) + hardhat(258), 218, 1.0) + sign2(124, 'รื้อใกล้ทางเท้า < 2 ม.', 'ต้องขออนุญาต', '#c0392b')),
 ('shop-contractor-who-liable', 'ctdouble', (-20, 380), lambda: BG('outdoor', 'L') + big(foldtable(128) + doc2(116, 86, 'สัญญาจ้าง', '#e07f1f') + hardhat(152, 146), 132, 1.2) + sign2(226, 'ผู้รับเหมาทำผิด', 'โทษเพิ่ม 2 เท่า', '#c0392b')),
 ('shop-contractor-who-liable', 'ctcompany', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 70) + nameplate(116) + nameplate(148, 116, 'บริษัท'), 132, 1.2) + sign2(226, 'กรรมการสั่ง / ละเว้น', 'ต้องรับโทษด้วย', '#c0392b')),
 ('shop-stop-order-still-open', 'sostop', (-20, 380), lambda: BG('menu:ชาบู', 'R') + big(mezzanine(214) + ropebarrier(184, 244), 214, 1.0) + sign2(124, 'ระงับ + ห้ามใช้', 'และต้องติดป้าย', '#c0392b')),
 ('shop-stop-order-still-open', 'soopen', (-20, 380), lambda: BG('shop', 'L') + big(daydial(126, '3', 'หมื่น/วัน', 146, '#c0392b'), 126, 1.4) + sign2(226, 'ยังฝ่าฝืนใช้ต่อ', 'ปรับ ≤ 30,000 ต่อวัน', '#c0392b')),
 ('shop-stop-order-still-open', 'soneighbor', (-20, 380), lambda: BG('shop', 'L') + big(wetwall(100, 146, 70) + pail(184), 140, 1.0) + sign2(226, 'เพื่อนบ้านเดือดร้อน', '= ผู้เสียหาย', '#3d7ea6')),
]

# ชุด v22 (เรื่อง 566–572)
def grillstove(x, y=116):
    return f'<g filter="{SH}"><rect x="{x-14}" y="{y-6}" width="28" height="6" rx="1.5" fill="#3a3a42"/></g><path d="M{x-12} {y-6}q12-14 24 0z" fill="#8a8f9a"/><path d="M{x-8} {y-10}h16M{x-6} {y-13}h12" stroke="#5a5f6a"/>' + steam(x, y-18)
def easeldraw(x, y=146):
    return easel(x, y)
def sewingtable(x, y=146):
    return teaktable(x, y, 64) + sewing(x, y-30)
def curtainroll(x, y=146):
    return fabricrolls(x, y)
def spraybooth(x, y=146):
    return (f'<rect x="{x-44}" y="{y-80}" width="88" height="80" fill="#cfd8dc" opacity=".6"/>' + sedan_cover(x, y)
            + ''.join(f'<circle cx="{x-30+i*9}" cy="{y-50-(i%3)*8}" r="{1.6+(i%2)}" fill="#e85a5a" opacity=".3"/>' for i in range(8)))
def sedan_cover(x, y=146):
    return f'<ellipse cx="{x}" cy="{y}" rx="38" ry="4" fill="#000" opacity=".18"/><path d="M{x-38} {y-4}q0-20 14-24l14-12h22l14 12q14 4 14 24z" fill="#a8b4c4"/><path d="M{x-30} {y-10}q30-6 60 0" stroke="#8a96a8" fill="none"/><path d="M{x-20} {y-26}q10 10 0 20M{x+14} {y-30}q-8 12 2 24" stroke="#8a96a8" fill="none"/>'
def shiftboard(x, y):
    s_ = f'<g filter="{SH}"><rect x="{x}" y="{y}" width="54" height="38" rx="2" fill="#fff"/></g><rect x="{x}" y="{y}" width="54" height="7" fill="#3a3a48"/><text x="{x+27}" y="{y+5.6}" font-size="4.6" text-anchor="middle" fill="#fff" font-weight="900" font-family="sans-serif">ตารางกะ</text>'
    for r, c in enumerate(['#f2c832', '#3d7ea6', '#e85a8a']):
        s_ += f'<rect x="{x+4}" y="{y+11+r*9}" width="10" height="6" rx="1" fill="{c}"/>' + ''.join(f'<rect x="{x+17+i*9}" y="{y+11+r*9}" width="7" height="6" rx="1" fill="{c}" opacity=".35"/>' for i in range(4))
    return s_
def gasmask(x, y=116):
    return f'<path d="M{x-8} {y-14}q8-6 16 0v8q-8 6-16 0z" fill="#3a3a42"/><circle cx="{x-6}" cy="{y-4}" r="3.4" fill="#5a5f6a"/><circle cx="{x+6}" cy="{y-4}" r="3.4" fill="#5a5f6a"/><path d="M{x-4} {y-12}h8" stroke="#8ad0ea" stroke-width="2"/>'
def xmastree(x, y=146):
    return shadow(x, y, 10, .14) + f'<rect x="{x-2}" y="{y-8}" width="4" height="8" fill="#6a4426"/><path d="M{x-14} {y-8}l14-16 14 16zM{x-11} {y-18}l11-14 11 14zM{x-8} {y-28}l8-12 8 12z" fill="#2e8a4a"/><circle cx="{x}" cy="{y-42}" r="2.4" fill="#f2c832"/>' + ''.join(f'<circle cx="{x+dx}" cy="{y+dy}" r="1.6" fill="{c}"/>' for dx, dy, c in ((-6, -12, '#e85a5a'), (5, -20, '#3d7ea6'), (-3, -26, '#f2c832'), (7, -11, '#e85a8a')))
def croissants(x, y=116):
    return ''.join(f'<path d="M{x-14+i*12} {y-3}q6-10 12 0q-6 3-12 0z" fill="#e0a050"/><path d="M{x-11+i*12} {y-5}l2-2M{x-8+i*12} {y-6}v-2M{x-5+i*12} {y-5}l-1-2" stroke="#b8803a" stroke-width=".8"/>' for i in range(3))
def bunkbed(x, y=146):
    return (shadow(x, y, 26, .14) + f'<path d="M{x-26} {y}v-64M{x+26} {y}v-64" stroke="#8a5a32" stroke-width="3"/><rect x="{x-24}" y="{y-16}" width="48" height="6" rx="2" fill="#e8eef6"/><rect x="{x-24}" y="{y-48}" width="48" height="6" rx="2" fill="#e8eef6"/>'
            f'<path d="M{x-26} {y-10}h52M{x-26} {y-42}h52M{x-26} {y-58}h52" stroke="#a0683a" stroke-width="2.4"/><rect x="{x-22}" y="{y-21}" width="12" height="5" rx="2" fill="#fff"/><rect x="{x-22}" y="{y-53}" width="12" height="5" rx="2" fill="#fff"/>')
RECIPES[:0] = [
 ('shop-association-merge-dissolve', 'mgjoin', (-20, 380), lambda: BG('cosmetic', 'R') + mirror(242, 66) + big(salonchair(206) + salonchair(240), 222, 1.08) + sign2(124, 'ควบรวมสมาคม', 'มติเกินกึ่งหนึ่ง', '#3d7ea6')),
 ('shop-association-merge-dissolve', 'mgdebt', (-20, 380), lambda: BG('office', 'L') + big(van(128) + box(170, 146, 22, 16), 140, 1.0) + sign2(226, 'สมาคมใหม่รับ', 'ทั้งทรัพย์สินและหนี้', '#e07f1f')),
 ('shop-association-merge-dissolve', 'mgend', (-20, 380), lambda: BG('office', 'L') + big(box(104, 146, 30, 22) + box(108, 124, 24, 18) + teaktable(160, 146, 40) + moneyjar(160, 116, 'เงินเหลือ'), 134, 1.1) + sign2(226, 'เงินเหลือหลังเลิก', 'แบ่งสมาชิกไม่ได้', '#c0392b')),
 ('shop-labour-inspector-visit', 'inenter', (-20, 380), lambda: BG('menu:หมูกระทะ', 'R') + big(teaktable(218, 146, 70) + grillstove(206) + idcard(240, 107, -3), 218, 1.08) + sign2(124, 'เจ้าหน้าที่เข้าตรวจ', 'ได้ในเวลาทำการ', '#3d7ea6')),
 ('shop-labour-inspector-visit', 'inblock', (-20, 380), lambda: BG('shop', 'L') + big(shutter(100, 92, 70, 54, '') + stopsign(184, 146), 140, 1.0) + sign2(226, 'ขัดขวางเจ้าหน้าที่', 'คุกไม่เกิน 1 ปี', '#c0392b')),
 ('shop-labour-inspector-visit', 'inorder', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 64) + regmail(110, 94) + doc2(146, 80, 'คำสั่ง', '#2e8a6a'), 132, 1.15) + sign2(226, 'ทำตามคำสั่งทัน', 'คดีอาญาระงับ', '#2e8a6a')),
 ('shop-10-staff-register-form', 'tnreg', (-20, 380), lambda: BG('bakery', 'R') + big(counter(186, 72, '#f6e8d8', '#8a5a32') + croissants(212, 118) + folders(240, 118), 222, 1.08) + sign2(124, 'ทำทะเบียนลูกจ้าง', 'ภายใน 15 วัน', '#3d7ea6')),
 ('shop-10-staff-register-form', 'tnform', (-20, 380), lambda: BG('shop', 'L') + big(xmastree(106) + teaktable(152, 146, 50) + envelope(144, 104) + calendar6(156, 82).replace('6 เดือน', 'ม.ค.'), 134, 1.1) + sign2(226, 'ยื่นแบบประจำปี', 'ภายในเดือน ม.ค.', '#3d7ea6')),
 ('shop-10-staff-register-form', 'tndrop', (-20, 380), lambda: BG('shop', 'L') + big(chairs3(108, 146, ('#c8945a', '#c8945a', '#c8945a')) + book(158, 108, 26, 14, '#2e8a6a', 'ข้อบังคับ') + teaktable(164, 146, 30), 136, 1.05) + sign2(226, 'ลูกจ้างลดลง', 'ยังต้องทำตาม', '#e07f1f')),
 ('shop-piece-rate-holiday-pay', 'pcavg', (-20, 380), lambda: BG('shop', 'R') + big(sewingtable(204) + fabricrolls(236, 146), 222, 1.05) + sign2(124, 'ค่าแรงตามชิ้น', 'วันหยุดจ่ายเฉลี่ย', '#3d7ea6')),
 ('shop-piece-rate-holiday-pay', 'pcmin', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 64) + balance(132, 116), 132, 1.2) + sign2(226, 'ค่าแรงขั้นต่ำ', 'ใช้กับทุกคน', '#2e8a6a')),
 ('shop-piece-rate-holiday-pay', 'pcdays', (-20, 380), lambda: BG('shop', 'L') + bunting(64, 96, 200, ['#f2c832', '#e85a5a', '#3d7ea6']) + big(teaktable(132, 146, 64) + calendar6(118, 82).replace('6 เดือน', 'วันหยุด'), 132, 1.15) + sign2(226, 'วันลา / วันหยุด', 'นับเป็นอายุงาน', '#3d7ea6')),
 ('shop-hazard-work-no-ot', 'hzban', (-20, 380), lambda: BG('parts', 'R') + big(spraybooth(214), 214, 1.0) + sign2(124, 'งานอันตราย', 'ห้าม OT / วันหยุด', '#c0392b')),
 ('shop-hazard-work-no-ot', 'hzplan', (-20, 380), lambda: BG('parts', 'L') + big(shiftboard(104, 76) + teaktable(132, 146, 60) + hardhat(132, 116), 132, 1.1) + sign2(226, 'งานล้น', 'เพิ่มคน / เพิ่มกะ', '#2e8a6a')),
 ('shop-hazard-work-no-ot', 'hzleave', (-20, 380), lambda: BG('gov', 'L') + crossplate(116, 84) + big(bench(132) + doc2(150, 92, 'ใบรับรองแพทย์', '#3aa86a'), 132, 1.1) + sign2(226, 'ลาทำหมัน', 'ตามใบรับรองแพทย์', '#3aa86a')),
 ('shop-company-labour-fine-settle', 'stdir', (-20, 380), lambda: BG('menu:ซูชิ', 'R') + big(counter(186, 72, '#f6efe2', '#c0392b') + sushi(208) + nameplate(244, 118, 'กรรมการ'), 222, 1.06) + sign2(124, 'กรรมการสั่ง / ละเลย', 'ต้องรับโทษด้วย', '#c0392b')),
 ('shop-company-labour-fine-settle', 'stfine', (-20, 380), lambda: BG('gov', 'L') + big(counter(100, 64, '#e8eef6', '#2e4a7a', y=122) + receipt(118, 86) + cashstack(150, 122, 'ค่าปรับ'), 132, 1.1) + sign2(226, 'จ่ายค่าปรับใน 30 วัน', 'คดีเลิกกัน', '#2e8a6a')),
 ('shop-company-labour-fine-settle', 'stcomply', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 64) + payslips(116, 116, 4) + doc2(146, 80, 'ลงชื่อรับ', '#2e8a6a'), 132, 1.15) + sign2(226, 'ทำตามทันเวลา', 'คดีระงับ', '#2e8a6a')),
 ('hostel-add-rooms-rename-transfer', 'hsrooms', (-20, 380), lambda: BG('home', 'R') + big(holewall(176, 146, 50) + bunkbed(246), 220, 1.0) + sign2(124, 'เพิ่มห้องพัก', 'ต้องขออนุญาตก่อน', '#3d7ea6')),
 ('hostel-add-rooms-rename-transfer', 'hsname', (-20, 380), lambda: BG('shop', 'L') + big(woodsign(130, 146, 'โฮสเทลใหม่') + ladder(166), 140, 1.05) + sign2(226, 'เปลี่ยนชื่อไม่ขอ', 'ปรับไม่เกิน 1 แสน', '#c0392b')),
 ('hostel-add-rooms-rename-transfer', 'hssell', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 64) + folders(118, 116) + keyribbon(150, 112), 132, 1.2) + sign2(226, 'ขายกิจการ', 'โอนใบอนุญาตต้องขอ', '#e07f1f')),
]

# ชุด v23 (เรื่อง 559–565) + พื้นหลังสุ่มแบบไม่ซ้ำ (BG variants)
def giftbox(x, y=116, c='#e85a5a'):
    return f'<g filter="{SH}"><rect x="{x-10}" y="{y-14}" width="20" height="14" rx="1.5" fill="{c}"/></g><rect x="{x-11}" y="{y-17}" width="22" height="4" rx="1" fill="{c}"/><path d="M{x} {y-17}v17" stroke="#f2c832" stroke-width="2.4"/><path d="M{x} {y-17}q-6-8-8-2q2 3 8 2q6 1 8-2q-2-6-8 2" fill="#f2c832"/>'
def steamer(x, y=116):
    return f'<g filter="{SH}"><ellipse cx="{x}" cy="{y-4}" rx="16" ry="5" fill="#c8945a"/></g><rect x="{x-16}" y="{y-16}" width="32" height="12" fill="#d8a86a"/><rect x="{x-16}" y="{y-26}" width="32" height="10" fill="#c8945a"/><ellipse cx="{x}" cy="{y-26}" rx="16" ry="4" fill="#e0bc8c"/>' + steam(x, y-32)
def protestsign(x, y=146, t='ขึ้นค่าแรง!'):
    return shadow(x, y, 8, .14) + f'<path d="M{x} {y}v-44" stroke="#a87a4a" stroke-width="2.4"/><g filter="{SH}"><rect x="{x-22}" y="{y-66}" width="44" height="24" rx="2" fill="#fff"/></g><text x="{x}" y="{y-51}" font-size="6.4" text-anchor="middle" fill="#c0392b" font-weight="900" font-family="sans-serif">{t}</text>'
def digiclock(x, y, t='24:00'):
    return f'<g filter="{SH}"><rect x="{x-20}" y="{y}" width="40" height="16" rx="3" fill="#1e2a2a"/></g><text x="{x}" y="{y+12}" font-size="9" text-anchor="middle" fill="#ff7a5a" font-weight="900" font-family="sans-serif">{t}</text>'
def siren(x, y=146):
    return shadow(x, y, 10, .14) + f'<rect x="{x-2}" y="{y-36}" width="4" height="36" fill="#8a8f9a"/><path d="M{x-10} {y-36}q0-14 10-14t10 14z" fill="#e85a5a"/><path d="M{x} {y-50}v14" stroke="#fff" stroke-width="1" opacity=".5"/><path d="M{x-16} {y-50}l-6-4M{x+16} {y-50}l6-4M{x-18} {y-42}h-6M{x+18} {y-42}h6" stroke="#e85a5a" stroke-width="1.6"/>'
def ropelights_shops(x, y=146):
    return ''.join(f'<rect x="{x+i*42}" y="{y-54}" width="38" height="54" fill="{c}"/><path d="M{x+i*42-3} {y-54}l22-12 22 12z" fill="#a0683a"/><rect x="{x+i*42+12}" y="{y-30}" width="14" height="30" fill="#6a4426"/>' for i, c in enumerate(['#e8c890', '#d8b880'])) + f'<path d="M{x-6} {y-62}q46 10 90 0" stroke="#5a5f6a" fill="none"/>' + ''.join(f'<circle cx="{x+i*12}" cy="{y-60+(4 if 2<i<6 else 2)}" r="2" fill="#f8d878"/>' for i in range(8))
def podium2(x, y=146):
    return podium(x, y) + mic(x+16, y-40)
def banner_hang(x, y, t, c='#2e4a7a'):
    return f'<path d="M{x-30} {y}h60" stroke="#5a5f6a"/><g filter="{SH}"><path d="M{x-28} {y}h56v20l-28 6-28-6z" fill="{c}"/></g><text x="{x}" y="{y+13}" font-size="6.4" text-anchor="middle" fill="#fff" font-weight="900" font-family="sans-serif">{t}</text>'
def rolltape_calc(x, y=116):
    return calc(x, y) + f'<path d="M{x+7} {y-20}q8-16 0-30q-6 10 4 18" fill="#fff" stroke="#c8bfae" stroke-width=".6"/>'
def medshelf(x, y):
    return shelfwall(x, y, 76, rows=2, items=('#fff', '#e8f4ec', '#fde2ec', '#cfe6f5', '#f6e8d0', '#e8eef8'))
RECIPES[:0] = [
 ('shop-labour-arbitrator-pick', 'arstuck', (-20, 380), lambda: BG('kitchen', 'R') + big(teaktable(218, 146, 70) + steamer(206) + daydial(244, '5', 'วัน', 116, '#e07f1f'), 218, 1.06) + sign2(124, 'ไกล่เกลี่ย 5 วัน', 'ยังไม่จบ', '#e07f1f')),
 ('shop-labour-arbitrator-pick', 'arhear', (-20, 380), lambda: BG('office', 'L') + big(roundtable2(132) + doc2(118, 80, 'หนังสือนัด', '#3d7ea6') + teacup(150, 116), 132, 1.2) + sign2(226, 'คนกลางแจ้งนัด', 'ภายใน 7 วัน', '#3d7ea6')),
 ('shop-labour-arbitrator-pick', 'aryear', (-20, 380), lambda: BG('shop', 'L') + lanterns(96, 200, 66) + big(teaktable(132, 146, 64) + giftbox(118, 116) + doc2(146, 80, 'คำชี้ขาด', '#2e8a6a'), 132, 1.15) + sign2(226, 'คำชี้ขาดผูกพัน', '1 ปี', '#2e8a6a')),
 ('shop-outsider-joins-strike', 'otrally', (-20, 380), lambda: BG('shop', 'R') + big(protestsign(196, 156) + protestsign(234, 156, 'หยุดงาน'), 216, 0.95) + sign2(124, 'คนนอกร่วมม็อบ', 'คุกไม่เกิน 1 เดือน', '#c0392b')),
 ('shop-outsider-joins-strike', 'otnotice', (-20, 380), lambda: BG('shop', 'L') + big(shutter(100, 92, 70, 54, 'แจ้งหยุดงาน') + digiclock(174, 96), 140, 1.0) + sign2(226, 'จะหยุดงาน', 'แจ้งก่อน ≥ 24 ชม.', '#e07f1f')),
 ('shop-outsider-joins-strike', 'otbribe', (-20, 380), lambda: BG('menu:คาเฟ่', 'L') + big(teaktable(132, 146, 64) + cashenvelope(126, 108) + cup(156, 116), 132, 1.2) + sign2(226, 'ผู้แทนรับเงิน', 'คุกไม่เกิน 1 ปี', '#c0392b')),
 ('shop-emergency-wage-freeze-lockout', 'crfreeze', (-20, 380), lambda: BG('shop', 'R') + big(cementbags(180) + rebars(236), 214, 1.08) + sign2(124, 'วิกฤต', 'รมต. ห้ามขึ้นค่าจ้างได้', '#c0392b')),
 ('shop-emergency-wage-freeze-lockout', 'crorder', (-20, 380), lambda: BG('shop', 'L') + big(shutter(100, 92, 70, 54, 'ปิดงาน') + govenvelope(176, 140), 140, 1.0) + sign2(226, 'รมต. สั่ง', 'รับกลับ + จ่ายค่าจ้าง', '#2e4a7a')),
 ('shop-emergency-wage-freeze-lockout', 'cremerg', (-20, 380), lambda: BG('outdoor', 'L') + big(siren(116) + hazardtape(130, 140, 50, 0), 136, 1.1) + sign2(226, 'พื้นที่ฉุกเฉิน', 'ห้ามปิดงาน', '#c0392b')),
 ('shop-owners-form-employer-association', 'asfound', (-20, 380), lambda: BG('outdoor', 'R') + water(92, 300, 134) + big(ropelights_shops(170), 214, 1.0) + sign2(124, 'ผู้เริ่มก่อการ', 'อย่างน้อย 3 คน', '#3d7ea6')),
 ('shop-owners-form-employer-association', 'asrules', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 64) + doc2(108, 80, 'ข้อบังคับ', '#3d7ea6') + doc2(134, 80, 'ข้อบังคับ', '#3d7ea6') + doc2(160, 80, 'ข้อบังคับ', '#3d7ea6'), 132, 1.05) + sign2(226, 'ชื่อต้องมีคำว่า', '"สมาคมนายจ้าง"', '#3d7ea6')),
 ('shop-owners-form-employer-association', 'asfirst', (-20, 380), lambda: BG('gov', 'L') + big(podium2(124) + chairs3(160, 146, ('#3d6a9a', '#3d6a9a', '#3d6a9a')), 136, 1.05) + sign2(226, 'ประชุมใหญ่ครั้งแรก', 'ภายใน 120 วัน', '#2e4a7a')),
 ('shop-association-member-rights', 'mbbook', (-20, 380), lambda: BG('shop', 'R') + big(washers(184, 2) + ledger(196, 92), 218, 1.05) + sign2(124, 'สมาชิก', 'ขอตรวจบัญชีได้', '#2e8a6a')),
 ('shop-association-member-rights', 'mbtalk', (-20, 380), lambda: BG('office', 'L') + banner_hang(132, 62, 'สมาคมนายจ้าง') + big(teaktable(132, 146, 70) + folders(118, 116) + doc2(146, 80, 'ข้อตกลง', '#2e8a6a'), 132, 1.15) + sign2(226, 'สมาคมเจรจา', 'ทำข้อตกลงแทนได้', '#2e8a6a')),
 ('shop-association-member-rights', 'mbout', (-20, 380), lambda: BG('gov', 'L') + big(shield(132, 132, '#2e8a6a') + teaktable(132, 146, 50), 132, 1.3) + sign2(226, 'ทำเพื่อสมาชิก', 'คุ้มกันแพ่ง / อาญา', '#2e8a6a')),
 ('shop-association-board-meeting-audit', 'bdwho', (-20, 380), lambda: BG('gov', 'R') + crossplate(242, 74) + big(counter(184, 76, '#eef6fa', '#3aa86a') + gel(206, 118) + gel(222, 118) + nameplate(244, 118, 'กรรมการ'), 222, 1.05) + sign2(124, 'กรรมการสมาคม', 'สัญชาติไทยโดยการเกิด', '#3aa86a')),
 ('shop-association-board-meeting-audit', 'bdgm', (-20, 380), lambda: BG('gov', 'L') + big(podium2(116) + chairs3(152, 146, ('#c0392b', '#c0392b', '#c0392b')), 134, 1.05) + sign2(226, 'จะแจกเงินสมาชิก', 'ต้องผ่านประชุมใหญ่', '#c0392b')),
 ('shop-association-board-meeting-audit', 'bdaudit', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 64) + rolltape_calc(118) + doc2(140, 80, 'งบดุล', '#3d7ea6'), 132, 1.15) + sign2(226, 'งบดุลประจำปี', 'ส่งนายทะเบียน 30 วัน', '#3d7ea6')),
 ('shop-association-registrar-inspect', 'rginspect', (-20, 380), lambda: BG('office', 'R') + big(filecabinet(200) + filecabinet(234), 218, 1.05) + sign2(124, 'นายทะเบียนตรวจได้', 'ในเวลาทำการ', '#3d7ea6')),
 ('shop-association-registrar-inspect', 'rgremove', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 74) + nameplate(110) + nameplate(132, 116, 'ว่าง') + nameplate(154), 132, 1.15) + sign2(226, 'ปลดกรรมการได้', 'ตาม 3 เหตุ', '#c0392b')),
 ('shop-association-registrar-inspect', 'rgappeal', (-20, 380), lambda: BG('gov', 'L') + big(daydial(132, '15', 'วัน', 146, '#7a5ab0'), 132, 1.45) + sign2(226, 'ไม่เห็นด้วย', 'อุทธรณ์ใน 15 วัน', '#7a5ab0')),
]

# ชุด v24 (เรื่อง 552–558)
def busboard(x, y):
    return f'<g filter="{SH}"><rect x="{x}" y="{y}" width="56" height="30" rx="2" fill="#1e2a3a"/></g>' + ''.join(f'<text x="{x+5}" y="{y+11+i*9}" font-size="5.4" fill="#f2c832" font-weight="900" font-family="sans-serif">{t}</text><text x="{x+51}" y="{y+11+i*9}" font-size="5.4" text-anchor="end" fill="#7af0a0" font-weight="900" font-family="sans-serif">{h}</text>' for i, (t, h) in enumerate((('เชียงใหม่', '08:30'), ('ขอนแก่น', '09:15'), ('ภูเก็ต', '10:00'))))
def luggage_trolley(x, y=146):
    return suitcase(x) + suitcase(x+22, y, '#e8833a')
def lockers(x, y=146, n=4):
    return shadow(x+n*9, y, n*10, .14) + ''.join(f'<g filter="{SH}"><rect x="{x+i*18}" y="{y-64}" width="16" height="64" rx="1" fill="{("#8ab0c8","#9ac0d8")[i%2]}"/></g><rect x="{x+i*18+11}" y="{y-38}" width="2" height="8" rx="1" fill="#5a6a7a"/><path d="M{x+i*18+3} {y-58}h10M{x+i*18+3} {y-55}h10" stroke="#5a6a7a" stroke-width=".8"/>' for i in range(n))
def apron(x, y):
    return f'<path d="M{x} {y}v4M{x-6} {y+4}h12l2 22h-16z" fill="#e85a5a" stroke="#c0392b" stroke-width=".6"/><path d="M{x-4} {y+12}h8" stroke="#fff"/>'
def wok(x, y=116):
    return f'<path d="M{x-16} {y-6}q16 12 32 0z" fill="#3a3a42"/><path d="M{x+16} {y-6}l12-3" stroke="#6a4426" stroke-width="3" stroke-linecap="round"/>' + steam(x, y-12) + f'<path d="M{x-14} {y}q14 6 28 0" stroke="#f2a03a" stroke-width="2" fill="none" opacity=".6"/>'
def spatowels(x, y=116):
    return ''.join(f'<rect x="{x-14+i*10}" y="{y-8-(i%2)*2}" width="9" height="8" rx="4" fill="{("#fff","#e8f4ec","#f6efe2")[i%3]}"/>' for i in range(3)) + f'<rect x="{x+18}" y="{y-10}" width="6" height="10" rx="1" fill="#f6efdc"/><path d="M{x+21} {y-10}q-2-3 0-5q2 2 0 5z" fill="#f2a03a"/>'
def frozenacct(x, y=146):
    return atm(x, y) + label(x, y-80, 'อายัด', bg='#c0392b', fg='#fff', fs=6)
def kbbq(x, y=116):
    return f'<circle cx="{x}" cy="{y-4}" r="10" fill="#3a3a42"/><circle cx="{x}" cy="{y-4}" r="7" fill="none" stroke="#8a8f9a" stroke-width="1"/><path d="M{x-6} {y-6}h12M{x-6} {y-2}h12" stroke="#c0392b" stroke-width="2"/>' + steam(x, y-14)
def corkpost(x, y):
    return f'<g filter="{SH}"><rect x="{x-26}" y="{y}" width="52" height="36" rx="2" fill="#b97a45"/></g><rect x="{x-23}" y="{y+3}" width="46" height="30" fill="#e9c896"/><rect x="{x-14}" y="{y+6}" width="28" height="24" fill="#fff"/><rect x="{x-14}" y="{y+6}" width="28" height="5" fill="#2e8a6a"/><circle cx="{x}" cy="{y+6}" r="1.6" fill="#d9363e"/>'
def carwash(x, y=146):
    return sedan_foam(x, y) + pail(x+46, y, '#3d9ac8')
def sedan_foam(x, y=146):
    return usedcar(x, y, '#3d7ea6') + ''.join(f'<circle cx="{x-28+i*8}" cy="{y-30-(i%3)*3}" r="{4+(i%2)}" fill="#fff" opacity=".9"/>' for i in range(8))
def crosscal(x, y):
    s_ = f'<g filter="{SH}"><rect x="{x}" y="{y}" width="44" height="34" rx="2" fill="#fff"/></g><rect x="{x}" y="{y}" width="44" height="7" rx="2" fill="#c0392b"/>'
    for i in range(14):
        cx = x+4+(i%7)*5.6; cy = y+11+(i//7)*10
        s_ += f'<rect x="{cx:.1f}" y="{cy}" width="4.4" height="7" rx=".6" fill="#e8eef2"/>'
        if i in (8, 9, 10): s_ += f'<path d="M{cx:.1f} {cy}l4.4 7M{cx+4.4:.1f} {cy}l-4.4 7" stroke="#c0392b" stroke-width="1.2"/>'
    return s_
RECIPES[:0] = [
 ('shop-labour-court-where-sued', 'lcwhy', (-20, 380), lambda: BG('bakery', 'R') + big(counter(186, 72, '#f6e8d8', '#8a5a32') + croissants(208, 118) + govenvelope(238, 118), 222, 1.06) + sign2(124, 'เรื่องจ้างงาน', 'ฟ้องที่ศาลแรงงาน', '#2e4a7a')),
 ('shop-labour-court-where-sued', 'lcwhere', (-20, 380), lambda: BG('gov', 'L') + busboard(100, 68) + big(luggage_trolley(116), 132, 1.15) + sign2(226, 'ฟ้องได้ที่', 'ที่ลูกจ้างทำงาน', '#3d7ea6')),
 ('shop-labour-court-where-sued', 'lcprov', (-20, 380), lambda: BG('outdoor', 'L') + big(govbuilding(98, 146, 70), 134, 1.0) + sign2(226, 'ไม่มีศาลแรงงาน', 'ฟ้องศาลจังหวัด', '#2e4a7a')),
 ('shop-labour-evidence-preserve', 'kpcam', (-20, 380), lambda: BG('shop', 'R') + cctv(250, 66) + big(counter(186, 72, '#e8eef6', '#3a5a7a') + register(214, 112), 222, 1.06) + sign2(124, 'กลัวหลักฐานหาย', 'ขอศาลสืบไว้ก่อน', '#3d7ea6')),
 ('shop-labour-evidence-preserve', 'kpseize', (-20, 380), lambda: BG('gov', 'L') + big(luggage_trolley(108) + seizetag(126, 120), 128, 1.15) + sign2(226, 'กรณีฉุกเฉิน', 'ขอยึด / อายัดไว้ก่อน', '#c0392b')),
 ('shop-labour-evidence-preserve', 'kpdetain', (-20, 380), lambda: BG('court', 'L') + big(judgebench(98, 146, 80), 136, 1.0) + sign2(226, 'ฝ่าฝืนคำสั่งศาล', 'กักขังไม่เกิน 6 เดือน', '#c0392b')),
 ('shop-labour-trial-judge-asks', 'trask', (-20, 380), lambda: BG('court', 'R') + big(judgebench(164, 146, 104), 214, 1.0) + sign2(124, 'ศาลเป็นคน', 'ซักถามพยานเอง', '#2e4a7a')),
 ('shop-labour-trial-judge-asks', 'trlist', (-20, 380), lambda: BG('parts', 'L') + big(teaktable(132, 146, 64) + crackedphones(118) + calendar6(150, 82).replace('6 เดือน', '≤ 7 วัน'), 132, 1.15) + sign2(226, 'เลื่อนนัด', 'ครั้งละไม่เกิน 7 วัน', '#e07f1f')),
 ('shop-labour-trial-judge-asks', 'trfair', (-20, 380), lambda: BG('gov', 'L') + big(roundtable2(132) + balance(132, 116), 132, 1.2) + sign2(226, 'ศาลคำนึงถึง', 'ฐานะของกิจการด้วย', '#2e8a6a')),
 ('shop-labour-judgment-beyond-claim', 'jdread', (-20, 380), lambda: BG('court', 'R') + big(witnessbench(206) + daydial(250, '3', 'วัน', 146, '#3d7ea6'), 222, 1.05) + sign2(124, 'สืบพยานเสร็จ', 'อ่านคำพิพากษาใน 3 วัน', '#2e4a7a')),
 ('shop-labour-judgment-beyond-claim', 'jdbeyond', (-20, 380), lambda: BG('menu:ตามสั่ง', 'L') + big(stove(126) + payslips(166, 116, 2) + teaktable(170, 146, 30), 140, 1.05) + sign2(226, 'เพื่อความเป็นธรรม', 'ให้เกินคำขอได้', '#e07f1f')),
 ('shop-labour-judgment-beyond-claim', 'jdbind', (-20, 380), lambda: BG('home', 'L') + big(lockers(98, 146, 4) + apron(118, 90), 132, 1.05) + sign2(226, 'ศาลกำหนดได้', 'ให้ผูกพันลูกจ้างอื่น', '#3d7ea6')),
 ('shop-labour-appeal-no-stay', 'stlaw', (-20, 380), lambda: BG('home', 'R') + big(teaktable(218, 146, 70) + spatowels(204) + folders(240, 116), 218, 1.06) + sign2(124, 'อุทธรณ์ข้อกฎหมาย', 'ภายใน 15 วัน', '#7a5ab0')),
 ('shop-labour-appeal-no-stay', 'stexec', (-20, 380), lambda: BG('outdoor', 'L') + big(frozenacct(134), 134, 1.1) + sign2(226, 'ยื่นอุทธรณ์แล้ว', 'ไม่หยุดการบังคับคดี', '#c0392b')),
 ('shop-labour-appeal-no-stay', 'stmore', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 60) + hourglass(124) + doc2(142, 80, 'คำร้อง', '#2e4a7a'), 132, 1.2) + sign2(226, 'ศาลแรงงาน', 'ย่น / ขยายเวลาได้', '#2e4a7a')),
 ('shop-staff-demands-agreement-post', 'agtable', (-20, 380), lambda: BG('menu:ปิ้งย่าง', 'R') + big(teaktable(218, 146, 76) + kbbq(204) + kbbq(232) + nameplate(218, 116, 'ผู้แทน ≤ 7'), 218, 1.06) + sign2(124, 'ผู้แทนลูกจ้าง', 'ไม่เกิน 7 คน', '#3d7ea6')),
 ('shop-staff-demands-agreement-post', 'agpost', (-20, 380), lambda: BG('home', 'L') + corkpost(124, 72) + big(lockers(104, 146, 3), 128, 1.0) + sign2(226, 'ประกาศ 30 วัน', 'จดทะเบียนใน 15 วัน', '#2e8a6a')),
 ('shop-staff-demands-agreement-post', 'agbind', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(132, 146, 64) + doc2(116, 80, 'สัญญาจ้าง', '#c0392b') + doc2(146, 80, 'ข้อตกลง', '#2e8a6a'), 132, 1.15) + sign2(226, 'สัญญาจ้างใหม่', 'ห้ามขัดข้อตกลง', '#c0392b')),
 ('shop-no-fire-during-demands', 'nfrule', (-20, 380), lambda: BG('outdoor', 'R') + big(sedan_foam(200) + pail(254, 146, '#3d9ac8'), 222, 1.0) + sign2(124, 'ระหว่างเจรจา', 'ห้ามไล่ออก / ย้าย', '#c0392b')),
 ('shop-no-fire-during-demands', 'nfexcept', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 64) + crosscal(110, 78), 132, 1.15) + sign2(226, 'หายไป 3 วันทำงานติด', 'เป็นข้อยกเว้น', '#e07f1f')),
 ('shop-no-fire-during-demands', 'nfstrike', (-20, 380), lambda: BG('outdoor', 'L') + big(cone(108) + cone(152) + hazardtape(108, 136, 44, 0), 130, 1.15) + sign2(226, 'ระหว่างนี้ลูกจ้าง', 'ห้ามนัดหยุดงาน', '#c0392b')),
]

# ชุด v25 (เรื่อง 545–551)
def sportsrack(x, y=146):
    return shadow(x, y, 26, .14) + f'<path d="M{x-26} {y}v-50h52v50" stroke="#8a8f9a" stroke-width="2" fill="none"/><path d="M{x-26} {y-26}h52" stroke="#8a8f9a" stroke-width="2"/>' + ''.join(f'<circle cx="{x-16+i*16}" cy="{y-34}" r="7" fill="{c}"/>' for i, c in enumerate(['#e8833a', '#fff', '#f2c832'])) + f'<path d="M{x-12} {y-34}h8M{x+16} {y-38}v8" stroke="#2a2a32" stroke-width=".8"/>' + ''.join(f'<rect x="{x-20+i*14}" y="{y-12}" width="10" height="10" rx="2" fill="{c}"/>' for i, c in enumerate(['#3d7ea6', '#e85a5a', '#2e8a6a']))
def flybills(x, y):
    return ''.join(f'<g transform="rotate({(-18,12,-6)[i]} {x+i*16} {y+i*6})"><rect x="{x+i*16-8}" y="{y+i*6-6}" width="16" height="12" fill="#fff" stroke="#c8bfae" stroke-width=".6"/><path d="M{x+i*16-5} {y+i*6-2}h10M{x+i*16-5} {y+i*6+1}h7" stroke="#e85a5a" stroke-width="1"/></g>' for i in range(3))
def pinkbook(x, y=116):
    return f'<g transform="rotate(-6 {x} {y-8})"><g filter="{SH}"><rect x="{x-11}" y="{y-16}" width="22" height="16" rx="1.5" fill="#f2a0c0"/></g><rect x="{x-11}" y="{y-16}" width="4" height="16" fill="#e07aa0"/><circle cx="{x+2}" cy="{y-8}" r="3" fill="#fff"/></g>'
def ambulance(x, y=146):
    return van(x, y, '#ffffff') + f'<path d="M{x-34} {y-26}h60" stroke="#c0392b" stroke-width="3"/><path d="M{x-14} {y-42}h6v-4h4v4h6v4h-6v4h-4v-4h-6z" fill="#c0392b"/><rect x="{x+2}" y="{y-56}" width="10" height="4" rx="1.5" fill="#e85a5a"/>'
def crib(x, y=146):
    return shadow(x, y, 22, .14) + f'<rect x="{x-24}" y="{y-34}" width="48" height="4" fill="#e8c8a0"/><rect x="{x-24}" y="{y-12}" width="48" height="4" fill="#e8c8a0"/>' + ''.join(f'<path d="M{x-22+i*6} {y-30}v18" stroke="#e8c8a0" stroke-width="1.6"/>' for i in range(8)) + f'<path d="M{x-24} {y}v-36M{x+24} {y}v-36" stroke="#c8a070" stroke-width="3"/><path d="M{x-16} {y-14}q16-8 32 0" fill="#cfe6f5"/>'
def babybottle(x, y=116):
    return f'<rect x="{x-4}" y="{y-14}" width="8" height="14" rx="2" fill="#f6f6f2" stroke="#c8d0d8" stroke-width=".6"/><path d="M{x-3} {y-14}l1-4h4l1 4z" fill="#f2c88a"/><path d="M{x-4} {y-6}h8" stroke="#8ab0d8"/>'
def flooded_shop(x, y=146):
    return shopclosed(x, y, 80) + watermark(x-6, x+86, y-30)
def survey_counter(x0, w=80):
    return counter(x0, w, '#d8b890', '#6a4a32') + espresso(x0+20, 112) + doc2(x0+42, 74, 'แบบสำรวจ', '#3d7ea6')
def eraser(x, y=116):
    return f'<rect x="{x-6}" y="{y-5}" width="12" height="5" rx="1" fill="#f2a0b0"/><rect x="{x}" y="{y-5}" width="6" height="5" rx="1" fill="#3d7ea6"/>'
def stripestall(x, y=146):
    return stall(x, y, '#3d9ac8')
def parallelbars(x, y=146):
    return shadow(x, y, 30, .12) + f'<path d="M{x-30} {y-26}h60M{x-30} {y-34}h60" stroke="#8a8f9a" stroke-width="3" stroke-linecap="round"/>' + ''.join(f'<path d="M{x-28+i*56} {y}v-36" stroke="#5a5f6a" stroke-width="2.4"/>' for i in range(2)) + f'<circle cx="{x+40}" cy="{y-8}" r="8" fill="#e8833a"/>'
def twoforms(x, y=116):
    return doc2(x-34, y-38, 'เงินป่วย', '#3d7ea6') + doc2(x+4, y-38, 'ทุพพลภาพ', '#7a5ab0') + f'<path d="M{x+16} {y-8}l3 3 6-7" stroke="#2e8a6a" stroke-width="2" fill="none"/>'
def bwphoto(x, y):
    return f'<g filter="{SH}"><rect x="{x-20}" y="{y}" width="40" height="28" rx="1" fill="#3a2a20"/></g><rect x="{x-17}" y="{y+3}" width="34" height="22" fill="#d8d4cc"/>' + ''.join(f'<circle cx="{x-10+i*10}" cy="{y+11}" r="3.4" fill="#8a8580"/><path d="M{x-15+i*10} {y+25}q5-9 10 0z" fill="#8a8580"/>' for i in range(3))
RECIPES[:0] = [
 ('shop-company-director-sso-settle', 'cpdirector', (-20, 380), lambda: BG('shop', 'R') + big(sportsrack(214), 214, 1.15) + sign2(124, 'กรรมการสั่งการ', 'ต้องรับโทษด้วย', '#c0392b')),
 ('shop-company-director-sso-settle', 'cpsettle', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 64) + doc2(114, 80, 'เปรียบเทียบปรับ', '#2e4a7a') + cashstack(150, 116, 'ค่าปรับ'), 132, 1.15) + sign2(226, 'จ่ายใน 30 วัน', 'คดีเลิกกัน', '#2e8a6a')),
 ('shop-company-director-sso-settle', 'cpleak', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 64) + folders(116, 116) + payslips(146, 116, 3), 132, 1.15) + sign2(226, 'ข้อมูลร้านรั่ว', 'ผู้ทำมีโทษ', '#c0392b')),
 ('shop-staff-pregnant-child-benefit', 'bbbirth', (-20, 380), lambda: BG('shop', 'R') + big(counter(186, 72, '#f6d0dc', '#c85a8a') + bucket(204, 118, '#f29ab8') + pinkbook(236), 222, 1.06) + sign2(124, 'คลอดบุตร', 'ฝากครรภ์ถึงทารก', '#c85a8a')),
 ('shop-staff-pregnant-child-benefit', 'bbhospital', (-20, 380), lambda: BG('gov', 'L') + crossplate(118, 80) + big(ambulance(138), 138, 1.0) + sign2(226, 'รักษานอกสิทธิ', 'ได้เงินทดแทนตามอัตรา', '#3d7ea6')),
 ('shop-staff-pregnant-child-benefit', 'bbchild', (-20, 380), lambda: BG('home', 'L') + big(crib(118).replace('#e8c8a0', '#c8945a').replace('#c8a070', '#8a5a32') + teaktable(164, 146, 30) + babybottle(164), 136, 1.1) + sign2(226, 'สงเคราะห์บุตร', 'ส่งสมทบ ≥ 12 เดือน', '#2e8a6a')),
 ('shop-flood-sso-deadline-extension', 'fdext', (-20, 380), lambda: BG('outdoor', 'R') + big(flooded_shop(176) + daydial(258, '15', 'วัน', 146, '#3d7ea6'), 222, 1.0) + sign2(124, 'มีเหตุจำเป็น', 'ขอขยายใน 15 วัน', '#3d7ea6')),
 ('shop-flood-sso-deadline-extension', 'fdfl', (-20, 380), lambda: BG('shop', 'L') + water(80, 200, 136) + big(teaktable(132, 146, 60) + calendar6(118, 82).replace('6 เดือน', 'ครบกำหนด') + pail(160, 116), 132, 1.1) + sign2(226, 'ขยายเวลาแล้ว', 'แต่เงินเพิ่มยังนับ', '#e07f1f')),
 ('shop-flood-sso-deadline-extension', 'fdcut', (-20, 380), lambda: BG('outdoor', 'L') + big(woodhouse(132, 146, 60) + watermark(96, 170, 128), 132, 1.0) + sign2(226, 'เขตภัยพิบัติ', 'ลดเงินสมทบ ≤ 6 เดือน', '#2e8a6a')),
 ('sso-survey-form-shop-owner', 'svform', (-20, 380), lambda: BG('menu:คาเฟ่', 'R') + big(survey_counter(184, 80), 222, 1.06) + sign2(124, 'ไม่ส่งแบบสำรวจคืน', 'ปรับไม่เกิน 5,000', '#c0392b')),
 ('sso-survey-form-shop-owner', 'svfalse', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 64) + payslips(112, 116, 2) + doc2(140, 80, 'แบบสำรวจ', '#3d7ea6') + eraser(164), 132, 1.15) + sign2(226, 'กรอกเท็จ', 'คุกไม่เกิน 6 เดือน', '#c0392b')),
 ('sso-survey-form-shop-owner', 'svsecret', (-20, 380), lambda: BG('gov', 'L') + big(safe(132) + teaktable(176, 146, 30) + sealedbox(162, 116, 24, 16), 140, 1.1) + sign2(226, 'ข้อมูลแบบสำรวจ', 'เป็นความลับ', '#2e8a6a')),
 ('ex-shop-staff-section39-continue', 'q39join', (-20, 380), lambda: BG('outdoor', 'R') + big(stripestall(214), 214, 1.08) + sign2(124, 'ส่งมาแล้ว ≥ 12 เดือน', 'สมัคร ม.39 ใน 6 เดือน', '#3d7ea6')),
 ('ex-shop-staff-section39-continue', 'q39end', (-20, 380), lambda: BG('outdoor', 'L') + big(teaktable(132, 146, 64) + crosscal(110, 78), 132, 1.15) + sign2(226, 'ไม่ส่ง 3 เดือนติด', 'สิ้นสภาพ', '#c0392b')),
 ('ex-shop-staff-section39-continue', 'q39count', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 64) + book(112, 104, 22, 12, '#3d7ea6', 'ม.33') + book(140, 104, 22, 12, '#2e8a6a', 'ม.39'), 132, 1.2) + sign2(226, 'ม.33 + ม.39', 'นับรวมทุกช่วง', '#2e8a6a')),
 ('shop-staff-disability-benefit', 'dsbcheck', (-20, 380), lambda: BG('parts', 'R') + big(teaktable(218, 146, 70) + folders(206, 116) + calendar6(232, 82).replace('6 เดือน', '15 เดือน'), 218, 1.06) + sign2(124, 'ส่งสมทบ ≥ 3 เดือน', 'ใน 15 เดือนก่อน', '#3d7ea6')),
 ('shop-staff-disability-benefit', 'dsbcare', (-20, 380), lambda: BG('gov', 'L') + big(parallelbars(126), 132, 1.1) + sign2(226, 'เงินทดแทนรายเดือน', 'ไม่เกิน 50% ค่าจ้าง', '#2e8a6a')),
 ('shop-staff-disability-benefit', 'dsbpick', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 72) + twoforms(132), 132, 1.15) + sign2(226, 'ป่วย + ทุพพลภาพ', 'ต้องเลือกอย่างเดียว', '#7a5ab0')),
 ('shop-own-welfare-reduce-sso-rate', 'wfplan', (-20, 380), lambda: BG('gold', 'R') + big(teaktable(218, 146, 70) + doc2(204, 80, 'สวัสดิการ', '#c8902a') + stamp(240, 116), 218, 1.06) + sign2(124, 'จัดสวัสดิการไว้', 'ก่อนกฎหมายใช้', '#c8902a')),
 ('shop-own-welfare-reduce-sso-rate', 'wfnew', (-20, 380), lambda: BG('home', 'L') + bwphoto(116, 68) + big(lockers(104, 146, 3), 128, 1.0) + sign2(226, 'ใช้ได้เฉพาะคนที่', 'เข้างานก่อนกฎหมายใช้', '#e07f1f')),
 ('shop-own-welfare-reduce-sso-rate', 'wfask', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 72) + folders(116, 116) + doc2(146, 80, 'ระเบียบ', '#2e4a7a'), 132, 1.15) + sign2(226, 'แสดงระเบียบ', 'ต่อคณะกรรมการ', '#2e4a7a')),
]

# ชุด v26 (เรื่อง 538–544)
def uvlamp(x, y=116):
    return f'<g filter="{SH}"><rect x="{x-12}" y="{y-6}" width="24" height="6" rx="1.5" fill="#3a3a48"/></g><path d="M{x-8} {y-6}v-12h16v12" fill="#2a2a38"/><rect x="{x-7}" y="{y-16}" width="14" height="3" fill="#a87af0"/><path d="M{x-10} {y-4}l-4 4M{x+10} {y-4}l4 4" stroke="#c8a0ff" stroke-width="1.2" opacity=".7"/>' + cash(x-16, y-2, -6)
def archivebox(x, y=146):
    return box(x-16, y, 32, 22, '#c8b090', '#b8a080') + f'<rect x="{x-8}" y="{y-16}" width="16" height="7" fill="#fff"/><text x="{x}" y="{y-10.6}" font-size="4.4" text-anchor="middle" fill="#5a4a3a" font-weight="900" font-family="sans-serif">คดีเก่า</text>'
def piggy(x, y=116, c='#f2a0b8'):
    return f'<g filter="{SH}"><ellipse cx="{x}" cy="{y-9}" rx="13" ry="9" fill="{c}"/></g><circle cx="{x+12}" cy="{y-10}" r="4" fill="{c}"/><circle cx="{x+13}" cy="{y-10}" r="1" fill="#c8607a"/><path d="M{x-6} {y-18}l3-4 3 4" fill="{c}"/><rect x="{x-3}" y="{y-19}" width="6" height="1.6" rx=".8" fill="#5a3a3a"/><path d="M{x-8} {y-1}v2M{x+6} {y-1}v2" stroke="{c}" stroke-width="3"/><circle cx="{x+5}" cy="{y-12}" r="1" fill="#2a2a32"/>'
def saucebottles(x, y=116):
    return ''.join(f'<rect x="{x-14+i*9}" y="{y-18}" width="7" height="18" rx="2" fill="#d9363e"/><rect x="{x-12.6+i*9}" y="{y-23}" width="4" height="5" fill="#2e8a4a"/><rect x="{x-14+i*9}" y="{y-12}" width="7" height="6" fill="#fff6dc"/>' for i in range(4))
def labelprinter(x, y=146):
    return shadow(x, y, 22, .15) + f'<g filter="{SH}"><rect x="{x-22}" y="{y-34}" width="44" height="34" rx="3" fill="#5a6a7a"/></g><rect x="{x-18}" y="{y-28}" width="36" height="10" rx="1.5" fill="#3a4a5a"/><circle cx="{x-24}" cy="{y-26}" r="9" fill="#f6efdc" stroke="#c8bfae"/><circle cx="{x-24}" cy="{y-26}" r="3" fill="#8a8f9a"/><path d="M{x-16} {y-18}h28v10h-28z" fill="#fff"/><rect x="{x-12}" y="{y-16}" width="10" height="5" fill="#d9363e"/><rect x="{x+1}" y="{y-16}" width="10" height="5" fill="#d9363e"/>'
def courtfront(x, y=146, w=100):
    return govbuilding(x, y, w).replace('#e8c04a', '#b8902a')
def lockedfile(x, y=116):
    return f'<g filter="{SH}"><rect x="{x-14}" y="{y-20}" width="28" height="20" rx="2" fill="#2e4a7a"/></g><rect x="{x-11}" y="{y-24}" width="16" height="5" rx="1" fill="#f2c832"/>' + padlock(x+4, y-6)
def districtmap(x, y, w=60, h=42):
    return (f'<g filter="{SH}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="#f6f2e8"/></g><path d="M{x+6} {y+10}q14-6 24 4t24-2v{h-14}h-48z" fill="#cfe8c8"/><path d="M{x+4} {y+h-12}q20-8 52 4" stroke="#8ab8e0" stroke-width="2.4" fill="none"/>'
            + ''.join(f'<path d="M{x+px} {y+py}q-4-6 0-10q4 4 0 10z" fill="#d9363e"/><circle cx="{x+px}" cy="{y+py-6}" r="1.4" fill="#fff"/>' for px, py in ((16, 20), (34, 30), (46, 18))))
def fertbags(x, y=146):
    return ''.join(f'<rect x="{x+i*24}" y="{y-26}" width="22" height="26" rx="4" fill="{c}"/><rect x="{x+i*24+4}" y="{y-18}" width="14" height="8" rx="1" fill="#fff"/><text x="{x+i*24+11}" y="{y-12}" font-size="4.4" text-anchor="middle" fill="{d}" font-weight="900" font-family="sans-serif">{t}</text>' for i, (c, d, t) in enumerate((('#7ab86a', '#2e6a2e', 'ปุ๋ย A'), ('#e8c060', '#8a6a1a', 'ปุ๋ย B')))) + shadow(x+23, y, 26, .14)
def auctionsign(x, y=146):
    return podium(x, y) + label(x+30, y-70, 'ขายทอดตลาด', bg='#c0392b', fg='#fff', fs=5.6)
def emptychairs(x, n=4, y=146):
    return chairs3(x, y, ('#c8945a', '#c8945a', '#c8945a')) + (chairs3(x+66, y, ('#c8945a', '#c8945a', '#c8945a')) if n > 3 else '')
def mixer(x, y=116):
    return f'<g filter="{SH}"><path d="M{x-10} {y}h20l-2-6h-16z" fill="#c0392b"/></g><path d="M{x-8} {y-6}v-20q0-4 4-4h12q4 0 4 4v4h-12v16z" fill="#d9363e"/><path d="M{x-4} {y-10}q4 6 8 0" fill="#c8ccd4"/><path d="M{x} {y-14}v6" stroke="#8a8f9a" stroke-width="1.6"/>'
def chain3(x, y):
    return ''.join(f'<g filter="{SH}"><rect x="{x+i*26}" y="{y}" width="20" height="14" rx="2" fill="#fff"/></g><rect x="{x+i*26}" y="{y}" width="20" height="4" fill="{c}"/>' + (f'<path d="M{x+i*26+20} {y+7}h6" stroke="#5a5f6a" stroke-width="1.6"/>' if i < 2 else '') for i, c in enumerate(['#2e4a7a', '#e07f1f', '#2e8a6a']))
def creditorq(x, y=146):
    return podium(x, y) + ''.join(f'<rect x="{x+20+i*14}" y="{y-14}" width="10" height="14" rx="2" fill="#5a6a8a"/><circle cx="{x+25+i*14}" cy="{y-18}" r="4" fill="#e8b896"/><text x="{x+25+i*14}" y="{y-5}" font-size="5" text-anchor="middle" fill="#fff" font-weight="900" font-family="sans-serif">{i+1}</text>' for i in range(3))
def deliveryvan_night(x, y=146):
    return van(x, y, '#f2f0ea') + digiclock(x+6, y-86, '21:00')
RECIPES[:0] = [
 ('same-type-repeat-3-years-half', 'smagain', (-20, 380), lambda: BG('shop', 'R') + big(counter(186, 72, '#d8f0e4', '#2e7a5a') + uvlamp(226, 118), 222, 1.06) + sign2(124, 'ผิดกลุ่มเดิมใน 3 ปี', 'โทษเพิ่มกึ่งหนึ่ง', '#c0392b')),
 ('same-type-repeat-3-years-half', 'smexclude', (-20, 380), lambda: BG('office', 'L') + big(archivebox(114) + archivebox(118, 124) + filecabinet(160), 136, 1.05) + sign2(226, 'ประมาท / ทำตอนเด็ก', 'ไม่นับเป็นผิดซ้ำ', '#2e8a6a')),
 ('same-type-repeat-3-years-half', 'smparent', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 64) + piggy(122) + doc2(146, 80, 'ข้อกำหนดศาล', '#2e4a7a'), 132, 1.15) + sign2(226, 'เด็กก่อเหตุ', 'พ่อแม่อาจต้องจ่าย', '#e07f1f')),
 ('label-order-printer-fine-settle', 'lborder', (-20, 380), lambda: BG('kitchen', 'R') + big(teaktable(218, 146, 70) + saucebottles(214), 218, 1.08) + sign2(124, 'ไม่แก้ฉลาก', 'ตามคำสั่ง = คุก/ปรับ', '#c0392b')),
 ('label-order-printer-fine-settle', 'lbprinter', (-20, 380), lambda: BG('warehouse', 'L') + big(labelprinter(134), 134, 1.2) + sign2(226, 'โรงพิมพ์รับทำฉลากผิด', 'ถูกปรับด้วย', '#c0392b')),
 ('label-order-printer-fine-settle', 'lbsettle', (-20, 380), lambda: BG('gov', 'L') + big(counter(100, 64, '#e8eef6', '#2e4a7a', y=122) + receipt(118, 86) + cashstack(150, 122, 'ค่าปรับ'), 132, 1.1) + sign2(226, 'จ่ายตามเปรียบเทียบ', 'คดีเลิกกัน', '#2e8a6a')),
 ('ocpb-sues-for-buyer-foundation-misuse', 'ocsue', (-20, 380), lambda: BG('outdoor', 'R') + big(courtfront(170, 146, 90), 216, 1.0) + sign2(124, 'สคบ.', 'ฟ้องแทนผู้บริโภคได้', '#2e4a7a')),
 ('ocpb-sues-for-buyer-foundation-misuse', 'ocfake', (-20, 380), lambda: BG('menu:คาเฟ่', 'L') + big(teaktable(132, 146, 64) + cashenvelope(122, 108) + cup(154, 116), 132, 1.2) + sign2(226, 'จ้างสมาคมฟ้องกลั่นแกล้ง', 'มีโทษ', '#c0392b')),
 ('ocpb-sues-for-buyer-foundation-misuse', 'ocsecret', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 64) + lockedfile(132), 132, 1.25) + sign2(226, 'เปิดเผยความลับร้าน', 'มีโทษ', '#c0392b')),
 ('competition-law-who-covered-admin-fine', 'cpwho', (-20, 380), lambda: BG('shop', 'R') + big(fertbags(190), 214, 1.15) + sign2(124, 'สหกรณ์ / ราชการ', 'ได้รับยกเว้น', '#2e8a6a')),
 ('competition-law-who-covered-admin-fine', 'cpmarket', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 70) + districtmap(102, 72), 132, 1.1) + sign2(226, 'ตลาด = ของทดแทนกันได้', '+ พื้นที่ขาย', '#3d7ea6')),
 ('competition-law-who-covered-admin-fine', 'cpfine', (-20, 380), lambda: BG('court', 'L') + big(podium(118) + teaktable(160, 146, 34) + seizetag(160, 112), 136, 1.1) + sign2(226, 'ไม่จ่ายค่าปรับปกครอง', 'ยึดขายทอดตลาดได้', '#c0392b')),
 ('shop-not-register-staff-social-security', 'sscomplain', (-20, 380), lambda: BG('gov', 'R') + big(counter(184, 76, '#e8eef6', '#2e4a7a') + folders(206, 118) + stamp(240, 118), 222, 1.06) + sign2(124, 'สปส. ขึ้นทะเบียน', 'ให้ลูกจ้างเองได้', '#2e4a7a')),
 ('shop-not-register-staff-social-security', 'ssfalse', (-20, 380), lambda: BG('noodle', 'L') + big(teaktable(132, 146, 64) + bowls(118, 116, 1) + payslips(148, 116, 2), 132, 1.15) + sign2(226, 'ไม่ยื่น / ยื่นเท็จ', 'มีโทษ', '#c0392b')),
 ('shop-not-register-staff-social-security', 'ssremain', (-20, 380), lambda: BG('shop', 'L') + big(emptychairs(100, 3) + teaktable(170, 146, 30) + book(160, 110, 20, 10, '#3d7ea6', 'สมทบ'), 136, 1.05) + sign2(226, 'ลูกจ้างลดลง', 'ยังต้องส่งต่อ', '#e07f1f')),
 ('agency-staff-subcontractor-social-security', 'agkitchen', (-20, 380), lambda: BG('bakery', 'R') + big(oven(200) + teaktable(244, 146, 34) + mixer(244), 222, 1.06) + sign2(124, 'ใช้งานที่ร้าน', 'ร้านเป็นนายจ้าง', '#3d7ea6')),
 ('agency-staff-subcontractor-social-security', 'agchain', (-20, 380), lambda: BG('outdoor', 'L') + chain3(96, 66) + big(scaffold(104, 146, 62, 62) + hardhat(178), 136, 1.0) + sign2(226, 'ผู้รับเหมาตลอดสาย', 'ร่วมรับผิด', '#e07f1f')),
 ('agency-staff-subcontractor-social-security', 'agpriority', (-20, 380), lambda: BG('court', 'L') + big(creditorq(104), 128, 1.05) + sign2(226, 'หนี้เงินสมทบ', 'บุริมสิทธิเท่าภาษี', '#2e4a7a')),
 ('sso-inspector-visits-shop', 'isvisit', (-20, 380), lambda: BG('shop', 'R') + big(counter(186, 72, '#e8eef6', '#3a5a7a') + idcard(208, 113, -3) + idcard(230, 113, 4), 222, 1.06) + sign2(124, 'ในเวลาทำการ', 'เจ้าหน้าที่เข้าตรวจได้', '#3d7ea6')),
 ('sso-inspector-visits-shop', 'issearch', (-20, 380), lambda: BG('outdoor', 'L') + big(van(130), 130, 1.0) + sign2(226, 'ค้นได้แต่ต้อง', 'มีเหตุ + ในเวลา', '#e07f1f')),
 ('sso-inspector-visits-shop', 'isregister', (-20, 380), lambda: BG('shop', 'L') + big(counter(100, 64, '#f2e2c8', '#8a5a32', y=122) + ledger(112, 104) + idcard(152, 119, -3), 132, 1.1) + sign2(226, 'ต้องมีทะเบียน', 'ผู้ประกันตนที่ร้าน', '#2e8a6a')),
]

# ชุด v27 (เรื่อง 531–537)
def sidewalksign(x, y=146, t='ชาบู'):
    return shadow(x, y, 12, .14) + f'<path d="M{x-12} {y}l8-40h8l8 40" fill="#2e3a34" stroke="#a0683a" stroke-width="2"/><text x="{x}" y="{y-26}" font-size="6.4" text-anchor="middle" fill="#fff" font-weight="900" font-family="sans-serif">{t}</text><path d="M{x-6} {y-18}h12M{x-5} {y-13}h10" stroke="#fff" opacity=".7"/>'
def oildrum(x, y=146):
    return shadow(x, y, 12, .16) + f'<g filter="{SH}"><rect x="{x-11}" y="{y-30}" width="22" height="30" rx="2" fill="#3a5a4a"/></g><path d="M{x-11} {y-20}h22M{x-11} {y-10}h22" stroke="#2a4a3a" stroke-width="1.6"/><ellipse cx="{x}" cy="{y-30}" rx="11" ry="3" fill="#4a6a5a"/><path d="M{x+14} {y}q10-2 18 2" fill="#2a2a30" opacity=".6"/>'
def drain(x, y=150):
    return f'<rect x="{x-16}" y="{y-5}" width="32" height="7" rx="1" fill="#5a5f6a"/>' + ''.join(f'<path d="M{x-12+i*5} {y-5}v7" stroke="#3a3a42" stroke-width="1.4"/>' for i in range(6))
def closedcal(x, y):
    return crosscal(x, y)
def sushichef_steamer(x, y=116):
    return steamer(x, y)
def bellorder(x, y=116):
    return bell(x, y)
def motorbike_wait(x, y=146):
    return motorbike(x, y)
def sprayed(x, y=146, w=86):
    return f'<rect x="{x}" y="{y-70}" width="{w}" height="70" fill="#e8dcc8"/><rect x="{x+8}" y="{y-56}" width="{w*.5:.0f}" height="40" fill="#cfe6f5"/><path d="M{x+14} {y-50}l10 14-6 8 8 10" stroke="#fff" stroke-width="1.6" fill="none"/><path d="M{x+w*.55:.0f} {y-60}q10 10 4 22t14 8" stroke="#d9363e" stroke-width="5" fill="none" stroke-linecap="round"/><rect x="{x+w*.66:.0f}" y="{y-40}" width="20" height="40" fill="#6a4426"/>'
def receiptlong(x, y=116):
    return f'<path d="M{x-8} {y}v-34h16v34l-3-2-2 2-3-2-3 2-2-2z" fill="#fff" stroke="#c8bfae" stroke-width=".6"/>' + ''.join(f'<path d="M{x-5} {y-30+i*5}h10" stroke="#c8bfae"/>' for i in range(5)) + f'<path d="M{x-5} {y-6}h10" stroke="#c0392b" stroke-width="1.6"/>'
def wreath(x, y):
    return f'<circle cx="{x}" cy="{y}" r="14" fill="none" stroke="#f2f2ec" stroke-width="6"/><circle cx="{x}" cy="{y}" r="14" fill="none" stroke="#e8c04a" stroke-width="1.4" stroke-dasharray="3 3"/><path d="M{x-6} {y+12}l-4 12M{x+6} {y+12}l4 12" stroke="#2a2a32" stroke-width="2"/>'
def stepscale(x, y=116):
    return f'<g filter="{SH}"><rect x="{x-22}" y="{y-26}" width="44" height="26" rx="2" fill="#fff"/></g>' + ''.join(f'<rect x="{x-18+i*13}" y="{y-20+i*3}" width="10" height="{16-i*3}" rx="1" fill="{c}"/><text x="{x-13+i*13}" y="{y-22+i*3}" font-size="4.4" text-anchor="middle" fill="#3a4659" font-weight="900" font-family="sans-serif">{t}</text>' for i, (c, t) in enumerate((('#3d7ea6', 'ตั้ง'), ('#e85a5a', '+'), ('#2e8a6a', '−'))))
RECIPES[:0] = [
 ('petty-offense-rules-incite-post', 'ptwhat', (-20, 380), lambda: BG('menu:ชาบู', 'R') + sidewalk(170, 290) + big(sidewalksign(210) + plant(246, 146, .8), 222, 1.15) + sign2(124, 'ลหุโทษ', 'ไม่มีเจตนาก็ผิด', '#c0392b')),
 ('petty-offense-rules-incite-post', 'pthelp', (-20, 380), lambda: BG('kitchen', 'L') + big(oildrum(122) + drain(158), 136, 1.15) + sign2(226, 'พยายาม / ช่วยลหุโทษ', 'ไม่ต้องรับโทษ', '#2e8a6a')),
 ('petty-offense-rules-incite-post', 'ptincite', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 64) + phonepost(118, 76, 'มาป่วนกัน!') + cup(156, 116), 132, 1.15) + sign2(226, 'โพสต์ชวนทำผิด', 'รับโทษ 1 ใน 2', '#c0392b')),
 ('shop-owner-jail-days-short-term', 'jlcount', (-20, 380), lambda: BG('parts', 'R') + big(teaktable(218, 146, 70) + crackedphones(204) + crosscal(222, 76), 218, 1.06) + sign2(124, 'วันที่ถูกขังมาแล้ว', 'หักออกจากโทษ', '#3d7ea6')),
 ('shop-owner-jail-days-short-term', 'jldetain', (-20, 380), lambda: BG('court', 'L') + big(witnessbench(132), 132, 1.15) + sign2(226, 'ไม่เคยติดคุก', 'ขอกักขังแทนได้', '#2e8a6a')),
 ('shop-owner-jail-days-short-term', 'jlfine', (-20, 380), lambda: BG('gov', 'L') + big(counter(100, 64, '#e8eef6', '#2e4a7a', y=122) + receipt(118, 86) + cashstack(150, 122, 'ค่าปรับ'), 132, 1.1) + sign2(226, 'ศาลยกโทษจำคุก', 'เหลือปรับอย่างเดียว', '#2e8a6a')),
 ('detention-at-home-keep-shop-open', 'dthome', (-20, 380), lambda: BG('home', 'R') + big(counter(186, 72, '#f6d0dc', '#3a8a5a') + pastrytray(214, 104), 222, 1.06) + sign2(124, 'ศาลสั่งได้', 'กักขังที่บ้าน', '#2e8a6a')),
 ('detention-at-home-keep-shop-open', 'dtwork', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(132, 146, 64) + steamer(122) + bell(154), 132, 1.15) + sign2(226, 'กักขังที่บ้าน', 'ยังทำอาชีพได้', '#2e8a6a')),
 ('detention-at-home-keep-shop-open', 'dtbreak', (-20, 380), lambda: BG('outdoor', 'L') + big(motorbike(130), 130, 1.1) + sign2(226, 'ผิดเงื่อนไข', 'เปลี่ยนเป็นจำคุกได้', '#c0392b')),
 ('criminal-case-time-limit-shop', 'pxold', (-20, 380), lambda: BG('shop', 'R') + big(cementbags(184), 214, 1.15) + sign2(124, 'ต้องฟ้อง + ได้ตัว', 'ภายในอายุความ', '#3d7ea6')),
 ('criminal-case-time-limit-shop', 'pxescape', (-20, 380), lambda: BG('gov', 'L') + busboard(98, 68) + big(suitcase(112) + teaktable(156, 146, 34) + hourglass(156), 132, 1.15) + sign2(226, 'หนีนานเกินกำหนด', 'ล่วงเลยการลงโทษ', '#e07f1f')),
 ('criminal-case-time-limit-shop', 'pxfine', (-20, 380), lambda: BG('court', 'L') + big(daydial(132, '5', 'ปี', 146, '#7a5ab0'), 132, 1.45) + sign2(226, 'บังคับค่าปรับ', 'ต้องทำใน 5 ปี', '#7a5ab0')),
 ('suspended-sentence-reoffend-shop', 'spreport', (-20, 380), lambda: BG('gov', 'R') + big(counter(184, 76, '#e8eef6', '#2e4a7a') + bell(204, 118) + doc2(226, 86, 'รายงานตัว', '#2e4a7a'), 222, 1.05) + sign2(124, 'ผิดเงื่อนไขคุมประพฤติ', 'โทษที่รอกลับมาได้', '#c0392b')),
 ('suspended-sentence-reoffend-shop', 'spnew', (-20, 380), lambda: BG('parts', 'L') + big(teaktable(132, 146, 64) + wrench(118, 108, 70) + label(150, 104, 'รอ 2 ปี', bg='#fff', fg='#c0392b', fs=5.6), 132, 1.15) + sign2(226, 'ผิดใหม่ + จำคุก', 'บวกโทษเดิมด้วย', '#c0392b')),
 ('suspended-sentence-reoffend-shop', 'spcalc', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 64) + stepscale(132), 132, 1.2) + sign2(226, 'คิดโทษตามลำดับ', 'ตั้ง → เพิ่ม → ลด', '#2e4a7a')),
 ('fine-only-pay-max-case-ends', 'fnmax', (-20, 380), lambda: BG('outdoor', 'R') + big(foldtable(214) + receiptlong(214, 122), 214, 1.2) + sign2(124, 'จ่ายค่าปรับสูงสุด', 'ก่อนสืบ = คดีระงับ', '#2e8a6a')),
 ('fine-only-pay-max-case-ends', 'fnmany', (-20, 380), lambda: BG('gov', 'L') + big(counter(100, 64, '#e8eef6', '#2e4a7a', y=122) + receipt(112, 86) + receipt(138, 86), 132, 1.1) + sign2(226, 'ผู้กระทำหลายคน', 'ปรับเป็นรายตัว', '#3d7ea6')),
 ('fine-only-pay-max-case-ends', 'fndeath', (-20, 380), lambda: BG('home', 'L') + big(temple(132) , 132, 1.0) + sign2(226, 'ผู้กระทำผิดเสียชีวิต', 'โทษระงับ', '#5a6a7a')),
 ('hired-to-scare-rival-went-too-far', 'scexceed', (-20, 380), lambda: BG('outdoor', 'R') + big(sprayed(176, 146, 86), 220, 1.0) + sign2(124, 'คนรับจ้างทำเกินสั่ง', 'ผู้จ้างผิดเท่าที่สั่ง', '#c0392b')),
 ('hired-to-scare-rival-went-too-far', 'scstop', (-20, 380), lambda: BG('outdoor', 'L') + big(usedcar(134, 146, '#3a3a48'), 134, 1.05) + sign2(226, 'เข้าไปขัดขวาง', 'รับผิดน้อยลง', '#2e8a6a')),
 ('hired-to-scare-rival-went-too-far', 'scpersonal', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 70) + familytree(104, 72), 132, 1.1) + sign2(226, 'เหตุส่วนตัว', 'ใช้เฉพาะคนนั้น', '#3d7ea6')),
]

# แก้ 4 ฉากตามที่ผู้ใช้ส่งรูป (v27 รอบ 2)
def stepboard(x, y=146):
    s_ = shadow(x, y, 30, .15) + f'<path d="M{x-24} {y}l8-30M{x+24} {y}l-8-30" stroke="#8a5a32" stroke-width="3"/>'
    s_ += f'<g filter="{SH}"><rect x="{x-40}" y="{y-80}" width="80" height="52" rx="3" fill="#8a5a32"/></g><rect x="{x-37}" y="{y-77}" width="74" height="46" rx="2" fill="#fbf6ec"/>'
    for i, (c, t, h) in enumerate((('#3d7ea6', 'ตั้ง', 20), ('#e85a5a', '+', 28), ('#2e8a6a', '−', 14))):
        bx = x-32+i*24
        s_ += f'<rect x="{bx}" y="{y-36-h}" width="16" height="{h}" rx="2" fill="{c}"/><text x="{bx+8}" y="{y-39-h}" font-size="6" text-anchor="middle" fill="{c}" font-weight="900" font-family="sans-serif">{t}</text>'
        if i < 2: s_ += f'<path d="M{bx+17} {y-48}h5l-2-2M{bx+22} {y-48}l-2 2" stroke="#8a8f9a" stroke-width="1.2" fill="none"/>'
    return s_
def gavel(x, y=116):
    return f'<ellipse cx="{x+6}" cy="{y-1}" rx="9" ry="2.4" fill="#6a4426"/><g transform="rotate(-30 {x} {y-8})"><rect x="{x-9}" y="{y-14}" width="18" height="8" rx="2" fill="#7a4a2a"/><rect x="{x-1.4}" y="{y-6}" width="2.8" height="14" rx="1" fill="#a0683a"/></g>'
def cashier_window(x0, w=96):
    s_ = counter(x0, w, '#e8eef6', '#2e4a7a', y=118)
    s_ += f'<rect x="{x0+4}" y="66" width="{w-8}" height="52" rx="2" fill="#cfe6f5" opacity=".45"/><rect x="{x0+4}" y="66" width="{w-8}" height="52" rx="2" fill="none" stroke="#8aa8c8" stroke-width="2"/><path d="M{x0+w/2} 66v52" stroke="#8aa8c8" stroke-width="2"/>'
    s_ += f'<rect x="{x0+w/2-14:.0f}" y="108" width="28" height="10" rx="5" fill="#2e4a7a" opacity=".25"/><rect x="{x0+10}" y="70" width="34" height="9" rx="1.5" fill="#2e4a7a"/><text x="{x0+27}" y="76.6" font-size="5" text-anchor="middle" fill="#fff" font-weight="900" font-family="sans-serif">ชำระค่าปรับ</text>'
    return s_
def receipt_flat(x, y, name, c='#3d7ea6'):
    return f'<g transform="rotate(-4 {x} {y})"><path d="M{x-11} {y}l2-7h18l2 7z" fill="#fff" stroke="#c8bfae" stroke-width=".6"/></g><rect x="{x-8}" y="{y+1}" width="16" height="6" rx="1" fill="{c}"/><text x="{x}" y="{y+5.6}" font-size="4.2" text-anchor="middle" fill="#fff" font-weight="900" font-family="sans-serif">{name}</text>'
def coins(x, y):
    return ''.join(f'<ellipse cx="{x+i*5}" cy="{y-i*1.6}" rx="4" ry="1.6" fill="#e8c04a" stroke="#b8902a" stroke-width=".5"/>' for i in range(3))
def cafe_vandal(x, y=146, w=96):
    s_ = shadow(x+w/2, y, w*.55, .16) + f'<rect x="{x}" y="{y-68}" width="{w}" height="68" fill="#efe2cc"/>' + awning(x-4, x+w+4, y-74, '#2e6a5a', '#f6efdc')
    s_ += f'<rect x="{x+6}" y="{y-56}" width="{w*.52:.0f}" height="40" fill="#bfdcef"/><rect x="{x+6}" y="{y-56}" width="{w*.52:.0f}" height="40" fill="none" stroke="#fff" stroke-width="2.4"/>'
    cx = x+6+w*.26
    s_ += f'<path d="M{cx:.0f} {y-38}l-8-10M{cx:.0f} {y-38}l10-8M{cx:.0f} {y-38}l-6 12M{cx:.0f} {y-38}l12 6M{cx:.0f} {y-38}l2 14" stroke="#fff" stroke-width="1.4"/><circle cx="{cx:.0f}" cy="{y-38}" r="2" fill="#fff"/>'
    s_ += f'<rect x="{x+w*.64:.0f}" y="{y-50}" width="22" height="50" rx="1" fill="#6a4426"/><circle cx="{x+w*.64+18:.0f}" cy="{y-24}" r="1.6" fill="#e8c04a"/>'
    s_ += f'<path d="M{x+w*.6:.0f} {y-62}q8-6 10 4t12-2q6-4 10 6" stroke="#d9363e" stroke-width="3.4" fill="none" stroke-linecap="round"/><path d="M{x+10} {y-8}q8-6 14 0t14-2" stroke="#8a4abf" stroke-width="3" fill="none" stroke-linecap="round"/>'
    s_ += f'<rect x="{x+w/2-18:.0f}" y="{y-66}" width="36" height="8" rx="1.5" fill="#2e6a5a"/><text x="{x+w/2:.0f}" y="{y-60}" font-size="5.4" text-anchor="middle" fill="#fff" font-weight="900" font-family="sans-serif">CAFÉ</text>'
    s_ += f'<path d="M{x+w+6} {y}l3-9 6 2-2 7zM{x+w+14} {y}l2-7 6 1 1 6z" fill="#c8744a"/><path d="M{x+w+8} {y-8}q2-8 6-10" stroke="#5aa06a" stroke-width="2" fill="none"/>'
    return s_
def wallframe_tree(x, y):
    return f'<path d="M{x} {y-8}l-14 8M{x} {y-8}l14 8" stroke="#8a6a4a" stroke-width=".8"/><circle cx="{x}" cy="{y-8}" r="1.4" fill="#8a8f9a"/><g filter="{SH}"><rect x="{x-24}" y="{y}" width="48" height="36" rx="2" fill="#a0683a"/></g><rect x="{x-21}" y="{y+3}" width="42" height="30" fill="#fbf6ec"/>' + f'<path d="M{x} {y+10}v6M{x-12} {y+16}h24M{x-12} {y+16}v5M{x+12} {y+16}v5M{x-12} {y+25}v3" stroke="#8a7a6a" stroke-width="1.2"/><circle cx="{x}" cy="{y+8}" r="3" fill="#c8a040"/><circle cx="{x-12}" cy="{y+23}" r="3" fill="#c0392b"/><circle cx="{x+12}" cy="{y+23}" r="3" fill="#3d7ea6"/><circle cx="{x-12}" cy="{y+30}" r="2.6" fill="#3a9a5a"/>'
def deskdrawer(x, y=146, w=70):
    return shadow(x, y, w*.55, .15) + f'<g filter="{SH}"><rect x="{x-w/2:.0f}" y="{y-32}" width="{w}" height="6" rx="1.5" fill="#8a5a32"/></g><rect x="{x-w/2+3:.0f}" y="{y-26}" width="{w*.4:.0f}" height="26" fill="#a0683a"/><rect x="{x-w/2+6:.0f}" y="{y-22}" width="{w*.4-6:.0f}" height="8" rx="1" fill="#b87a45"/><rect x="{x-w/2+6:.0f}" y="{y-12}" width="{w*.4-6:.0f}" height="8" rx="1" fill="#b87a45"/><circle cx="{x-w/2+w*.2+3:.0f}" cy="{y-18}" r="1.2" fill="#e8c04a"/><circle cx="{x-w/2+w*.2+3:.0f}" cy="{y-8}" r="1.2" fill="#e8c04a"/><path d="M{x+w/2-5:.0f} {y-26}v26" stroke="#6a4426" stroke-width="3"/>'
def keyonring(x, y):
    return f'<circle cx="{x}" cy="{y-3}" r="3" fill="none" stroke="#c8a040" stroke-width="1.4"/><path d="M{x+2} {y-1}l8 2v2l-2 0v2l-2 0" stroke="#c8a040" stroke-width="1.6" fill="none"/>'
RECIPES[:0] = [
 ('suspended-sentence-reoffend-shop', 'spcalc', (-20, 380), lambda: BG('court', 'L') + big(stepboard(122) + teaktable(170, 146, 32) + gavel(166), 140, 1.1) + sign2(226, 'คิดโทษตามลำดับ', 'ตั้ง → เพิ่ม → ลด', '#2e4a7a')),
 ('fine-only-pay-max-case-ends', 'fnmany', (-20, 380), lambda: BG('gov', 'L') + big(cashier_window(88, 92) + receipt_flat(112, 112, 'คนที่ 1') + receipt_flat(140, 112, 'คนที่ 2', '#e07f1f') + coins(160, 116), 134, 1.0) + sign2(226, 'ผู้กระทำหลายคน', 'ปรับเป็นรายตัว', '#3d7ea6')),
 ('hired-to-scare-rival-went-too-far', 'scexceed', (-20, 380), lambda: BG('outdoor', 'R') + big(cafe_vandal(168, 146, 92), 220, 1.0) + sign2(124, 'คนรับจ้างทำเกินสั่ง', 'ผู้จ้างผิดเท่าที่สั่ง', '#c0392b')),
 ('hired-to-scare-rival-went-too-far', 'scpersonal', (-20, 380), lambda: BG('gov', 'L') + wallframe_tree(130, 74) + big(deskdrawer(136, 146, 76) + keyonring(156, 114) + nameplate(124, 114, 'ร.ต.อ.'), 136, 1.05) + sign2(226, 'เหตุส่วนตัว', 'ใช้เฉพาะคนนั้น', '#3d7ea6')),
]

# ชุด v28 (เรื่อง 524–530)
def herbshop(x, y=146, w=90):
    s_ = shadow(x+w/2, y, w*.55, .15) + f'<rect x="{x}" y="{y-66}" width="{w}" height="66" fill="#e2ecd8"/>' + awning(x-4, x+w+4, y-72, '#2e7a4a', '#f2f6e8')
    s_ += _rolldoor(x+8, w-16).replace('y="70"', f'y="{y-58}"').replace('height="76"', 'height="58"').replace('y="64"', f'y="{y-64}"')
    s_ += f'<g transform="rotate(-4 {x+w/2} {y-30})"><g filter="{SH}"><rect x="{x+w/2-16}" y="{y-40}" width="32" height="20" fill="#fff"/></g><rect x="{x+w/2-16}" y="{y-40}" width="32" height="5" fill="#c0392b"/><text x="{x+w/2}" y="{y-26}" font-size="4.8" text-anchor="middle" fill="#2a2a32" font-weight="900" font-family="sans-serif">คำสั่งศาล</text></g>'
    return s_ + f'<rect x="{x+w/2-20}" y="{y-70}" width="40" height="8" rx="1.5" fill="#2e7a4a"/><text x="{x+w/2}" y="{y-64}" font-size="5" text-anchor="middle" fill="#fff" font-weight="900" font-family="sans-serif">ยาสมุนไพร</text>'
def marketgate(x, y=146):
    return (f'<path d="M{x-40} {y}v-70M{x+40} {y}v-70" stroke="#c0392b" stroke-width="5"/><rect x="{x-48}" y="{y-82}" width="96" height="16" rx="3" fill="#c0392b"/><text x="{x}" y="{y-70.6}" font-size="8" text-anchor="middle" fill="#fff6c8" font-weight="900" font-family="sans-serif">ตลาดสด</text>'
            + hazardtape(x-38, y-26, 76, 0) + shadow(x, y, 44, .12))
def antiques(x, y=146):
    return shadow(x+20, y, 34, .14) + box(x-10, y, 30, 20, '#a8805a') + f'<path d="M{x+30} {y}l-4-18h16l-4 18z" fill="#c8a040"/><ellipse cx="{x+34}" cy="{y-18}" rx="8" ry="2" fill="#a88030"/>' + f'<rect x="{x+48}" y="{y-26}" width="16" height="26" rx="2" fill="#7a5a3a"/><circle cx="{x+56}" cy="{y-17}" r="5" fill="#f6efe2"/><path d="M{x+56} {y-17}v-3M{x+56} {y-17}l2 1" stroke="#2a2a32" stroke-width=".8"/>' + f'<path d="M{x-6} {y-20}l6-10 8 4" stroke="#8a8f9a" stroke-width="2" fill="none"/>'
def twobikes(x, y=146):
    return bicycle(x, y, '#3d7ea6') + bicycle(x+52, y, '#3d7ea6')
def floodmarket(x, y=146):
    return water(x-40, x+90, 126) + stall(x+20, y, '#e8833a').replace('fill="#e8833a"', 'fill="#e8833a"') + rain(10, 13)
def goldcounter(x0, w=90):
    return counter(x0, w, '#7a1e1e', '#e8c04a', y=118) + f'<rect x="{x0+6}" y="122" width="{w-12}" height="14" rx="1" fill="#fff7dc" opacity=".55"/>' + ''.join(f'<path d="M{x0+12+i*14} 126q5 8 10 0" stroke="#e8b830" stroke-width="1.8" fill="none"/>' for i in range(int((w-20)/14))) + f'<rect x="{x0+w-34}" y="108" width="24" height="10" rx="1" fill="#3a2a20"/><rect x="{x0+w-30}" y="110" width="16" height="4" fill="#7ac08a"/>'
def safe_alarm(x, y=146):
    return safe(x, y) + f'<circle cx="{x+30}" cy="{y-70}" r="6" fill="#e85a5a"/><path d="M{x+20} {y-78}l-4-4M{x+40} {y-78}l4-4M{x+30} {y-80}v-5" stroke="#e85a5a" stroke-width="1.6"/><path d="M{x+30} {y-64}v-4" stroke="#8a8f9a"/>'
def toyshelf(x, y=146):
    s_ = shadow(x, y, 30, .14) + f'<rect x="{x-30}" y="{y-60}" width="60" height="60" fill="#f6d0dc"/>' + ''.join(f'<rect x="{x-30}" y="{y-40+r*20}" width="60" height="3" fill="#e0a0b8"/>' for r in range(2))
    s_ += f'<circle cx="{x-18}" cy="{y-48}" r="6" fill="#c8945a"/><circle cx="{x-22}" cy="{y-54}" r="2.4" fill="#c8945a"/><circle cx="{x-14}" cy="{y-54}" r="2.4" fill="#c8945a"/><rect x="{x-4}" y="{y-54}" width="10" height="12" rx="2" fill="#3d9ae0"/><circle cx="{x+18}" cy="{y-48}" r="6" fill="#f2c832"/>'
    s_ += f'<rect x="{x-24}" y="{y-34}" width="14" height="10" rx="1" fill="#e85a5a"/><circle cx="{x+2}" cy="{y-28}" r="5" fill="#7ab86a"/><path d="M{x+12} {y-24}l6-10 6 10z" fill="#8a6abf"/>'
    return s_ + f'<rect x="{x-24}" y="{y-16}" width="48" height="12" rx="2" fill="#5ab0e0"/><circle cx="{x-16}" cy="{y-2}" r="3" fill="#2a2a32"/><circle cx="{x+16}" cy="{y-2}" r="3" fill="#2a2a32"/>'
def cashdrawer_open(x, y=116):
    return f'<g filter="{SH}"><rect x="{x-18}" y="{y-10}" width="36" height="10" rx="1.5" fill="#3a3a48"/></g><path d="M{x-16} {y}h32l4 6h-40z" fill="#5a5a6a"/>' + ''.join(f'<rect x="{x-13+i*7}" y="{y+1}" width="5" height="3" fill="{("#7ac08a","#e8c04a")[i%2]}"/>' for i in range(4))
def steeltable_bottle(x, y=146):
    return shadow(x, y, 26, .14) + f'<rect x="{x-26}" y="{y-30}" width="52" height="4" rx="1" fill="#c8ccd4"/><path d="M{x-22} {y}v-26M{x+22} {y}v-26" stroke="#a8aeb8" stroke-width="2.4"/>' + f'<rect x="{x}" y="{y-37.6}" width="18" height="7.6" rx="2" fill="#2e7a4a"/><rect x="{x+18}" y="{y-35.6}" width="6" height="3.6" fill="#2e7a4a"/><ellipse cx="{x+30}" cy="{y-30.6}" rx="6" ry="1.2" fill="#c8a040" opacity=".6"/>' + bowls(x-12, y-30, 1)
def brokenplates(x, y=150):
    return ''.join(f'<path d="M{x+dx} {y}l{a} -{b} {c} {d}z" fill="#f6f6f2" stroke="#c8d0d8" stroke-width=".6"/>' for dx, a, b, c, d in ((-20, 4, 6, 6, 4), (-6, 3, 7, 7, 5), (8, 5, 5, 5, 3), (20, 4, 6, 6, 4)))
def ticketbook(x, y=116):
    return f'<g filter="{SH}"><rect x="{x-12}" y="{y-16}" width="24" height="16" rx="1.5" fill="#fff"/></g><rect x="{x-12}" y="{y-16}" width="24" height="5" fill="#e07f1f"/><text x="{x}" y="{y-12}" font-size="3.8" text-anchor="middle" fill="#fff" font-weight="900" font-family="sans-serif">ใบสั่ง</text><path d="M{x-8} {y-7}h16M{x-8} {y-4}h10" stroke="#c8bfae"/>'
def throwarc(x0, x1, y=96):
    return f'<path d="M{x0} {y+20}q{(x1-x0)/2} -40 {x1-x0} 0" stroke="#8a8f9a" stroke-width="1.4" stroke-dasharray="3 3" fill="none"/>'
def cctvscreens(x, y):
    return ''.join(f'<g filter="{SH}"><rect x="{x+i*30}" y="{y}" width="26" height="20" rx="2" fill="#2a2a32"/></g><rect x="{x+i*30+2}" y="{y+2}" width="22" height="16" fill="#3d5a7a"/><circle cx="{x+i*30+13}" cy="{y+8}" r="3" fill="#e8b896"/><path d="M{x+i*30+8} {y+18}q5-6 10 0" fill="#8a96a8"/><text x="{x+i*30+20}" y="{y+6}" font-size="3" fill="#e85a5a" font-family="sans-serif">REC</text>' for i in range(2))
def sharptable(x, y=146):
    return teaktable(x, y, 60) + f'<path d="M{x+30} {y-30}l6-2-2 6z" fill="#e85a5a"/><circle cx="{x+33}" cy="{y-30}" r="6" fill="none" stroke="#e85a5a" stroke-width="1.2" stroke-dasharray="2 1.4"/>' + bowls(x-6, y-30, 1)
def fakebrand_rack(x, y=146):
    return shirtrack(x, y, ('#f6f2ec', '#fff', '#e8eef6'))
def goodconduct(x, y=116):
    return doc2(x-34, y-38, 'ใบรับรอง', '#2e8a6a') + cashenvelope(x+10, y-8)
RECIPES[:0] = [
 ('court-ban-occupation-zone-bond', 'sfban', (-20, 380), lambda: BG('outdoor', 'R') + big(herbshop(174, 146, 90), 220, 1.0) + sign2(124, 'ทำผิดเพราะอาชีพ', 'ห้ามประกอบ ≤ 5 ปี', '#c0392b')),
 ('court-ban-occupation-zone-bond', 'sfzone', (-20, 380), lambda: BG('outdoor', 'L') + big(marketgate(134), 134, 1.0) + sign2(226, 'ห้ามเข้าเขต', '≤ 5 ปีหลังพ้นโทษ', '#c0392b')),
 ('court-ban-occupation-zone-bond', 'sfbond', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 64) + doc2(116, 80, 'ทัณฑ์บน', '#2e4a7a') + gavel(152), 132, 1.15) + sign2(226, 'จะก่อเหตุร้าย', 'ศาลสั่งทำทัณฑ์บน', '#2e4a7a')),
 ('didnt-know-law-mistake-necessity', 'mslaw', (-20, 380), lambda: BG('shop', 'R') + big(antiques(186), 214, 1.15) + sign2(124, 'อ้างไม่รู้กฎหมาย', 'แก้ตัวไม่ได้', '#c0392b')),
 ('didnt-know-law-mistake-necessity', 'msfact', (-20, 380), lambda: BG('outdoor', 'L') + big(twobikes(108), 134, 1.0) + sign2(226, 'สำคัญผิดว่าของตัวเอง', 'อาจไม่ผิด', '#2e8a6a')),
 ('didnt-know-law-mistake-necessity', 'msnecessity', (-20, 380), lambda: BG('outdoor', 'L') + big(floodmarket(116), 136, 1.0) + sign2(226, 'จำเป็นจริง', 'ไม่ต้องรับโทษ', '#2e8a6a')),
 ('family-theft-attempt-accomplice', 'ftfamily', (-20, 380), lambda: BG('gold', 'R') + big(goldcounter(182, 84), 224, 1.06) + sign2(124, 'ลักทรัพย์ญาติสายตรง', 'ยอมความได้', '#c8902a')),
 ('family-theft-attempt-accomplice', 'ftattempt', (-20, 380), lambda: BG('office', 'L') + big(safe_alarm(124), 132, 1.2) + sign2(226, 'พยายามลัก', 'โทษ 2 ใน 3', '#c0392b')),
 ('family-theft-attempt-accomplice', 'ftgroup', (-20, 380), lambda: BG('gold', 'L') + cctv(170, 66) + big(cctvscreens(100, 84) + teaktable(128, 146, 66), 128, 1.1) + sign2(226, 'ร่วมกันทำ', 'เป็นตัวการทุกคน', '#c0392b')),
 ('young-staff-minor-offender', 'ygkid', (-20, 380), lambda: BG('shop', 'R') + big(toyshelf(214), 214, 1.15) + sign2(124, 'อายุไม่เกิน 12 ปี', 'ไม่ต้องรับโทษ', '#2e8a6a')),
 ('young-staff-minor-offender', 'ygteen', (-20, 380), lambda: BG('shop', 'L') + big(counter(100, 64, '#f6d0dc', '#c85a8a', y=122) + cashdrawer_open(132, 118), 132, 1.1) + sign2(226, 'อายุ 15–18 ปี', 'ลงโทษได้ ลดกึ่งหนึ่ง', '#e07f1f')),
 ('young-staff-minor-offender', 'ygadult', (-20, 380), lambda: BG('shop', 'L') + big(counter(100, 64, '#e2d6f2', '#7a5ab0', y=122) + bell(132, 122), 132, 1.1) + sign2(226, 'อายุ 18–20 ปี', 'ศาลลดโทษได้', '#7a5ab0')),
 ('drunk-mental-illness-official-order', 'drdrunk', (-20, 380), lambda: BG('menu:ข้าวต้ม', 'R') + big(steeltable_bottle(214), 214, 1.15) + sign2(124, 'อ้างว่าเมา', 'แก้ตัวไม่ได้', '#c0392b')),
 ('drunk-mental-illness-official-order', 'drmental', (-20, 380), lambda: BG('kitchen', 'L') + big(steeltable_bottle(124) + brokenplates(162), 136, 1.05) + sign2(226, 'ไม่รู้ผิดชอบ', 'ไม่ต้องรับโทษ', '#2e8a6a')),
 ('drunk-mental-illness-official-order', 'drorder', (-20, 380), lambda: BG('outdoor', 'L') + big(stall(128) + teaktable(176, 146, 26) + ticketbook(176), 140, 1.0) + sign2(226, 'ทำตามคำสั่งโดยสุจริต', 'ไม่ต้องรับโทษ', '#2e8a6a')),
 ('aimed-one-hit-another-wrong-person', 'msaim', (-20, 380), lambda: BG('outdoor', 'R') + big(stall(214, 146, '#e85a8a'), 214, 1.0) + sign2(124, 'ปาพลาดโดนคนอื่น', 'ถือว่าเจตนา', '#c0392b')),
 ('aimed-one-hit-another-wrong-person', 'mswrong', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 70) + cctvscreens(104, 90), 132, 1.1) + sign2(226, 'ทำร้ายผิดคน', 'อ้างไม่เจตนาไม่ได้', '#c0392b')),
 ('aimed-one-hit-another-wrong-person', 'msresult', (-20, 380), lambda: BG('noodle', 'L') + big(sharptable(128), 132, 1.15) + sign2(226, 'ผลหนักขึ้น', 'ต้องเป็นผลธรรมดา', '#3d7ea6')),
 ('repeat-offense-mitigation-shop', 'rponeact', (-20, 380), lambda: BG('shop', 'R') + big(fakebrand_rack(212), 214, 1.1) + sign2(124, 'กรรมเดียวหลายบท', 'ใช้บทหนักสุด', '#c0392b')),
 ('repeat-offense-mitigation-shop', 'rprepeat', (-20, 380), lambda: BG('outdoor', 'L') + big(courtfront(98, 146, 70), 134, 1.0) + sign2(226, 'ผิดซ้ำใน 5 ปี', 'เพิ่มโทษ 1 ใน 3', '#c0392b')),
 ('repeat-offense-mitigation-shop', 'rpmitigate', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 70) + goodconduct(132, 116), 132, 1.15) + sign2(226, 'มีเหตุบรรเทา', 'ลดได้ไม่เกินครึ่ง', '#2e8a6a')),
]

# ชุด v29 (เรื่อง 517–523)
def furnset(x, y=146):
    return sofa2(x, y, '#c8945a', 64) + f'<path d="M{x+42} {y}v-40" stroke="#5a5f6a" stroke-width="2"/><path d="M{x+34} {y-40}h16l-3-10h-10z" fill="#f2d890"/>'
def quotepaper(x, y=116, a='฿12,000', b='฿18,000'):
    return f'<g transform="rotate(-4 {x} {y-14})"><g filter="{SH}"><rect x="{x-16}" y="{y-34}" width="32" height="34" fill="#fff"/></g><rect x="{x-16}" y="{y-34}" width="32" height="7" fill="#3d7ea6"/><text x="{x}" y="{y-28.6}" font-size="4.2" text-anchor="middle" fill="#fff" font-weight="900" font-family="sans-serif">ใบเสนอราคา</text><text x="{x}" y="{y-17}" font-size="5.6" text-anchor="middle" fill="#8a8f9a" font-weight="900" font-family="sans-serif">{a}</text><path d="M{x-11} {y-19}h22" stroke="#c0392b" stroke-width="1.4"/><text x="{x}" y="{y-7}" font-size="6.4" text-anchor="middle" fill="#c0392b" font-weight="900" font-family="sans-serif">{b}</text></g>'
def paperreams(x, y=146):
    return shadow(x+16, y, 26, .14) + ''.join(f'<rect x="{x+(i%2)*26}" y="{y-12-(i//2)*12}" width="24" height="12" rx="1" fill="#fff" stroke="#d8dee4"/><rect x="{x+(i%2)*26}" y="{y-8-(i//2)*12}" width="24" height="4" fill="{("#3d7ea6","#2e8a6a")[i%2]}"/>' for i in range(3)) + f'<rect x="{x+26}" y="{y-24}" width="24" height="12" rx="1" fill="none" stroke="#c0392b" stroke-dasharray="2 1.6"/><text x="{x+38}" y="{y-15}" font-size="7" text-anchor="middle" fill="#c0392b" font-weight="900" font-family="sans-serif">?</text>'
def sticks(x, y=146):
    return ''.join(f'<path d="M{x+i*10} {y}l{6-i*3} -40" stroke="#8a5a32" stroke-width="3" stroke-linecap="round"/>' for i in range(3))
def stage_road(x, y=146):
    return stage(x-50, 100) + f'<rect x="{x-50}" y="{y+2}" width="100" height="4" fill="#4a4a52"/>' + cone(x-60) + cone(x+60)
def droopwire(x0, x1, y=74):
    return f'<path d="M{x0} 146v-{146-y}M{x1} 146v-{146-y}" stroke="#8a6a4a" stroke-width="3"/><path d="M{x0} {y}q{(x1-x0)*.3:.0f} 30 {(x1-x0)*.45:.0f} 50M{x1} {y}q-{(x1-x0)*.3:.0f} 30 -{(x1-x0)*.45:.0f} 50" stroke="#2a2a32" stroke-width="1.4" fill="none"/>'
def dirtmound(x, y=146):
    return f'<path d="M{x-34} {y}q16-30 34-30t34 30z" fill="#a0683a"/><path d="M{x-20} {y-12}q6-4 12 0M{x+6} {y-18}q6-3 10 2" stroke="#7a4a2a" fill="none"/>'
def seafoodtank(x, y=146):
    return shadow(x, y, 26, .14) + f'<g filter="{SH}"><rect x="{x-26}" y="{y-40}" width="52" height="34" rx="2" fill="#bfe8f8" opacity=".85"/></g><rect x="{x-26}" y="{y-40}" width="52" height="34" rx="2" fill="none" stroke="#8ab0c8" stroke-width="2"/><rect x="{x-28}" y="{y-6}" width="56" height="6" fill="#5a6a7a"/>' + ''.join(f'<path d="M{x-16+i*14} {y-20}q5-4 10 0q-5 4-10 0zM{x-16+i*14} {y-20}l-4-3v6z" fill="#f2833a"/>' for i in range(3))
def fireworks(x, y):
    return ''.join(f'<path d="M{x} {y}l{dx} {dy}" stroke="{c}" stroke-width="1.6" stroke-linecap="round"/>' for dx, dy, c in ((0, -12, '#f2c832'), (9, -8, '#e85a8a'), (12, 0, '#5ae0f0'), (9, 8, '#f2c832'), (0, 12, '#e85a8a'), (-9, 8, '#5ae0f0'), (-12, 0, '#f2c832'), (-9, -8, '#e85a8a')))
def ricecurry(x0, w=80):
    return counter(x0, w, '#f6e2c8', '#c8602a') + ''.join(f'<rect x="{x0+8+i*22}" y="106" width="18" height="10" rx="2" fill="#c8ccd4"/><ellipse cx="{x0+17+i*22}" cy="106" rx="9" ry="2.6" fill="{c}"/>' for i, c in enumerate(['#e8833a', '#7ab86a', '#c0392b']))
def lockeddoor(x, y=146):
    return door204(x, y, 'ห้องเก็บของ', False) + padlock(x+10, y-30)
def impoundlot(x, y=146):
    return f'<rect x="{x-60}" y="{y-30}" width="120" height="3" fill="#8a8f9a"/>' + ''.join(f'<path d="M{x-60+i*24} {y}v-32" stroke="#8a8f9a" stroke-width="2"/>' for i in range(6)) + pickup(x, y)
def boltcutter(x, y=116):
    return f'<path d="M{x-16} {y-2}l14-6M{x-16} {y-8}l14 2" stroke="#c0392b" stroke-width="3.4" stroke-linecap="round"/><path d="M{x-2} {y-8}l12-2M{x-2} {y-4}l12 0" stroke="#5a5f6a" stroke-width="2.4" stroke-linecap="round"/>'
def bigcal30(x, y):
    return bigcal(x, y, 'ค่าปรับ', ('30',)).replace('28)', '30)')
def broom(x, y=146):
    return f'<path d="M{x} {y-6}l14-50" stroke="#a87a4a" stroke-width="2.4"/><path d="M{x-8} {y}l6-12h8l2 12z" fill="#e8c060"/>' + ''.join(f'<path d="M{x-6+i*3} {y}l1-10" stroke="#c8a040"/>' for i in range(5))
def leafpile(x, y=146):
    return ''.join(f'<ellipse cx="{x+dx}" cy="{y-dy}" rx="4" ry="2" fill="{c}" transform="rotate({(dx*7)%60} {x+dx} {y-dy})"/>' for dx, dy, c in ((-8, 2, '#c8a040'), (-2, 4, '#e8833a'), (4, 2, '#7ab86a'), (8, 5, '#c8a040'), (0, 7, '#e8833a')))
RECIPES[:0] = [
 ('tax-official-offers-discount', 'txoffer', (-20, 380), lambda: BG('home', 'R') + big(furnset(206), 214, 1.25) + sign2(124, 'ประเมินภาษีต่ำแลกเงิน', 'ผิดทั้งสองฝ่าย', '#c0392b')),
 ('tax-official-offers-discount', 'txovercharge', (-20, 380), lambda: BG('shop', 'L') + big(counter(100, 64, '#f2e2c8', '#8a5a32', y=122) + receipt(116, 86) + cashstack(150, 122, 'เกิน'), 132, 1.1) + sign2(226, 'เจ้าหน้าที่เก็บเกิน', 'จำคุก 5–20 ปี', '#c0392b')),
 ('tax-official-offers-discount', 'txdelay', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 64) + folders(118, 116) + folders(118, 108) + hourglass(154), 132, 1.15) + sign2(226, 'ดองเรื่องโดยมิชอบ', 'จำคุก 1–10 ปี', '#c0392b')),
 ('selling-to-government-officer-fraud', 'gvinflate', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(218, 146, 70) + quotepaper(218, 118), 218, 1.0) + sign2(124, 'เขียนราคาเกินแบ่งเงิน', 'รัฐเสียหาย ผิด', '#c0392b')),
 ('selling-to-government-officer-fraud', 'gvshort', (-20, 380), lambda: BG('office', 'L') + big(paperreams(110), 132, 1.5) + sign2(226, 'ส่งไม่ครบแต่เซ็นรับ', 'จำคุก 5–20 ปี', '#c0392b')),
 ('selling-to-government-officer-fraud', 'gvinterest', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 70) + nameplate(116, 116, 'จัดซื้อ') + doc2(140, 80, 'สัญญา', '#c0392b'), 132, 1.15) + sign2(226, 'มีส่วนได้เสีย', 'จำคุก 1–10 ปี', '#c0392b')),
 ('threaten-official-auction-court', 'thcoerce', (-20, 380), lambda: BG('outdoor', 'R') + big(govbuilding(176, 146, 74) + sticks(258), 220, 0.9) + sign2(124, 'ขู่ให้ถอนคำสั่ง', 'จำคุกไม่เกิน 4 ปี', '#c0392b')),
 ('threaten-official-auction-court', 'thauction', (-20, 380), lambda: BG('court', 'L') + big(podium(116) + chairs3(150, 146, ('#3d6a9a', '#3d6a9a', '#3d6a9a')), 134, 1.05) + sign2(226, 'กันคนประมูล', 'ผิดกฎหมาย', '#c0392b')),
 ('threaten-official-auction-court', 'thcourt', (-20, 380), lambda: BG('court', 'L') + big(judgebench(98, 146, 80), 136, 1.0) + sign2(226, 'ดูหมิ่นศาล', 'จำคุก 1–7 ปี', '#c0392b')),
 ('grand-opening-public-danger', 'opgun', (-20, 380), lambda: BG('menu:ซีฟู้ด', 'R') + fireworks(250, 62) + big(seafoodtank(214), 214, 1.2) + sign2(124, 'ยิงปืนฉลองในชุมชน', 'ผิดกฎหมาย', '#c0392b')),
 ('grand-opening-public-danger', 'oproad', (-20, 380), lambda: BG('outdoor', 'L') + big(droopwire(100, 176, 80) + cone(116) + cone(160), 138, 1.0) + sign2(226, 'เวทีขวางถนน / สายขาด', 'ผิดกฎหมาย', '#c0392b')),
 ('grand-opening-public-danger', 'opflood', (-20, 380), lambda: BG('outdoor', 'L') + big(dirtmound(110) + woodhouse(166, 146, 40) + watermark(144, 188, 128), 136, 1.0) + sign2(226, 'ถมดินจนน้ำท่วม', 'จำคุกไม่เกิน 5 ปี', '#c0392b')),
 ('staff-harm-child-trust-embezzle', 'htinjury', (-20, 380), lambda: BG('kitchen', 'R') + big(ricecurry(186, 76), 224, 1.06) + sign2(124, 'ทำร้ายจนสาหัส', 'จำคุก 6 เดือน–10 ปี', '#c0392b')),
 ('staff-harm-child-trust-embezzle', 'htchild', (-20, 380), lambda: BG('home', 'L') + big(lockeddoor(132), 132, 1.0) + sign2(226, 'ทารุณเด็กที่พึ่งเรา', 'ผิดกฎหมาย', '#c0392b')),
 ('staff-harm-child-trust-embezzle', 'htbroker', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 64) + cashenvelope(120, 108) + doc2(146, 80, 'มัดจำ', '#e07f1f'), 132, 1.15) + sign2(226, 'นายหน้าเบียดบังเงิน', 'จำคุกไม่เกิน 5 ปี', '#c0392b')),
 ('seized-items-confiscation-return', 'cfcar', (-20, 380), lambda: BG('gov', 'R') + big(impoundlot(214), 214, 1.0) + sign2(124, 'ของคนอื่นที่ไม่รู้เห็น', 'ศาลไม่ริบ', '#2e8a6a')),
 ('seized-items-confiscation-return', 'cftool', (-20, 380), lambda: BG('warehouse', 'L') + big(teaktable(132, 146, 64) + boltcutter(122) + cashenvelope(150, 108), 132, 1.15) + sign2(226, 'เงินสินบน', 'ต้องริบ', '#c0392b')),
 ('seized-items-confiscation-return', 'cfdeliver', (-20, 380), lambda: BG('court', 'L') + big(daydial(132, '1', 'ปี', 146, '#7a5ab0'), 132, 1.45) + sign2(226, 'ขอคืนของกลาง', 'ยื่นภายใน 1 ปี', '#7a5ab0')),
 ('fine-unpaid-detention-community', 'fnlate', (-20, 380), lambda: BG('shop', 'R') + big(counter(186, 72, '#f2e2c8', '#8a5a32') + bigcal(198, 80, 'ค่าปรับ', ('30',)), 222, 1.0) + sign2(124, 'ไม่จ่ายใน 30 วัน', 'ยึดทรัพย์ / กักขัง', '#c0392b')),
 ('fine-unpaid-detention-community', 'fndays', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 64) + calc(118, 116) + label(150, 104, '500 = 1 วัน', bg='#fff', fg='#3d7ea6', fs=5.6), 132, 1.15) + sign2(226, '500 บาท = 1 วัน', 'กักขังไม่เกิน 1 ปี', '#3d7ea6')),
 ('fine-unpaid-detention-community', 'fnservice', (-20, 380), lambda: BG('outdoor', 'L') + big(broom(124) + leafpile(150) + bench(176), 144, 1.0) + sign2(226, 'ไม่มีเงินจ่าย', 'ขอทำงานบริการสังคม', '#2e8a6a')),
]

# ชุด v30 (เรื่อง 510–516)
def burstpipe(x0, x1, y=148):
    return f'<rect x="{x0}" y="{y-6}" width="{x1-x0}" height="8" rx="4" fill="#8a9aa8"/><path d="M{(x0+x1)/2-4:.0f} {y-6}l4-6 4 6" fill="#6a7a88"/>' + ''.join(f'<path d="M{(x0+x1)/2:.0f} {y-10}q{dx} -14 {dx*2} -4" stroke="#7ab8e0" stroke-width="2.4" fill="none"/>' for dx in (-8, -3, 3, 8)) + f'<ellipse cx="{(x0+x1)/2:.0f}" cy="{y+2}" rx="30" ry="3" fill="#7ab8e0" opacity=".5"/>'
def crowdedvan(x, y=146):
    return van(x, y, '#f2f0ea') + ''.join(f'<circle cx="{x-34+i*10}" cy="{y-42}" r="3.6" fill="#e8b896"/>' for i in range(5)) + f'<path d="M{x+16} {y-48}l8 4v20l-8 2" fill="#e8eef6" stroke="#8a8f9a"/>'
def fishpond_phone(x, y=146):
    return pond(x, y, 100)
def treasurejar(x, y=146):
    return pit(x, y)
def officeruniform(x, y=146):
    return f'<path d="M{x} {y}v-30" stroke="#8a8f9a" stroke-width="2"/><path d="M{x-10} {y-30}h20" stroke="#8a8f9a" stroke-width="2"/><g filter="{SH}"><path d="M{x-12} {y-30}l-4 26h32l-4-26q-6 4-12 4t-12-4z" fill="#8a7a5a"/></g><circle cx="{x-4}" cy="{y-20}" r="1.2" fill="#e8c04a"/><circle cx="{x-4}" cy="{y-14}" r="1.2" fill="#e8c04a"/><rect x="{x+3}" y="{y-24}" width="7" height="4" fill="#c0392b"/>'
def sealedcrates(x, y=146):
    return sealedbox(x, y, 36, 26) + sealedbox(x+40, y, 30, 22)
def brokenseal(x, y=146):
    return box(x, y, 40, 28, '#d8b080', '#c8a070') + f'<path d="M{x+4} {y-24}l12 10M{x+36} {y-24}l-10 8" stroke="#c0392b" stroke-width="3"/><path d="M{x+16} {y-14}l4 2M{x+26} {y-16}l-3 3" stroke="#c0392b" stroke-width="3"/>' + f'<g transform="rotate(20 {x+20} {y-30})"><rect x="{x+10}" y="{y-34}" width="20" height="8" rx="1" fill="#fff"/><path d="M{x+18} {y-34}l2 8" stroke="#c0392b" stroke-width="1.6"/></g>'
def cctvscreen_del(x, y=116):
    return laptop(x, y, w=44, scr='#3d5a7a') + f'<rect x="{x-12}" y="{y-26}" width="24" height="7" rx="1" fill="#c0392b"/><text x="{x}" y="{y-21}" font-size="4.4" text-anchor="middle" fill="#fff" font-weight="900" font-family="sans-serif">ลบไฟล์?</text>'
def steelbars(x, y=146):
    return shadow(x+20, y, 30, .14) + ''.join(f'<path d="M{x} {y-4-i*4}h50" stroke="#7a8a9a" stroke-width="3" stroke-linecap="round"/>' for i in range(6))
def evidenceroom(x, y=146):
    return filecabinet(x) + box(x+24, y, 30, 20, '#c8b090') + f'<rect x="{x+30}" y="{y-14}" width="18" height="6" fill="#fff"/><text x="{x+39}" y="{y-9.6}" font-size="4" text-anchor="middle" fill="#c0392b" font-weight="900" font-family="sans-serif">ของกลาง</text>'
RECIPES[:0] = [
 ('shop-renovation-public-danger', 'rnbuild', (-20, 380), lambda: BG('outdoor', 'R') + big(mezzanine(214) + scaffold(186, 146, 30, 60), 214, 1.0) + sign2(124, 'ต่อเติมไม่ตามหลักวิชา', 'จำคุกไม่เกิน 5 ปี', '#c0392b')),
 ('shop-renovation-public-danger', 'rnutility', (-20, 380), lambda: BG('outdoor', 'L') + big(burstpipe(92, 184) + cone(112) + cone(168), 138, 1.0) + sign2(226, 'ท่อน้ำ / ไฟชุมชนเสีย', 'ผิดอาญา', '#c0392b')),
 ('shop-renovation-public-danger', 'rnvan', (-20, 380), lambda: BG('outdoor', 'L') + big(crowdedvan(132), 132, 1.0) + sign2(226, 'รถรับจ้างคนแน่น', 'จำคุกไม่เกิน 1 ปี', '#c0392b')),
 ('shop-quarrel-rumor-treasure', 'qrknife', (-20, 380), lambda: BG('outdoor', 'R') + big(stall(214, 146, '#c0392b') + vegcrates(180, 146).replace('crate', 'crate'), 214, 1.0) + sign2(124, 'ชักอาวุธตอนวิวาท', 'ผิดกฎหมาย', '#c0392b')),
 ('shop-quarrel-rumor-treasure', 'qrrumor', (-20, 380), lambda: BG('outdoor', 'L') + big(pond(126, 146, 70) + phonepost(160, 78, 'ข่าวลือ!'), 136, 1.0) + sign2(226, 'ปล่อยข่าวเท็จ', 'ให้คนตื่นตกใจ = ผิด', '#c0392b')),
 ('shop-quarrel-rumor-treasure', 'qrgold', (-20, 380), lambda: BG('home', 'L') + big(pit(124) + shovel(156), 130, 1.35) + sign2(226, 'เจอของฝังแล้วเก็บเอง', 'ผิดกฎหมาย', '#c0392b')),
 ('inspector-bribe-fake-official', 'brfake', (-20, 380), lambda: BG('outdoor', 'R') + big(teaktable(218, 146, 66) + idcard(206, 107, -6) + label(234, 110, 'ปลอม!', bg='#c0392b', fg='#fff', fs=6), 218, 1.2) + sign2(124, 'แต่งชุดปลอมเป็น จนท.', 'ผิดกฎหมาย', '#c0392b')),
 ('inspector-bribe-fake-official', 'brreal', (-20, 380), lambda: BG('kitchen', 'L') + big(stove(124) + teaktable(170, 146, 30) + idcard(170, 107, -3), 140, 1.05) + sign2(226, 'เจ้าพนักงานเรียกเงิน', 'จำคุก 5–20 ปี', '#c0392b')),
 ('inspector-bribe-fake-official', 'broffer', (-20, 380), lambda: BG('gov', 'L') + big(counter(100, 64, '#e8eef6', '#2e4a7a', y=122) + cashenvelope(126, 112), 132, 1.1) + sign2(226, 'ผู้ให้สินบน', 'ก็ผิดด้วย', '#c0392b')),
 ('shop-seal-seized-goods-official', 'sefight', (-20, 380), lambda: BG('cosmetic', 'R') + big(sealedcrates(184), 220, 1.1) + sign2(124, 'ด่า / ขัดขวาง จนท.', 'ผิดทั้งคู่', '#c0392b')),
 ('shop-seal-seized-goods-official', 'sebreak', (-20, 380), lambda: BG('warehouse', 'L') + big(brokenseal(112), 132, 1.2) + sign2(226, 'แกะตราที่ยึด', 'จำคุกไม่เกิน 2 ปี', '#c0392b')),
 ('shop-seal-seized-goods-official', 'selie', (-20, 380), lambda: BG('gov', 'L') + big(counter(100, 64, '#d8e4f0', '#2e4a7a', y=122) + doc2(118, 86, 'แจ้งของหาย', '#c0392b') + shield(152, 122, '#2e4a7a'), 132, 1.1) + sign2(226, 'แจ้งเท็จต่อ จนท.', 'ผิดกฎหมาย', '#c0392b')),
 ('false-police-report-shop', 'frstaff', (-20, 380), lambda: BG('parts', 'R') + big(counter(186, 72, '#3a4a5a', '#2a3440') + cashdrawer_open(222, 118), 222, 1.06) + sign2(124, 'แจ้งความเท็จ', 'จำคุกไม่เกิน 2 ปี', '#c0392b')),
 ('false-police-report-shop', 'frinsure', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 64) + doc2(114, 80, 'ใบเคลม', '#3d7ea6') + doc2(146, 80, 'แจ้งความ', '#c0392b'), 132, 1.15) + sign2(226, 'สร้างเรื่องงัดร้าน', 'จำคุก + ปรับ', '#c0392b')),
 ('false-police-report-shop', 'frsue', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 60) + folders(124, 116) + doc2(146, 80, 'ถอนฟ้อง', '#2e8a6a'), 132, 1.15) + sign2(226, 'ถอนฟ้องเท็จเร็ว', 'ลดโทษได้', '#2e8a6a')),
 ('summons-ignore-false-testimony', 'smsummons', (-20, 380), lambda: BG('parts', 'R') + big(teaktable(218, 146, 70) + govenvelope(206) + wrench(240, 108, 70), 218, 1.08) + sign2(124, 'ไม่ไปตามหมายเรียก', 'ผิดกฎหมาย', '#c0392b')),
 ('summons-ignore-false-testimony', 'smperjury', (-20, 380), lambda: BG('court', 'L') + big(witnessbox(132), 132, 1.25) + sign2(226, 'เบิกความเท็จ', 'จำคุกไม่เกิน 5 ปี', '#c0392b')),
 ('summons-ignore-false-testimony', 'smfake', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 64) + laptop(132, 116, w=48, scr='#3d5a7a'), 132, 1.2) + sign2(226, 'ตัดต่อหลักฐาน', 'ผิดกฎหมาย', '#c0392b')),
 ('hide-evidence-seized-assets', 'hdhelp', (-20, 380), lambda: BG('shop', 'R') + cctv(248, 66) + big(teaktable(226, 146, 64) + cctvscreen_del(226), 226, 1.08) + sign2(124, 'ลบหลักฐานช่วยคนอื่น', 'จำคุกไม่เกิน 5 ปี', '#c0392b')),
 ('hide-evidence-seized-assets', 'hdseize', (-20, 380), lambda: BG('office', 'L') + big(crate(100, 146, w=40, h=26) + crate(108, 120, w=30, h=22) + handtruck(168), 134, 1.15) + sign2(226, 'ยักย้ายของจะถูกยึด', 'จำคุกไม่เกิน 3 ปี', '#c0392b')),
 ('hide-evidence-seized-assets', 'hdcourt', (-20, 380), lambda: BG('court', 'L') + big(evidenceroom(116), 134, 1.1) + sign2(226, 'ของที่ส่งศาล', 'ห้ามทำหาย', '#c0392b')),
]

# ชุด v31 (เรื่อง 503–509)
def juicebar(x0, w=84):
    return counter(x0, w, '#fff4c8', '#e85a8a') + ''.join(f'<path d="M{x0+12+i*20} 112l-2-18h14l-2 18z" fill="{c}"/><path d="M{x0+18+i*20} 94l3-8" stroke="#3a3a42" stroke-width="1.4"/>' for i, c in enumerate(['#f2c832', '#f27a8a', '#7ab86a'])) + f'<rect x="{x0+w-18}" y="88" width="12" height="24" rx="2" fill="#c8ccd4"/><path d="M{x0+w-16} 88v-6h8v6" fill="#e8eef2"/>'
def curry_pot(x, y=116):
    return f'<g filter="{SH}"><path d="M{x-16} {y}v-16q0-3 3-3h26q3 0 3 3v16z" fill="#8a8f9a"/></g><ellipse cx="{x}" cy="{y-19}" rx="15" ry="3" fill="#c0603a"/>' + steam(x, y-24) + f'<path d="M{x+18} {y-24}l6-10h6l-2 10z" fill="#5ab05a"/><path d="M{x+20} {y-24}q4 4 2 8" stroke="#5ab05a" stroke-width="1.4" fill="none"/>'
def firstaid(x, y=116):
    return f'<g filter="{SH}"><rect x="{x-14}" y="{y-14}" width="28" height="14" rx="2" fill="#fff"/></g><rect x="{x-16}" y="{y-16}" width="32" height="4" rx="1.5" fill="#d9363e"/><path d="M{x-3} {y-11}h6v3h3v6h-3v3h-6v-3h-3v-6h3z" fill="#d9363e"/>'
def openedenv(x, y=116):
    return f'<g transform="rotate(-6 {x} {y-10})"><g filter="{SH}"><rect x="{x-18}" y="{y-18}" width="36" height="18" rx="1.5" fill="#f6efdc"/></g><path d="M{x-18} {y-18}l18 -12 18 12" fill="#ece2c8" stroke="#d8ccb0"/><rect x="{x-10}" y="{y-26}" width="20" height="14" fill="#fff"/><text x="{x}" y="{y-16}" font-size="4.4" text-anchor="middle" fill="#c0392b" font-weight="900" font-family="sans-serif">ลับ</text></g>'
def recipebook(x, y=116):
    return f'<g filter="{SH}"><path d="M{x-20} {y}v-14q10-4 20 0q10-4 20 0v14q-10-4-20 0q-10-4-20 0z" fill="#fff6dc"/></g><path d="M{x} {y-14}v14" stroke="#c8a070"/><text x="{x-10}" y="{y-6}" font-size="4.6" text-anchor="middle" fill="#c0392b" font-weight="900" font-family="sans-serif">สูตร</text>' + padlock(x+12, y-4)
def sidewalk_boxes(x, y=146):
    return sidewalk(x-50, x+60) + box(x-30, y, 28, 20, '#d8b080') + box(x-26, y-20, 22, 16, '#e0bc8c') + crate(x+4, y, w=32, h=18) + ''.join(fruit(x+10+i*7, y-20, '#e8833a', 4) for i in range(3))
def dirtywater(x, y=150):
    return f'<ellipse cx="{x}" cy="{y}" rx="40" ry="6" fill="#6a7a5a" opacity=".85"/><path d="M{x-30} {y-3}q6-4 12 0" stroke="#a8b890" stroke-width="1.4" fill="none"/>' + ''.join(f'<path d="M{x-24+i*14} {y-1}q3-3 6 0q-3 3-6 0z" fill="#c8ccd4"/>' for i in range(4)) + pail(x+52, y-4, '#5a8aa8')
def notice_door(x, y=146):
    return door204(x, y, 'ร้าน', False) + f'<g transform="rotate(-3 {x} {y-40})"><g filter="{SH}"><rect x="{x-12}" y="{y-52}" width="24" height="20" fill="#fff"/></g><rect x="{x-12}" y="{y-52}" width="24" height="5" fill="#e07f1f"/><text x="{x}" y="{y-38}" font-size="4" text-anchor="middle" fill="#2a2a32" font-weight="900" font-family="sans-serif">เทศกิจ</text></g>'
def horsecart(x, y=146):
    return (shadow(x, y, 34, .15) + f'<g filter="{SH}"><path d="M{x-40} {y-20}q-2-12 10-14h14l6-12h6l-2 10q8 2 8 12v6z" fill="#a87a4a"/></g><path d="M{x-36} {y-12}l-2 12M{x-28} {y-12}l-1 12M{x-6} {y-12}l1 12M{x+2} {y-12}l2 12" stroke="#8a5a32" stroke-width="2.4"/>'
            f'<path d="M{x-6} {y-30}l6-14 4 2-4 12" fill="#a87a4a"/><path d="M{x+4} {y-22}h18" stroke="#6a4426" stroke-width="2"/><rect x="{x+20}" y="{y-34}" width="24" height="18" rx="2" fill="#c0392b"/><circle cx="{x+30}" cy="{y-8}" r="8" fill="none" stroke="#5a3a24" stroke-width="2.4"/><path d="M{x+30} {y-16}v16M{x+22} {y-8}h16" stroke="#5a3a24"/>')
def goat(x, y=146):
    return shadow(x, y, 12, .14) + f'<ellipse cx="{x}" cy="{y-14}" rx="12" ry="7" fill="#f6f2ec"/><path d="M{x-8} {y-8}v8M{x-3} {y-8}v8M{x+4} {y-8}v8M{x+9} {y-8}v8" stroke="#5a5a5a" stroke-width="1.6"/><path d="M{x+10} {y-18}l6-4 4 2-2 6-6 0z" fill="#f6f2ec"/><path d="M{x+16} {y-22}l2-4M{x+18} {y-21}l3-3" stroke="#8a7a6a"/><circle cx="{x+17}" cy="{y-17}" r=".8" fill="#2a2a32"/>'
def vegbed(x0, w=80, y=146):
    return f'<rect x="{x0}" y="{y-8}" width="{w}" height="8" rx="2" fill="#8a5a32"/>' + ''.join(f'<path d="M{x0+6+i*12} {y-8}q-5-8 0-12q5 4 0 12z" fill="#5ab05a"/><path d="M{x0+6+i*12} {y-8}q4-6 8-6" stroke="#4a9a4a" fill="none"/>' for i in range(int(w/12)))
def doglead(x, y=146):
    return dog(x, y+6, '#6a4a32', 1.0)
def usedscooters(x, y=146):
    return scooter_r(x, y) + V.scooter(x+46, y, '#c0392b').replace("'+k+'", K) + label(x+20, y-50, 'ผ่อนได้', bg='#fff', fg='#c0392b', fs=5.6)
def creditcard(x, y=116, c='#3d7ea6'):
    return f'<g transform="rotate(-8 {x} {y-6})"><g filter="{SH}"><rect x="{x-12}" y="{y-14}" width="24" height="15" rx="2" fill="{c}"/></g><rect x="{x-9}" y="{y-10}" width="6" height="4" rx="1" fill="#e8c04a"/><path d="M{x-9} {y-3}h16" stroke="#fff" stroke-width="1" opacity=".7"/></g>'
def edc(x, y=116):
    return f'<g filter="{SH}"><rect x="{x-10}" y="{y-24}" width="20" height="24" rx="3" fill="#3a3a48"/></g><rect x="{x-7}" y="{y-21}" width="14" height="7" rx="1" fill="#bfe8c8"/>' + ''.join(f'<rect x="{x-7+(i%3)*5}" y="{y-12+(i//3)*4}" width="4" height="3" rx=".6" fill="#8a8f9a"/>' for i in range(6)) + f'<rect x="{x-12}" y="{y-26}" width="8" height="5" rx="1" fill="#e85a3a" opacity=".9"/>'
RECIPES[:0] = [
 ('food-adulteration-shop-crime', 'fdcolor', (-20, 380), lambda: BG('shop', 'R') + big(juicebar(184, 80), 222, 1.06) + sign2(124, 'ปลอมปนแล้วขาย', 'ผิดอาญา', '#c0392b')),
 ('food-adulteration-shop-crime', 'fdpoison', (-20, 380), lambda: BG('outdoor', 'L') + big(teaktable(132, 146, 64) + curry_pot(126), 132, 1.15) + sign2(226, 'เจือของมีพิษ', 'จำคุก 6 เดือน–10 ปี', '#c0392b')),
 ('food-adulteration-shop-crime', 'fdchoke', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 64) + firstaid(124) + cup(152, 116), 132, 1.15) + sign2(226, 'เห็นคนอันตราย', 'ช่วยได้ต้องช่วย', '#2e8a6a')),
 ('shop-secret-letter-leak', 'scletter', (-20, 380), lambda: BG('office', 'R') + big(teaktable(218, 146, 70) + openedenv(218), 218, 1.15) + openedenv(236, 146) + sign2(124, 'เปิดซองของคนอื่น', 'ผิดอาญา', '#c0392b')),
 ('shop-secret-letter-leak', 'scauditor', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 64) + ledger(112, 98) + lockedfile(150), 132, 1.15) + sign2(226, 'ผู้สอบบัญชีเปิดความลับ', 'ผิดกฎหมาย', '#c0392b')),
 ('shop-secret-letter-leak', 'screcipe', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(132, 146, 64) + recipebook(128) + saucebottles(160, 116), 132, 1.1) + sign2(226, 'สูตรลับของร้าน', 'ห้ามเอาไปใช้', '#c0392b')),
 ('shopfront-sidewalk-petty', 'sfsidewalk', (-20, 380), lambda: BG('shop', 'R') + big(sidewalk_boxes(214), 214, 1.1) + sign2(124, 'วางของเกะกะทางเท้า', 'ปรับไม่เกิน 5,000', '#e07f1f')),
 ('shopfront-sidewalk-petty', 'sfdirty', (-20, 380), lambda: BG('outdoor', 'L') + big(dirtywater(112) + crate(150, 146, w=30, h=18), 132, 1.15) + sign2(226, 'น้ำเสียเปรอะคน', 'ผิดลหุโทษ', '#c0392b')),
 ('shopfront-sidewalk-petty', 'sforder', (-20, 380), lambda: BG('shop', 'L') + big(notice_door(132), 132, 1.0) + sign2(226, 'คำสั่งเจ้าพนักงาน', 'ต้องทำตาม', '#e07f1f')),
 ('shop-animals-petty-crime', 'anfierce', (-20, 380), lambda: BG('outdoor', 'R') + big(dog(214, 152, '#6a4a32', 1.4) + plant(256, 146, .8), 220, 1.0) + sign2(124, 'ปล่อยสัตว์ดุเดินลำพัง', 'ผิดลหุโทษ', '#c0392b')),
 ('shop-animals-petty-crime', 'anwork', (-20, 380), lambda: BG('outdoor', 'L') + big(horsecart(120), 124, 1.0) + sign2(226, 'ใช้สัตว์แก่ทำงานเกิน', 'ผิดกฎหมาย', '#c0392b')),
 ('shop-animals-petty-crime', 'anfarm', (-20, 380), lambda: BG('outdoor', 'L') + big(vegbed(96, 70) + goat(140) + goat(170), 136, 1.1) + sign2(226, 'ต้อนสัตว์เข้าแปลงคนอื่น', 'โทษหนักกว่าปล่อย', '#c0392b')),
 ('shop-credit-hidden-fees-usury', 'usfake', (-20, 380), lambda: BG('parts', 'R') + big(usedscooters(190), 214, 1.0) + sign2(124, 'เขียนยอดกู้เท็จ', 'ปิดดอกเบี้ย = ผิด', '#c0392b')),
 ('shop-credit-hidden-fees-usury', 'usbenefit', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 64) + doc2(112, 80, 'ค่าธรรมเนียม', '#e07f1f') + cashstack(150, 116, 'แฝง'), 132, 1.15) + sign2(226, 'เรียกประโยชน์อื่น', 'ผิดเหมือนกัน', '#c0392b')),
 ('shop-credit-hidden-fees-usury', 'usbuyer', (-20, 380), lambda: BG('outdoor', 'L') + big(woodhouse(128, 146, 66) + streetlamp(172), 140, 1.0) + sign2(226, 'รู้ที่มาแล้วยังทวง', 'โทษเท่ากัน', '#c0392b')),
 ('card-skimming-at-shop', 'skdevice', (-20, 380), lambda: BG('cosmetic', 'R') + big(counter(186, 72, '#fde2ec', '#b85a8a') + edc(222, 118), 222, 1.08) + sign2(124, 'มีเครื่องก๊อปบัตร', 'จำคุก 1–5 ปี', '#c0392b')),
 ('card-skimming-at-shop', 'skother', (-20, 380), lambda: BG('shop', 'L') + big(counter(100, 64, '#e8f4ec', '#2e8a6a', y=122) + register(120, 112) + creditcard(154, 120), 132, 1.1) + sign2(226, 'ใช้บัตรคนอื่น', 'จำคุกไม่เกิน 5 ปี', '#c0392b')),
 ('card-skimming-at-shop', 'skheavier', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 64) + creditcard(120, 116, '#c8902a') + calc(152, 116), 132, 1.2) + sign2(226, 'บัตรเครดิต', 'โทษหนักขึ้นกึ่งหนึ่ง', '#c0392b')),
 ('shop-false-docs-crime', 'fdforge', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(222, 146, 64) + landtitle(206, 84) + magnifier(246, 110, 6, 80), 222, 1.15) + sign2(124, 'ปลอมโฉนด / ตั๋วเงิน', 'จำคุก 1–10 ปี', '#c0392b')),
 ('shop-false-docs-crime', 'fdregister', (-20, 380), lambda: BG('gov', 'L') + big(counter(100, 64, '#e8eef6', '#2e4a7a', y=122) + doc2(116, 86, 'จดทะเบียน', '#c0392b') + stamp(152, 120), 132, 1.1) + sign2(226, 'ให้ จนท. จดเท็จ', 'จำคุกไม่เกิน 3 ปี', '#c0392b')),
 ('shop-false-docs-crime', 'fdaudit', (-20, 380), lambda: BG('office', 'L') + big(counter(100, 64, '#e8e0cc', '#2e6a4a', y=122) + doc2(116, 86, 'งบการเงิน', '#c0392b') + stamp(152, 120), 132, 1.1) + sign2(226, 'รับรองเท็จ + เอาไปใช้', 'ผิดทั้งคู่', '#c0392b')),
]

# ชุด v32 (เรื่อง 496–502)
def stairs_up(x, y=146):
    return shadow(x, y, 26, .14) + ''.join(f'<rect x="{x-30+i*10}" y="{y-8-i*9}" width="{60-i*10}" height="9" fill="{("#c8945a","#b8844a")[i%2]}"/>' for i in range(6)) + f'<path d="M{x-30} {y-8}l50-54" stroke="#6a4426" stroke-width="2.4"/>'
def karaoke(x, y=146):
    return tvstand(x, y) + mic(x+34, y) + ''.join(f'<path d="M{x-30+i*12} {y-60}q2-6 4 0" stroke="#f27ab8" stroke-width="1.4" fill="none"/>' for i in range(5))
def ovenshop(x, y=146):
    return oven(x, y) + oven(x+40, y)
def bumper(x, y=146):
    return usedcar(x-24, y, '#f2c832') + van(x+52, y, '#f2f0ea').replace('#3d7ea6', '#e85a8a')
def envelopes3(x, y=116):
    return ''.join(f'<g transform="rotate({(-6,2,8)[i]} {x-18+i*18} {y-8})"><g filter="{SH}"><rect x="{x-28+i*18}" y="{y-16}" width="20" height="13" rx="1" fill="#fffaf0"/></g><path d="M{x-28+i*18} {y-16}l10 7 10-7" fill="none" stroke="#e6dccb"/></g>' for i in range(3))
def branchfront(x, y=146):
    return shopclosed(x, y, 84).replace('fill="#e8d0a8"', 'fill="#e2d6f2"') + label(x+42, y-82, 'สาขาเชียงใหม่', bg='#7a5ab0', fg='#fff', fs=5.4)
def phonesrack(x0, w=84):
    return showcase_phones(x0, w)
def rentalcase(x, y=146):
    return shadow(x, y, 20, .14) + f'<g filter="{SH}"><rect x="{x-20}" y="{y-60}" width="40" height="60" rx="2" fill="#8ab0a8"/></g><rect x="{x-16}" y="{y-56}" width="32" height="34" fill="#dff0ec" opacity=".8"/>' + ''.join(f'<rect x="{x-12+i*9}" y="{y-48}" width="6" height="{12+i*3}" rx="1" fill="{c}"/>' for i, c in enumerate(['#e85a8a', '#3d7ea6', '#f2c832'])) + label(x, y-66, 'ให้เช่า', bg='#fff', fg='#2e8a6a', fs=5.4)
def ac_unit(x, y):
    return f'<g filter="{SH}"><rect x="{x-24}" y="{y}" width="48" height="16" rx="3" fill="#f6f6f2"/></g><path d="M{x-20} {y+12}h40" stroke="#c8d0d8"/><circle cx="{x+18}" cy="{y+5}" r="1.4" fill="#5ae08a"/><path d="M{x-12} {y+18}q2 4 0 8M{x} {y+18}q2 4 0 8M{x+12} {y+18}q2 4 0 8" stroke="#bfe8f8" fill="none"/>'
def clothes_shop_dust(x, y=146):
    return shirtrack(x, y, ('#f6c8d8', '#e8eef6', '#f6efe2')) + ''.join(f'<circle cx="{x-20+i*10}" cy="{y-70+(i%2)*4}" r="1" fill="#c8bfae" opacity=".7"/>' for i in range(5))
def powerstrip_chain(x, y=146):
    return ''.join(f'<rect x="{x+i*26}" y="{y-6}" width="22" height="6" rx="2" fill="#f6f6f2" stroke="#c8ccd4" stroke-width=".6"/><path d="M{x+22+i*26} {y-3}q2 0 4 0" stroke="#5a5f6a" stroke-width="1.4"/>' for i in range(3)) + f'<path d="M{x+30} {y-10}q4-8 8 0q4-10 8 0" stroke="#e8833a" stroke-width="2.4" fill="none"/>' + f'<path d="M{x+34} {y-16}q4-12 10-6" fill="#f2a03a" opacity=".8"/>'
def warehouse_fire(x, y=146):
    return burnt(x, y, 70, 62) + flames(x+20, y-60) + flames(x+48, y-56)
def smokemarket(x, y=146):
    return stall(x, y, '#8a8f9a') + ''.join(f'<circle cx="{x-20+i*14}" cy="{y-80-(i%2)*8}" r="{8+(i%3)*2}" fill="#8a8f9a" opacity=".35"/>' for i in range(4))
RECIPES[:0] = [
 ('relative-lives-above-shop', 'rlleave', (-20, 380), lambda: BG('home', 'R') + big(stairs_up(214) + box(250, 146, 26, 18), 220, 1.0) + sign2(124, 'สิทธิอาศัยหมดแล้ว', 'ต้องคืนห้อง', '#3a7a4a')),
 ('relative-lives-above-shop', 'rlmisuse', (-20, 380), lambda: BG('home', 'L') + big(karaoke(120), 132, 1.1) + sign2(226, 'ใช้ห้องผิดทาง', 'เจ้าของคัดค้านได้', '#c0392b')),
 ('relative-lives-above-shop', 'rldeadline', (-20, 380), lambda: BG('office', 'L') + big(daydial(132, '1', 'ปี', 146, '#3a7a4a'), 132, 1.45) + sign2(226, 'คดีสิทธิเก็บกิน', 'ฟ้องภายใน 1 ปี', '#3a7a4a')),
 ('shop-company-who-signs', 'coagent', (-20, 380), lambda: BG('bakery', 'R') + big(teaktable(218, 146, 70) + nameplate(204, 116, 'กรรมการ') + doc2(226, 80, 'สัญญา', '#3d7ea6'), 218, 1.06) + sign2(124, 'บริษัททำสัญญา', 'ผ่านผู้แทน', '#3d7ea6')),
 ('shop-company-who-signs', 'coconflict', (-20, 380), lambda: BG('shop', 'L') + big(ovenshop(108), 130, 1.05) + sign2(226, 'ขัดประโยชน์ตัวเอง', 'ทำแทนบริษัทไม่ได้', '#c0392b')),
 ('shop-company-who-signs', 'codamage', (-20, 380), lambda: BG('outdoor', 'L') + big(bumper(120), 136, 0.95) + sign2(226, 'ทำตามหน้าที่', 'บริษัทรับผิด', '#e07f1f')),
 ('debtor-domicile-where-send', 'dmmove', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(218, 146, 70) + envelopes3(218), 218, 1.15) + sign2(124, 'มีหลายบ้าน', 'ส่งที่ไหนก็ได้', '#3d7ea6')),
 ('debtor-domicile-where-send', 'dmchoose', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 64) + doc2(114, 80, 'ที่อยู่ส่งหนังสือ', '#3d7ea6') + stamp(150, 116), 132, 1.15) + sign2(226, 'ตกลงที่อยู่ไว้', '= ภูมิลำเนาเฉพาะการ', '#3d7ea6')),
 ('debtor-domicile-where-send', 'dmbranch', (-20, 380), lambda: BG('outdoor', 'L') + big(branchfront(94), 136, 1.0) + sign2(226, 'สั่งของที่สาขา', 'ส่งหนังสือที่สาขาได้', '#7a5ab0')),
 ('customer-incapacitated-contract', 'icorder', (-20, 380), lambda: BG('shop', 'R') + big(phonesrack(182, 84), 224, 1.06) + sign2(124, 'คนไร้ความสามารถซื้อ', '= โมฆียะ', '#e07f1f')),
 ('customer-incapacitated-contract', 'icepisode', (-20, 380), lambda: BG('shop', 'L') + big(counter(100, 64, '#f6efd8', '#7a5ab0', y=122) + receipt(120, 86) + label(150, 112, '?', bg='#fff', fg='#7a5ab0', fs=9), 132, 1.1) + sign2(226, 'ยังไม่มีคำสั่งศาล', 'ดูว่าร้านรู้หรือไม่', '#7a5ab0')),
 ('customer-incapacitated-contract', 'icguard', (-20, 380), lambda: BG('shop', 'L') + big(rentalcase(128), 128, 1.1) + sign2(226, 'ค้ำ / กู้ / เช่านาน', 'ต้องขอผู้พิทักษ์', '#2e8a6a')),
 ('sell-shop-what-goes-along', 'sgtree', (-20, 380), lambda: BG('outdoor', 'R') + big(mangotree(206) + fence(232, 290), 220, 1.0) + sign2(124, 'ไม้ยืนต้น', 'ติดไปกับที่ดิน', '#3a7a4a')),
 ('sell-shop-what-goes-along', 'sgfixture', (-20, 380), lambda: BG('menu:คาเฟ่', 'L') + ac_unit(132, 68) + big(teaktable(132, 146, 60) + espresso(132, 116), 132, 1.1) + sign2(226, 'ติดไว้ชั่วคราว', 'ไม่ใช่ส่วนควบ', '#3d7ea6')),
 ('sell-shop-what-goes-along', 'sgfruit', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 64) + landtitle(110, 88) + cashstack(156, 116, 'ค่าเช่า'), 132, 1.15) + sign2(226, 'ค่าเช่า', '= ดอกผลนิตินัย', '#c8902a')),
 ('owner-gone-agent-property', 'ogsell', (-20, 380), lambda: BG('home', 'R') + big(clothes_shop_dust(220).replace('#f6c8d8', '#e85a8a').replace('#e8eef6', '#3d7ea6').replace('#f6efe2', '#f2c832'), 220, 1.1) + sign2(124, 'ทำเกินอำนาจ', 'ต้องขออนุญาตศาล', '#c0392b')),
 ('owner-gone-agent-property', 'ogspecial', (-20, 380), lambda: BG('home', 'L') + big(stairs_up(128) + box(164, 146, 26, 18) + crack(150, 80), 132, 1.0) + sign2(226, 'ตัวแทนทำเสียหาย', 'ขอศาลถอดได้', '#c0392b')),
 ('owner-gone-agent-property', 'ogcourt', (-20, 380), lambda: BG('outdoor', 'L') + big(courtfront(98, 146, 70), 134, 1.0) + sign2(226, 'ศาลสั่งได้', 'ให้ประกัน · แถลง · ถอด', '#2e4a7a')),
 ('shop-fire-criminal-risk', 'frarson', (-20, 380), lambda: BG('outdoor', 'R') + big(warehouse_fire(178), 214, 1.0) + sign2(124, 'วางเพลิงโกดัง', 'โทษหนัก', '#c0392b')),
 ('shop-fire-criminal-risk', 'frcareless', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 70) + powerstrip_chain(104, 116), 132, 1.2) + sign2(226, 'ประมาทจนไฟไหม้', 'ติดคุกได้', '#c0392b')),
 ('shop-fire-criminal-risk', 'frassist', (-20, 380), lambda: BG('outdoor', 'L') + big(smokemarket(126) + pail(170), 138, 1.0) + sign2(226, 'จนท. เรียกแล้วไม่ช่วย', 'ผิดลหุโทษ', '#c0392b')),
]

# ชุด v33 (เรื่อง 489–495)
def dishonor_bill(x, y=116):
    return doc2(x, y-36, 'ตั๋วแลกเงิน', '#c0392b') + label(x+10, y-12, 'ปฏิเสธจ่าย', bg='#c0392b', fg='#fff', fs=5.4, rot=-8)
def leanboard(x, y=146):
    return f'<g transform="rotate(-9 {x} {y})">' + billboard(x, y) + '</g>' + crack(x+6, y-30) + f'<path d="M{x-40} {y-70}l-8-10M{x-46} {y-62}l-12-4" stroke="#c0392b" stroke-width="2" stroke-linecap="round"/>'
def firebreak(x, y=146):
    return burnt(x, y, 60, 56) + flames(x+12, y-56) + f'<rect x="{x+40}" y="{y-14}" width="34" height="14" rx="2" fill="#e8c8a0"/><rect x="{x+46}" y="{y-24}" width="22" height="10" rx="2" fill="#d8b890"/>'
def stormscooter(x, y=146):
    return scooterdown(x, y) + ''.join(f'<path d="M{x-40+i*12} {y-92+(i%3)*6}l-4 10" stroke="#6aa6d6" stroke-width="1.6" stroke-linecap="round"/>' for i in range(8))
def kidapron(x, y=146):
    return counter(x-34, 68, '#f6efd8', '#e8833a', y=122) + cashdrawer(x+6, 116) + label(x-14, 104, 'เด็กช่วยขาย', bg='#fff6dc', fg='#e07f1f', fs=5.4)
def wornhouse(x, y=146):
    return holewall(x, y, 88) + leakstain(x+18, 70)
RECIPES[:0] = [
 ('bill-dishonor-notice-content', 'bdrefuse', (-20, 380), lambda: BG('office', 'R') + big(teaktable(222, 146, 70) + dishonor_bill(222, 120), 222, 1.0) + sign2(124, 'ปฏิเสธในตั๋วแล้ว', 'ไม่ต้องคัดค้าน', '#3d7ea6')),
 ('bill-dishonor-notice-content', 'bdletter', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + envelopes3(132) + label(132, 84, '7 รายการ', bg='#7a5ab0', fg='#fff', fs=6.4), 132, 1.15) + sign2(226, 'คำบอกกล่าว', 'ต้องมี 7 รายการ', '#7a5ab0')),
 ('bill-dishonor-notice-content', 'bdprotest', (-20, 380), lambda: BG('gov', 'L') + big(copier2(126), 128, 1.1) + sign2(226, 'คำคัดค้าน', 'คัดสำเนาตั๋วทั้งใบ', '#e07f1f')),
 ('partnership-register-details', 'ptchoose', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(218, 146, 70) + doc2(218, 80, 'จดทะเบียนห้าง', '#2e8a6a') + stamp(240, 116), 218, 1.12) + sign2(124, 'ห้างจำกัด', 'ต้องจดทะเบียน', '#2e8a6a')),
 ('partnership-register-details', 'ptform', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(118, 80, 'ทุนหุ้นส่วน', '#3d7ea6') + cashstack(150, 116, '3 คน'), 132, 1.12) + sign2(226, 'กรอกเงินที่ลง', 'ของแต่ละคน', '#3d7ea6')),
 ('partnership-register-details', 'ptabroad', (-20, 380), lambda: BG('home', 'L') + big(luggage_trolley(128), 128, 1.1) + sign2(226, 'อยู่ต่างประเทศ', 'นับจากวันข่าวถึง', '#7a5ab0')),
 ('partner-careless-term-ends', 'ptneglect', (-20, 380), lambda: BG('kitchen', 'R') + big(brokencabinet(218) + brokenplates(186, 150), 214, 1.0) + sign2(124, 'สะเพร่าทำเสียหาย', 'ต้องชดใช้ห้าง', '#c0392b')),
 ('partner-careless-term-ends', 'ptterm', (-20, 380), lambda: BG('shop', 'L') + big(daydial(130, '31', 'ธ.ค.', 146, '#e07f1f'), 130, 1.35) + sign2(226, 'ครบกำหนดยังค้าต่อ', '= ห้างไม่มีกำหนด', '#e07f1f')),
 ('partner-careless-term-ends', 'ptbankrupt', (-20, 380), lambda: BG('office', 'L') + big(auctionsign(128), 128, 1.1) + sign2(226, 'หุ้นส่วนล้มละลาย', 'ห้างต้องเลิก', '#5a5f6a')),
 ('neighbor-building-danger-shop', 'nbcrack', (-20, 380), lambda: BG('outdoor', 'R') + big(leanboard(226), 226, 0.8) + sign2(124, 'ป้ายจะพังใส่ร้าน', 'เรียกให้แก้ได้', '#c0392b')),
 ('neighbor-building-danger-shop', 'nbjoint', (-20, 380), lambda: BG('shop', 'L') + big(cafe_vandal(128, 146, 90), 128, 1.0) + sign2(226, 'หลายคนทำพัง', 'รับผิดร่วมกัน', '#7a5ab0')),
 ('neighbor-building-danger-shop', 'nbfire', (-20, 380), lambda: BG('outdoor', 'L') + big(firebreak(104), 124, 1.0) + sign2(226, 'กันไฟลามส่วนรวม', 'ไม่ต้องชดใช้', '#2e8a6a')),
 ('taken-goods-damaged-interest', 'tkstorm', (-20, 380), lambda: BG('outdoor', 'R') + big(stormscooter(216), 216, 1.05) + sign2(124, 'เอาไปโดยไม่มีสิทธิ์', 'พังเองก็ต้องจ่าย', '#c0392b')),
 ('taken-goods-damaged-interest', 'tkinterest', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + calc(116, 104) + coins(148, 116), 132, 1.15) + sign2(226, 'ราคา + ดอกเบี้ย', 'นับจากวันประเมิน', '#3d7ea6')),
 ('taken-goods-damaged-interest', 'tkoverpay', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + moneybag(132, 116, 'เต็ม'), 132, 1.15) + sign2(226, 'ได้ไปโดยทุจริต', 'ใช้คืนเต็มราคา', '#e07f1f')),
 ('run-shop-for-absent-owner', 'rufee', (-20, 380), lambda: BG('gov', 'R') + big(cashier_window(172, 96), 220, 1.0) + sign2(124, 'จ่ายแทนตาม กม.', 'ทำแทนได้', '#2e8a6a')),
 ('run-shop-for-absent-owner', 'ruminor', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + cashdrawer(124, 116) + label(150, 108, 'เด็กช่วยขาย', bg='#fff6dc', fg='#e07f1f', fs=5.4), 132, 1.15) + sign2(226, 'เด็กช่วยดูร้าน', 'รับผิดแค่บางส่วน', '#7a5ab0')),
 ('run-shop-for-absent-owner', 'ruwrong', (-20, 380), lambda: BG('outdoor', 'L') + big(twoshops(124), 126, 0.95) + sign2(226, 'ช่วยผิดร้าน', 'ผูกพันคนที่ตั้งใจ', '#e07f1f')),
 ('sell-back-shophouse-terms', 'sbnosell', (-20, 380), lambda: BG('outdoor', 'R') + big(shopclosed(216, 146, 86) + label(216, 60, 'ห้ามขายต่อ', bg='#3d7ea6', fg='#fff', fs=6), 216, 1.0) + sign2(124, 'ตกลงห้ามขายต่อ', 'ทำได้', '#3d7ea6')),
 ('sell-back-shophouse-terms', 'sbworn', (-20, 380), lambda: BG('home', 'L') + big(wornhouse(128), 128, 1.0) + sign2(226, 'โทรมเพราะผู้ซื้อ', 'ต้องชดใช้', '#c0392b')),
 ('sell-back-shophouse-terms', 'sbeasement', (-20, 380), lambda: BG('outdoor', 'L') + big(sidewalk(60, 200, 150) + shopclosed(120, 146, 70), 124, 0.95) + sign2(226, 'ทางเดินตาม กม.', 'ผู้ขายไม่ผิด', '#2e8a6a')),
]

# ชุด v34 (เรื่อง 482–488)
RECIPES[:0] = [
 ('dorm-duty-fines-award-perks', 'awshield', (-20, 380), lambda: BG('home', 'L') + big(bunkbed(128), 128, 1.05) + sign2(226, 'หอไม่ทำประกันภัย', 'ปรับ ≤ 3 แสน', '#c0392b')),
 ('dorm-duty-fines-award-perks', 'awlate', (-20, 380), lambda: BG('office', 'R') + big(teaktable(218, 146, 70) + doc2(232, 80, 'ทะเบียนผู้พัก', '#c0392b') + nameplate(204, 116, 'กรรมการ'), 218, 1.08) + sign2(124, 'นิติบุคคลผิด', 'กรรมการรับโทษด้วย', '#c0392b')),
 ('dorm-duty-fines-award-perks', 'awstage', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + trophy(118, 116) + doc2(150, 80, 'ลดหย่อนภาษี', '#2e8a6a'), 132, 1.12) + sign2(226, 'ได้เกียรติคุณ', 'ลดหย่อนภาษีได้', '#2e8a6a')),
 ('dorm-license-revoke-steps', 'rvtoilet', (-20, 380), lambda: BG('home', 'L') + big(door204(118, 146, 'ห้องน้ำ', False) + wetfloor(156), 128, 1.0) + sign2(226, 'ไม่ได้มาตรฐาน', 'แจ้งให้แก้ก่อน', '#e07f1f')),
 ('dorm-license-revoke-steps', 'rvdeadline', (-20, 380), lambda: BG('office', 'R') + big(daydial(218, '60', 'วัน', 146, '#c0392b'), 218, 1.35) + sign2(124, 'ไม่แก้ตามสั่ง', 'โอนกิจการใน 60 วัน', '#c0392b')),
 ('dorm-license-revoke-steps', 'rvrefund', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + moneyjar(132, 116, 'เงินประกัน'), 132, 1.15) + sign2(226, 'ก่อนเพิกถอน', 'คืนเงินผู้พัก', '#2e8a6a')),
 ('dorm-license-manager-penalties', 'pnbuy', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + govenvelope(122, 116) + stamp(152, 116), 132, 1.15) + sign2(226, 'ไม่มีใบอนุญาต', 'ปรับทุกวันที่ฝ่าฝืน', '#c0392b')),
 ('dorm-license-manager-penalties', 'pnroof', (-20, 380), lambda: BG('outdoor', 'R') + big(scaffold(214, 146, 72, 72) + hardhat(256), 218, 1.0) + sign2(124, 'ต่อเติมไม่ขออนุญาต', 'จำคุก ≤ 3 เดือน', '#c0392b')),
 ('dorm-license-manager-penalties', 'pndesk', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(146, 80, 'ใบอนุญาต', '#3d7ea6') + nameplate(118, 116, 'ผู้จัดการ'), 132, 1.12) + sign2(226, 'ผู้จัดการหอพัก', 'ต้องมีใบอนุญาต', '#3d7ea6')),
 ('mortgaged-building-renovate', 'mrnotice', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(218, 146, 70) + govenvelope(208, 116) + label(238, 108, '60 วัน', bg='#3d7ea6', fg='#fff', fs=6.4), 218, 1.12) + sign2(124, 'ธนาคารบังคับจำนอง', 'ต้องบอกก่อน 60 วัน', '#3d7ea6')),
 ('mortgaged-building-renovate', 'mrrenovate', (-20, 380), lambda: BG('home', 'L') + big(ladder(116, 146, 66) + pail(150, 146, '#e8833a'), 130, 1.05) + sign2(226, 'รีโนเวทราคางอก', 'เรียกได้เท่าที่งอก', '#2e8a6a')),
 ('mortgaged-building-renovate', 'mrlost', (-20, 380), lambda: BG('outdoor', 'L') + big(lockeddoor(126), 126, 1.0) + sign2(226, 'ตึกหลุดมือ', 'ไม่ย้อนหลัง', '#5a5f6a')),
 ('dorm-inspector-visit-unlicensed', 'ipnight', (-20, 380), lambda: BG('outdoor', 'L') + big(officeruniform(128), 128, 1.0) + sign2(226, 'เข้าตรวจได้', 'ตะวันขึ้น – ตก', '#e07f1f')),
 ('dorm-inspector-visit-unlicensed', 'ipdoor', (-20, 380), lambda: BG('home', 'R') + big(lockeddoor(218), 218, 1.0) + sign2(124, 'ขัดขวางเจ้าหน้าที่', 'จำคุก ≤ 3 เดือน', '#c0392b')),
 ('dorm-inspector-visit-unlicensed', 'ipcard', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(132, 80, 'บัตรเจ้าหน้าที่', '#3d7ea6'), 132, 1.15) + sign2(226, 'ขอดูบัตรก่อน', 'ไม่มีบัตร ไม่ต้องให้เข้า', '#3d7ea6')),
 ('dorm-money-fines-settle', 'fnwallet', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + wallet(116, 116) + cashstack(150, 116, '≤1 ด.'), 132, 1.15) + sign2(226, 'ประกัน ≤ 1 เดือน', 'ล่วงหน้า ≤ 3 เดือน', '#3d7ea6')),
 ('dorm-money-fines-settle', 'fnmale', (-20, 380), lambda: BG('home', 'R') + big(door204(218, 146, 'หอหญิง', False), 218, 1.0) + sign2(124, 'หอหญิงรับผู้ชาย', 'จำคุก ≤ 6 เดือน', '#c0392b')),
 ('dorm-money-fines-settle', 'fnoffice', (-20, 380), lambda: BG('gov', 'L') + big(cashier_window(84, 96), 132, 1.0) + sign2(226, 'จ่ายค่าปรับใน 15 วัน', 'คดีเลิก', '#2e8a6a')),
 ('pledged-shares-third-party', 'pgnote', (-20, 380), lambda: BG('office', 'R') + big(teaktable(218, 146, 70) + chequebook(210, 116) + stamp(242, 116), 218, 1.15) + sign2(124, 'ตั๋วเพื่อเขาสั่ง', 'สลักหลังจำนำ', '#3d7ea6')),
 ('pledged-shares-third-party', 'pgshare', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + sharecerts(120, 116) + doc2(150, 80, 'สมุดผู้ถือหุ้น', '#7a5ab0'), 132, 1.12) + sign2(226, 'หุ้นระบุชื่อ', 'จดในสมุดบริษัท', '#7a5ab0')),
 ('pledged-shares-third-party', 'pgdue', (-20, 380), lambda: BG('shop', 'L') + big(safe(128), 128, 1.05) + sign2(226, 'ครบก่อนหนี้', 'ของเป็นประกันแทน', '#e07f1f')),
]

# ชุด v35 (เรื่อง 475–481)
RECIPES[:0] = [
 ('bankrupt-debtor-duties-meeting', 'bdmeet', (-20, 380), lambda: BG('gov', 'L') + big(emptychairs(96, 3), 126, 1.0) + sign2(226, 'ประชุมเจ้าหนี้', 'ลูกหนี้ต้องมาตอบ', '#3d7ea6')),
 ('bankrupt-debtor-duties-meeting', 'bdgate', (-20, 380), lambda: BG('outdoor', 'R') + big(irongate(218) + luggage_trolley(256), 222, 0.95) + sign2(124, 'หนีไม่มาศาล', 'ออกหมายจับได้', '#c0392b')),
 ('bankrupt-debtor-duties-meeting', 'bdacct', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + bigregister(122, 116) + label(152, 108, '6 เดือน', bg='#2e8a6a', fg='#fff', fs=6), 132, 1.12) + sign2(226, 'บัญชีรับ–จ่าย', 'ส่งทุก 6 เดือน', '#2e8a6a')),
 ('discharged-debtor-revoke-new-debt', 'rvland', (-20, 380), lambda: BG('outdoor', 'L') + big(grassplot(76, 96) + woodsign(126, 146, 'ขายทอดตลาด'), 126, 1.0) + sign2(226, 'ปลดแล้ว', 'ยังต้องช่วยขายทรัพย์', '#e07f1f')),
 ('discharged-debtor-revoke-new-debt', 'rvbook', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(218, 146, 70) + bigregister(206, 116) + govenvelope(238, 116), 218, 1.12) + sign2(124, 'ไม่ส่งบัญชี', 'แจ้งเจ้าพนักงาน', '#c0392b')),
 ('discharged-debtor-revoke-new-debt', 'rvnews', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + newspaper(132, 116, 'หนี้ใหม่'), 132, 1.12) + sign2(226, 'หนี้หลังปลด', 'ยื่นขอรับชำระได้', '#2e8a6a')),
 ('bankrupt-discharge-creditor-view', 'bcnotice', (-20, 380), lambda: BG('office', 'L') + big(daydial(130, '14', 'วัน', 146, '#3d7ea6'), 130, 1.35) + sign2(226, 'แจ้งเจ้าหนี้', 'ล่วงหน้า 14 วัน', '#3d7ea6')),
 ('bankrupt-discharge-creditor-view', 'bchearing', (-20, 380), lambda: BG('court', 'R') + big(teaktable(218, 146, 70) + piechart(218, 72, 50, 40) + gavel(240, 116), 218, 1.0) + sign2(124, 'จ่ายไม่ถึง 50%', 'ศาลปลดไม่ได้', '#c0392b')),
 ('bankrupt-discharge-creditor-view', 'bcfree', (-20, 380), lambda: BG('outdoor', 'L') + big(courtfront(126, 146, 96), 126, 0.95) + sign2(226, 'ปลดแล้ว', 'อาจมีเงื่อนไข', '#7a5ab0')),
 ('dorm-manager-license-shop', 'dmlaundry', (-20, 380), lambda: BG('home', 'L') + big(washers(106, 2), 128, 1.0) + sign2(226, 'ผู้จัดการหอ', 'อายุ 30 ปีขึ้นไป', '#3d7ea6')),
 ('dorm-manager-license-shop', 'dmtravel', (-20, 380), lambda: BG('home', 'R') + big(luggage_trolley(218), 218, 1.1) + sign2(124, 'ไม่อยู่ ตั้งคนแทน', 'แจ้งใน 15 วัน', '#e07f1f')),
 ('dorm-manager-license-shop', 'dmframe', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(132, 80, 'ใบอนุญาต 2 ปี', '#2e8a6a') + hourglass(156, 116), 132, 1.12) + sign2(226, 'ใบอนุญาต 2 ปี', 'ยื่นต่อก่อนหมด', '#2e8a6a')),
 ('dorm-rules-sign-insurance', 'drlobby', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(132, 146, 66) + doc2(132, 80, 'กรมธรรม์', '#3d7ea6') + shield(156, 112), 132, 1.12) + sign2(226, 'ต้องมี', 'ประกันภัยผู้พัก', '#3d7ea6')),
 ('dorm-rules-sign-insurance', 'drsign', (-20, 380), lambda: BG('outdoor', 'R') + big(woodsign(218, 146, 'หอพักสุขใจ'), 218, 1.1) + sign2(124, 'ป้ายชื่อ', 'ต้องขึ้นต้น "หอพัก"', '#e07f1f')),
 ('dorm-rules-sign-insurance', 'drstaff', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(124, 80, 'ประวัติพนักงาน', '#7a5ab0') + stamp(154, 116, '#2e8a6a'), 132, 1.12) + sign2(226, 'ตรวจประวัติ', 'ก่อนจ้างงาน', '#7a5ab0')),
 ('dorm-register-duties-7days', 'rgfire', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + firstaid(132, 116), 132, 1.15) + sign2(226, 'ดูแลความปลอดภัย', 'เจ้าของ + ผู้จัดการ', '#c0392b')),
 ('dorm-register-duties-7days', 'rgdesk', (-20, 380), lambda: BG('office', 'R') + big(teaktable(218, 146, 70) + bigregister(208, 116) + label(240, 108, '7 วัน', bg='#c0392b', fg='#fff', fs=6.4), 218, 1.12) + sign2(124, 'ส่งทะเบียนผู้พัก', 'ภายใน 7 วัน', '#c0392b')),
 ('dorm-register-duties-7days', 'rghall', (-20, 380), lambda: BG('condo', 'L') + big(door204(126, 146, '305', True), 126, 1.0) + sign2(226, 'คนนอกเข้าห้อง', 'ต้องได้รับอนุญาต', '#7a5ab0')),
 ('dorm-renovate-rename-close', 'dcroof', (-20, 380), lambda: BG('outdoor', 'L') + big(scaffold(124, 146, 72, 72), 124, 1.0) + sign2(226, 'จะต่อเติม', 'ขอนายทะเบียนก่อน', '#3d7ea6')),
 ('dorm-renovate-rename-close', 'dcmove', (-20, 380), lambda: BG('home', 'R') + big(daydial(218, '90', 'วัน', 146, '#c0392b'), 218, 1.35) + sign2(124, 'จะเลิกหอพัก', 'แจ้งผู้พัก 90 วัน', '#c0392b')),
 ('dorm-renovate-rename-close', 'dcheir', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + familytree(132, 80), 132, 1.0) + sign2(226, 'ทายาทรับช่วง', 'ยื่นใน 180 วัน', '#2e8a6a')),
]

# ชุด v36 (เรื่อง 468–474) · สลับองค์ประกอบ: ของวางพื้นชิ้นใหญ่/ฉากนอกอาคาร ลดโต๊ะ+เอกสาร
RECIPES[:0] = [
 ('partnership-debtor-bankrupt-partner', 'bpliq', (-20, 380), lambda: BG('shop', 'L') + big(emptyrack(124), 124, 1.1) + sign2(226, 'ทุนหมด หนี้ท่วม', 'ผู้ชำระบัญชีขอได้', '#e07f1f')),
 ('partnership-debtor-bankrupt-partner', 'bppartner', (-20, 380), lambda: BG('outdoor', 'R') + big(shopclosed(218, 146, 86) + label(218, 60, 'หจก.', bg='#7a5ab0', fg='#fff', fs=6.4), 218, 1.0) + sign2(124, 'ตามหุ้นส่วนได้เลย', 'ไม่ต้องฟ้องใหม่', '#7a5ab0')),
 ('partnership-debtor-bankrupt-partner', 'bpmeeting', (-20, 380), lambda: BG('gov', 'L') + big(roundtable2(126) + emptychairs(150, 1), 128, 1.0) + sign2(226, 'มติประนอมไม่ผ่าน', 'พิพากษาล้มละลาย', '#c0392b')),
 ('bankrupt-debtor-fleeing-interim', 'brairport', (-20, 380), lambda: BG('office', 'L') + planewin(78, 62, 96, 46) + big(luggage_trolley(126), 126, 1.1) + sign2(226, 'ลูกหนี้จะหนี', 'ขอศาลฝ่ายเดียวได้', '#c0392b')),
 ('bankrupt-debtor-fleeing-interim', 'brwarehouse', (-20, 380), lambda: BG('warehouse', 'R') + big(forklift(204) + pallets(246, 146, 1), 216, 1.15) + sign2(124, 'เข้าค้นโกดัง', 'ตะวันขึ้น – ตก', '#e07f1f')),
 ('bankrupt-debtor-fleeing-interim', 'brcourt', (-20, 380), lambda: BG('outdoor', 'L') + big(courtfront(126, 146, 96), 126, 0.95) + sign2(226, 'คดีมีมูล', 'พิทักษ์ทรัพย์ชั่วคราว', '#3d7ea6')),
 ('debtor-died-estate-bankrupt', 'bemart', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + photoframe_bw(132, 80) + candles(156, 116), 132, 1.1) + sign2(226, 'ลูกหนี้เสียชีวิต', 'ฟ้องได้ภายใน 1 ปี', '#5a5f6a')),
 ('debtor-died-estate-bankrupt', 'beheir', (-20, 380), lambda: BG('court', 'R') + big(teaktable(218, 146, 70) + familytree(212, 78) + gavel(244, 116), 218, 1.05) + sign2(124, 'อ้างไม่ใช่ทายาท', 'ศาลไต่สวนก่อน', '#7a5ab0')),
 ('debtor-died-estate-bankrupt', 'beoffice', (-20, 380), lambda: BG('home', 'L') + big(safe(116) + moneybag(156, 146, 'เหลือ'), 130, 1.0) + sign2(226, 'ใช้หนี้แล้วเหลือ', 'คืนทายาท', '#2e8a6a')),
 ('shop-files-bankruptcy-deposit', 'bfcounter', (-20, 380), lambda: BG('gov', 'L') + big(cashier_window(84, 96), 132, 1.0) + sign2(226, 'ฟ้องล้มละลาย', 'วางเงิน 5,000 บาท', '#3d7ea6')),
 ('shop-files-bankruptcy-deposit', 'bfcrowd', (-20, 380), lambda: BG('outdoor', 'R') + big(teaktable(218, 146, 70) + doc2(204, 80, 'คดีที่ 1', '#2e8a6a') + doc2(234, 80, 'คดีที่ 2', '#c0392b'), 218, 1.05) + sign2(124, 'หลายร้านฟ้องซ้ำ', 'คดีเด็ดขาดไปก่อน', '#e07f1f')),
 ('shop-files-bankruptcy-deposit', 'bfcourt', (-20, 380), lambda: BG('office', 'L') + big(daydial(130, '7', 'วัน', 146, '#7a5ab0'), 130, 1.35) + sign2(226, 'ส่งหมายนัด', 'ก่อนนั่งพิจารณา 7 วัน', '#7a5ab0')),
 ('contract-farming-dispute-mediation', 'fmcoffee', (-20, 380), lambda: BG('outdoor', 'L') + big(coffeeseedlings(120, 146, 5), 124, 1.0) + sign2(226, 'มีปัญหาสัญญา', 'ไกล่เกลี่ยก่อนฟ้อง', '#2e8a6a')),
 ('contract-farming-dispute-mediation', 'fmprovince', (-20, 380), lambda: BG('gov', 'R') + big(thaimap(222, 84), 222, 0.9) + sign2(124, 'ไร่หลายจังหวัด', 'ยื่นที่พื้นที่ส่วนใหญ่', '#3d7ea6')),
 ('contract-farming-dispute-mediation', 'fmoffice', (-20, 380), lambda: BG('outdoor', 'L') + big(vegcrates(124), 124, 1.05) + sign2(226, 'ไกล่เกลี่ย', 'เสร็จใน 20 วัน', '#e07f1f')),
 ('bankrupt-court-appeal-limits', 'bkcourt', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + lawbooks(122, 116) + label(154, 108, '5 กรณี', bg='#b8902a', fg='#fff', fs=6.4), 132, 1.12) + sign2(226, 'อุทธรณ์ได้', 'เฉพาะ 5 กรณี', '#b8902a')),
 ('bankrupt-court-appeal-limits', 'bkdesk', (-20, 380), lambda: BG('office', 'R') + big(daydial(218, '15', 'วัน', 146, '#c0392b'), 218, 1.35) + sign2(124, 'ศาลไม่รับอุทธรณ์', 'ขออนุญาตใน 15 วัน', '#c0392b')),
 ('bankrupt-court-appeal-limits', 'bksupreme', (-20, 380), lambda: BG('outdoor', 'L') + big(govbuilding(124, 146, 100), 124, 0.95) + sign2(226, 'คดีอาญา', 'ใช้ ป.วิ.อาญา', '#5a5f6a')),
 ('bankrupt-court-evidence-keep', 'bvoffice', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + doc2(124, 80, 'คำร้องสืบพยาน', '#3d7ea6') + hourglass(156, 116), 132, 1.12) + sign2(226, 'กลัวหลักฐานหาย', 'ขอสืบพยานไว้ก่อน', '#3d7ea6')),
 ('bankrupt-court-evidence-keep', 'bkvan', (-20, 380), lambda: BG('outdoor', 'R') + big(sealedcrates(214), 214, 1.0) + sign2(124, 'กรณีฉุกเฉิน', 'ยึดเอกสารไว้ก่อน', '#c0392b')),
 ('bankrupt-court-evidence-keep', 'bkpost', (-20, 380), lambda: BG('outdoor', 'L') + big(postbox(124), 124, 1.15) + sign2(226, 'ส่งหมาย', 'ไปรษณีย์ลงทะเบียนได้', '#e07f1f')),
]

# ชุด v37 (เรื่อง 461–467)
def passportdesk(x, y=116):
    return f'<g filter="{SH}"><rect x="{x-12}" y="{y-20}" width="24" height="20" rx="2" fill="#7a1e2e"/></g><circle cx="{x}" cy="{y-11}" r="4.4" fill="none" stroke="#e8c04a" stroke-width="1.2"/><path d="M{x-6} {y-4}h12" stroke="#e8c04a" stroke-width="1"/>'
RECIPES[:0] = [
 ('contract-farming-shop-buyer-rules', 'fbmango', (-20, 380), lambda: BG('outdoor', 'L') + big(mangotree(122, 146, 0), 122, 1.0) + sign2(226, 'สัญญาขาดรายละเอียด', 'เกษตรกรเลือกได้', '#2e8a6a')),
 ('contract-farming-shop-buyer-rules', 'fbsplit', (-20, 380), lambda: BG('office', 'R') + big(teaktable(218, 146, 70) + twoforms(218, 116), 218, 1.12) + sign2(124, 'แบ่งสัญญาเลี่ยง กม.', 'ทำไม่ได้', '#c0392b')),
 ('contract-farming-shop-buyer-rules', 'fboffice', (-20, 380), lambda: BG('shop', 'L') + big(fertbags(124), 124, 1.3) + sign2(226, 'ปุ๋ยที่ร้านกำหนด', 'มีปัญหา ร้านรับผิด', '#e07f1f')),
 ('condo-company-turns-foreign-nominee', 'cnfashion', (-20, 380), lambda: BG('shop', 'L') + big(mannequin(110) + mannequin(146), 128, 1.0) + sign2(226, 'บริษัทกลายเป็นต่างด้าว', 'แจ้งใน 60 วัน', '#3d7ea6')),
 ('condo-company-turns-foreign-nominee', 'cnnominee', (-20, 380), lambda: BG('condo', 'R') + big(teaktable(218, 146, 70) + doc2(206, 80, 'โฉนดห้องชุด', '#c0392b') + passportdesk(240, 116), 218, 1.1) + sign2(124, 'ถือห้องแทนต่างชาติ', 'จำคุกได้', '#c0392b')),
 ('condo-company-turns-foreign-nominee', 'cnoffice', (-20, 380), lambda: BG('outdoor', 'L') + big(govbuilding(124, 146, 100), 124, 0.95) + sign2(226, 'เจ้าพนักงาน', 'แจ้งกรมที่ดิน', '#5a5f6a')),
 ('cafe-ride-architect-plan-rules', 'crfamily', (-20, 380), lambda: BG('home', 'L') + big(slide(124), 124, 1.05) + sign2(226, 'เครื่องเล่นใหญ่', 'อาจนับเป็นอาคาร', '#e07f1f')),
 ('cafe-ride-architect-plan-rules', 'crplan', (-20, 380), lambda: BG('office', 'R') + big(teaktable(218, 146, 70) + firemap2(200, 84, 40, 32) + exitsign(244, 96), 218, 1.08) + sign2(124, 'ทางหนีไฟ', 'ต้องตรวจทุกครั้ง', '#c0392b')),
 ('cafe-ride-architect-plan-rules', 'croffice', (-20, 380), lambda: BG('outdoor', 'L') + big(minitrain(124), 124, 1.0) + sign2(226, 'รัฐมนตรีสั่งแก้', 'ทำใน 120 วัน', '#7a5ab0')),
 ('neighbor-illegal-build-victim', 'nbmango', (-20, 380), lambda: BG('outdoor', 'L') + big(scaffold(110, 146, 64, 80) + crack(150, 100), 124, 1.0) + sign2(226, 'อยู่ติดกัน', 'นับเป็นผู้เสียหาย', '#c0392b')),
 ('neighbor-illegal-build-victim', 'nbsite', (-20, 380), lambda: BG('outdoor', 'R') + big(hardhat(196) + daydial(240, '30', 'วัน', 146, '#e07f1f'), 222, 1.3) + sign2(124, 'ผู้คุมงาน', 'พิสูจน์ใน 30 วัน', '#e07f1f')),
 ('neighbor-illegal-build-victim', 'nboffice', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + govenvelope(124, 116) + stamp(154, 116), 132, 1.12) + sign2(226, 'แจ้งท้องถิ่น', 'ทำเป็นหนังสือ', '#3d7ea6')),
 ('condo-unit-buy-for-shop-check', 'cbbakery', (-20, 380), lambda: BG('bakery', 'L') + big(cakestand(124), 124, 1.05) + sign2(226, 'สัญญาซื้อห้องชุด', 'ตามแบบรัฐมนตรี', '#3d7ea6')),
 ('condo-unit-buy-for-shop-check', 'cbrules', (-20, 380), lambda: BG('condo', 'R') + big(elevator(218), 218, 1.0) + sign2(124, 'อ่านข้อบังคับ', 'ก่อนเปิดร้าน', '#e07f1f')),
 ('condo-unit-buy-for-shop-check', 'cboffice', (-20, 380), lambda: BG('office', 'L') + big(condocut(124), 124, 1.0) + sign2(226, 'เช็กแผนผัง', 'และอัตราส่วนห้อง', '#2e8a6a')),
 ('condo-foreign-heir-nationality', 'chbakery', (-20, 380), lambda: BG('bakery', 'L') + big(teaktable(132, 146, 66) + croissants(132, 116), 132, 1.15) + sign2(226, 'แจ้ง 60 วัน', 'ขายภายใน 1 ปี', '#3d7ea6')),
 ('condo-foreign-heir-nationality', 'chpassport', (-20, 380), lambda: BG('home', 'R') + big(teaktable(218, 146, 70) + passportdesk(206, 116) + bigcal30(238, 76), 218, 1.1) + sign2(124, 'ไม่แจ้ง', 'ปรับรายวัน', '#c0392b')),
 ('condo-foreign-heir-nationality', 'choffice', (-20, 380), lambda: BG('gov', 'L') + big(daydial(112, '60', 'วัน', 146, '#3d7ea6') + daydial(152, '180', 'วัน', 146, '#7a5ab0'), 132, 1.0) + sign2(226, 'จดวันไว้', '60 / 180 วัน', '#7a5ab0')),
 ('condo-officer-inspect-juristic', 'cotoys', (-20, 380), lambda: BG('shop', 'L') + big(frozenacct(124), 124, 1.05) + sign2(226, 'เรียกเอกสาร', 'และอายัดบัญชีได้', '#3d7ea6')),
 ('condo-officer-inspect-juristic', 'colocked', (-20, 380), lambda: BG('condo', 'R') + big(lockeddoor(218), 218, 1.0) + sign2(124, 'ขัดขวางการตรวจ', 'จำคุกได้', '#c0392b')),
 ('condo-officer-inspect-juristic', 'cooffice', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(132, 80, 'บัตรเจ้าหน้าที่', '#2e8a6a') + shield(158, 112, '#2e8a6a'), 132, 1.1) + sign2(226, 'เจ้าหน้าที่', 'ห้ามข่มขู่', '#2e8a6a')),
]

# ชุด v38 (เรื่อง 454–460)
def landplot2(x, w=110, t='ที่ดิน'):
    return grassplot(x - w // 2, w) + stakes(x - w // 2 + 4, x + w // 2 - 4) + woodsign(x, 146, t)
def glassesrack(x, y=146):
    return showcase(x - 40, 80, y) + ''.join(f'<g transform="translate({x-30+i*20} {y-44})"><circle cx="-4" cy="0" r="3.6" fill="none" stroke="#2a2a32" stroke-width="1.4"/><circle cx="5" cy="0" r="3.6" fill="none" stroke="#2a2a32" stroke-width="1.4"/><path d="M-.4 0h1.8" stroke="#2a2a32"/></g>' for i in range(4))
RECIPES[:0] = [
 ('land-nominee-for-foreigner', 'nmspa', (-20, 380), lambda: BG('cosmetic', 'L') + big(teaktable(132, 146, 66) + spatowels(132, 116), 132, 1.15) + sign2(226, 'ถือที่ดินแทนต่างด้าว', 'มีโทษอาญา', '#c0392b')),
 ('land-nominee-for-foreigner', 'nmland', (-20, 380), lambda: BG('outdoor', 'R') + big(landplot2(218, 100, 'อธิบดีสั่งขาย'), 218, 1.0) + sign2(124, 'ที่ดินถือแทน', 'อธิบดีสั่งขายได้', '#e07f1f')),
 ('land-nominee-for-foreigner', 'nmoffice', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + moneybag(132, 116, '5 หมื่น'), 132, 1.15) + sign2(226, 'ผิดเงื่อนไข', 'ปรับ 5 หมื่น', '#c0392b')),
 ('foreign-share-company-land', 'fccoffee', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + piechart(132, 70, 52, 42), 132, 1.05) + sign2(226, 'หุ้นต่างชาติ > 49%', '= ต่างด้าว', '#e07f1f')),
 ('foreign-share-company-land', 'fcgroup', (-20, 380), lambda: BG('outdoor', 'R') + big(twoshops(214), 214, 0.95) + sign2(124, 'บริษัทลูกของต่างด้าว', 'นับเป็นต่างด้าว', '#7a5ab0')),
 ('foreign-share-company-land', 'fcoffice', (-20, 380), lambda: BG('outdoor', 'L') + big(landplot2(124, 100, 'ส่วนเกิน'), 124, 1.0) + sign2(226, 'เป็นต่างด้าวทีหลัง', 'ขายที่ส่วนเกิน', '#3d7ea6')),
 ('foreigner-land-use-change-sell', 'furamen', (-20, 380), lambda: BG('noodle', 'L') + big(teaktable(132, 146, 66) + bowls(132, 112, 2), 132, 1.15) + sign2(226, 'เลิกใช้ที่ดิน', 'แจ้งใน 30 วัน', '#3d7ea6')),
 ('foreigner-land-use-change-sell', 'fusell', (-20, 380), lambda: BG('outdoor', 'R') + big(auctionsign(218), 218, 1.05) + sign2(124, 'ต้องขายที่ดิน', 'ใน 180 วัน – 1 ปี', '#c0392b')),
 ('foreigner-land-use-change-sell', 'fuoffice', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + doc2(124, 80, 'ขอเปลี่ยนการใช้', '#2e8a6a') + stamp(154, 116, '#2e8a6a'), 132, 1.12) + sign2(226, 'จะเปลี่ยนกิจการ', 'ขอก่อนเลิกใช้', '#2e8a6a')),
 ('foreigner-land-for-shop', 'flitalian', (-20, 380), lambda: BG('menu:พิซซ่า', 'L') + big(teaktable(132, 146, 66) + pizzaoven(132, 112), 132, 1.0) + sign2(226, 'ต่างชาติซื้อที่ดิน', 'ต้องรัฐมนตรีอนุญาต', '#3d7ea6')),
 ('foreigner-land-for-shop', 'flinherit', (-20, 380), lambda: BG('court', 'R') + big(teaktable(218, 146, 70) + gavel(206, 116) + label(238, 108, '2 ปี', bg='#c0392b', fg='#fff', fs=7), 218, 1.15) + sign2(124, 'ฝ่าฝืน', 'จำคุกได้ 2 ปี', '#c0392b')),
 ('foreigner-land-for-shop', 'floffice', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'ตรวจคุณสมบัติ', '#e07f1f') + cashstack(154, 116, 'มัดจำ'), 132, 1.12) + sign2(226, 'ตรวจสิทธิ์ก่อน', 'ค่อยวางมัดจำ', '#e07f1f')),
 ('condo-committee-shop-seat', 'cmoptic', (-20, 380), lambda: BG('shop', 'L') + big(glassesrack(126), 126, 1.05) + sign2(226, 'นิติบุคคลเจ้าของห้อง', 'ส่งตัวแทน 1 คน', '#3d7ea6')),
 ('condo-committee-shop-seat', 'cmboard', (-20, 380), lambda: BG('condo', 'R') + big(roundtable2(216) + nameplate(216, 116, 'กรรมการ'), 216, 1.1) + sign2(124, 'เคยทุจริต', 'เป็นกรรมการไม่ได้', '#c0392b')),
 ('condo-committee-shop-seat', 'cmchair', (-20, 380), lambda: BG('gov', 'L') + big(daydial(130, '7', 'วัน', 146, '#7a5ab0'), 130, 1.35) + sign2(226, 'ขอเปิดประชุม', 'ประธานนัดใน 7 วัน', '#7a5ab0')),
 ('condo-manager-hire-fire', 'mhvet', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + ballotbox(132, 116), 132, 1.15) + sign2(226, 'ตั้งผู้จัดการ', 'มติ ¼ ของเสียงทั้งหมด', '#3d7ea6')),
 ('condo-manager-hire-fire', 'mhmeeting', (-20, 380), lambda: BG('condo', 'R') + big(emptychairs(200, 3), 228, 1.0) + sign2(124, 'ผู้จัดการผิดสัญญา', 'ที่ประชุมถอดได้', '#e07f1f')),
 ('condo-manager-hire-fire', 'mhoffice', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + doc2(124, 80, 'จดทะเบียนผู้จัดการ', '#c0392b') + deskclock(156, 116), 132, 1.12) + sign2(226, 'ไม่จดทะเบียน', 'ปรับได้', '#c0392b')),
 ('building-appeal-board-visit', 'abstationery', (-20, 380), lambda: BG('shop', 'L') + big(stationery(124), 124, 1.05) + sign2(226, 'ต่างจังหวัด', 'ผู้ว่าฯ เป็นประธาน', '#3d7ea6')),
 ('building-appeal-board-visit', 'abshop', (-20, 380), lambda: BG('outdoor', 'R') + big(shutter(176, 64, 84, 82, 'ไม่มาชี้แจง'), 218, 1.0) + sign2(124, 'ไม่มา ไม่ส่งเอกสาร', 'มีโทษ', '#c0392b')),
 ('building-appeal-board-visit', 'aboffice', (-20, 380), lambda: BG('outdoor', 'L') + big(shopclosed(124, 146, 84), 124, 1.0) + sign2(226, 'เข้าตรวจร้าน', 'ได้ช่วงกลางวัน', '#e07f1f')),
]

# ชุด v39 (เรื่อง 447–453)
RECIPES[:0] = [
 ('condo-shop-cost-proxy-lien', 'cplaundry', (-20, 380), lambda: BG('home', 'L') + big(washers(106, 2), 128, 1.0) + sign2(226, 'ค่าใช้จ่ายเฉพาะ', 'ห้องที่จ่ายเท่านั้นโหวต', '#3d7ea6')),
 ('condo-shop-cost-proxy-lien', 'cpmeeting', (-20, 380), lambda: BG('condo', 'R') + big(teaktable(218, 146, 70) + ballotbox(206, 116) + doc2(238, 80, 'ใบมอบฉันทะ', '#c0392b'), 218, 1.08) + sign2(124, 'มอบฉันทะ', 'ห้ามให้ผู้จัดการ', '#c0392b')),
 ('condo-shop-cost-proxy-lien', 'cpoffice', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + bigregister(122, 116) + stamp(154, 116), 132, 1.12) + sign2(226, 'ค้างค่าส่วนกลาง', 'นิติบุคคลมีบุริมสิทธิ', '#e07f1f')),
 ('cafe-screening-theater-license', 'cmcafe', (-20, 380), lambda: BG('shop', 'L') + big(cinemaseats(86, 3), 126, 1.0) + sign2(226, 'ฉายหนังเก็บเงิน', 'ต้องใบอนุญาตโรงมหรสพ', '#7a5ab0')),
 ('cafe-screening-theater-license', 'cmscreen', (-20, 380), lambda: BG('office', 'R') + big(teaktable(218, 146, 70) + crackedtv(218, 116), 218, 1.15) + sign2(124, 'ระบบความปลอดภัยเสีย', 'สั่งห้ามใช้ได้', '#c0392b')),
 ('cafe-screening-theater-license', 'cmrenew', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'ใบอนุญาตโรงมหรสพ', '#7a5ab0') + hourglass(156, 116), 132, 1.12) + sign2(226, 'ใบอนุญาต', 'ต่ออายุก่อนหมด', '#7a5ab0')),
 ('shop-land-transfer-fee-2pct', 'lfagri', (-20, 380), lambda: BG('outdoor', 'L') + big(landplot2(124, 100, 'ราคาประเมิน'), 124, 1.0) + sign2(226, 'ค่าโอน 2%', 'คิดจากราคาประเมิน', '#3d7ea6')),
 ('shop-land-transfer-fee-2pct', 'lfcounter', (-20, 380), lambda: BG('outdoor', 'R') + big(govbuilding(216, 146, 100), 216, 0.95) + sign2(124, 'ยกที่ให้ราชการ', 'ยกเว้นค่าโอน', '#2e8a6a')),
 ('shop-land-transfer-fee-2pct', 'lfdeed', (-20, 380), lambda: BG('gov', 'L') + big(filecabinet(126), 126, 1.05) + sign2(226, 'ฉบับสำนักงานหาย', 'ทำใหม่ได้', '#e07f1f')),
 ('condo-title-lost-mortgage-fix', 'ctnail', (-20, 380), lambda: BG('cosmetic', 'L') + big(salonchair(124), 124, 1.05) + sign2(226, 'ซื้อจากโครงการครั้งแรก', 'ต้องปลอดจำนอง', '#2e8a6a')),
 ('condo-title-lost-mortgage-fix', 'ctland', (-20, 380), lambda: BG('home', 'R') + big(daydial(218, '30', 'วัน', 146, '#e07f1f'), 218, 1.35) + sign2(124, 'ไม่เห็นด้วย', 'คัดค้านใน 30 วัน', '#e07f1f')),
 ('condo-title-lost-mortgage-fix', 'ctdeedrep', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(118, 80, 'ใบแทน', '#3d7ea6') + torndoc(152, 116), 132, 1.1) + sign2(226, 'หนังสือห้องชุดหาย', 'ขอใบแทนได้', '#3d7ea6')),
 ('condo-annual-accounts-check', 'cacafe', (-20, 380), lambda: BG('home', 'L') + big(daydial(128, '120', 'วัน', 146, '#3d7ea6'), 128, 1.35) + sign2(226, 'อนุมัติงบดุล', 'ภายใน 120 วัน', '#3d7ea6')),
 ('condo-annual-accounts-check', 'caoffice2', (-20, 380), lambda: BG('condo', 'R') + big(teaktable(218, 146, 70) + piechart(218, 72, 48, 38), 218, 1.0) + sign2(124, 'เจ้าของร่วม', 'ขอตรวจดูได้', '#2e8a6a')),
 ('condo-annual-accounts-check', 'caparking', (-20, 380), lambda: BG('outdoor', 'L') + big(carport(126, 146, 80) + usedcar(104, 146, '#e85a5a'), 126, 0.95) + sign2(226, 'ส่วนกลางเสียหาย', 'นิติบุคคลฟ้องแทน', '#7a5ab0')),
 ('boundary-marker-move-permit', 'mkgarage', (-20, 380), lambda: BG('outdoor', 'L') + big(garage(112, 146, 80) + redpole(162), 124, 0.95) + sign2(226, 'ย้ายหมุดเขต', 'ต้องขออนุญาต', '#c0392b')),
 ('boundary-marker-move-permit', 'mkland', (-20, 380), lambda: BG('gov', 'R') + big(daydial(218, '15', 'วัน', 146, '#7a5ab0'), 218, 1.35) + sign2(124, 'ไม่เห็นด้วย', 'อุทธรณ์ใน 15 วัน', '#7a5ab0')),
 ('boundary-marker-move-permit', 'mksurvey', (-20, 380), lambda: BG('outdoor', 'L') + big(surveytripod(112) + redpole(150), 126, 1.05) + sign2(226, 'ช่างรังวัดเข้า', 'กลางวัน + แจ้งก่อน', '#e07f1f')),
 ('building-rule-query-local', 'bqsouvenir', (-20, 380), lambda: BG('shop', 'L') + big(toyshelf(124), 124, 1.0) + sign2(226, 'หารือท้องถิ่น', 'ตอบใน 30 วัน', '#3d7ea6')),
 ('building-rule-query-local', 'bqstreet', (-20, 380), lambda: BG('outdoor', 'R') + big(billboard(222), 222, 0.85) + sign2(124, 'ประกาศห้ามสร้าง', 'อยู่ได้ 1 ปี', '#e07f1f')),
 ('building-rule-query-local', 'bqorder', (-20, 380), lambda: BG('outdoor', 'L') + big(notice_door(124), 124, 1.0) + sign2(226, 'ปิดคำสั่งไว้', '3 วัน ถือว่าทราบ', '#c0392b')),
]

# ชุด v40 (เรื่อง 440–446)
def bulbdoc(x, y=116):
    return doc2(x, y-36, 'คำขอสิทธิบัตร', '#e07f1f') + f'<circle cx="{x+16}" cy="{y-46}" r="7" fill="#ffd84a" stroke="#e0a020"/><rect x="{x+13}" y="{y-40}" width="6" height="4" fill="#9aa0aa"/>'
def guitar(x, y=146):
    return shadow(x, y, 12, .12) + f'<g transform="rotate(-12 {x} {y})"><ellipse cx="{x}" cy="{y-14}" rx="12" ry="14" fill="#c8783a"/><ellipse cx="{x}" cy="{y-30}" rx="9" ry="10" fill="#c8783a"/><circle cx="{x}" cy="{y-18}" r="3.6" fill="#3a2414"/><rect x="{x-2}" y="{y-72}" width="4" height="40" fill="#6a4426"/><rect x="{x-3.6}" y="{y-80}" width="7" height="9" rx="1" fill="#3a2414"/></g>'
RECIPES[:0] = [
 ('patent-fees-both-types-state-use', 'pfkitchen', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(132, 146, 66) + bulbdoc(128, 116), 132, 1.1) + sign2(226, 'ยื่นคำขอ', 'ค่าธรรมเนียม 1,000 บาท', '#e07f1f')),
 ('patent-fees-both-types-state-use', 'pfoffice', (-20, 380), lambda: BG('office', 'R') + big(teaktable(218, 146, 70) + twoforms(218, 116), 218, 1.12) + sign2(124, 'ยื่นซ้อนสองแบบ', 'นับเป็นอนุสิทธิบัตร', '#7a5ab0')),
 ('patent-fees-both-types-state-use', 'pfgov', (-20, 380), lambda: BG('gov', 'L') + big(daydial(130, '60', 'วัน', 146, '#3d7ea6'), 130, 1.35) + sign2(226, 'รัฐใช้สิทธิบัตร', 'อุทธรณ์ค่าตอบแทน 60 วัน', '#3d7ea6')),
 ('band-performer-moral-rights', 'brcafe', (-20, 380), lambda: BG('shop', 'L') + big(guitar(108) + mic(146), 126, 1.15) + sign2(226, 'นักดนตรีหลายคน', 'ตั้งตัวแทนร่วมได้', '#3d7ea6')),
 ('band-performer-moral-rights', 'brstage', (-20, 380), lambda: BG('shop', 'R') + big(emptystage(218), 218, 0.95) + sign2(124, 'ตัดต่อคลิปวง', 'ห้ามบิดเบือนจนเสียชื่อ', '#c0392b')),
 ('band-performer-moral-rights', 'broffice', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(124, 80, 'สัญญาจ้างวง', '#2e8a6a') + stamp(154, 116, '#2e8a6a'), 132, 1.12) + sign2(226, 'ตกลงกับวง', 'ทำเป็นหนังสือ', '#2e8a6a')),
 ('condo-dissolution-liquidation', 'cdspa', (-20, 380), lambda: BG('cosmetic', 'L') + big(teaktable(132, 146, 66) + spatowels(132, 116), 132, 1.15) + sign2(226, 'เลิกอาคารชุด', 'จดทะเบียนใน 30 วัน', '#3d7ea6')),
 ('condo-dissolution-liquidation', 'cdtitle', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(218, 146, 70) + doc2(206, 80, 'หนังสือห้องชุด', '#c0392b') + label(240, 108, 'คืน 30 วัน', bg='#c0392b', fg='#fff', fs=5.6), 218, 1.1) + sign2(124, 'ส่งคืนหนังสือห้องชุด', 'ภายใน 30 วัน', '#c0392b')),
 ('condo-dissolution-liquidation', 'cdoffice', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + coinstacks(132, 116), 132, 1.15) + sign2(226, 'เงินที่เหลือ', 'แบ่งตามส่วนห้อง', '#2e8a6a')),
 ('fire-zone-redevelopment-plan', 'fpdessert', (-20, 380), lambda: BG('bakery', 'L') + big(daydial(128, '45', 'วัน', 146, '#e07f1f'), 128, 1.35) + sign2(226, 'แผนปรับปรุงเขต', 'รู้ผลใน 45 วัน', '#e07f1f')),
 ('fire-zone-redevelopment-plan', 'fpzone', (-20, 380), lambda: BG('outdoor', 'R') + big(meshfence(176, 262) + sootwall(218, 146, 70), 218, 1.0) + sign2(124, 'ขยายห้ามสร้าง', 'อีก 60 วัน', '#c0392b')),
 ('fire-zone-redevelopment-plan', 'fpoffice', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + firemap(132, 70, 56, 40), 132, 1.0) + sign2(226, 'ถูกเวนคืน', 'ตาม กม.เวนคืน', '#5a5f6a')),
 ('fire-zone-45-day-ban', 'fzsilk', (-20, 380), lambda: BG('shop', 'L') + big(fabricrolls(124), 124, 1.05) + sign2(226, 'ร้านในย่านไฟไหม้', 'ดูประกาศเขตเพลิงไหม้', '#e07f1f')),
 ('fire-zone-45-day-ban', 'fzruins', (-20, 380), lambda: BG('outdoor', 'R') + big(burnt(216, 146, 70, 62), 216, 1.0) + sign2(124, 'เขตเพลิงไหม้', 'ห้ามสร้าง 45 วัน', '#c0392b')),
 ('fire-zone-45-day-ban', 'fzoffice', (-20, 380), lambda: BG('home', 'L') + big(bigcal(124, 70, 'ม.ค.', ('15',)), 124, 1.1) + sign2(226, 'นับวันไว้', 'ครบ 45 วันค่อยสร้าง', '#3d7ea6')),
 ('building-inspector-site-visit', 'ikorean', (-20, 380), lambda: BG('menu:ปิ้งย่างเกาหลี', 'L') + big(teaktable(132, 146, 66) + kbbq(132, 116), 132, 1.15) + sign2(226, 'นายช่างเข้าตรวจ', 'ได้ช่วงกลางวัน', '#e07f1f')),
 ('building-inspector-site-visit', 'icounter', (-20, 380), lambda: BG('warehouse', 'R') + big(ladder(204, 146, 64) + hardhat(244), 220, 1.05) + sign2(124, 'ใช้อาคารผิดประเภท', 'เข้าตรวจได้', '#c0392b')),
 ('building-inspector-site-visit', 'ioffice2', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(124, 80, 'ใบผู้ตรวจสอบอาคาร', '#3d7ea6') + nameplate(154, 116, 'วิศวกร'), 132, 1.1) + sign2(226, 'คนตรวจอาคาร', 'ต้องเป็นผู้ตรวจสอบ', '#3d7ea6')),
 ('land-tax-letter-delivery-extension', 'tlplants', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + govenvelope(124, 116) + plant(154, 116, .6), 132, 1.15) + sign2(226, 'เจ้าของไม่อยู่', 'คนในร้านรับแทนได้', '#2e8a6a')),
 ('land-tax-letter-delivery-extension', 'tldoor', (-20, 380), lambda: BG('outdoor', 'R') + big(notice_door(218), 218, 1.0) + sign2(124, 'ปิดหนังสือหน้าร้าน', '7 วัน ถือว่ารับ', '#e07f1f')),
 ('land-tax-letter-delivery-extension', 'tloffice', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + doc2(124, 80, 'ขอขยายเวลา', '#7a5ab0') + hourglass(156, 116), 132, 1.12) + sign2(226, 'ขอขยายเวลา', 'ก่อนครบกำหนด', '#7a5ab0')),
]

# ชุด v41 (เรื่อง 433–439)
def acboxes(x, y=146):
    return box(x - 18, y, 34, 26) + box(x + 18, y, 34, 26) + box(x, y - 26, 34, 24) + ac_unit(x, y - 66)
def fruitcrates(x, y=146):
    return crate(x - 36, y - 26, 34, 26) + crate(x + 2, y - 26, 34, 26) + ''.join(f'<circle cx="{x-30+i*7}" cy="{y-28}" r="3.4" fill="{("#f29a2a", "#e8c040", "#e85a3a")[i%3]}"/>' for i in range(10))
def potteryset(x, y=116):
    return ''.join(f'<path d="M{x-24+i*16} {y}q-6-8 0-14q-2-4 2-6h4q4 2 2 6q6 6 0 14z" fill="{c}" stroke="#7a4a2a" stroke-width=".6"/>' for i, c in enumerate(('#c8744a', '#d89a5a', '#a85a3a', '#e0b07a')))
def billset(x, y=116):
    return ''.join(f'<g transform="translate({(i-1)*14} {abs(i-1)*2}) rotate({(i-1)*7} {x} {y})"><rect x="{x-16}" y="{y-26}" width="32" height="22" rx="1.4" fill="#fffaf0" stroke="#c8bfae"/><text x="{x}" y="{y-12}" font-size="6" text-anchor="middle" fill="#3d7ea6" font-weight="700">ฉบับ {i+1}</text></g>' for i in range(3))
def portcontainers(x, y=146):
    cs = ('#3d7ea6', '#c0392b', '#2e8a6a', '#e07f1f')
    return ''.join(f'<rect x="{x-46+(i%2)*46}" y="{y-24-(i//2)*24}" width="44" height="22" rx="1" fill="{cs[i]}"/>' + ''.join(f'<path d="M{x-42+(i%2)*46+j*6} {y-22-(i//2)*24}v18" stroke="#fff" stroke-opacity=".3"/>' for j in range(7)) for i in range(4))
RECIPES[:0] = [
 ('community-mediation-center-shop', 'ccair', (-20, 380), lambda: BG('shop', 'L') + big(acboxes(126), 126, 1.0) + sign2(226, 'คดีแพ่ง', 'ไม่เกิน 5 แสน', '#3d7ea6')),
 ('community-mediation-center-shop', 'cccounter', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(218, 146, 70) + ribbonenv(218, 116), 218, 1.15) + sign2(124, 'ให้ซองผู้ไกล่เกลี่ย', 'มีโทษ', '#c0392b')),
 ('community-mediation-center-shop', 'cccert', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(124, 80, 'หนังสือรับรอง', '#2e8a6a') + stamp(154, 116, '#2e8a6a'), 132, 1.12) + sign2(226, 'มีหนังสือรับรอง', 'บังคับได้', '#2e8a6a')),
 ('land-tax-appeal-board-court', 'tabuild', (-20, 380), lambda: BG('outdoor', 'L') + big(govbuilding(124, 146, 100), 124, 0.95) + sign2(226, 'ส่งเอกสาร', 'ภายใน 15 วัน', '#3d7ea6')),
 ('land-tax-appeal-board-court', 'tacommittee', (-20, 380), lambda: BG('court', 'R') + big(daydial(218, '30', 'วัน', 146, '#c0392b'), 218, 1.35) + sign2(124, 'ไม่พอใจผล', 'ฟ้องศาลใน 30 วัน', '#c0392b')),
 ('land-tax-appeal-board-court', 'taoffice', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + doc2(124, 80, 'แบบแจ้งข้อมูล', '#c0392b') + stamp(154, 116, '#c0392b'), 132, 1.12) + sign2(226, 'แจ้งข้อมูลเท็จ', 'จำคุกได้', '#c0392b')),
 ('hotel-inspection-admin-fine', 'hihomestay', (-20, 380), lambda: BG('home', 'L') + big(bunkbed(128), 128, 1.05) + sign2(226, 'เจ้าหน้าที่เข้าตรวจ', 'ช่วงกลางวัน', '#e07f1f')),
 ('hotel-inspection-admin-fine', 'hilobby', (-20, 380), lambda: BG('condo', 'R') + keyrack(204, 64) + big(teaktable(218, 146, 70) + bell(218, 116), 218, 1.15) + sign2(124, 'ปฏิเสธแขกไม่มีเหตุ', 'ปรับได้', '#c0392b')),
 ('hotel-inspection-admin-fine', 'hioffice', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + govenvelope(124, 116) + label(152, 108, 'สั่งแก้', bg='#3d7ea6', fg='#fff', fs=6.4), 132, 1.15) + sign2(226, 'นายทะเบียน', 'สั่งให้แก้ไขได้', '#3d7ea6')),
 ('arbitration-award-refuse-enforce', 'aefruit', (-20, 380), lambda: BG('shop', 'L') + big(fruitcrates(126), 126, 1.15) + sign2(226, 'ไม่ได้รับแจ้งตั้งอนุญาโต', 'ศาลปฏิเสธได้', '#e07f1f')),
 ('arbitration-award-refuse-enforce', 'aecourt', (-20, 380), lambda: BG('outdoor', 'R') + big(courtfront(218, 146, 96), 218, 0.95) + sign2(124, 'ชี้ขาดนอกขอบเขต', 'บังคับไม่ได้', '#c0392b')),
 ('arbitration-award-refuse-enforce', 'aeoffice', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + gavel(124, 116) + doc2(152, 80, 'คำชี้ขาด', '#7a5ab0'), 132, 1.1) + sign2(226, 'ขัดความสงบเรียบร้อย', 'ศาลปฏิเสธเอง', '#7a5ab0')),
 ('warehouse-pledge-notice-auction', 'wpsugar', (-20, 380), lambda: BG('shop', 'L') + big(ricesacks(126), 126, 1.15) + sign2(226, 'รับประทวนเป็นประกัน', 'ต้องแจ้งนายคลัง', '#3d7ea6')),
 ('warehouse-pledge-notice-auction', 'wpauction', (-20, 380), lambda: BG('outdoor', 'R') + big(auctionsign(218), 218, 1.05) + sign2(124, 'ขายแล้วเงินไม่พอ', 'จดยอดไว้ในประทวน', '#e07f1f')),
 ('warehouse-pledge-notice-auction', 'wpoffice', (-20, 380), lambda: BG('office', 'L') + big(daydial(128, '1', 'ปี', 146, '#7a5ab0'), 128, 1.35) + sign2(226, 'ไล่เบี้ยคนสลักหลัง', 'ภายใน 1 ปี', '#7a5ab0')),
 ('warehouse-receipt-split-lost', 'wrrice', (-20, 380), lambda: BG('warehouse', 'L') + big(teaktable(132, 146, 66) + doc2(124, 80, 'ใบรับของคลัง', '#2e8a6a') + label(154, 108, 'สลักหลัง', bg='#2e8a6a', fg='#fff', fs=5.6), 132, 1.12) + sign2(226, 'โอนสินค้าในคลัง', 'สลักหลังใบรับ', '#2e8a6a')),
 ('warehouse-receipt-split-lost', 'wrlost', (-20, 380), lambda: BG('home', 'R') + big(teaktable(218, 146, 70) + torndoc(206, 116) + moneybag(240, 116, 'ประกัน'), 218, 1.12) + sign2(124, 'ใบรับหาย', 'วางประกันขอใหม่', '#c0392b')),
 ('warehouse-receipt-split-lost', 'wroffice', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + lawbooks(122, 116) + chequebook(154, 116), 132, 1.15) + sign2(226, 'เรื่องไม่มีบัญญัติ', 'ใช้หลักตั๋วเงิน', '#3d7ea6')),
 ('bill-of-exchange-set-copies', 'bspottery', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + potteryset(132, 116), 132, 1.15) + sign2(226, 'ตั๋วหลายฉบับ', 'ต้องมีเลขลำดับ', '#3d7ea6')),
 ('bill-of-exchange-set-copies', 'bsport', (-20, 380), lambda: BG('outdoor', 'R') + big(portcontainers(218), 218, 1.0) + sign2(124, 'สลักหลังซ้ำหลายฉบับ', 'รับผิดทุกฉบับ', '#c0392b')),
 ('bill-of-exchange-set-copies', 'bspaid', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + billset(132, 116), 132, 1.15) + sign2(226, 'จ่ายฉบับเดียว', 'จบทั้งสำรับ', '#2e8a6a')),
]

# ชุด v42 (เรื่อง 426–432)
def policebox(x, y=146):
    return (shadow(x, y, 34, .14) + f'<g filter="{SH}"><rect x="{x-32}" y="{y-80}" width="64" height="80" rx="3" fill="#f2efe6"/></g><rect x="{x-36}" y="{y-90}" width="72" height="14" rx="2" fill="#2a3a5a"/>'
            f'<text x="{x}" y="{y-80}" font-size="7.4" text-anchor="middle" fill="#fff" font-weight="700">สถานีตำรวจ</text><rect x="{x-12}" y="{y-44}" width="24" height="44" fill="#6a8aa8"/><rect x="{x-26}" y="{y-66}" width="14" height="14" fill="#cfe4f2"/><rect x="{x+12}" y="{y-66}" width="14" height="14" fill="#cfe4f2"/>'
            f'<circle cx="{x+28}" cy="{y-94}" r="3" fill="#c0392b"/><circle cx="{x+20}" cy="{y-94}" r="3" fill="#3d7ea6"/>')
def brokenpane(x, y=146):
    return (shadow(x, y, 32, .12) + f'<rect x="{x-32}" y="{y-86}" width="64" height="86" rx="2" fill="#8a6a4a"/><rect x="{x-28}" y="{y-82}" width="56" height="78" fill="#cfe8f4"/>'
            f'<path d="M{x+4} {y-50}l-14-24M{x+4} {y-50}l18-20M{x+4} {y-50}l22 10M{x+4} {y-50}l-6 34M{x+4} {y-50}l-26 4" stroke="#7a9ab0" stroke-width="1.2"/><path d="M{x-10} {y-64}l14 4l12-10M{x-14} {y-46}l18-4l14 14" stroke="#7a9ab0" fill="none"/>'
            + ''.join(f'<path d="M{x-20+i*9} {y-2}l3-4l3 4z" fill="#cfe8f4" stroke="#7a9ab0" stroke-width=".5"/>' for i in range(5)))
def chickenbucket(x, y=116):
    return (f'<path d="M{x-14} {y-26}h28l-3 26h-22z" fill="#c0392b"/><path d="M{x-12} {y-20}h24M{x-11} {y-10}h22" stroke="#fff" stroke-width="2"/>'
            + ''.join(f'<ellipse cx="{x-9+i*6}" cy="{y-28}" rx="4" ry="5" fill="#d8903a"/>' for i in range(4)))
def groceryshelf(x, y=146):
    cs = ('#e85a5a', '#f2c832', '#3d7ea6', '#5aa06a', '#e07f1f')
    g = shadow(x, y, 40, .12) + f'<rect x="{x-40}" y="{y-84}" width="80" height="84" fill="#c89a6a"/>'
    for r in range(3):
        g += f'<rect x="{x-38}" y="{y-82+r*27}" width="76" height="25" fill="#f6efe2"/>' + ''.join(f'<rect x="{x-35+j*12}" y="{y-78+r*27+(j%2)*4}" width="9" height="{17-(j%2)*4}" fill="{cs[(j+r)%5]}"/>' for j in range(6))
    return g
RECIPES[:0] = [
 ('criminal-mediation-deal-done', 'caphone', (-20, 380), lambda: BG('shop', 'L') + big(showcase_phones(80, 100), 128, 1.0) + sign2(226, 'ตกลงกันได้', 'ลงชื่อทุกฝ่าย', '#2e8a6a')),
 ('criminal-mediation-deal-done', 'cacounter', (-20, 380), lambda: BG('gov', 'R') + big(cashier_window(172, 96), 220, 1.0) + sign2(124, 'จงใจไม่จ่าย', 'ดำเนินคดีต่อ', '#c0392b')),
 ('criminal-mediation-deal-done', 'cadone', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(124, 80, 'คำสั่งยุติคดี', '#3d7ea6') + stamp(154, 116, '#3d7ea6'), 132, 1.12) + sign2(226, 'อัยการสั่งยุติ', 'คดีจบ', '#3d7ea6')),
 ('criminal-mediation-session-shop', 'cslaundry', (-20, 380), lambda: BG('home', 'L') + big(washers(106, 2), 128, 1.0) + sign2(226, 'เลือกคนกลาง', 'ภายใน 7 วัน', '#3d7ea6')),
 ('criminal-mediation-session-shop', 'csroom', (-20, 380), lambda: BG('outdoor', 'R') + big(policebox(218), 218, 1.0) + sign2(124, 'วันไกล่เกลี่ย', 'ต้องไปด้วยตัวเอง', '#e07f1f')),
 ('criminal-mediation-session-shop', 'csoffice', (-20, 380), lambda: BG('gov', 'L') + big(roundtable2(118) + emptychairs(146, 1), 126, 1.05) + sign2(226, 'ไม่อยากไกล่เกลี่ยต่อ', 'ถอนตัวได้ทุกเมื่อ', '#7a5ab0')),
 ('agent-tort-safety-rule', 'agtagent', (-20, 380), lambda: BG('outdoor', 'R') + big(scooter_r(218, 146) + box(232, 120, 20, 16), 218, 1.1) + sign2(124, 'ตัวแทนทำเสียหาย', 'ร้านร่วมรับผิด', '#c0392b')),
 ('agent-tort-safety-rule', 'agtsafety', (-20, 380), lambda: BG('warehouse', 'L') + big(wetfloor(110) + hardhat(150), 128, 1.25) + sign2(226, 'ฝ่าฝืนกฎความปลอดภัย', 'ถือว่าผิดไว้ก่อน', '#e07f1f')),
 ('agent-tort-safety-rule', 'agtcriminal', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + gavel(124, 116) + doc2(152, 80, 'คดีแพ่ง', '#3d7ea6'), 132, 1.1) + sign2(226, 'ฟ้องแพ่ง', 'ไม่ต้องรอคดีอาญา', '#3d7ea6')),
 ('arbitration-award-typo-costs', 'ahfactory', (-20, 380), lambda: BG('warehouse', 'L') + big(conveyor(126), 126, 1.05) + sign2(226, 'ยื่นเอกสาร', 'ส่งอีกฝ่ายด้วย', '#3d7ea6')),
 ('arbitration-award-typo-costs', 'ahfixdesk', (-20, 380), lambda: BG('office', 'R') + big(daydial(218, '30', 'วัน', 146, '#e07f1f'), 218, 1.35) + sign2(124, 'ตัวเลขผิด', 'ขอแก้ใน 30 วัน', '#e07f1f')),
 ('arbitration-award-typo-costs', 'ahdesk', (-20, 380), lambda: BG('court', 'L') + big(courtfront(126, 146, 96), 126, 0.95) + sign2(226, 'ไม่ระบุค่าใช้จ่าย', 'ร้องศาลได้', '#7a5ab0')),
 ('shop-criminal-mediation-police', 'cmchicken', (-20, 380), lambda: BG('menu:ไก่ทอด', 'L') + big(teaktable(132, 146, 66) + chickenbucket(132, 116), 132, 1.15) + sign2(226, 'คดียอมความได้', 'ไกล่เกลี่ยได้', '#2e8a6a')),
 ('shop-criminal-mediation-police', 'cmstation', (-20, 380), lambda: BG('shop', 'R') + big(brokenpane(218), 218, 1.0) + sign2(124, 'ไกล่เกลี่ยได้', 'ถ้าสมัครใจทั้งคู่', '#e07f1f')),
 ('shop-criminal-mediation-police', 'cmoffice', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + hourglass(124, 116) + label(152, 106, 'หยุดนับ', bg='#7a5ab0', fg='#fff', fs=6), 132, 1.15) + sign2(226, 'ระหว่างไกล่เกลี่ย', 'อายุความหยุดนับ', '#7a5ab0')),
 ('land-tax-exempt-adjacent-plots', 'lxgrocery', (-20, 380), lambda: BG('shop', 'L') + big(groceryshelf(126), 126, 1.0) + sign2(226, 'ที่ดินบางส่วน', 'ได้ยกเว้นภาษี', '#2e8a6a')),
 ('land-tax-exempt-adjacent-plots', 'lxplots', (-20, 380), lambda: BG('outdoor', 'R') + big(stakes(170, 266) + woodsign(196, 146, 'แปลง 1') + woodsign(244, 146, 'แปลง 2'), 220, 1.1) + sign2(124, 'แปลงติดกัน', 'รวมมูลค่าคิดภาษี', '#e07f1f')),
 ('land-tax-exempt-adjacent-plots', 'lxoffice', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + doc2(124, 80, 'ราคาประเมิน', '#3d7ea6') + coinstacks(154, 116), 132, 1.12) + sign2(226, 'ใช้ราคาประเมิน', 'ของกรมธนารักษ์', '#3d7ea6')),
 ('land-tax-survey-shop-list', 'lscafe', (-20, 380), lambda: BG('shop', 'L') + big(daydial(128, '15', 'วัน', 146, '#3d7ea6'), 128, 1.35) + sign2(226, 'จะเข้าสำรวจ', 'ประกาศก่อน 15 วัน', '#3d7ea6')),
 ('land-tax-survey-shop-list', 'lsgarden', (-20, 380), lambda: BG('outdoor', 'R') + big(surveytripod(200) + plant(240, 146, 1.2), 218, 1.05) + sign2(124, 'เจ้าหน้าที่มา', 'ขอดูบัตรก่อน', '#e07f1f')),
 ('land-tax-survey-shop-list', 'lsdesk', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + bigregister(122, 116) + label(154, 108, 'ผิด', bg='#c0392b', fg='#fff', fs=7), 132, 1.15) + sign2(226, 'บัญชีที่ดินผิด', 'สั่งแก้ได้', '#c0392b')),
]

# ชุด v43 (เรื่อง 419–425)
def bigphone2(x, y=116, t='โอเค ตกลง'):
    return (f'<g filter="{SH}"><rect x="{x-15}" y="{y-50}" width="30" height="50" rx="5" fill="#2a2e38"/></g><rect x="{x-12}" y="{y-45}" width="24" height="38" rx="2" fill="#eaf4fb"/>'
            f'<rect x="{x-10}" y="{y-40}" width="16" height="7" rx="3" fill="#fff" stroke="#c8d8e4" stroke-width=".5"/><rect x="{x-6}" y="{y-30}" width="16" height="7" rx="3" fill="#7ac08a"/>'
            f'<text x="{x+2}" y="{y-25}" font-size="3.4" text-anchor="middle" fill="#fff" font-weight="700">{t}</text><circle cx="{x}" cy="{y-3.6}" r="1.6" fill="#5a5f6a"/>')
def parcelshelf(x, y=146):
    g = shadow(x, y, 40, .12) + f'<path d="M{x-40} {y}v-84M{x+40} {y}v-84" stroke="#7a5a3a" stroke-width="3"/>' + ''.join(f'<rect x="{x-40}" y="{y-84+r*28}" width="80" height="3" fill="#a07a4a"/>' for r in range(4))
    for r in range(3):
        for j in range(3):
            g += box(x - 24 + j * 24, y - 59 + r * 28, 18, 14 + (j % 2) * 4)
    return g + f'<rect x="{x+10}" y="{y-50}" width="14" height="8" fill="#fff" stroke="#c0392b" stroke-width=".6"/><text x="{x+17}" y="{y-44.6}" font-size="3.6" text-anchor="middle" fill="#c0392b">รอรับ</text>'
def houseplus(x, y=146):
    return framehouse(x - 14, y, 70) + f'<rect x="{x+22}" y="{y-40}" width="28" height="40" fill="#f6efd8" stroke="#e07f1f" stroke-width="1.4" stroke-dasharray="3 2"/><path d="M{x+20} {y-40}l16-14l16 14" fill="none" stroke="#e07f1f" stroke-width="1.4" stroke-dasharray="3 2"/><path d="M{x+36} {y-64}v-14m-5 5l5-5l5 5" stroke="#2e8a6a" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
def nolsign(x, y=116):
    return f'<g filter="{SH}"><rect x="{x-24}" y="{y-26}" width="48" height="26" rx="2" fill="#fffaf0"/></g><text x="{x}" y="{y-15}" font-size="5" text-anchor="middle" fill="#5a3a12" font-weight="700">ร้านไม่รับผิด</text><text x="{x}" y="{y-7}" font-size="5" text-anchor="middle" fill="#5a3a12" font-weight="700">ทุกกรณี</text><path d="M{x-22} {y-24}l44 22M{x+22} {y-24}l-44 22" stroke="#c0392b" stroke-width="2.4" stroke-linecap="round" opacity=".85"/>'
RECIPES[:0] = [
 ('customer-no-pickup-default', 'npdesign', (-20, 380), lambda: BG('office', 'R') + big(easel(218), 218, 1.05) + sign2(124, 'ลูกค้ายังไม่ส่งแบบ', 'ร้านรอได้', '#3d7ea6')),
 ('customer-no-pickup-default', 'nppickup', (-20, 380), lambda: BG('shop', 'L') + big(parcelshelf(126), 126, 1.05) + sign2(226, 'ไม่มารับของ', '= ลูกค้าผิดนัด', '#e07f1f')),
 ('customer-no-pickup-default', 'npkeep', (-20, 380), lambda: BG('warehouse', 'L') + big(teaktable(132, 146, 66) + box(120, 116, 24, 20) + box(148, 116, 20, 16) + box(134, 96, 18, 14), 132, 1.15) + sign2(226, 'ยังต้องเก็บรักษา', 'อย่างวิญญูชน', '#2e8a6a')),
 ('chat-deal-contract-formed', 'cdphone', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + bigphone2(132, 116), 132, 1.2) + sign2(226, 'ตกลงทางโทรศัพท์', 'ต้องตอบตอนนั้น', '#3d7ea6')),
 ('chat-deal-contract-formed', 'cdlate', (-20, 380), lambda: BG('outdoor', 'R') + big(van(218, 146, '#f2f0ea'), 218, 1.0) + sign2(124, 'คำตอบมาช้า', 'ต้องรีบแจ้ง', '#e07f1f')),
 ('chat-deal-contract-formed', 'cdterms', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(124, 80, 'ร่างสัญญา', '#c0392b') + label(154, 106, '? ราคา', bg='#c0392b', fg='#fff', fs=5.6), 132, 1.12) + sign2(226, 'ข้อสำคัญยังไม่ครบ', '= ยังไม่มีสัญญา', '#c0392b')),
 ('contractor-property-privilege', 'ctpvalue', (-20, 380), lambda: BG('outdoor', 'R') + big(houseplus(214), 214, 1.0) + sign2(124, 'บุริมสิทธิผู้รับเหมา', 'เท่าราคาที่เพิ่มขึ้น', '#2e8a6a')),
 ('contractor-property-privilege', 'ctpregister', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + doc2(124, 80, 'ประมาณราคา', '#3d7ea6') + stamp(154, 116, '#3d7ea6'), 132, 1.12) + sign2(226, 'จดประมาณราคา', 'ก่อนลงมือ', '#3d7ea6')),
 ('contractor-property-privilege', 'ctpland', (-20, 380), lambda: BG('outdoor', 'L') + big(framehouse(124, 146, 84), 124, 1.05) + sign2(226, 'จดแล้ว', 'ได้ก่อนผู้รับจำนอง', '#2e8a6a')),
 ('debtor-loses-time-benefit', 'dtsecurity', (-20, 380), lambda: BG('home', 'R') + big(safe_alarm(218), 218, 1.05) + sign2(124, 'ของประกันหาย', 'เรียกทั้งหมดได้', '#c0392b')),
 ('debtor-loses-time-benefit', 'dtbankrupt', (-20, 380), lambda: BG('outdoor', 'L') + big(auctionsign(126), 126, 1.05) + sign2(226, 'ถูกพิทักษ์เด็ดขาด', 'หนี้ถึงกำหนดทันที', '#e07f1f')),
 ('debtor-loses-time-benefit', 'dtcondition', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + moneyjar(132, 116, 'มัดจำ'), 132, 1.15) + sign2(226, 'ระหว่างรอผล', 'ขอมัดจำได้', '#3d7ea6')),
 ('no-liability-clause-cancel', 'nlclause', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + nolsign(132, 116), 132, 1.2) + sign2(226, 'ประมาทร้ายแรง', 'ยกเว้นไม่ได้', '#c0392b')),
 ('no-liability-clause-cancel', 'nlimpossible', (-20, 380), lambda: BG('kitchen', 'R') + big(brokencabinet(218) + brokenplates(186, 150), 214, 1.0) + sign2(124, 'พ้นวิสัยเพราะร้าน', 'ลูกค้าเลิกได้', '#e07f1f')),
 ('no-liability-clause-cancel', 'nllost', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + crackedphones(132, 116), 132, 1.15) + sign2(226, 'ลูกค้าทำพังเอง', 'เลิกสัญญาไม่ได้', '#7a5ab0')),
 ('paid-wrong-person-receipt', 'wpreceipt', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + receiptlong(132, 116), 132, 1.15) + sign2(226, 'ถือใบเสร็จมา', 'นับว่ามีสิทธิรับ', '#3d7ea6')),
 ('paid-wrong-person-receipt', 'wpgarnish', (-20, 380), lambda: BG('outdoor', 'R') + big(frozenacct(218), 218, 1.05) + sign2(124, 'อายัดแล้วยังจ่าย', '= ต้องจ่ายซ้ำ', '#c0392b')),
 ('paid-wrong-person-receipt', 'wporder', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + chequebook(122, 116) + stamp(154, 116), 132, 1.15) + sign2(226, 'หนี้ตามเขาสั่ง', 'สลักหลัง + ส่งมอบ', '#2e8a6a')),
 ('setoff-after-garnish', 'sgbuy', (-20, 380), lambda: BG('office', 'R') + big(teaktable(218, 146, 70) + doc2(206, 80, 'ซื้อหนี้', '#c0392b') + label(240, 106, 'หลังอายัด', bg='#c0392b', fg='#fff', fs=5.4), 218, 1.1) + sign2(124, 'ได้หนี้มาทีหลัง', 'หักกลบไม่ได้', '#c0392b')),
 ('setoff-after-garnish', 'sgbranch', (-20, 380), lambda: BG('outdoor', 'L') + big(twoshops(124), 126, 0.95) + sign2(226, 'จ่ายต่างที่', 'หักได้ แต่จ่ายค่าเสียหาย', '#e07f1f')),
 ('setoff-after-garnish', 'sgexempt', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + piggy(132, 116), 132, 1.15) + sign2(226, 'ทรัพย์ที่ยึดไม่ได้', '= โอนไม่ได้', '#7a5ab0')),
]

# ชุด v44 (เรื่อง 412–418)
def lathe2(x, y=146):
    return (shadow(x, y, 40, .14) + f'<rect x="{x-38}" y="{y-14}" width="76" height="14" fill="#5a6470"/><g filter="{SH}"><rect x="{x-40}" y="{y-44}" width="80" height="30" rx="3" fill="#3d7ea6"/></g>'
            f'<rect x="{x-34}" y="{y-40}" width="22" height="22" rx="2" fill="#2e6a8e"/><circle cx="{x-23}" cy="{y-29}" r="6" fill="#d8dce2" stroke="#8a94a0"/><rect x="{x-10}" y="{y-32}" width="44" height="6" fill="#c8ccd2"/>'
            f'<rect x="{x+20}" y="{y-40}" width="14" height="22" rx="2" fill="#2e6a8e"/><circle cx="{x+27}" cy="{y-46}" r="3" fill="#e0b040"/><path d="M{x+27} {y-49}v-8" stroke="#5a5f6a" stroke-width="1.4"/>')
def toolbox2(x, y=146):
    return shadow(x, y, 20, .12) + f'<g filter="{SH}"><rect x="{x-20}" y="{y-20}" width="40" height="20" rx="2" fill="#c0392b"/></g><path d="M{x-10} {y-20}v-6h20v6" fill="none" stroke="#5a5f6a" stroke-width="2"/><rect x="{x-20}" y="{y-12}" width="40" height="2" fill="#8a2a1e"/><path d="M{x+14} {y-22}l12-16" stroke="#8a94a0" stroke-width="3" stroke-linecap="round"/><circle cx="{x+27}" cy="{y-40}" r="4" fill="none" stroke="#8a94a0" stroke-width="2.4"/>'
def globe2(x, y=116):
    return (f'<path d="M{x} {y}v-4M{x-10} {y}h20" stroke="#7a4a2a" stroke-width="2.4"/><path d="M{x+14} {y-20}a16 16 0 0 1-26 14" fill="none" stroke="#b8902a" stroke-width="1.6"/>'
            f'<circle cx="{x}" cy="{y-20}" r="13" fill="#6aa6d6"/><path d="M{x-8} {y-28}q6 2 4 8q-4 2-2 8M{x+4} {y-30}q6 4 2 10q4 4 0 8" fill="#7ab86a"/>')
RECIPES[:0] = [
 ('movable-seller-privilege', 'mvpright', (-20, 380), lambda: BG('warehouse', 'R') + big(lathe2(218), 218, 1.15) + sign2(124, 'ผู้ขายเงินเชื่อ', 'บุริมสิทธิเหนือเครื่อง', '#3d7ea6')),
 ('movable-seller-privilege', 'mvporder', (-20, 380), lambda: BG('shop', 'L') + big(toolbox2(126), 126, 1.4) + sign2(226, 'ลำดับบุริมสิทธิ', 'เช่า → ซ่อม → ผู้ขาย', '#e07f1f')),
 ('movable-seller-privilege', 'mvplost', (-20, 380), lambda: BG('outdoor', 'L') + big(pickup(124) + box(124, 116, 30, 22), 124, 1.0) + sign2(226, 'ขายส่งมอบคนนอกแล้ว', '= หมดบุริมสิทธิ', '#c0392b')),
 ('bankrupt-unclaimed-fees', 'bkuunpaid', (-20, 380), lambda: BG('office', 'R') + big(teaktable(218, 146, 70) + coinstacks(206, 116) + hourglass(242, 116), 218, 1.15) + sign2(124, 'เงินปันผลไม่มีคนรับ', 'เก็บ 5 ปี 2 เดือน', '#e07f1f')),
 ('bankrupt-unclaimed-fees', 'bkunotice', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + envelopes3(132), 132, 1.15) + sign2(226, 'หนังสือแจ้งไม่ถึงบางคน', 'การประชุมไม่เสีย', '#3d7ea6')),
 ('bankrupt-unclaimed-fees', 'bkuabroad', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + globe2(132, 116), 132, 1.2) + sign2(226, 'ล้มละลายในไทย', 'มีผลแค่ทรัพย์ในไทย', '#7a5ab0')),
 ('bankrupt-buyer-credit-crime', 'bkcrcredit', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(218, 146, 70) + receiptlong(208, 116) + label(240, 108, '≥ 2,000', bg='#c0392b', fg='#fff', fs=6), 218, 1.15) + sign2(124, 'ซื้อเชื่อไม่บอกว่าล้มละลาย', '= มีความผิด', '#c0392b')),
 ('bankrupt-buyer-credit-crime', 'bkcrname', (-20, 380), lambda: BG('outdoor', 'L') + big(shopclosed(124, 146, 84), 124, 1.0) + sign2(226, 'ใช้ชื่อคนอื่นบังหน้า', '= มีความผิด', '#c0392b')),
 ('bankrupt-buyer-credit-crime', 'bkcrreport', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + doc2(124, 80, 'สำนวนสอบสวน', '#3d7ea6') + nameplate(154, 116, 'เจ้าพนักงาน'), 132, 1.1) + sign2(226, 'เจ้าพนักงานพิทักษ์ทรัพย์', 'มีอำนาจสอบสวน', '#3d7ea6')),
 ('bankrupt-creditor-crimes', 'bkcdoffer', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + ribbonenv(122, 116) + ballotbox(154, 116), 132, 1.15) + sign2(226, 'รับเงินแลกโหวต', 'ปรับ 5 เท่า', '#c0392b')),
 ('bankrupt-creditor-crimes', 'bkcdfake', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(218, 146, 70) + doc2(218, 80, 'ขอรับชำระหนี้', '#c0392b') + label(244, 106, 'ปลอม', bg='#c0392b', fg='#fff', fs=6), 218, 1.12) + sign2(124, 'ยื่นหนี้ไม่จริง', 'จำคุก ≤ 2 ปี', '#c0392b')),
 ('bankrupt-creditor-crimes', 'bkcdfile', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + doc2(124, 80, 'อ้างเป็นเจ้าหนี้', '#e07f1f') + gavel(154, 116), 132, 1.1) + sign2(226, 'อ้างเป็นเจ้าหนี้เท็จ', 'ปรับ 5,000', '#e07f1f')),
 ('bankrupt-asset-hiding', 'bkhstore', (-20, 380), lambda: BG('warehouse', 'R') + big(sedan_cover(218), 218, 1.0) + sign2(124, 'รับฝากซ่อนทรัพย์', 'ผิดด้วย', '#c0392b')),
 ('bankrupt-asset-hiding', 'bkhflee', (-20, 380), lambda: BG('office', 'L') + planewin(78, 62, 96, 46) + big(luggage_trolley(126), 126, 1.1) + sign2(226, 'หนีพร้อมทรัพย์', 'เกิน 2,000 = ผิด', '#c0392b')),
 ('bankrupt-asset-hiding', 'bkhseize', (-20, 380), lambda: BG('court', 'L') + big(daydial(128, '14', 'วัน', 146, '#3d7ea6'), 128, 1.35) + sign2(226, 'ค้านเจ้าพนักงาน', 'ร้องศาลใน 14 วัน', '#3d7ea6')),
 ('bankrupt-prefiling-fraud', 'bkpsell', (-20, 380), lambda: BG('outdoor', 'L') + big(sidewalk_boxes(124), 124, 1.05) + sign2(226, 'เทขายของติดหนี้', 'จำคุก ≤ 2 ปี', '#c0392b')),
 ('bankrupt-prefiling-fraud', 'bkpbooks', (-20, 380), lambda: BG('office', 'R') + big(archivebox(218), 218, 1.5) + sign2(124, 'บัญชีหาย', 'สันนิษฐานว่าลูกหนี้ทำ', '#e07f1f')),
 ('bankrupt-prefiling-fraud', 'bkpmissing', (-20, 380), lambda: BG('kitchen', 'L') + big(emptyrack(124), 124, 1.15) + sign2(226, 'ทรัพย์หายอธิบายไม่ได้', 'จำคุก ≤ 1 ปี', '#7a5ab0')),
 ('landlord-hotel-carrier-privilege', 'lhproom', (-20, 380), lambda: BG('condo', 'L') + big(bunkbed(110) + box(156, 146, 26, 22), 128, 1.0) + sign2(226, 'ของที่ผู้เช่าเอาเข้ามา', 'มีบุริมสิทธิ', '#3d7ea6')),
 ('landlord-hotel-carrier-privilege', 'lhpdeposit', (-20, 380), lambda: BG('home', 'R') + big(daydial(218, '3', 'งวด', 146, '#e07f1f'), 218, 1.35) + sign2(124, 'แบ่งเฉลี่ยกับคนอื่น', 'ได้แค่ 3 งวด', '#e07f1f')),
 ('landlord-hotel-carrier-privilege', 'lhpcarrier', (-20, 380), lambda: BG('outdoor', 'L') + big(van(124), 124, 1.0) + sign2(226, 'ผู้ขนส่ง', 'บุริมสิทธิของบนรถ', '#2e8a6a')),
]

# ชุด v45 (เรื่อง 405–411)
def batonpass(x, y=146):
    return nameplate(x - 20, y - 30, 'ผู้บริหารแผน') + f'<path d="M{x-2} {y-44}h16m-5-4l5 4l-5 4" stroke="#2e8a6a" stroke-width="2" fill="none" stroke-linecap="round"/>'
def fourcards(x, y=116):
    return ''.join(f'<g filter="{SH}"><rect x="{x-34+i*17}" y="{y-24}" width="15" height="22" rx="2" fill="{c}"/></g><text x="{x-26.5+i*17}" y="{y-9}" font-size="8" text-anchor="middle" fill="#fff" font-weight="900">{i+1}</text>' for i, c in enumerate(('#3d7ea6', '#2e8a6a', '#e07f1f', '#7a5ab0')))
RECIPES[:0] = [
 ('rehab-who-in-charge', 'rwcapprove', (-20, 380), lambda: BG('office', 'R') + big(teaktable(224, 146, 70) + doc2(212, 84, 'แผนฟื้นฟู', '#2e8a6a') + nameplate(244, 116, 'ผู้บริหารแผน'), 224, 1.0) + sign2(124, 'ศาลเห็นชอบแผน', 'ผู้บริหารแผนรับไม้', '#2e8a6a')),
 ('rehab-who-in-charge', 'rwcinterim', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + keyonring(120, 116) + nameplate(152, 116, 'รักษาการ'), 132, 1.15) + sign2(226, 'ยังไม่มีผู้บริหาร', 'เจ้าพนักงานรักษาการ', '#3d7ea6')),
 ('rehab-who-in-charge', 'rwcreturn', (-20, 380), lambda: BG('outdoor', 'L') + big(shopclosed(124, 146, 84), 124, 1.0) + sign2(226, 'ศาลยกเลิกแผน', 'กลับกรรมการเดิม', '#e07f1f')),
 ('bankrupt-final-close', 'bkcpay', (-20, 380), lambda: BG('office', 'L') + big(daydial(128, '14', 'วัน', 146, '#3d7ea6'), 128, 1.35) + sign2(226, 'ส่งบัญชีเงินค้าง', 'ภายใน 14 วัน', '#3d7ea6')),
 ('bankrupt-final-close', 'bkcobject', (-20, 380), lambda: BG('court', 'R') + big(teaktable(218, 146, 70) + archivebox(206, 116) + gavel(240, 116), 218, 1.12) + sign2(124, 'จะปิดคดี', 'เจ้าหนี้ค้านได้', '#e07f1f')),
 ('bankrupt-final-close', 'bkcreopen', (-20, 380), lambda: BG('outdoor', 'L') + big(landplot2(124, 100, 'เจอทรัพย์ใหม่'), 124, 1.0) + sign2(226, 'พบทรัพย์ทีหลัง', 'เปิดแบ่งต่อได้', '#2e8a6a')),
 ('bankrupt-trustee-complaint', 'bktcommittee', (-20, 380), lambda: BG('gov', 'L') + big(roundtable2(118) + emptychairs(146, 1), 126, 1.05) + sign2(226, 'จะยอมความ', 'กรรมการเจ้าหนี้ต้องเห็นชอบ', '#7a5ab0')),
 ('bankrupt-trustee-complaint', 'bktobject', (-20, 380), lambda: BG('office', 'R') + big(daydial(226, '14', 'วัน', 146, '#c0392b'), 226, 1.1) + sign2(124, 'ไม่พอใจเจ้าพนักงาน', 'ร้องศาลใน 14 วัน', '#c0392b')),
 ('bankrupt-trustee-complaint', 'bktsue', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + doc2(124, 80, 'คำฟ้อง', '#3d7ea6') + hourglass(156, 116), 132, 1.12) + sign2(226, 'ฟ้องเจ้าพนักงาน', 'ภายใน 6 เดือน', '#3d7ea6')),
 ('sme-plan-administrator', 'smaclock', (-20, 380), lambda: BG('office', 'R') + big(teaktable(218, 146, 70) + doc2(206, 80, 'รายงานแผน', '#3d7ea6') + deskclock(240, 116), 218, 1.1) + sign2(124, 'ผู้บริหารแผนรายงาน', 'ทุก 3 เดือน', '#3d7ea6')),
 ('sme-plan-administrator', 'smaremove', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + gavel(124, 116) + doc2(152, 80, 'คำร้อง', '#c0392b'), 132, 1.1) + sign2(226, 'ไม่ทำตามแผน', 'ร้องศาลได้', '#c0392b')),
 ('sme-plan-administrator', 'smavote', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(132, 146, 66) + ballotbox(132, 116) + label(158, 104, '2/3', bg='#7a5ab0', fg='#fff', fs=7), 132, 1.15) + sign2(226, 'มีคนค้านแผน', 'ต้องได้ 2 ใน 3', '#7a5ab0')),
 ('sme-rehab-crimes', 'smchide', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + bigregister(122, 116) + label(154, 106, 'แต่งยอด', bg='#c0392b', fg='#fff', fs=5.6), 132, 1.15) + sign2(226, 'แต่งยอดหนี้', 'จำคุก ≤ 5 ปี', '#c0392b')),
 ('sme-rehab-crimes', 'smcadmin', (-20, 380), lambda: BG('home', 'R') + big(safe_alarm(218), 218, 1.05) + sign2(124, 'ผู้บริหารแผนทุจริต', 'จำคุก ≤ 5 ปี', '#c0392b')),
 ('sme-rehab-crimes', 'smcreport', (-20, 380), lambda: BG('outdoor', 'L') + big(policebox(124), 124, 1.0) + sign2(226, 'เจ้าหนี้แจ้งความได้', 'นับเป็นผู้เสียหาย', '#3d7ea6')),
 ('sme-rehab-end-cancel', 'smeresult', (-20, 380), lambda: BG('gov', 'L') + big(daydial(128, '14', 'วัน', 146, '#e07f1f'), 128, 1.35) + sign2(226, 'แผนไม่สำเร็จ', 'รายงานศาลใน 14 วัน', '#e07f1f')),
 ('sme-rehab-end-cancel', 'smecancel', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(218, 146, 70) + doc2(206, 80, 'หนี้ตามแผน', '#2e8a6a') + shield(240, 112, '#2e8a6a'), 218, 1.1) + sign2(124, 'ศาลยกเลิกคำสั่ง', 'หนี้ตามแผนไม่เปลี่ยน', '#2e8a6a')),
 ('sme-rehab-end-cancel', 'smewithdraw', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + receiptlong(122, 116) + stamp(154, 116, '#2e8a6a'), 132, 1.15) + sign2(226, 'สิ่งที่ทำไปแล้ว', 'ไม่ถูกกระทบ', '#7a5ab0')),
 ('bankrupt-annul', 'bkagrounds', (-20, 380), lambda: BG('court', 'R') + big(teaktable(218, 146, 70) + fourcards(218, 116), 218, 1.2) + sign2(124, 'ยกเลิกล้มละลาย', 'ได้ 4 เหตุ', '#3d7ea6')),
 ('bankrupt-annul', 'bkadebt', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + doc2(124, 80, 'หนี้ค้างร้าน', '#c0392b') + label(154, 106, 'ยังอยู่', bg='#c0392b', fg='#fff', fs=6), 132, 1.12) + sign2(226, 'ยกเลิกเพราะเหตุ (1)(2)', 'หนี้ไม่หลุด', '#c0392b')),
 ('bankrupt-annul', 'bkaprep', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + newspaper(132, 116, 'ราชกิจจาฯ'), 132, 1.15) + sign2(226, 'ศาลยกเลิกแล้ว', 'ประกาศราชกิจจาฯ + นสพ.', '#5a5f6a')),
]

# ชุด v46 (เรื่อง 398–404)
def balance2(x, y=116):
    return (f'<path d="M{x} {y}v-40M{x-12} {y}h24" stroke="#b8902a" stroke-width="2.6"/><path d="M{x-24} {y-38}h48" stroke="#b8902a" stroke-width="2.4"/><circle cx="{x}" cy="{y-42}" r="3" fill="#e0b84a"/>'
            + ''.join(f'<path d="M{x+d} {y-38}l-8 16h16z" fill="none" stroke="#b8902a" stroke-width="1"/><path d="M{x+d-10} {y-22}q10 8 20 0z" fill="#e0b84a"/>' for d in (-22, 22)))
def magnifier2(x, y=116, t='เกินจริง'):
    return doc2(x - 6, y - 36, 'ยอดหนี้', '#c0392b') + f'<circle cx="{x+10}" cy="{y-18}" r="9" fill="#dff0fb" fill-opacity=".6" stroke="#3a3f4a" stroke-width="2.4"/><path d="M{x+16} {y-11}l8 9" stroke="#3a3f4a" stroke-width="3.4" stroke-linecap="round"/>'
def tomorrowcal(x, y=116):
    return f'<g filter="{SH}"><rect x="{x-20}" y="{y-34}" width="40" height="34" rx="3" fill="#fff"/></g><rect x="{x-20}" y="{y-34}" width="40" height="10" rx="3" fill="#e07f1f"/><text x="{x}" y="{y-26.6}" font-size="6" text-anchor="middle" fill="#fff" font-weight="700">พรุ่งนี้</text><text x="{x}" y="{y-7}" font-size="16" text-anchor="middle" fill="#3a3f4a" font-weight="900">+1</text>'
def bigstop(x, y=146, t='พักหนี้'):
    import math
    pts = ' '.join(f'{x+20*math.cos(math.radians(22.5+45*i)):.1f},{y-56+20*math.sin(math.radians(22.5+45*i)):.1f}' for i in range(8))
    return shadow(x, y, 12, .14) + f'<path d="M{x} {y}v-40" stroke="#8a8f9a" stroke-width="3.4"/><polygon points="{pts}" fill="#d9363e" stroke="#fff" stroke-width="2"/><text x="{x}" y="{y-53}" font-size="8.6" text-anchor="middle" fill="#fff" font-weight="900">{t}</text>'
RECIPES[:0] = [
 ('rehab-plan-meeting-stall', 'pmsadjourn', (-20, 380), lambda: BG('office', 'R') + big(teaktable(218, 146, 70) + tomorrowcal(218, 116), 218, 1.2) + sign2(124, 'ประชุมไม่จบวันนี้', 'นัดต่อพรุ่งนี้', '#e07f1f')),
 ('rehab-plan-meeting-stall', 'pmsnoshow', (-20, 380), lambda: BG('gov', 'L') + big(emptychairs(96, 3), 126, 1.0) + sign2(226, 'ผู้ทำแผนไม่มาอีก', 'โหวตตั้งคนใหม่', '#c0392b')),
 ('rehab-plan-meeting-stall', 'pmsnewplanner', (-20, 380), lambda: BG('home', 'L') + big(daydial(128, '45', 'วัน', 146, '#3d7ea6'), 128, 1.35) + sign2(226, 'ผู้ทำแผนคนใหม่', 'ส่งแผนใน 45 วัน', '#3d7ea6')),
 ('rehab-vote-buying-crime', 'vbxoffer', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(218, 146, 70) + ribbonenv(206, 116) + ballotbox(240, 116), 218, 1.15) + sign2(124, 'ให้เงินแลกโหวต', 'ให้ก็ผิด รับก็ผิด', '#c0392b')),
 ('rehab-vote-buying-crime', 'vbxleak', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + lockedfile(132, 116), 132, 1.15) + sign2(226, 'เปิดข้อมูลลับ', 'จำคุก ≤ 3 ปี', '#7a5ab0')),
 ('rehab-vote-buying-crime', 'vbxplanner', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + cashdrawer_open(132, 116), 132, 1.15) + sign2(226, 'ผู้ทำแผนทุจริต', 'จำคุก ≤ 5 ปี', '#c0392b')),
 ('rehab-false-claim-crime', 'fcxinflate', (-20, 380), lambda: BG('office', 'R') + big(teaktable(218, 146, 70) + magnifier2(218, 116), 218, 1.15) + sign2(124, 'ยื่นหนี้เท็จ', 'จำคุก ≤ 3 ปี', '#c0392b')),
 ('rehab-false-claim-crime', 'fcxhide', (-20, 380), lambda: BG('gov', 'L') + big(daydial(128, '15', 'วัน', 146, '#e07f1f'), 128, 1.35) + sign2(226, 'รู้ว่าหนี้เท็จ', 'แจ้งใน 15 วัน', '#e07f1f')),
 ('rehab-false-claim-crime', 'fcxreport', (-20, 380), lambda: BG('outdoor', 'L') + big(policebox(124), 124, 1.0) + sign2(226, 'เจ้าหนี้รายอื่น', 'เป็นผู้เสียหาย', '#3d7ea6')),
 ('sme-rehab-stay-rules', 'smsfreeze', (-20, 380), lambda: BG('shop', 'R') + big(bigstop(226), 226, 1.1) + sign2(124, 'ศาลรับคำร้อง', 'พักหนี้ทันที', '#c0392b')),
 ('sme-rehab-stay-rules', 'smshire', (-20, 380), lambda: BG('warehouse', 'L') + big(lathe2(126), 126, 1.15) + sign2(226, 'เครื่องเช่าซื้อ', 'ค้าง 2 งวดติด ยึดได้', '#e07f1f')),
 ('sme-rehab-stay-rules', 'smspay', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + moneybag(122, 116, 'จ่ายลับ') + label(154, 106, 'นอกแผน', bg='#c0392b', fg='#fff', fs=5.6), 132, 1.15) + sign2(226, 'จ่ายนอกการค้าปกติ', 'จำคุก ≤ 3 ปี', '#c0392b')),
 ('sme-plan-contents-approval', 'smpcheck', (-20, 380), lambda: BG('home', 'L') + big(daydial(128, '3', 'ปี', 146, '#2e8a6a'), 128, 1.35) + sign2(226, 'ระยะเวลาแผน', 'ไม่เกิน 3 ปี', '#2e8a6a')),
 ('sme-plan-contents-approval', 'smpcourt', (-20, 380), lambda: BG('court', 'R') + big(teaktable(226, 146, 70) + balance2(226, 116), 226, 1.05) + sign2(124, 'เจ้าหนี้กลุ่มเดียวกัน', 'ต้องได้เท่ากัน', '#b8902a')),
 ('sme-plan-contents-approval', 'smpobject', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + doc2(124, 80, 'คำคัดค้านแผน', '#c0392b') + label(154, 106, '≥ 3 วัน', bg='#c0392b', fg='#fff', fs=6), 132, 1.12) + sign2(226, 'ค้านแผน', 'ก่อนนัดแรก ≥ 3 วัน', '#c0392b')),
 ('rehab-creditor-committee-court', 'ccxcommittee', (-20, 380), lambda: BG('condo', 'L') + big(roundtable2(118) + emptychairs(146, 1), 126, 1.05) + sign2(226, 'ตั้งกรรมการเจ้าหนี้', 'โต้แย้ง = เจ้าพนักงานชี้', '#7a5ab0')),
 ('rehab-creditor-committee-court', 'ccxhearing', (-20, 380), lambda: BG('court', 'R') + big(daydial(226, '3', 'วัน', 146, '#3d7ea6'), 226, 1.15) + sign2(124, 'แจ้งวันพิจารณา', 'ล่วงหน้า ≥ 3 วัน', '#3d7ea6')),
 ('rehab-creditor-committee-court', 'ccxobject', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + doc2(124, 80, 'คำค้านแผน', '#e07f1f') + gavel(154, 116), 132, 1.1) + sign2(226, 'ไม่ได้รับแผน', 'ค้านต่อศาลได้', '#e07f1f')),
 ('sme-plan-binding-missing-debt', 'smbnotice', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + openedenv(132, 116), 132, 1.15) + sign2(226, 'ไม่ได้รับแจ้งแผน', 'ถามก่อนว่าผูกไหม', '#3d7ea6')),
 ('sme-plan-binding-missing-debt', 'smbclaim', (-20, 380), lambda: BG('court', 'R') + big(teaktable(218, 146, 70) + gavel(206, 116) + doc2(238, 80, 'ยกเลิกคำสั่ง', '#c0392b'), 218, 1.08) + sign2(124, 'ผิดสาระสำคัญ', 'ขอยกเลิกคำสั่ง', '#c0392b')),
 ('sme-plan-binding-missing-debt', 'smbadmin', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + nameplate(132, 116, 'ผู้บริหารแผน') + keyonring(160, 116), 132, 1.15) + sign2(226, 'อำนาจจัดการ', 'อยู่ที่ผู้บริหารแผน', '#2e8a6a')),
]

# ชุด v47 (เรื่อง 391–397)
def handcuffs(x, y=116):
    return f'<circle cx="{x-9}" cy="{y-8}" r="7" fill="none" stroke="#8a94a0" stroke-width="3"/><circle cx="{x+9}" cy="{y-8}" r="7" fill="none" stroke="#8a94a0" stroke-width="3"/><path d="M{x-2} {y-9}h4" stroke="#5a5f6a" stroke-width="2.4"/>'
def threeshops(x, y=146):
    cs = ('#e85a5a', '#3d7ea6', '#2e8a6a')
    g = ''
    for i, c in enumerate(cs):
        cx = x - 46 + i * 46
        g += shadow(cx, y, 20, .1) + f'<rect x="{cx-20}" y="{y-50}" width="40" height="50" fill="#f6efe2"/><path d="M{cx-23} {y-50}h46l-3 10h-40z" fill="{c}"/><rect x="{cx-8}" y="{y-28}" width="16" height="28" fill="#8a6a4a"/><rect x="{cx-17}" y="{y-36}" width="8" height="8" fill="#cfe4f2"/>'
    return g
def podiummic(x, y=146):
    return podium2(x, y) + mic(x + 30, y)
RECIPES[:0] = [
 ('rehab-interim-manager-deal', 'imxhandover', (-20, 380), lambda: BG('office', 'R') + big(teaktable(218, 146, 70) + keyonring(206, 116) + nameplate(240, 116, 'ผู้บริหารเดิม'), 218, 1.15) + sign2(124, 'ศาลสั่งฟื้นฟูแล้ว', 'ผู้บริหารเดิมหมดอำนาจ', '#c0392b')),
 ('rehab-interim-manager-deal', 'imxorder', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'คำสั่งศาล', '#3d7ea6') + box(156, 116, 22, 18), 132, 1.12) + sign2(226, 'ก่อนส่งของ', 'ขอดูคำสั่งศาล', '#3d7ea6')),
 ('rehab-interim-manager-deal', 'imxswitch', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + nameplate(118, 116, 'ผู้ทำแผน') + keyonring(154, 116), 132, 1.15) + sign2(226, 'ตั้งผู้ทำแผนแล้ว', 'อำนาจย้ายไป', '#2e8a6a')),
 ('rehab-planner-claws-back', 'clwletter', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + openedenv(120, 116) + label(154, 106, '14 วัน', bg='#c0392b', fg='#fff', fs=6), 132, 1.15) + sign2(226, 'ไม่ตอบใน 14 วัน', '= หนี้เด็ดขาด', '#c0392b')),
 ('rehab-planner-claws-back', 'clwpaid', (-20, 380), lambda: BG('court', 'R') + big(daydial(236, '14', 'วัน', 146, '#e07f1f'), 236, 0.95) + sign2(124, 'ถูกยืนยันหนี้', 'ค้านศาลใน 14 วัน', '#e07f1f')),
 ('rehab-planner-claws-back', 'clwrevoke', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + cashdrawer_open(124, 116) + label(156, 106, '3 เดือน', bg='#7a5ab0', fg='#fff', fs=6), 132, 1.15) + sign2(226, 'ลูกค้าจ่ายใน 3 เดือน', 'อาจถูกขอคืน', '#7a5ab0')),
 ('rehab-choose-planner-vote', 'cpvnotice', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(124, 80, 'แจ้งความประสงค์', '#3d7ea6') + deskclock(156, 116), 132, 1.12) + sign2(226, 'จะเสนอผู้ทำแผน', 'แจ้งก่อนวันประชุม', '#3d7ea6')),
 ('rehab-choose-planner-vote', 'cpvproxy', (-20, 380), lambda: BG('condo', 'R') + big(teaktable(218, 146, 70) + ballotbox(206, 116) + stamp(240, 116, '#c0392b'), 218, 1.15) + sign2(124, 'ค้านเสียงเจ้าหนี้อื่น', 'คำสั่งเป็นที่สุด', '#e07f1f')),
 ('rehab-choose-planner-vote', 'cpvtally', (-20, 380), lambda: BG('gov', 'L') + big(emptychairs(96, 3), 126, 1.0) + sign2(226, 'ลูกหนี้เสนอด้วย', 'ต้องได้ 2 ใน 3', '#7a5ab0')),
 ('rehab-cancel-effect', 'reend', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + torndoc(132, 116), 132, 1.2) + sign2(226, 'หนี้ที่ไม่ได้ยื่น', 'ลูกหนี้หลุดพ้น', '#c0392b')),
 ('rehab-cancel-effect', 'reannounce', (-20, 380), lambda: BG('office', 'R') + big(teaktable(218, 146, 70) + receiptlong(206, 116) + shield(240, 112, '#2e8a6a'), 218, 1.12) + sign2(124, 'สิ่งที่ทำไปแล้ว', 'ไม่ถูกกระทบ', '#2e8a6a')),
 ('rehab-cancel-effect', 'refail', (-20, 380), lambda: BG('outdoor', 'L') + big(auctionsign(126), 126, 1.05) + sign2(226, 'ถูกพิทักษ์เด็ดขาด', 'ยื่นขอรับชำระใหม่', '#e07f1f')),
 ('rehab-petition-hearing-objection', 'rphnews', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + newspaper(132, 116, 'นัดไต่สวน'), 132, 1.15) + sign2(226, 'ประกาศนัดไต่สวน', 'เริ่มนับถอยหลัง', '#3d7ea6')),
 ('rehab-petition-hearing-objection', 'rphobject', (-20, 380), lambda: BG('court', 'R') + big(daydial(226, '3', 'วัน', 146, '#c0392b'), 226, 1.15) + sign2(124, 'ยื่นคัดค้าน', 'ก่อนนัดแรก ≥ 3 วัน', '#c0392b')),
 ('rehab-petition-hearing-objection', 'rphcourt', (-20, 380), lambda: BG('court', 'L') + big(emptychairs(96, 3), 126, 1.0) + sign2(226, 'ไม่มาศาล', '= ไม่ติดใจค้าน', '#5a5f6a')),
 ('creditor-files-rehab', 'crftally', (-20, 380), lambda: BG('outdoor', 'R') + big(threeshops(218), 218, 0.95) + sign2(124, '3 ร้านรวมกัน', 'หนี้ ≥ 10 ล้าน', '#3d7ea6')),
 ('creditor-files-rehab', 'crfdeposit', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + cashstack(122, 116, '50,000') + coins(154, 116), 132, 1.15) + sign2(226, 'ค่าคำร้อง 1,000', '+ ประกัน 50,000', '#e07f1f')),
 ('creditor-files-rehab', 'crfwithdraw', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + doc2(124, 80, 'ขอถอนคำร้อง', '#7a5ab0') + gavel(154, 116), 132, 1.1) + sign2(226, 'จะถอนคำร้อง', 'ศาลต้องอนุญาต', '#7a5ab0')),
 ('rehab-debtor-statement-summons', 'dssmeet', (-20, 380), lambda: BG('gov', 'L') + big(podiummic(118), 126, 1.05) + sign2(226, 'เจ้าหนี้ถามได้', 'ลูกหนี้ต้องตอบ', '#3d7ea6')),
 ('rehab-debtor-statement-summons', 'dssstate', (-20, 380), lambda: BG('warehouse', 'R') + big(teaktable(218, 146, 70) + bigregister(206, 116) + box(240, 116, 22, 18), 218, 1.15) + sign2(124, 'ทรัพย์ของคนอื่น', 'ต้องลงในคำชี้แจง', '#e07f1f')),
 ('rehab-debtor-statement-summons', 'dsssummon', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + govenvelope(120, 116) + handcuffs(154, 116), 132, 1.2) + sign2(226, 'ขัดขืนหมายเรียก', 'ออกหมายจับได้', '#c0392b')),
]

# ชุด v48 (เรื่อง 384–390)
def checkboard(x, y=146, t='แผนฟื้นฟู'):
    g = shadow(x, y, 26, .12) + f'<path d="M{x-18} {y}l6-30M{x+18} {y}l-6-30" stroke="#7a5a3a" stroke-width="3"/><g filter="{SH}"><rect x="{x-30}" y="{y-94}" width="60" height="66" rx="3" fill="#fffaf0"/></g><rect x="{x-30}" y="{y-94}" width="60" height="12" rx="3" fill="#3d7ea6"/><text x="{x}" y="{y-85.4}" font-size="6.4" text-anchor="middle" fill="#fff" font-weight="700">{t}</text>'
    for i in range(4):
        g += f'<rect x="{x-24}" y="{y-76+i*11}" width="7" height="7" rx="1" fill="#fff" stroke="#8a8f9a"/><path d="M{x-23} {y-72+i*11}l2 2l4-5" stroke="#2e8a6a" stroke-width="1.6" fill="none"/><rect x="{x-13}" y="{y-74+i*11}" width="{30-(i%2)*8}" height="3" rx="1" fill="#c8ccd2"/>'
    return g
def downchart(x, y=116):
    return f'<g filter="{SH}"><rect x="{x-24}" y="{y-34}" width="48" height="34" rx="2" fill="#fff"/></g>' + ''.join(f'<rect x="{x-18+i*10}" y="{y-28+i*5}" width="7" height="{24-i*5}" fill="#6aa6d6"/>' for i in range(4)) + f'<path d="M{x-18} {y-30}l30 18" stroke="#c0392b" stroke-width="2"/><path d="M{x+12} {y-12}l-6 0M{x+12} {y-12}l-1-6" stroke="#c0392b" stroke-width="2"/>'
def fxboard(x, y=146):
    g = shadow(x, y, 28, .12) + f'<path d="M{x} {y}v-30" stroke="#5a5f6a" stroke-width="3"/><g filter="{SH}"><rect x="{x-32}" y="{y-96}" width="64" height="66" rx="3" fill="#1e2a3a"/></g>'
    for i, (c, v) in enumerate((('USD', '35.80'), ('EUR', '38.20'), ('JPY', '0.24'), ('CNY', '4.95'))):
        g += f'<text x="{x-24}" y="{y-80+i*14}" font-size="6.4" fill="#ffe08a" font-weight="700">{c}</text><text x="{x+24}" y="{y-80+i*14}" font-size="6.4" text-anchor="end" fill="#7ae0a0" font-family="monospace">{v}</text>'
    return g
def swaparrows(x, y=116):
    return coins(x - 16, y) + coins(x + 16, y) + f'<path d="M{x-12} {y-30}q12-10 24 0m-4-4l4 4l-5 2" stroke="#2e8a6a" stroke-width="2" fill="none"/><path d="M{x+12} {y-22}q-12 10-24 0m4 4l-4-4l5-2" stroke="#e07f1f" stroke-width="2" fill="none"/>'
def lockedforklift(x, y=146):
    return forklift(x) + f'<path d="M{x-30} {y-30}h60" stroke="#8a8f9a" stroke-width="2" stroke-dasharray="3 2"/><rect x="{x-6}" y="{y-36}" width="12" height="10" rx="1.4" fill="#e0b040"/><path d="M{x-4} {y-36}v-4a4 4 0 0 1 8 0v4" stroke="#8a8f9a" stroke-width="1.8" fill="none"/>'
RECIPES[:0] = [
 ('rehab-plan-vote', 'rvread', (-20, 380), lambda: BG('office', 'L') + big(checkboard(126), 126, 1.05) + sign2(226, 'แผนฟื้นฟู', 'ต้องมีรายการขั้นต่ำ', '#3d7ea6')),
 ('rehab-plan-vote', 'rvvote', (-20, 380), lambda: BG('condo', 'R') + big(teaktable(228, 146, 70) + ballotbox(216, 116) + label(248, 106, 'หนี้ 2/3', bg='#7a5ab0', fg='#fff', fs=5.6), 228, 1.0) + sign2(124, 'แต่ละกลุ่ม', 'ข้างมาก + หนี้ 2/3', '#7a5ab0')),
 ('rehab-plan-vote', 'rvfollow', (-20, 380), lambda: BG('home', 'L') + big(daydial(128, '3', 'เดือน', 146, '#2e8a6a'), 128, 1.35) + sign2(226, 'ผู้บริหารแผน', 'รายงานทุก 3 เดือน', '#2e8a6a')),
 ('rehab-stay-relief', 'rsstuck', (-20, 380), lambda: BG('warehouse', 'L') + big(lockedforklift(126), 126, 1.1) + sign2(226, 'ทรัพย์ไม่จำเป็นต่อแผน', 'ขอศาลผ่อนได้', '#e07f1f')),
 ('rehab-stay-relief', 'rsprotect', (-20, 380), lambda: BG('office', 'R') + big(teaktable(218, 146, 70) + downchart(218, 116), 218, 1.2) + sign2(124, 'หลักประกันราคาตก', 'ขอชดเชยได้', '#c0392b')),
 ('rehab-stay-relief', 'rslimit', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + hourglass(124, 116) + label(154, 106, '+1 ปี', bg='#3d7ea6', fg='#fff', fs=6.4), 132, 1.15) + sign2(226, 'อายุความครบระหว่างฟื้นฟู', 'ยืดออก 1 ปี', '#3d7ea6')),
 ('rehab-setoff-fx', 'sfboth', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + swaparrows(132, 116), 132, 1.35) + sign2(226, 'ค้างกันอยู่ก่อน', 'หักกลบได้', '#2e8a6a')),
 ('rehab-setoff-fx', 'sflate', (-20, 380), lambda: BG('home', 'R') + big(bigstop(238, 146, 'ห้ามหัก'), 238, 0.95) + sign2(124, 'ได้สิทธิหลังศาลสั่ง', 'หักกลบไม่ได้', '#c0392b')),
 ('rehab-setoff-fx', 'sffx', (-20, 380), lambda: BG('outdoor', 'L') + big(fxboard(126), 126, 1.05) + sign2(226, 'หนี้เงินตราต่างประเทศ', 'คิดเรทวันศาลสั่ง', '#3d7ea6')),
 ('rehab-plan-amend', 'pacheck', (-20, 380), lambda: BG('office', 'L') + big(daydial(128, '3', 'เดือน', 146, '#3d7ea6'), 128, 1.35) + sign2(226, 'แผนต้องส่ง', 'ภายใน 3 เดือน', '#3d7ea6')),
 ('rehab-plan-amend', 'paask', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(218, 146, 70) + doc2(206, 80, 'ขอแก้ไขแผน', '#e07f1f') + label(240, 106, '≥ 3 วัน', bg='#e07f1f', fg='#fff', fs=6), 218, 1.1) + sign2(124, 'ยื่นขอแก้แผน', 'ก่อนประชุม ≥ 3 วัน', '#e07f1f')),
 ('rehab-plan-amend', 'pavote', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(132, 146, 66) + twoforms(132, 116), 132, 1.15) + sign2(226, 'โหวตเรื่องแก้ก่อน', 'แล้วค่อยรับแผน', '#7a5ab0')),
 ('rehab-missed-claim', 'rmforgot', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + torndoc(132, 116), 132, 1.2) + sign2(226, 'ไม่ยื่นขอรับชำระ', '= หมดสิทธิ', '#c0392b')),
 ('rehab-missed-claim', 'rmsupply', (-20, 380), lambda: BG('outdoor', 'R') + big(van(218), 218, 1.0) + sign2(124, 'ส่งของหลังศาลสั่ง', 'ไม่ต้องยื่นขอรับชำระ', '#2e8a6a')),
 ('rehab-missed-claim', 'rmprep', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + newspaper(120, 116, 'ประกาศ') + receiptlong(156, 116), 132, 1.12) + sign2(226, 'ดูประกาศ', 'แยกบิลก่อน–หลัง', '#3d7ea6')),
 ('rehab-claim-objection', 'rocount', (-20, 380), lambda: BG('gov', 'L') + big(daydial(128, '14', 'วัน', 146, '#e07f1f'), 128, 1.35) + sign2(226, 'โต้แย้งหนี้คนอื่น', 'ภายใน 14 วัน', '#e07f1f')),
 ('rehab-claim-objection', 'roresult', (-20, 380), lambda: BG('office', 'R') + big(teaktable(218, 146, 70) + magnifier2(218, 116), 218, 1.15) + sign2(124, 'มีคนโต้แย้ง', 'สอบสวนแล้วสั่ง', '#3d7ea6')),
 ('rehab-claim-objection', 'rosecured', (-20, 380), lambda: BG('home', 'L') + big(safe(126), 126, 1.05) + sign2(226, 'เจ้าหนี้มีประกัน', 'ไม่ยื่นก็ได้', '#2e8a6a')),
 ('rehab-planner-removal', 'prstall', (-20, 380), lambda: BG('outdoor', 'L') + big(shopclosed(124, 146, 84), 124, 1.0) + sign2(226, 'ไม่ทำตามแผน', 'ขอศาลปลดได้', '#c0392b')),
 ('rehab-planner-removal', 'prend', (-20, 380), lambda: BG('office', 'R') + big(teaktable(218, 146, 70) + nameplate(218, 116, 'ตำแหน่งว่าง'), 218, 1.15) + sign2(124, 'ตาย ลาออก ศาลปลด', 'พ้นตำแหน่ง', '#5a5f6a')),
 ('rehab-planner-removal', 'prnew', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + gavel(124, 116) + nameplate(156, 116, 'ศาลตั้ง'), 132, 1.15) + sign2(226, 'เลือกใหม่ 2 ครั้งไม่ได้', 'ศาลตั้งให้', '#7a5ab0')),
]

# ชุด v49 (เรื่อง 377–383)
def scale_debt(x, y=146, t='≥ 2 ล้าน'):
    return (shadow(x, y, 22, .14) + f'<rect x="{x-20}" y="{y-10}" width="40" height="10" rx="2" fill="#5a6470"/><path d="M{x} {y-10}v-40" stroke="#5a6470" stroke-width="3"/><path d="M{x-30} {y-50}h60" stroke="#5a6470" stroke-width="2.6"/>'
            f'<path d="M{x-30} {y-50}l-8 14h16zM{x+30} {y-50}l-8 14h16z" fill="none" stroke="#8a94a0"/><path d="M{x-40} {y-36}q10 6 20 0z" fill="#c0392b"/><path d="M{x+20} {y-36}q10 6 20 0z" fill="#e0b84a"/>'
            + box(x - 30, y - 38, 14, 10) + box(x - 30, y - 48, 12, 9) + f'<text x="{x}" y="{y-14}" font-size="5.4" text-anchor="middle" fill="#fff" font-weight="700">{t}</text>')
def stockpile(x, y=146):
    return box(x - 24, y, 30, 24) + box(x + 8, y, 30, 24) + box(x - 8, y - 24, 30, 22) + f'<rect x="{x-22}" y="{y-58}" width="44" height="10" rx="2" fill="#c0392b"/><text x="{x}" y="{y-51}" font-size="5.6" text-anchor="middle" fill="#fff" font-weight="700">กองทรัพย์สิน</text>'
RECIPES[:0] = [
 ('sme-rehab-eligibility', 'seamount', (-20, 380), lambda: BG('shop', 'L') + big(scale_debt(126), 126, 1.15) + sign2(226, 'บุคคลธรรมดา', 'หนี้ ≥ 2 ล้าน', '#3d7ea6')),
 ('sme-rehab-eligibility', 'sestatus', (-20, 380), lambda: BG('home', 'R') + big(daydial(222, '30', 'วัน', 146, '#e07f1f'), 222, 1.15) + sign2(124, 'ทวงแล้ว 30 วัน', 'ยังไม่จ่าย', '#e07f1f')),
 ('sme-rehab-eligibility', 'seblock', (-20, 380), lambda: BG('outdoor', 'L') + big(auctionsign(126), 126, 1.05) + sign2(226, 'ถูกพิทักษ์เด็ดขาดแล้ว', '= ยื่นช้าไป', '#c0392b')),
 ('trustee-rejects-contract', 'rcletter', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + torndoc(132, 116), 132, 1.2) + sign2(226, 'สัญญาภาระเกินประโยชน์', 'เจ้าพนักงานไม่รับได้', '#e07f1f')),
 ('trustee-rejects-contract', 'rcclaim', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(218, 146, 70) + doc2(206, 80, 'ขอรับชำระหนี้', '#2e8a6a') + coins(240, 116), 218, 1.1) + sign2(124, 'ร้านเสียหาย', 'ขอรับชำระได้', '#2e8a6a')),
 ('trustee-rejects-contract', 'rcprep', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + openedenv(120, 116) + archivebox(156, 116), 132, 1.12) + sign2(226, 'จดวันที่ได้รับแจ้ง', 'รวมหลักฐานไว้', '#3d7ea6')),
 ('buy-from-bankrupt-estate', 'beoffer', (-20, 380), lambda: BG('warehouse', 'L') + big(stockpile(126), 126, 1.1) + sign2(226, 'ซื้อไม่ผ่านประมูล', 'กรรมการต้องเห็นชอบ', '#3d7ea6')),
 ('buy-from-bankrupt-estate', 'betax', (-20, 380), lambda: BG('office', 'R') + big(teaktable(218, 146, 70) + doc2(218, 80, 'ภาษีค้างปีก่อน', '#c0392b') + stamp(244, 116, '#2e8a6a'), 218, 1.1) + sign2(124, 'ผู้ซื้อทรัพย์', 'ไม่รับภาษีปีก่อน', '#2e8a6a')),
 ('buy-from-bankrupt-estate', 'besummon', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + govenvelope(132, 116), 132, 1.2) + sign2(226, 'มีของลูกหนี้อยู่', 'ต้องไปตามหมาย', '#c0392b')),
 ('bankrupt-dividend-timing', 'bdwait', (-20, 380), lambda: BG('home', 'L') + big(daydial(128, '6', 'เดือน', 146, '#2e8a6a'), 128, 1.3) + sign2(226, 'แบ่งเงิน', 'ทุกไม่เกิน 6 เดือน', '#2e8a6a')),
 ('bankrupt-dividend-timing', 'bdhold', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(218, 146, 70) + moneyjar(218, 116, 'กันไว้'), 218, 1.15) + sign2(124, 'มีข้อโต้แย้ง', 'กันส่วนไว้ก่อน', '#e07f1f')),
 ('bankrupt-dividend-timing', 'bdtrack', (-20, 380), lambda: BG('office', 'L') + big(checkboard(126, 146, 'ติดตามคดี'), 126, 1.05) + sign2(226, 'จดวันพิพากษา', 'ตามทุก 6 เดือน', '#3d7ea6')),
 ('guarantor-claim-bankrupt', 'gcworry', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + doc2(124, 80, 'สัญญาค้ำประกัน', '#7a5ab0') + piggy(156, 116), 132, 1.12) + sign2(226, 'ผู้ค้ำประกัน', 'ยื่นไว้ก่อนได้', '#7a5ab0')),
 ('guarantor-claim-bankrupt', 'gcfull', (-20, 380), lambda: BG('gov', 'R') + big(bigstop(238, 146, 'ซ้ำ'), 238, 0.95) + sign2(124, 'เจ้าหนี้ยื่นเต็มแล้ว', 'ผู้ค้ำยื่นไม่ได้', '#c0392b')),
 ('guarantor-claim-bankrupt', 'gcprep', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + bigphone2(124, 116, 'ยื่นหรือยัง?') + hourglass(156, 116), 132, 1.2) + sign2(226, 'ถามเจ้าหนี้', 'แล้วยื่นให้ทัน', '#3d7ea6')),
 ('bankrupt-dividend-objection', 'bodcheck', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + magnifier2(132, 116), 132, 1.15) + sign2(226, 'ไม่คัดค้านบัญชี', '= เป็นที่สุด', '#e07f1f')),
 ('bankrupt-dividend-objection', 'bodobject', (-20, 380), lambda: BG('court', 'R') + big(daydial(226, '7', 'วัน', 146, '#c0392b'), 226, 1.1) + sign2(124, 'ไม่พอใจคำสั่ง', 'ร้องศาลใน 7 วัน', '#c0392b')),
 ('bankrupt-dividend-objection', 'bodprep', (-20, 380), lambda: BG('gov', 'L') + big(daydial(110, '7', 'วัน', 146, '#3d7ea6') + daydial(150, '7', 'วัน', 146, '#c0392b'), 130, 1.05) + sign2(226, 'ค้าน 7 วัน', 'ร้องศาลอีก 7 วัน', '#7a5ab0')),
 ('sme-rehab-petition', 'spcontent', (-20, 380), lambda: BG('office', 'L') + big(checkboard(126, 146, 'แผน SME'), 126, 1.05) + sign2(226, 'ยื่นคำร้อง', 'แนบแผนมาเลย', '#3d7ea6')),
 ('sme-rehab-petition', 'spfee', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(228, 146, 70) + cashstack(216, 116, '10,000') + coins(250, 116), 228, 1.0) + sign2(124, 'ค่าคำร้อง 1,000', '+ ประกัน 10,000', '#e07f1f')),
 ('sme-rehab-petition', 'sphearing', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + balance2(132, 116), 132, 1.15) + sign2(226, 'ศาลดู', 'สุจริต + แผนเข้าเกณฑ์', '#2e8a6a')),
]

# ชุด v50 (เรื่อง 370–376)
def handsup(x, y=146):
    g = ''
    for i in range(4):
        cx = x - 36 + i * 24
        g += f'<path d="M{cx} {y}v-{40+(i%2)*8}" stroke="{("#f2c8a0", "#d8a878", "#e8b890", "#c89068")[i]}" stroke-width="7" stroke-linecap="round"/><circle cx="{cx}" cy="{y-44-(i%2)*8}" r="5.4" fill="{("#f2c8a0", "#d8a878", "#e8b890", "#c89068")[i]}"/>'
    return g + f'<rect x="{x-46}" y="{y-14}" width="92" height="14" rx="3" fill="#5a6a8a"/><text x="{x}" y="{y-4}" font-size="6" text-anchor="middle" fill="#fff">ยกมือ?</text>'
def threeverdict(x, y=116):
    cs = (('ยก', '#c0392b'), ('เต็ม', '#2e8a6a'), ('บางส่วน', '#e07f1f'))
    return ''.join(f'<g filter="{SH}"><rect x="{x-36+i*25}" y="{y-22}" width="22" height="20" rx="2" fill="{c}"/></g><text x="{x-25+i*25}" y="{y-9}" font-size="5.4" text-anchor="middle" fill="#fff" font-weight="700">{t}</text>' for i, (t, c) in enumerate(cs))
def votebooth(x, y=146):
    return (shadow(x, y, 26, .14) + f'<rect x="{x-26}" y="{y-86}" width="52" height="86" fill="#3d5a8a"/><rect x="{x-22}" y="{y-80}" width="44" height="80" fill="#e8eef6"/>'
            f'<path d="M{x-22} {y-80}q6 30 2 80h-2zM{x+22} {y-80}q-6 30-2 80h2z" fill="#c0392b"/>' + ''.join(f'<path d="M{x-16+i*8} {y-80}q2 40 0 80" stroke="#a83228" stroke-width="1" fill="none"/>' for i in range(5))
            + f'<path d="M{x-22} {y-80}h44" stroke="#c0392b" stroke-width="6"/><rect x="{x-20}" y="{y-98}" width="40" height="12" rx="2" fill="#2e8a6a"/><text x="{x}" y="{y-89.6}" font-size="6.4" text-anchor="middle" fill="#fff" font-weight="700">ลงคะแนนลับ</text>')
RECIPES[:0] = [
 ('bankrupt-business-continue', 'bcnews', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + newspaper(132, 116, 'พิทักษ์ทรัพย์'), 132, 1.15) + sign2(226, 'มีผลทันที', 'ตั้งแต่วันพิทักษ์ทรัพย์', '#c0392b')),
 ('bankrupt-business-continue', 'bcmanager', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(228, 146, 70) + nameplate(216, 116, 'ผู้จัดการ') + keyonring(250, 116), 228, 1.0) + sign2(124, 'คนจัดการร้าน', 'เจ้าพนักงาน / ผู้จัดการ', '#3d7ea6')),
 ('bankrupt-business-continue', 'bcsafe', (-20, 380), lambda: BG('outdoor', 'L') + big(stall(124), 124, 1.0) + sign2(226, 'ส่งของต่อ', 'ถามอำนาจ เก็บเงินไว', '#2e8a6a')),
 ('company-debenture-preferred', 'cdbond', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + sharecerts(132, 116), 132, 1.2) + sign2(226, 'บริษัทจำกัด', 'ออกหุ้นกู้ไม่ได้', '#c0392b')),
 ('company-debenture-preferred', 'cdoffer', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(228, 146, 70) + doc2(218, 84, 'หนังสือชี้ชวน', '#3d7ea6') + stamp(250, 116, '#3d7ea6'), 228, 1.0) + sign2(124, 'หนังสือเสนอขาย', 'ลงวันที่ + กรรมการเซ็น', '#3d7ea6')),
 ('company-debenture-preferred', 'cdpref', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + lockedfile(132, 116), 132, 1.2) + sign2(226, 'หุ้นบุริมสิทธิ', 'ห้ามแก้ภายหลัง', '#7a5ab0')),
 ('bankrupt-vs-enforcement', 'beauction', (-20, 380), lambda: BG('outdoor', 'L') + big(auctionsign(126), 126, 1.05) + sign2(226, 'ขายยังไม่บริบูรณ์', 'ยันกองทรัพย์ไม่ได้', '#c0392b')),
 ('bankrupt-vs-enforcement', 'behold', (-20, 380), lambda: BG('warehouse', 'R') + big(sealedcrates(214), 214, 1.0) + sign2(124, 'ยึดแล้วยังไม่ขาย', 'ส่งต่อเจ้าพนักงาน', '#e07f1f')),
 ('bankrupt-vs-enforcement', 'berace', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + gavel(124, 116) + shield(156, 112, '#2e8a6a'), 132, 1.15) + sign2(226, 'ขายบริบูรณ์ก่อน', '= ปลอดภัย', '#2e8a6a')),
 ('bankrupt-composition-vote', 'bcvote', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + envelopes3(132), 132, 1.15) + sign2(226, 'ไปประชุมไม่ได้', 'โหวตเป็นหนังสือ', '#3d7ea6')),
 ('bankrupt-composition-vote', 'bccourt', (-20, 380), lambda: BG('outdoor', 'R') + big(courtfront(218, 146, 96), 218, 0.95) + sign2(124, 'โหวตรับแล้ว', 'ยังค้านต่อศาลได้', '#e07f1f')),
 ('bankrupt-composition-vote', 'bcafter', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(124, 80, 'สัญญาค้ำ', '#7a5ab0') + keyonring(156, 116), 132, 1.12) + sign2(226, 'ประนอมหนี้แล้ว', 'ผู้ค้ำไม่หลุด', '#7a5ab0')),
 ('proxy-form-secret-ballot', 'pbform', (-20, 380), lambda: BG('office', 'L') + big(checkboard(126, 146, 'ใบมอบฉันทะ'), 126, 1.05) + sign2(226, 'ใบมอบฉันทะ', 'วันที่ + ลายเซ็น + 3 รายการ', '#3d7ea6')),
 ('proxy-form-secret-ballot', 'pbvote', (-20, 380), lambda: BG('condo', 'R') + big(votebooth(222), 222, 1.0) + sign2(124, 'ไม่เชื่อผลยกมือ', 'ขอลงคะแนนลับได้', '#7a5ab0')),
 ('proxy-form-secret-ballot', 'pbprep', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + ballotbox(122, 116) + doc2(154, 80, 'มอบฉันทะ', '#2e8a6a'), 132, 1.12) + sign2(226, 'เตรียมใบมอบฉันทะ', 'ขอคะแนนลับให้ทัน', '#2e8a6a')),
 ('bankrupt-claim-rent-interest', 'brrent', (-20, 380), lambda: BG('outdoor', 'L') + big(stall(124, 146, '#3d7ea6'), 124, 1.0) + sign2(226, 'ค่าเช่าแผง', 'คิดถึงวันพิทักษ์', '#3d7ea6')),
 ('bankrupt-claim-rent-interest', 'brinterest', (-20, 380), lambda: BG('office', 'R') + big(teaktable(218, 146, 70) + downchart(218, 116), 218, 1.15) + sign2(124, 'ดอกเบี้ยหลังพิทักษ์', 'ขอไม่ได้', '#c0392b')),
 ('bankrupt-claim-rent-interest', 'brprep', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + calc(120, 104) + receiptlong(154, 116), 132, 1.15) + sign2(226, 'คิดยอดหนี้', 'ถึงวันพิทักษ์ทรัพย์', '#e07f1f')),
 ('bankrupt-claim-objection', 'bocheck', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + magnifier2(132, 116), 132, 1.15) + sign2(226, 'ไปวันตรวจคำขอ', 'โต้แย้งได้', '#3d7ea6')),
 ('bankrupt-claim-objection', 'boresult', (-20, 380), lambda: BG('court', 'R') + big(teaktable(218, 146, 70) + threeverdict(218, 116), 218, 1.2) + sign2(124, 'เจ้าพนักงานสั่ง', 'ยก / เต็ม / บางส่วน', '#7a5ab0')),
 ('bankrupt-claim-objection', 'boprep', (-20, 380), lambda: BG('home', 'L') + big(daydial(128, '14', 'วัน', 146, '#e07f1f'), 128, 1.3) + sign2(226, 'รวมหลักฐาน', 'คัดค้านใน 14 วัน', '#e07f1f')),
]

# ชุด v51 (เรื่อง 363–369)
def bigcheque2(x, y=116, note='', crossed=False):
    g = (f'<g filter="{SH}"><rect x="{x-30}" y="{y-24}" width="60" height="24" rx="2" fill="#eaf6ee"/></g><rect x="{x-30}" y="{y-24}" width="60" height="5" rx="2" fill="#2e8a6a"/>'
         f'<text x="{x-26}" y="{y-13}" font-size="4.4" fill="#2e6a4a" font-weight="700">เช็ค</text><path d="M{x-26} {y-8}h30M{x+8} {y-8}h16" stroke="#9ab8a6" stroke-width="1"/><path d="M{x+6} {y-14}q4-4 8 0t8 0" stroke="#3d7ea6" fill="none" stroke-width=".9"/>')
    if crossed:
        g += f'<path d="M{x-14} {y-24}l-8 24M{x-6} {y-24}l-8 24" stroke="#c0392b" stroke-width="1.3"/>'
    if note:
        g += f'<rect x="{x-2}" y="{y-36}" width="34" height="10" rx="2" fill="#c0392b"/><text x="{x+15}" y="{y-29}" font-size="5" text-anchor="middle" fill="#fff" font-weight="700">{note}</text>'
    return g
def handshake2(x, y=116):
    return (f'<path d="M{x-30} {y-10}h14l10-8h8" stroke="#3d7ea6" stroke-width="9" stroke-linecap="round" fill="none"/><path d="M{x+30} {y-10}h-14l-10-8h-6" stroke="#e07f1f" stroke-width="9" stroke-linecap="round" fill="none"/>'
            f'<ellipse cx="{x}" cy="{y-18}" rx="10" ry="6" fill="#f2c8a0"/><path d="M{x-6} {y-21}v6M{x-2} {y-22}v7M{x+2} {y-22}v7M{x+6} {y-21}v6" stroke="#d8a878" stroke-width=".9"/>')
def tombstone_frame(x, y=116):
    return f'<path d="M{x} {y}v-4M{x-10} {y}h20" stroke="#5a4a3a" stroke-width="2.4"/><g filter="{SH}"><rect x="{x-14}" y="{y-38}" width="28" height="34" rx="2" fill="#2a2a32"/></g><rect x="{x-10}" y="{y-34}" width="20" height="26" fill="#d8d8d8"/><circle cx="{x}" cy="{y-25}" r="5" fill="#9a9a9a"/><path d="M{x-7} {y-10}q7-10 14 0" fill="#9a9a9a"/><path d="M{x-14} {y-38}l6 6M{x+14} {y-38}l-6 6" stroke="#2a2a32" stroke-width="3"/>'
RECIPES[:0] = [
 ('cheque-expired-debt-remains', 'cedrawer', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + bigcheque2(124, 116, 'ขาดอายุ') + receiptlong(160, 116), 132, 1.15) + sign2(226, 'เช็คหมดสิทธิ', '≠ หนี้ค่าของหาย', '#e07f1f')),
 ('cheque-expired-debt-remains', 'cepause', (-20, 380), lambda: BG('office', 'R') + big(teaktable(236, 146, 66) + hourglass(224, 116) + nameplate(254, 116, 'คนนั้น'), 236, 0.95) + sign2(124, 'อายุความสะดุดกับใคร', 'มีผลแค่คนนั้น', '#7a5ab0')),
 ('cheque-expired-debt-remains', 'ceprep', (-20, 380), lambda: BG('home', 'L') + big(checkboard(126, 146, 'กันเช็คหมดอายุ'), 126, 1.05) + sign2(226, 'ขึ้นเงินเร็ว', 'เก็บใบส่งของไว้', '#2e8a6a')),
 ('limited-partner-rival-shop', 'lrrival', (-20, 380), lambda: BG('outdoor', 'L') + big(twoshops(124), 126, 0.95) + sign2(226, 'หุ้นส่วนจำกัดความรับผิด', 'เปิดร้านแข่งได้', '#e07f1f')),
 ('limited-partner-rival-shop', 'lrsell', (-20, 380), lambda: BG('office', 'R') + big(teaktable(226, 146, 70) + sharecerts(214, 116) + coins(248, 116), 226, 1.05) + sign2(124, 'โอนหุ้นของตัวเอง', 'ไม่ต้องขอใคร', '#3d7ea6')),
 ('limited-partner-rival-shop', 'lrdeal', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + handshake2(124, 116) + doc2(160, 80, 'ข้อจำกัด', '#2e8a6a'), 132, 1.1) + sign2(226, 'ตกลงข้อห้าม', 'เขียนไว้ก่อน', '#2e8a6a')),
 ('lost-cheque-notify', 'lcstolen', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + openedenv(120, 116) + bigphone2(154, 116, 'เช็คหาย!'), 132, 1.15) + sign2(226, 'เช็คหาย/ถูกขโมย', 'แจ้งเป็นหนังสือทันที', '#c0392b')),
 ('lost-cheque-notify', 'lcreissue', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(236, 146, 66) + bigcheque2(236, 116, 'ใบใหม่'), 236, 0.95) + sign2(124, 'หายก่อนถึงกำหนด', 'ขอใบใหม่ได้', '#2e8a6a')),
 ('lost-cheque-notify', 'lcsafe', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + camera(118, 116) + bigcheque2(152, 116, '', True), 132, 1.15) + sign2(226, 'ถ่ายรูป + ขีดคร่อม', 'แล้วรีบฝาก', '#3d7ea6')),
 ('bearer-share-certificate', 'bsissue', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'ข้อบังคับบริษัท', '#3d7ea6') + cashstack(156, 116, 'เต็ม'), 132, 1.1) + sign2(226, 'ออกหุ้นผู้ถือ', 'ข้อบังคับให้ + จ่ายเต็ม', '#3d7ea6')),
 ('bearer-share-certificate', 'bshandover', (-20, 380), lambda: BG('home', 'R') + big(teaktable(226, 146, 70) + handshake2(214, 116) + sharecerts(246, 116), 226, 1.05) + sign2(124, 'ส่งมอบใบหุ้น', '= โอนแล้ว', '#2e8a6a')),
 ('bearer-share-certificate', 'bsdirector', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + nameplate(120, 116, 'กรรมการ') + sharecerts(154, 116), 132, 1.15) + sign2(226, 'หุ้นคุณสมบัติกรรมการ', 'ต้องระบุชื่อ', '#7a5ab0')),
 ('limited-capital-cut-creditor', 'lkcut', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + downchart(132, 116), 132, 1.2) + sign2(226, 'ลดทุนยังไม่จด', 'ยันร้านไม่ได้', '#c0392b')),
 ('limited-capital-cut-creditor', 'lkdate', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(226, 146, 70) + doc2(216, 84, 'จดลดทุน', '#3d7ea6') + stamp(248, 116, '#3d7ea6'), 226, 1.05) + sign2(124, 'มีผลแค่', 'หนี้หลังวันจด', '#3d7ea6')),
 ('limited-capital-cut-creditor', 'lkprep', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + receiptlong(120, 116) + receiptlong(150, 116), 132, 1.15) + sign2(226, 'แยกบิล', 'ก่อน–หลังวันจด', '#e07f1f')),
 ('limited-partner-bankrupt', 'lbshares', (-20, 380), lambda: BG('warehouse', 'L') + big(stockpile(126), 126, 1.1) + sign2(226, 'หุ้นของคนล้มละลาย', 'ขายเข้ากองทรัพย์', '#e07f1f')),
 ('limited-partner-bankrupt', 'lbofficer', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(236, 146, 66) + govenvelope(224, 116) + nameplate(254, 116, 'จพท.'), 236, 0.95) + sign2(124, 'ติดต่อ', 'เจ้าพนักงานพิทักษ์ทรัพย์', '#3d7ea6')),
 ('limited-partner-bankrupt', 'lbliquidate', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + calc(120, 104) + archivebox(156, 116), 132, 1.15) + sign2(226, 'หุ้นส่วนจำกัดฯ', 'เป็นผู้ชำระบัญชีได้', '#2e8a6a')),
 ('limited-partner-dies', 'ldshop', (-20, 380), lambda: BG('outdoor', 'L') + big(stall(124, 146, '#2e8a6a'), 124, 1.0) + sign2(226, 'หุ้นส่วนจำกัดฯ ตาย', 'ห้างไม่ต้องเลิก', '#2e8a6a')),
 ('limited-partner-dies', 'ldheir', (-20, 380), lambda: BG('home', 'R') + big(teaktable(226, 146, 70) + tombstone_frame(212, 116) + sharecerts(246, 116), 226, 1.05) + sign2(124, 'ทายาท', 'เป็นหุ้นส่วนแทน', '#5a5f6a')),
 ('limited-partner-dies', 'ldplan', (-20, 380), lambda: BG('office', 'L') + big(checkboard(126, 146, 'สัญญาห้าง'), 126, 1.05) + sign2(226, 'เรื่องหุ้นส่วนตาย', 'เขียนสัญญาไว้ก่อน', '#3d7ea6')),
]

# ชุด v52 (เรื่อง 356–362)
def closeddoor(x, y=146, t='พิจารณาลับ'):
    return (shadow(x, y, 26, .14) + f'<rect x="{x-28}" y="{y-92}" width="56" height="92" fill="#6a4426"/><rect x="{x-24}" y="{y-88}" width="23" height="88" fill="#8a5a32"/><rect x="{x+1}" y="{y-88}" width="23" height="88" fill="#8a5a32"/>'
            f'<circle cx="{x-4}" cy="{y-44}" r="2" fill="#e0c080"/><circle cx="{x+4}" cy="{y-44}" r="2" fill="#e0c080"/><rect x="{x-22}" y="{y-74}" width="44" height="13" rx="2" fill="#c0392b"/><text x="{x}" y="{y-65}" font-size="6.4" text-anchor="middle" fill="#fff" font-weight="700">{t}</text>')
def shopsign2(x, y=146, t='ร้านสมชาย', cross=False):
    g = shadow(x, y, 30, .14) + f'<path d="M{x-24} {y}v-50M{x+24} {y}v-50" stroke="#5a5f6a" stroke-width="3"/><g filter="{SH}"><rect x="{x-38}" y="{y-74}" width="76" height="26" rx="3" fill="#f2c832"/></g><text x="{x}" y="{y-57}" font-size="9" text-anchor="middle" fill="#5a3a12" font-weight="900">{t}</text>'
    if cross:
        g += f'<path d="M{x-34} {y-72}l68 22M{x+34} {y-72}l-68 22" stroke="#c0392b" stroke-width="3" stroke-linecap="round" opacity=".9"/>'
    return g
def mergeshops(x, y=146):
    return (shadow(x, y, 46, .12) + f'<rect x="{x-46}" y="{y-44}" width="32" height="44" fill="#f6efe2"/><path d="M{x-48} {y-44}h36l-2 8h-32z" fill="#3d7ea6"/><rect x="{x+14}" y="{y-44}" width="32" height="44" fill="#f6efe2"/><path d="M{x+12} {y-44}h36l-2 8h-32z" fill="#e07f1f"/>'
            f'<path d="M{x-10} {y-26}h8m-3-4l3 4l-3 4M{x+10} {y-26}h-8m3-4l-3 4l3 4" stroke="#2e8a6a" stroke-width="2" fill="none"/><rect x="{x-14}" y="{y-70}" width="28" height="14" rx="3" fill="#7a5ab0"/><text x="{x}" y="{y-60}" font-size="5.6" text-anchor="middle" fill="#fff" font-weight="700">ห้างใหม่</text>')
RECIPES[:0] = [
 ('closed-hearing-shop', 'chopen', (-20, 380), lambda: BG('outdoor', 'L') + big(courtfront(126, 146, 96), 126, 0.95) + sign2(226, 'พิจารณาคดี', 'หลักคือเปิดเผย', '#3d7ea6')),
 ('closed-hearing-shop', 'chclose', (-20, 380), lambda: BG('court', 'R') + big(closeddoor(226), 226, 0.95) + sign2(124, 'ห้ามเข้าฟัง', 'ห้ามเผยแพร่', '#c0392b')),
 ('closed-hearing-shop', 'chprep', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + recipebook(122, 116) + lockedfile(156, 116), 132, 1.15) + sign2(226, 'ขอลับ', 'เฉพาะส่วนที่ลับ', '#7a5ab0')),
 ('limited-partner-claims-more', 'lcboast', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + bigphone2(124, 116, 'ลงทุน 5 ล้าน!') + cashstack(156, 116, '?'), 132, 1.15) + sign2(226, 'อวดว่าลงเท่าไร', 'รับผิดเท่านั้น', '#e07f1f')),
 ('limited-partner-claims-more', 'lcwhat', (-20, 380), lambda: BG('office', 'R') + big(teaktable(236, 146, 66) + coinstacks(224, 116) + box(254, 116, 20, 16), 236, 0.95) + sign2(124, 'ลงหุ้นจำกัดฯ', 'เป็นเงิน/ทรัพย์สิน', '#3d7ea6')),
 ('limited-partner-claims-more', 'lcproof', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + camera(120, 116) + doc2(154, 80, 'ทะเบียนห้าง', '#2e8a6a'), 132, 1.1) + sign2(226, 'แคปไว้', 'เทียบทะเบียน', '#2e8a6a')),
 ('partner-sells-profit', 'spsell', (-20, 380), lambda: BG('outdoor', 'L') + big(stall(124, 146, '#e07f1f'), 124, 1.0) + sign2(226, 'ขายส่วนกำไร', 'คนซื้อไม่เป็นหุ้นส่วน', '#e07f1f')),
 ('partner-sells-profit', 'spsalary', (-20, 380), lambda: BG('office', 'R') + big(teaktable(236, 146, 66) + doc2(226, 84, 'บำเหน็จ', '#3d7ea6') + moneybag(256, 116, ''), 236, 0.95) + sign2(124, 'ผู้จัดการขอเงินเดือน', 'ต้องตกลงไว้', '#3d7ea6')),
 ('partner-sells-profit', 'spdeal', (-20, 380), lambda: BG('home', 'L') + big(checkboard(126, 146, 'ข้อตกลงหุ้นส่วน'), 126, 1.05) + sign2(226, 'เขียนให้ชัด', 'กำไร เงินเดือน โอนสิทธิ', '#2e8a6a')),
 ('silent-partner-share', 'sfdeal', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + handshake2(132, 116), 132, 1.2) + sign2(226, 'ไม่มีชื่อในดีล', 'ยังขอส่วนแบ่งได้', '#2e8a6a')),
 ('silent-partner-share', 'sfsue', (-20, 380), lambda: BG('court', 'R') + big(bigstop(238, 146, 'คนนอก'), 238, 0.95) + sign2(124, 'หุ้นส่วนลับฟ้องคนนอก', 'ใช้สิทธิไม่ได้', '#c0392b')),
 ('silent-partner-share', 'sfprep', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'สัญญาในนามร้าน', '#3d7ea6') + stamp(156, 116, '#3d7ea6'), 132, 1.1) + sign2(226, 'เซ็นในนามร้าน', 'เก็บหลักฐานไว้', '#3d7ea6')),
 ('partner-personal-creditor', 'pcshop', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + piggy(124, 116) + label(154, 106, 'กำไร', bg='#2e8a6a', fg='#fff', fs=6), 132, 1.15) + sign2(226, 'ห้างยังอยู่', 'ยึดได้แค่ส่วนกำไร', '#2e8a6a')),
 ('partner-personal-creditor', 'pcdissolve', (-20, 380), lambda: BG('warehouse', 'R') + big(stockpile(224), 224, 1.0) + sign2(124, 'ห้างเลิกแล้ว', 'ยึดถึงหุ้นในทรัพย์', '#e07f1f')),
 ('partner-personal-creditor', 'pcsplit', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + box(118, 116, 22, 18) + piggy(152, 116, '#7ab8e8'), 132, 1.15) + sign2(226, 'ทรัพย์ห้าง', '≠ ทรัพย์ส่วนตัว', '#7a5ab0')),
 ('partnership-merge-creditor', 'mcletter', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + openedenv(132, 116), 132, 1.2) + sign2(226, 'ห้างจะควบรวม', 'ต้องแจ้งเจ้าหนี้', '#3d7ea6')),
 ('partnership-merge-creditor', 'mcobject', (-20, 380), lambda: BG('office', 'R') + big(teaktable(236, 146, 66) + moneybag(224, 116, 'ใช้หนี้') + shield(254, 112, '#2e8a6a'), 236, 0.95) + sign2(124, 'เจ้าหนี้คัดค้าน', 'ใช้หนี้หรือให้ประกัน', '#e07f1f')),
 ('partnership-merge-creditor', 'mcnew', (-20, 380), lambda: BG('outdoor', 'L') + big(mergeshops(126), 126, 1.05) + sign2(226, 'ห้างใหม่', 'รับหนี้เดิมไปด้วย', '#7a5ab0')),
 ('ex-partner-name-shop', 'enname', (-20, 380), lambda: BG('outdoor', 'L') + big(shopsign2(126, 146, 'ห้างสมชาย', True), 126, 1.0) + sign2(226, 'ออกจากหุ้นส่วนแล้ว', 'ขอให้งดใช้ชื่อได้', '#c0392b')),
 ('ex-partner-name-shop', 'enrisk', (-20, 380), lambda: BG('shop', 'R') + big(shopsign2(232, 146, 'ห้างสมชาย'), 232, 0.9) + sign2(124, 'ชื่อยังติดอยู่', 'คนยังเข้าใจผิด', '#e07f1f')),
 ('ex-partner-name-shop', 'enclose', (-20, 380), lambda: BG('office', 'L') + big(checkboard(126, 146, 'ถอนชื่อ'), 126, 1.05) + sign2(226, 'ส่งหนังสือ แก้ทะเบียน', 'แจ้งคู่ค้า', '#2e8a6a')),
]

# ชุด v53 (เรื่อง 349–355)
def tilestack(x, y=146):
    cs = ('#e8e2d6', '#cfd8e0', '#e0c8b0', '#d8e6d0')
    g = shadow(x, y, 34, .12) + f'<rect x="{x-36}" y="{y-6}" width="72" height="6" fill="#a07a4a"/>'
    for r in range(5):
        for j in range(2):
            g += f'<rect x="{x-34+j*35}" y="{y-12-r*7}" width="33" height="6" rx=".8" fill="{cs[(r+j)%4]}" stroke="#a8a296" stroke-width=".6"/>'
    return g + f'<g transform="rotate(-8 {x+26} {y-60})"><rect x="{x+10}" y="{y-68}" width="30" height="30" fill="{cs[2]}" stroke="#a8a296"/><path d="M{x+10} {y-53}h30M{x+25} {y-68}v30" stroke="#fff"/></g>'
def weekendcal(x, y=116):
    g = f'<g filter="{SH}"><rect x="{x-30}" y="{y-36}" width="60" height="36" rx="3" fill="#fff"/></g><rect x="{x-30}" y="{y-36}" width="60" height="9" rx="3" fill="#3d7ea6"/>'
    for i, d in enumerate(('จ', 'อ', 'พ', 'พฤ', 'ศ', 'ส', 'อา')):
        hl = i >= 5
        g += f'<rect x="{x-27+i*8}" y="{y-24}" width="7" height="18" rx="1" fill="{"#f6c8c8" if hl else "#f2f2ee"}"/><text x="{x-23.5+i*8}" y="{y-17}" font-size="3.4" text-anchor="middle" fill="{"#c0392b" if hl else "#5a5f6a"}" font-weight="700">{d}</text>'
    return g + f'<circle cx="{x+20}" cy="{y-11}" r="3.6" fill="none" stroke="#c0392b" stroke-width="1.2"/>'
def filetower(x, y=116):
    cs = ('#3d7ea6', '#e07f1f', '#2e8a6a', '#c0392b', '#7a5ab0', '#e8c040')
    return ''.join(f'<rect x="{x-14+(i%2)*3}" y="{y-6-i*6}" width="28" height="5.4" rx="1" fill="{cs[i%6]}"/>' for i in range(9)) + ''.join(f'<rect x="{x+18+(i%2)*2}" y="{y-6-i*6}" width="24" height="5.4" rx="1" fill="{cs[(i+3)%6]}"/>' for i in range(6))
RECIPES[:0] = [
 ('case-struck-off', 'sotile', (-20, 380), lambda: BG('shop', 'L') + big(tilestack(126), 126, 1.15) + sign2(226, 'จำหน่ายคดี', '≠ ศาลตัดสินว่าแพ้', '#3d7ea6')),
 ('case-struck-off', 'sodeath', (-20, 380), lambda: BG('home', 'R') + big(teaktable(236, 146, 66) + tombstone_frame(224, 116) + archivebox(254, 116), 236, 0.95) + sign2(124, 'คู่ความตาย/โอนศาล', 'จำหน่ายคดีได้', '#5a5f6a')),
 ('case-struck-off', 'sokeep', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + weekendcal(124, 116) + deskclock(160, 116), 132, 1.12) + sign2(226, 'ไม่อยากถูกจำหน่าย', 'ไปศาล + ทำตามสั่ง', '#2e8a6a')),
 ('court-efiling-shop', 'efonline', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + bigphone2(122, 116, 'ยื่นสำเร็จ') + openedenv(152, 116), 128, 0.95) + sign2(226, 'ยื่นออนไลน์ได้', 'ตามข้อกำหนดศาล', '#3d7ea6')),
 ('court-efiling-shop', 'efcounter', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(236, 146, 66) + doc2(226, 84, 'คำร้อง', '#e07f1f') + stamp(256, 116, '#e07f1f'), 236, 0.95) + sign2(124, 'ยื่นที่เจ้าหน้าที่', 'หรือระหว่างพิจารณา', '#e07f1f')),
 ('court-efiling-shop', 'efverbal', (-20, 380), lambda: BG('court', 'L') + big(podiummic(118), 126, 1.05) + sign2(226, 'บางเรื่อง', 'ขอศาลด้วยวาจาได้', '#7a5ab0')),
 ('company-authority-sue', 'casign', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + magnifier2(132, 116), 132, 1.15) + sign2(226, 'คนเซ็นฟ้อง', 'ตรวจอำนาจกรรมการ', '#e07f1f')),
 ('company-authority-sue', 'capetition', (-20, 380), lambda: BG('court', 'R') + big(teaktable(236, 146, 66) + twoforms(236, 116), 236, 1.0) + sign2(124, 'คำร้องโต้อำนาจ', 'ยื่นพร้อมคำให้การ', '#3d7ea6')),
 ('company-authority-sue', 'caown', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + nameplate(120, 116, 'กรรมการ') + stamp(154, 116, '#2e8a6a'), 132, 1.15) + sign2(226, 'ร้านฟ้องเอง', 'เซ็นให้ถูกคน', '#2e8a6a')),
 ('court-inspect-expert', 'ipoven', (-20, 380), lambda: BG('bakery', 'L') + big(lathe2(126), 126, 1.15) + sign2(226, 'เครื่องยกไปศาลไม่ได้', 'ศาลไปตรวจได้', '#e07f1f')),
 ('court-inspect-expert', 'ipexpert', (-20, 380), lambda: BG('warehouse', 'R') + big(teaktable(236, 146, 66) + doc2(226, 84, 'ผู้เชี่ยวชาญ', '#3d7ea6') + hardhat(256, 116), 236, 0.95) + sign2(124, 'คู่ความตกลง', 'ตั้งผู้เชี่ยวชาญได้', '#3d7ea6')),
 ('court-inspect-expert', 'ipreport', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'รายงาน', '#2e8a6a') + calc(156, 104), 132, 1.1) + sign2(226, 'อ่านรายงานแล้ว', 'ขอความเห็นเพิ่มได้', '#2e8a6a')),
 ('court-hearing-schedule', 'htweekend', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + weekendcal(132, 116), 132, 1.25) + sign2(226, 'เรื่องฉุกเฉิน', 'นัดวันหยุดก็ได้', '#c0392b')),
 ('court-hearing-schedule', 'htpostpone', (-20, 380), lambda: BG('court', 'R') + big(teaktable(236, 146, 66) + filetower(226, 116), 236, 0.95) + sign2(124, 'คดีล้นศาล', 'เลื่อนนัดได้', '#e07f1f')),
 ('court-hearing-schedule', 'htready', (-20, 380), lambda: BG('office', 'L') + big(luggage_trolley(110) + archivebox(150), 128, 1.0) + sign2(226, 'พร้อมทุกนัด', 'เผื่อถูกเลื่อน', '#2e8a6a')),
 ('enforcement-cost-deposit', 'edorder', (-20, 380), lambda: BG('outdoor', 'L') + big(usedcar(124, 146, '#5a8ac8'), 124, 1.0) + sign2(226, 'จะยึดรถลูกหนี้', 'ต้องวางค่าใช้จ่าย', '#3d7ea6')),
 ('enforcement-cost-deposit', 'edobject', (-20, 380), lambda: BG('gov', 'R') + big(daydial(236, '7', 'วัน', 146, '#e07f1f'), 236, 0.95) + sign2(124, 'ไม่เห็นด้วย', 'ค้านใน 7 วัน', '#e07f1f')),
 ('enforcement-cost-deposit', 'edhold', (-20, 380), lambda: BG('outdoor', 'L') + big(bigstop(126, 146, 'งด'), 126, 1.1) + sign2(226, 'ไม่วางเงิน', 'งดบังคับคดี', '#c0392b')),
 ('court-fee-basics', 'fblist', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + receiptlong(120, 116) + lawbooks(152, 116), 132, 1.15) + sign2(226, 'ค่าฤชาธรรมเนียม', 'รวมค่าทนายด้วย', '#3d7ea6')),
 ('court-fee-basics', 'fbpay', (-20, 380), lambda: BG('court', 'R') + big(teaktable(236, 146, 66) + cashstack(224, 116, 'ค่าขึ้นศาล') + govenvelope(256, 116), 236, 0.95) + sign2(124, 'ค่าขึ้นศาล', 'จ่ายตอนยื่นฟ้อง', '#e07f1f')),
 ('court-fee-basics', 'fbexempt', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'ขอยกเว้น', '#2e8a6a') + piggy(156, 116), 132, 1.1) + sign2(226, 'ขอยกเว้นค่าธรรมเนียม', 'ยังไม่ต้องจ่าย', '#2e8a6a')),
]

# ชุด v54 (เรื่อง 342–348)
def transdoc(x, y=116):
    return (f'<g filter="{SH}"><rect x="{x-30}" y="{y-34}" width="26" height="34" rx="1.4" fill="#fff"/><rect x="{x+4}" y="{y-34}" width="26" height="34" rx="1.4" fill="#fffaf0"/></g>'
            f'<text x="{x-17}" y="{y-24}" font-size="6" text-anchor="middle" fill="#3d7ea6" font-weight="900">EN</text><text x="{x+17}" y="{y-24}" font-size="6" text-anchor="middle" fill="#c0392b" font-weight="900">ไทย</text>'
            + ''.join(f'<path d="M{x-26} {y-18+i*5}h18M{x+8} {y-18+i*5}h18" stroke="#c8ccd2" stroke-width="1.2"/>' for i in range(3)) + f'<path d="M{x-6} {y-30}h10m-3-3l3 3l-3 3" stroke="#2e8a6a" stroke-width="1.6" fill="none"/>')
def mergefiles(x, y=116, split=False):
    a = f'<g filter="{SH}"><rect x="{x-34}" y="{y-26}" width="22" height="26" rx="1.4" fill="#3d7ea6"/><rect x="{x+12}" y="{y-26}" width="22" height="26" rx="1.4" fill="#e07f1f"/></g>'
    if split:
        return a + f'<path d="M{x-8} {y-14}h-6m3-3l-3 3l3 3M{x+8} {y-14}h6m-3-3l3 3l-3 3" stroke="#c0392b" stroke-width="1.8" fill="none"/>'
    return a + f'<path d="M{x-10} {y-14}h6m-3-3l3 3l-3 3M{x+10} {y-14}h-6m3-3l-3 3l3 3" stroke="#2e8a6a" stroke-width="1.8" fill="none"/>'
RECIPES[:0] = [
 ('lawyer-withdraws-shop', 'lwquit', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + nameplate(120, 116, 'ทนายความ') + openedenv(154, 116), 132, 1.15) + sign2(226, 'ทนายถอนตัวได้', 'ต้องแจ้งร้านก่อน', '#e07f1f')),
 ('lawyer-withdraws-shop', 'lwnotice', (-20, 380), lambda: BG('court', 'R') + big(daydial(236, '+', 'เลื่อนนัด', 146, '#3d7ea6'), 236, 0.95) + sign2(124, 'ศาลเลื่อนให้', 'แต่งทนายใหม่', '#3d7ea6')),
 ('lawyer-withdraws-shop', 'lwnew', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + archivebox(118, 116) + weekendcal(154, 116), 132, 1.1) + sign2(226, 'ส่งต่อทนายใหม่', 'สำนวน วันนัด กำหนดเวลา', '#2e8a6a')),
 ('foreign-document-translate', 'fdinvoice', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + transdoc(132, 116), 132, 1.2) + sign2(226, 'เอกสารต่างประเทศ', 'แปล + รับรอง', '#3d7ea6')),
 ('foreign-document-translate', 'fdtrans', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(236, 146, 66) + doc2(226, 84, 'แก้ไข', '#c0392b') + stamp(256, 116, '#c0392b'), 236, 0.95) + sign2(124, 'ห้ามขูดลบ', 'ขีดฆ่า + ลงชื่อ', '#c0392b')),
 ('foreign-document-translate', 'fdpoa', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + magnifier2(124, 116) + nameplate(158, 116, 'พยาน'), 132, 1.12) + sign2(226, 'สงสัยเอกสาร', 'ขอพยานรับรอง', '#7a5ab0')),
 ('witness-no-show', 'wnempty', (-20, 380), lambda: BG('court', 'L') + big(emptychairs(96, 3), 126, 1.0) + sign2(226, 'พยานไม่มา', 'ศาลตัดสินต่อได้', '#c0392b')),
 ('witness-no-show', 'wnwarrant', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(236, 146, 66) + govenvelope(224, 116) + handcuffs(256, 116), 236, 1.0) + sign2(124, 'จงใจไม่มา', 'ออกหมายจับได้', '#c0392b')),
 ('witness-no-show', 'wnprep', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + bigphone2(124, 116, 'พรุ่งนี้ศาลนะ') + govenvelope(156, 116), 132, 1.05) + sign2(226, 'โทรเตือนพยาน', 'มีหมาย + คนสำรอง', '#2e8a6a')),
 ('court-waits-criminal-case', 'wcshop', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + cashdrawer_open(132, 116), 132, 1.15) + sign2(226, 'ผลคดีอาญาอาจเปลี่ยน', 'ขอรอได้', '#e07f1f')),
 ('court-waits-criminal-case', 'wcpetition', (-20, 380), lambda: BG('court', 'R') + big(teaktable(236, 146, 66) + hourglass(224, 116) + doc2(254, 84, 'คดีอาญา', '#c0392b'), 236, 0.95) + sign2(124, 'ศาลแพ่งรอ', 'จนคดีอื่นตัดสิน', '#7a5ab0')),
 ('court-waits-criminal-case', 'wcresume', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'ขอพิจารณาต่อ', '#2e8a6a') + gavel(156, 116), 132, 1.1) + sign2(226, 'คดีอาญาจบแล้ว', 'ขอเริ่มต่อได้', '#2e8a6a')),
 ('fact-admission-notice', 'faletter', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + envelopes3(132), 132, 1.15) + sign2(226, 'ส่งหนังสือรับรองข้อเท็จจริง', 'ก่อนสืบ ≥ 7 วัน', '#3d7ea6')),
 ('fact-admission-notice', 'facourt', (-20, 380), lambda: BG('court', 'R') + big(teaktable(236, 146, 66) + doc2(226, 84, 'ข้อเท็จจริง', '#2e8a6a') + stamp(256, 116, '#2e8a6a'), 236, 0.95) + sign2(124, 'อีกฝ่ายไม่ตอบ', '= ถือว่ายอมรับ', '#2e8a6a')),
 ('fact-admission-notice', 'faprep', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + doc2(118, 80, 'สำเนา', '#7a5ab0') + archivebox(156, 116), 132, 1.1) + sign2(226, 'ส่งสำเนา', 'มีต้นฉบับให้ดู', '#7a5ab0')),
 ('trade-secret-testimony', 'tsrecipe', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(132, 146, 66) + recipebook(122, 116) + lockedfile(156, 116), 132, 1.15) + sign2(226, 'สูตรที่กฎหมายคุ้มครอง', 'ปฏิเสธให้การได้', '#2e8a6a')),
 ('trade-secret-testimony', 'tscheck', (-20, 380), lambda: BG('court', 'R') + big(teaktable(236, 146, 66) + gavel(224, 116) + lockedfile(254, 116), 236, 1.0) + sign2(124, 'เหตุฟังไม่ขึ้น', 'ศาลบังคับให้เบิกความ', '#c0392b')),
 ('trade-secret-testimony', 'tslawyer', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + nameplate(120, 116, 'ทนายความ') + shield(154, 112, '#3d7ea6'), 132, 1.15) + sign2(226, 'ความลับลูกความ', 'ทนายปฏิเสธได้', '#3d7ea6')),
 ('related-cases-merge', 'mgtwo', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + mergefiles(132, 116), 132, 1.2) + sign2(226, 'คดีเกี่ยวเนื่องกัน', 'ขอรวมพิจารณาได้', '#2e8a6a')),
 ('related-cases-merge', 'mgpetition', (-20, 380), lambda: BG('office', 'R') + big(teaktable(236, 146, 66) + doc2(226, 84, 'ขอรวมคดี', '#3d7ea6') + deskclock(256, 116), 236, 0.95) + sign2(124, 'ยื่นคำร้อง', 'ก่อนศาลพิพากษา', '#3d7ea6')),
 ('related-cases-merge', 'mgsplit', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + mergefiles(132, 116, True), 132, 1.2) + sign2(226, 'เรื่องไม่เกี่ยวกัน', 'ขอแยกพิจารณา', '#e07f1f')),
]

# ชุด v55 (เรื่อง 335–341)
def medcert(x, y=116):
    return doc2(x, y - 36, 'ใบรับรองแพทย์', '#2e8a6a') + f'<rect x="{x+6}" y="{y-14}" width="12" height="12" rx="2" fill="#fff" stroke="#c0392b"/><path d="M{x+12} {y-12}v8M{x+8} {y-8}h8" stroke="#c0392b" stroke-width="2"/>'
def stethoscope(x, y=116):
    return f'<path d="M{x-10} {y-26}v10a10 10 0 0 0 20 0v-10" stroke="#3a3f4a" stroke-width="2" fill="none"/><path d="M{x} {y-6}q0 6 8 6h6" stroke="#3a3f4a" stroke-width="2" fill="none"/><circle cx="{x+16}" cy="{y}" r="4" fill="#8a94a0" stroke="#3a3f4a"/><circle cx="{x-10}" cy="{y-27}" r="1.6" fill="#3a3f4a"/><circle cx="{x+10}" cy="{y-27}" r="1.6" fill="#3a3f4a"/>'
def nophone(x, y=116, t='ห้ามไลฟ์'):
    return (bigphone2(x, y, '● LIVE') + f'<circle cx="{x}" cy="{y-25}" r="22" fill="none" stroke="#c0392b" stroke-width="3.4"/><path d="M{x-15} {y-40}l30 30" stroke="#c0392b" stroke-width="3.4"/>'
            f'<rect x="{x-20}" y="{y+2}" width="40" height="10" rx="2" fill="#c0392b"/><text x="{x}" y="{y+9}" font-size="5.6" text-anchor="middle" fill="#fff" font-weight="700">{t}</text>')
def silentphone(x, y=116):
    return bigphone2(x, y, '🔕 ปิดเสียง') + f'<path d="M{x+18} {y-40}q6 6 0 12M{x+22} {y-44}q10 10 0 20" stroke="#c0392b" stroke-width="1.6" fill="none"/><path d="M{x+15} {y-46}l14 26" stroke="#c0392b" stroke-width="2"/>'
RECIPES[:0] = [
 ('staff-proxy-court-date', 'pdcounter', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'ใบมอบฉันทะ', '#3d7ea6') + idcard(156, 110), 132, 1.1) + sign2(226, 'ส่งลูกน้องไปแทน', 'ได้บางเรื่อง', '#3d7ea6')),
 ('staff-proxy-court-date', 'pdletter', (-20, 380), lambda: BG('office', 'R') + big(teaktable(236, 146, 66) + handshake2(226, 116) + nameplate(258, 116, 'ทนาย'), 236, 0.95) + sign2(124, 'จะยอมความ', 'ไปเองหรือให้ทนาย', '#e07f1f')),
 ('staff-proxy-court-date', 'pdcheck', (-20, 380), lambda: BG('home', 'L') + big(checkboard(126, 146, 'ไปศาลแทน'), 126, 1.05) + sign2(226, 'ใบมอบฉันทะ + บัตร', '+ เลขคดี', '#2e8a6a')),
 ('witness-summons-shop', 'wsrefuse', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + govenvelope(132, 116), 132, 1.2) + sign2(226, 'พยานไม่ยอมมาเอง', 'ขอศาลออกหมายเรียก', '#3d7ea6')),
 ('witness-summons-shop', 'wsrequest', (-20, 380), lambda: BG('gov', 'R') + big(daydial(236, '3', 'วัน', 146, '#e07f1f'), 236, 0.95) + sign2(124, 'หมายต้องถึงพยาน', 'ล่วงหน้า 3 วัน', '#e07f1f')),
 ('witness-summons-shop', 'wsprep', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'ที่อยู่พยาน', '#7a5ab0') + bigphone2(156, 116, 'จะถามเรื่อง...'), 132, 1.05) + sign2(226, 'เตรียมที่อยู่', 'และเรื่องที่จะถาม', '#7a5ab0')),
 ('law-question-first', 'lqold', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + hourglass(122, 116) + doc2(154, 80, 'หนี้เก่า', '#5a5f6a'), 132, 1.1) + sign2(226, 'ชี้ข้อกฎหมายแล้วจบ', 'ขอชี้ก่อนได้', '#2e8a6a')),
 ('law-question-first', 'lqpetition', (-20, 380), lambda: BG('court', 'R') + big(teaktable(236, 146, 66) + gavel(224, 116) + lawbooks(254, 116), 236, 0.95) + sign2(124, 'ศาลชี้ข้อกฎหมาย', 'อาจพิพากษาเลย', '#3d7ea6')),
 ('law-question-first', 'lqprep', (-20, 380), lambda: BG('outdoor', 'L') + big(courtfront(126, 146, 96), 126, 0.95) + sign2(226, 'ไม่พอใจผล', 'อุทธรณ์ได้ตาม กม.', '#7a5ab0')),
 ('adjournment-illness-proof', 'sakitchen', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(132, 146, 66) + medcert(124, 116) + stethoscope(160, 116), 132, 1.1) + sign2(226, 'ป่วยจริง', 'ใบแพทย์วันนั้น', '#2e8a6a')),
 ('adjournment-illness-proof', 'sadoctor', (-20, 380), lambda: BG('home', 'R') + big(teaktable(236, 146, 66) + stethoscope(226, 116) + govenvelope(256, 116), 236, 1.0) + sign2(124, 'ศาลสงสัย', 'ส่งแพทย์มาตรวจได้', '#3d7ea6')),
 ('adjournment-illness-proof', 'saprep', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + medcert(120, 116) + nameplate(156, 116, 'พยานสำรอง'), 132, 1.1) + sign2(226, 'เผื่อป่วย', 'พยานสำรอง + ใบแพทย์', '#e07f1f')),
 ('court-costs-who-pays', 'fesettle', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + handshake2(124, 116) + coins(158, 116), 132, 1.15) + sign2(226, 'ยอมความไม่ตกลงค่าใช้จ่าย', 'ต่างคนต่างจ่าย', '#3d7ea6')),
 ('court-costs-who-pays', 'fedelay', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(236, 146, 66) + hourglass(224, 116) + moneybag(256, 116, 'จ่ายเอง'), 236, 0.95) + sign2(124, 'ถ่วงคดี', 'จ่ายเองแม้ชนะ', '#c0392b')),
 ('court-costs-who-pays', 'feplan', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + receiptlong(124, 116) + magnifier2(156, 116), 132, 1.1) + sign2(226, 'บัญชีค่าใช้จ่าย', 'ขอสำเนาดูได้', '#2e8a6a')),
 ('contempt-of-court-shop', 'ccmlive', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + nophone(132, 116), 132, 1.0) + sign2(226, 'ศาลสั่งห้าม', 'ห้ามไลฟ์ในห้องพิจารณา', '#c0392b')),
 ('contempt-of-court-shop', 'ccmhide', (-20, 380), lambda: BG('home', 'R') + big(lockeddoor(228), 228, 0.95) + sign2(124, 'หลบไม่รับหมาย', '= ละเมิดอำนาจศาล', '#c0392b')),
 ('contempt-of-court-shop', 'ccmmanner', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + silentphone(132, 116), 132, 1.0) + sign2(226, 'ก่อนเข้าห้องพิจารณา', 'ปิดเสียงมือถือ', '#3d7ea6')),
 ('minor-customer-lawsuit', 'mnsale', (-20, 380), lambda: BG('shop', 'L') + big(showcase_phones(80, 100), 128, 1.0) + sign2(226, 'ผู้เยาว์ซื้อไม่มียินยอม', '= โมฆียะ', '#e07f1f')),
 ('minor-customer-lawsuit', 'mnguard', (-20, 380), lambda: BG('court', 'R') + big(teaktable(236, 146, 66) + familytree(236, 82), 236, 0.95) + sign2(124, 'ผู้แทนบกพร่อง', 'ศาลสั่งแก้', '#7a5ab0')),
 ('minor-customer-lawsuit', 'mnprep', (-20, 380), lambda: BG('home', 'L') + big(daydial(128, '+', 'เลื่อนนัด', 146, '#3d7ea6'), 128, 1.3) + sign2(226, 'ผู้แทนตาย', 'ศาลเลื่อนให้หาคนใหม่', '#5a5f6a')),
]

# ชุด v56 (เรื่อง 328–334)
def redfolder(x, y=116, t='ฉุกเฉิน'):
    return f'<g filter="{SH}"><path d="M{x-24} {y}v-28h16l4 4h28v24z" fill="#c0392b"/></g><rect x="{x-20}" y="{y-20}" width="40" height="12" rx="2" fill="#fff"/><text x="{x}" y="{y-11.4}" font-size="6.4" text-anchor="middle" fill="#c0392b" font-weight="900">{t}</text>'
def holidaycal(x, y=116):
    g = f'<g filter="{SH}"><rect x="{x-28}" y="{y-36}" width="56" height="36" rx="3" fill="#fff"/></g><rect x="{x-28}" y="{y-36}" width="56" height="9" rx="3" fill="#e07f1f"/>'
    for i in range(7):
        c = '#f6c8c8' if i in (2, 3, 4) else '#f2f2ee'
        g += f'<rect x="{x-25+i*7.4}" y="{y-24}" width="6.4" height="18" rx="1" fill="{c}"/>'
    return g + f'<path d="M{x-10} {y-15}h20" stroke="#c0392b" stroke-width="1.2"/><path d="M{x+16} {y-14}l4 4l-4 4" stroke="#2e8a6a" stroke-width="1.6" fill="none"/><text x="{x}" y="{y-29.4}" font-size="5" text-anchor="middle" fill="#fff" font-weight="700">หยุดยาว</text>'
RECIPES[:0] = [
 ('party-dies-during-case', 'hsnews', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + tombstone_frame(124, 116) + archivebox(156, 116), 132, 1.15) + sign2(226, 'ตายระหว่างคดี', 'เลื่อน ไม่ใช่จบ', '#5a5f6a')),
 ('party-dies-during-case', 'hsrequest', (-20, 380), lambda: BG('court', 'R') + big(daydial(236, '1', 'ปี', 146, '#3d7ea6'), 236, 1.2) + sign2(124, 'ขอให้ทายาทเข้าแทน', 'ยื่นใน 1 ปี', '#3d7ea6')),
 ('party-dies-during-case', 'hsestate', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + familytree(132, 82), 132, 1.0) + sign2(226, 'ทวงจากกองมรดก', 'ไม่ใช่ตัวทายาท', '#7a5ab0')),
 ('emergency-court-order', 'uotruck', (-20, 380), lambda: BG('outdoor', 'L') + big(pickup(124), 124, 1.0) + sign2(226, 'ขนเครื่องคืนนี้', 'ยื่นคำขอฉุกเฉิน', '#c0392b')),
 ('emergency-court-order', 'uohearing', (-20, 380), lambda: BG('court', 'R') + big(teaktable(236, 146, 66) + camera(224, 116) + gavel(256, 116), 236, 1.0) + sign2(124, 'ฉุกเฉินจริง', 'ต้องมีหลักฐาน', '#e07f1f')),
 ('emergency-court-order', 'uofile', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + redfolder(132, 116), 132, 1.25) + sign2(226, 'เตรียมแฟ้มฉุกเฉิน', 'พร้อมเสมอ', '#c0392b')),
 ('court-deadline-holiday', 'hcfirstday', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + weekendcal(132, 116), 132, 1.25) + sign2(226, 'นับระยะเวลา', 'ไม่นับวันแรก', '#3d7ea6')),
 ('court-deadline-holiday', 'hcholiday', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(236, 146, 66) + holidaycal(236, 116), 236, 1.0) + sign2(124, 'ครบตรงวันหยุด', 'ยื่นวันทำการถัดไป', '#2e8a6a')),
 ('court-deadline-holiday', 'hccalendar', (-20, 380), lambda: BG('office', 'L') + big(daydial(128, '-3', 'วัน', 146, '#e07f1f'), 128, 1.3) + sign2(226, 'กันพลาด', 'ยื่นก่อนครบ 3 วัน', '#e07f1f')),
 ('judge-recusal-shop', 'rjhall', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + familytree(132, 82), 132, 1.0) + sign2(226, 'ผู้พิพากษาเป็นญาติ', 'คัดค้านได้', '#c0392b')),
 ('judge-recusal-shop', 'rjpetition', (-20, 380), lambda: BG('office', 'R') + big(teaktable(236, 146, 66) + doc2(226, 84, 'คำคัดค้าน', '#7a5ab0') + deskclock(256, 116), 236, 0.95) + sign2(124, 'รู้เหตุแล้ว', 'ยื่นก่อนสืบพยาน', '#7a5ab0')),
 ('judge-recusal-shop', 'rjpolite', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'หลักฐาน', '#2e8a6a') + camera(156, 116), 132, 1.1) + sign2(226, 'ยื่นอย่างสุภาพ', 'แนบหลักฐาน', '#2e8a6a')),
 ('interim-order-appeal', 'ioadjourn', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'โต้แย้งคำสั่ง', '#e07f1f') + stamp(156, 116, '#e07f1f'), 132, 1.1) + sign2(226, 'คำสั่งระหว่างคดี', 'โต้แย้งไว้ก่อน', '#e07f1f')),
 ('interim-order-appeal', 'ioprotect', (-20, 380), lambda: BG('gov', 'R') + big(daydial(244, '1', 'เดือน', 146, '#3d7ea6'), 244, 1.1) + sign2(124, 'คำสั่งคุ้มครอง', 'อุทธรณ์ใน 1 เดือน', '#3d7ea6')),
 ('interim-order-appeal', 'iocalendar', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + weekendcal(124, 116) + nameplate(160, 116, 'จดวันสั่ง'), 132, 1.1) + sign2(226, 'จดวันคำสั่ง', 'ทุกครั้ง', '#2e8a6a')),
 ('irregular-procedure-revoke', 'rvoldshop', (-20, 380), lambda: BG('outdoor', 'L') + big(notice_door(124), 124, 1.0) + sign2(226, 'ส่งหมายผิดที่อยู่', '= ผิดระเบียบ', '#c0392b')),
 ('irregular-procedure-revoke', 'rv8days', (-20, 380), lambda: BG('court', 'R') + big(daydial(236, '8', 'วัน', 146, '#e07f1f'), 236, 0.95) + sign2(124, 'รู้แล้ว', 'ยื่นภายใน 8 วัน', '#e07f1f')),
 ('irregular-procedure-revoke', 'rvpetition', (-20, 380), lambda: BG('shop', 'L') + big(checkboard(126, 146, 'อัปเดตที่อยู่'), 126, 1.05) + sign2(226, 'ที่อยู่ร้านเปลี่ยน', 'อัปเดตทุกช่องทาง', '#3d7ea6')),
 ('court-mediation-settle', 'cmsummon', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + govenvelope(132, 116), 132, 1.2) + sign2(226, 'ศาลสั่งมาเอง', 'ต้องไปด้วยตัวเอง', '#c0392b')),
 ('court-mediation-settle', 'cmroom', (-20, 380), lambda: BG('court', 'R') + big(roundtable2(222) + emptychairs(246, 1), 230, 1.0) + sign2(124, 'ไกล่เกลี่ยได้', 'ทุกขั้นตอน', '#2e8a6a')),
 ('court-mediation-settle', 'cmagree', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'สัญญายอม', '#c0392b') + gavel(156, 116), 132, 1.1) + sign2(226, 'ผิดนัดสัญญายอม', 'บังคับได้เต็ม', '#c0392b')),
]

# ชุด v57 (เรื่อง 321–327)
def cateringtray(x, y=116):
    return (f'<ellipse cx="{x}" cy="{y-2}" rx="30" ry="4" fill="#c8ccd2"/><path d="M{x-26} {y-4}a26 18 0 0 1 52 0z" fill="#d8dce2"/><path d="M{x-22} {y-8}a22 13 0 0 1 30-10" stroke="#fff" stroke-width="2" fill="none"/><circle cx="{x}" cy="{y-24}" r="3" fill="#8a94a0"/>')
def notecard(x, y=116):
    return f'<g transform="rotate(-6 {x} {y})"><rect x="{x-16}" y="{y-22}" width="32" height="22" rx="1.4" fill="#fff6a8"/></g>' + ''.join(f'<path d="M{x-12} {y-16+i*5}h22" stroke="#c8b860" stroke-width="1"/>' for i in range(3)) + f'<circle cx="{x}" cy="{y-11}" r="16" fill="none" stroke="#c0392b" stroke-width="2.4"/><path d="M{x-11} {y-22}l22 22" stroke="#c0392b" stroke-width="2.4"/>'
def roofsheets(x, y=146):
    g = shadow(x, y, 34, .12)
    for i in range(5):
        g += f'<rect x="{x-34}" y="{y-8-i*6}" width="68" height="5" fill="{("#7a9ab8", "#8aaac8")[i%2]}"/>' + ''.join(f'<path d="M{x-30+k*8} {y-8-i*6}v5" stroke="#5a7a98" stroke-width=".8"/>' for k in range(9))
    return g
RECIPES[:0] = [
 ('issues-day-closing-statement', 'idbike', (-20, 380), lambda: BG('outdoor', 'L') + big(bicycle(124, 146, '#e07f1f'), 124, 1.15) + sign2(226, 'นัดสืบพยาน', 'แจ้งล่วงหน้า 15 วัน', '#3d7ea6')),
 ('issues-day-closing-statement', 'idcourt', (-20, 380), lambda: BG('court', 'R') + big(teaktable(236, 146, 66) + handshake2(226, 116) + stamp(258, 116, '#2e8a6a'), 236, 1.0) + sign2(124, 'ยอมรับข้อเท็จจริงแล้ว', 'เรื่องนั้นยุติ', '#2e8a6a')),
 ('issues-day-closing-statement', 'idoffice', (-20, 380), lambda: BG('office', 'L') + big(podiummic(118), 126, 1.05) + sign2(226, 'สืบพยานเสร็จ', 'แถลงปิดคดีได้', '#7a5ab0')),
 ('appeal-reply-court-powers', 'arfilter', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'คำแก้อุทธรณ์', '#3d7ea6') + hourglass(156, 116), 132, 1.1) + sign2(226, 'คำแก้อุทธรณ์', 'ภายใน 15 วัน', '#3d7ea6')),
 ('appeal-reply-court-powers', 'arcourt', (-20, 380), lambda: BG('court', 'R') + big(daydial(240, '15', 'วัน', 146, '#c0392b'), 240, 1.1) + sign2(124, 'ศาลไม่รับอุทธรณ์', 'ค้านใน 15 วัน', '#c0392b')),
 ('appeal-reply-court-powers', 'aroffice', (-20, 380), lambda: BG('outdoor', 'L') + big(courtfront(126, 146, 96), 126, 0.95) + sign2(226, 'ศาลอุทธรณ์', 'ส่งคดีกลับไปได้', '#7a5ab0')),
 ('pay-into-court-stop-interest', 'picater', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(132, 146, 66) + cateringtray(132, 116), 132, 1.15) + sign2(226, 'วางเงินที่ศาล', 'ก่อนพิพากษาได้', '#2e8a6a')),
 ('pay-into-court-stop-interest', 'picourt', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(236, 146, 66) + coinstacks(226, 116) + hourglass(256, 116), 236, 1.0) + sign2(124, 'วางแต่ไม่ยอมรับผิด', 'ดอกเบี้ยยังเดิน', '#c0392b')),
 ('pay-into-court-stop-interest', 'pioffice', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + gavel(124, 116) + doc2(156, 80, 'คำพิพากษา', '#3d7ea6'), 132, 1.1) + sign2(226, 'วางเงินแล้ว', 'ศาลยังต้องตัดสิน', '#3d7ea6')),
 ('supreme-court-leave-shop', 'sptea', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + teaset(122, 116) + doc2(156, 80, 'ขออนุญาตฎีกา', '#7a5ab0'), 132, 1.1) + sign2(226, 'จะฎีกา', 'ต้องขออนุญาต', '#7a5ab0')),
 ('supreme-court-leave-shop', 'spcourt', (-20, 380), lambda: BG('court', 'R') + big(teaktable(236, 146, 66) + lawbooks(226, 116) + label(256, 106, 'สำคัญ', bg='#c0392b', fg='#fff', fs=6), 236, 1.0) + sign2(124, 'ต้องเป็น', 'ปัญหาสำคัญ', '#c0392b')),
 ('supreme-court-leave-shop', 'spoffice', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'อนุญาตให้ฎีกา', '#2e8a6a') + stamp(156, 116, '#2e8a6a'), 132, 1.1) + sign2(226, 'ได้รับอนุญาต', 'ศาลล่างอาจตัดสินใหม่', '#2e8a6a')),
 ('shop-witness-on-stand', 'wtmart', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + govenvelope(132, 116), 132, 1.2) + sign2(226, 'ได้หมายพยานแล้ว', 'ต้องไปศาล', '#c0392b')),
 ('shop-witness-on-stand', 'wtcourt', (-20, 380), lambda: BG('court', 'R') + big(teaktable(236, 146, 66) + notecard(236, 116), 236, 1.1) + sign2(124, 'เบิกความ', 'ห้ามอ่านโน้ต', '#c0392b')),
 ('shop-witness-on-stand', 'wtoffice', (-20, 380), lambda: BG('office', 'L') + big(daydial(128, '7', 'วัน', 146, '#3d7ea6'), 128, 1.3) + sign2(226, 'บันทึกถ้อยคำพยาน', 'ส่งก่อน 7 วัน', '#3d7ea6')),
 ('court-fee-refund-shop', 'frroof', (-20, 380), lambda: BG('outdoor', 'L') + big(roofsheets(126), 126, 1.25) + sign2(226, 'ยอมความกันได้', 'ขอคืนค่าขึ้นศาล', '#2e8a6a')),
 ('court-fee-refund-shop', 'frcourt', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(236, 146, 66) + moneybag(226, 116, 'บังคับคดี') + nameplate(258, 116, 'เจ้าหนี้'), 236, 1.0) + sign2(124, 'ค่าบังคับคดี', 'เจ้าหนี้จ่ายก่อน', '#e07f1f')),
 ('court-fee-refund-shop', 'frhelp', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + piggy(124, 116) + magnifier2(158, 116), 132, 1.1) + sign2(226, 'ขอยกเว้นแต่มีเงิน', 'ศาลสั่งให้จ่าย', '#c0392b')),
 ('court-deadline-extension', 'etsummons', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + govenvelope(122, 116) + hourglass(156, 116), 132, 1.15) + sign2(226, 'ขอขยายเวลา', 'ยื่นก่อนครบกำหนด', '#3d7ea6')),
 ('court-deadline-extension', 'etpetition', (-20, 380), lambda: BG('court', 'R') + big(teaktable(236, 146, 66) + doc2(224, 84, 'เหตุขอขยาย', '#e07f1f') + camera(256, 116), 236, 1.0) + sign2(124, 'ทุกเหตุผล', 'แนบหลักฐาน', '#e07f1f')),
 ('court-deadline-extension', 'etlate', (-20, 380), lambda: BG('outdoor', 'L') + big(bigstop(126, 146, 'เลย'), 126, 1.1) + sign2(226, 'เลยกำหนดแล้ว', 'ต้องมีเหตุสุดวิสัย', '#c0392b')),
]

# ชุด v58 (เรื่อง 314–320)
def flowerbuckets(x, y=146):
    g = ''
    for i, c in enumerate(('#e85a8a', '#f2c832', '#e8833a', '#a87ad8')):
        cx = x - 36 + i * 24
        g += shadow(cx, y, 10, .1) + f'<path d="M{cx-9} {y}l-2-22h22l-2 22z" fill="#8aa0b0"/>' + ''.join(f'<path d="M{cx-4+k*4} {y-22}v-{14+k*3}" stroke="#5aa06a" stroke-width="1.4"/><circle cx="{cx-4+k*4}" cy="{y-36-k*3}" r="4.2" fill="{c}"/>' for k in range(3))
    return g
def bathtub(x, y=146):
    return (shadow(x, y, 36, .14) + f'<path d="M{x-40} {y-34}h80v8q0 22-22 26h-36q-22-4-22-26z" fill="#f6f6f2" stroke="#c8ccd2"/><path d="M{x+30} {y-34}v-24h-10" stroke="#a8b0ba" stroke-width="3" fill="none"/>'
            f'<path d="M{x-30} {y-30}l14 18M{x-16} {y-30}l-4 12" stroke="#7a5a3a" stroke-width="1.4"/><rect x="{x-36}" y="{y-4}" width="6" height="4" fill="#a8b0ba"/><rect x="{x+30}" y="{y-4}" width="6" height="4" fill="#a8b0ba"/>')
def icecart(x, y=146):
    return (shadow(x, y, 30, .14) + f'<rect x="{x-30}" y="{y-44}" width="60" height="34" rx="4" fill="#f6f6f2" stroke="#c8ccd2"/><rect x="{x-30}" y="{y-44}" width="60" height="9" rx="3" fill="#5ac0c8"/>'
            f'<text x="{x}" y="{y-37.4}" font-size="5.6" text-anchor="middle" fill="#fff" font-weight="700">ไอศกรีม</text><circle cx="{x-18}" cy="{y-6}" r="6" fill="#3a3f4a"/><circle cx="{x+18}" cy="{y-6}" r="6" fill="#3a3f4a"/>'
            + ''.join(f'<path d="M{x-14+k*14} {y-48}l-4-10h8z" fill="#e8c890"/><circle cx="{x-14+k*14}" cy="{y-60}" r="5" fill="{("#f6a8c8", "#fff0c0", "#8a5a3a")[k]}"/>' for k in range(3)))
def fishrack(x, y=146):
    return (shadow(x, y, 30, .12) + f'<rect x="{x-32}" y="{y-24}" width="64" height="24" rx="2" fill="#4a7ab0"/><rect x="{x-30}" y="{y-28}" width="60" height="6" fill="#dff0fb"/>'
            + ''.join(f'<path d="M{x-26+k*13} {y-30}q6-6 12 0q-6 6-12 0z" fill="#a8b8c8"/><path d="M{x-26+k*13} {y-30}l-3-3v6z" fill="#a8b8c8"/>' for k in range(4))
            + f'<path d="M{x+36} {y}l14-70" stroke="#7a5a3a" stroke-width="2"/><path d="M{x+50} {y-70}q10 20 4 40" stroke="#c8ccd2" fill="none"/>')
RECIPES[:0] = [
 ('trial-day-no-show', 'nstable', (-20, 380), lambda: BG('court', 'L') + big(emptychairs(96, 3), 126, 1.0) + sign2(226, 'โจทก์ไม่มาศาล', 'คดีถูกจำหน่าย', '#c0392b')),
 ('trial-day-no-show', 'nscourt', (-20, 380), lambda: BG('court', 'R') + big(teaktable(236, 146, 66) + gavel(224, 116) + hourglass(256, 116), 236, 1.0) + sign2(124, 'อีกฝ่ายขาดนัด', 'ยังไม่ชนะทันที', '#e07f1f')),
 ('trial-day-no-show', 'nsoffice', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + openedenv(122, 116) + weekendcal(156, 116), 132, 1.1) + sign2(226, 'หมายนัดไม่ถึง', 'ศาลเลื่อนนัด', '#3d7ea6')),
 ('shop-documents-in-court', 'dcflower', (-20, 380), lambda: BG('shop', 'L') + big(flowerbuckets(126), 126, 1.1) + sign2(226, 'ต้นฉบับหาย', 'ใช้สำเนาได้', '#2e8a6a')),
 ('shop-documents-in-court', 'dccourt', (-20, 380), lambda: BG('court', 'R') + big(teaktable(236, 146, 66) + doc2(224, 84, 'สัญญาเป็นหนังสือ', '#c0392b') + lockedfile(256, 116), 236, 1.0) + sign2(124, 'ห้ามสืบพยาน', 'แก้ข้อความเอกสาร', '#c0392b')),
 ('shop-documents-in-court', 'dcoffice', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + camera(122, 116) + nameplate(156, 116, 'พยานรู้เห็น'), 132, 1.15) + sign2(226, 'พยานบุคคล', 'ต้องรู้เห็นเอง', '#7a5ab0')),
 ('judgment-costs-who-pays', 'jcbuild', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'เหตุผลคำพิพากษา', '#3d7ea6') + lawbooks(156, 116), 132, 1.1) + sign2(226, 'คำพิพากษา', 'ต้องมีเหตุผล', '#3d7ea6')),
 ('judgment-costs-who-pays', 'jcdesk', (-20, 380), lambda: BG('office', 'R') + big(teaktable(236, 146, 66) + piechart(236, 72, 40, 32), 236, 1.0) + sign2(124, 'ชนะไม่เต็มคำขอ', 'อาจจ่ายค่าศาลบางส่วน', '#e07f1f')),
 ('judgment-costs-who-pays', 'jcoffice', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + coinstacks(116, 116) + coinstacks(150, 116), 132, 1.15) + sign2(226, 'จำเลยหลายคน', 'แบ่งค่าศาลเท่ากัน', '#7a5ab0')),
 ('shop-appeal-deadline-limit', 'adaircon', (-20, 380), lambda: BG('shop', 'L') + big(acboxes(126), 126, 1.0) + sign2(226, 'คดี ≤ 5 หมื่น', 'ห้ามอุทธรณ์ข้อเท็จจริง', '#c0392b')),
 ('shop-appeal-deadline-limit', 'adcourt', (-20, 380), lambda: BG('court', 'R') + big(teaktable(236, 146, 66) + cashstack(224, 116, 'วางเงิน') + deskclock(256, 116), 236, 1.0) + sign2(124, 'อุทธรณ์ใน 1 เดือน', 'พร้อมวางเงิน', '#3d7ea6')),
 ('shop-appeal-deadline-limit', 'adoffice', (-20, 380), lambda: BG('outdoor', 'L') + big(auctionsign(126), 126, 1.05) + sign2(226, 'อุทธรณ์อยู่', 'ยังบังคับคดีได้', '#e07f1f')),
 ('expert-site-preserve-evidence', 'esbath', (-20, 380), lambda: BG('home', 'L') + big(bathtub(126), 126, 1.15) + sign2(226, 'ช่างชำนาญ', 'เป็นพยานผู้เชี่ยวชาญได้', '#3d7ea6')),
 ('expert-site-preserve-evidence', 'escondo', (-20, 380), lambda: BG('condo', 'R') + big(teaktable(236, 146, 66) + hardhat(224, 116) + magnifier2(256, 116), 236, 1.0) + sign2(124, 'ขอศาล', 'ตรวจสถานที่ได้', '#2e8a6a')),
 ('expert-site-preserve-evidence', 'esoffice', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + camera(122, 116) + redfolder(158, 116, 'สืบไว้ก่อน'), 132, 1.1) + sign2(226, 'กลัวหลักฐานหาย', 'ขอสืบไว้ก่อน', '#e07f1f')),
 ('document-held-by-other-side', 'odice', (-20, 380), lambda: BG('outdoor', 'L') + big(icecart(124), 124, 1.15) + sign2(226, 'ถูกคัดค้าน', 'ต้องนำต้นฉบับมา', '#3d7ea6')),
 ('document-held-by-other-side', 'odcourt', (-20, 380), lambda: BG('court', 'R') + big(teaktable(236, 146, 66) + torndoc(226, 116) + gavel(256, 116), 236, 1.0) + sign2(124, 'ซ่อนหรือทำลายเอกสาร', '= ถือว่ายอมรับ', '#c0392b')),
 ('document-held-by-other-side', 'odoffice', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'เอกสารราชการ', '#2e8a6a') + stamp(156, 116, '#2e8a6a'), 132, 1.1) + sign2(226, 'เอกสารราชการ', 'สันนิษฐานว่าแท้', '#2e8a6a')),
 ('judgment-typo-final-date', 'jtfishing', (-20, 380), lambda: BG('shop', 'L') + big(fishrack(122), 124, 1.15) + sign2(226, 'พิมพ์ผิดเล็กน้อย', 'ขอศาลแก้ได้', '#3d7ea6')),
 ('judgment-typo-final-date', 'jtcourt', (-20, 380), lambda: BG('court', 'R') + big(bigstop(238, 146, 'ซ้ำ'), 238, 0.95) + sign2(124, 'ตัดสินแล้ว', 'ห้ามพิจารณาซ้ำ', '#c0392b')),
 ('judgment-typo-final-date', 'jtoffice', (-20, 380), lambda: BG('home', 'L') + big(daydial(128, '1', 'เดือน', 146, '#7a5ab0'), 128, 1.3) + sign2(226, 'ไม่อุทธรณ์', 'ถึงที่สุดเมื่อพ้นกำหนด', '#7a5ab0')),
]

# ชุด v59 (เรื่อง 307–313)
def toolwall(x, y=146):
    g = shadow(x, y, 36, .12) + f'<rect x="{x-38}" y="{y-90}" width="76" height="60" rx="2" fill="#c8a070"/>' + ''.join(f'<circle cx="{x-32+i*8}" cy="{y-86+j*8}" r=".8" fill="#8a6a4a"/>' for i in range(9) for j in range(7))
    g += f'<path d="M{x-28} {y-78}v26M{x-34} {y-78}h12" stroke="#5a5f6a" stroke-width="3"/><path d="M{x-10} {y-80}l6 28" stroke="#c0392b" stroke-width="3"/><circle cx="{x+12}" cy="{y-70}" r="7" fill="none" stroke="#8a94a0" stroke-width="3"/><path d="M{x+12} {y-63}v12" stroke="#8a94a0" stroke-width="3"/><path d="M{x+26} {y-80}h8v24h-8z" fill="#e0b040"/>'
    return g + teaktable(x, y, 80)
def globeparcel(x, y=116):
    return globe2(x - 14, y) + box(x + 18, y, 22, 18) + f'<rect x="{x+10}" y="{y-14}" width="16" height="6" fill="#fff"/><text x="{x+18}" y="{y-9.6}" font-size="3.4" text-anchor="middle" fill="#3d7ea6">TH</text>'
RECIPES[:0] = [
 ('court-papers-to-shop', 'cptyre', (-20, 380), lambda: BG('warehouse', 'L') + big(tires(104) + postbox(152), 128, 1.1) + sign2(226, 'ไปรษณีย์ลงทะเบียน', 'ก็มีผล', '#3d7ea6')),
 ('court-papers-to-shop', 'cpcounter', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(244, 146, 60) + govenvelope(234, 116) + nameplate(262, 116, 'อายุ 20+'), 244, 0.9) + sign2(124, 'ลูกจ้างอายุเกิน 20', 'รับหมายแทนได้', '#2e8a6a')),
 ('court-papers-to-shop', 'cpshutter', (-20, 380), lambda: BG('outdoor', 'L') + big(shutter(84, 64, 84, 82, 'ปิดหมายแล้ว'), 126, 1.0) + sign2(226, 'ปิดหมายไว้', 'มีผลเมื่อพ้น 15 วัน', '#e07f1f')),
 ('shops-joint-suit-lawyer', 'jsmarket', (-20, 380), lambda: BG('outdoor', 'L') + big(threeshops(126), 126, 0.95) + sign2(226, 'ถูกโกงเหมือนกัน', 'เป็นโจทก์ร่วมได้', '#2e8a6a')),
 ('shops-joint-suit-lawyer', 'jscourt', (-20, 380), lambda: BG('court', 'R') + big(teaktable(236, 146, 66) + doc2(224, 84, 'ใบแต่งทนาย', '#3d7ea6') + nameplate(256, 116, 'คดีนี้'), 236, 1.0) + sign2(124, 'ใบแต่งทนาย', 'ใช้เฉพาะคดีนั้น', '#3d7ea6')),
 ('shops-joint-suit-lawyer', 'jsoffice', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + handshake2(122, 116) + doc2(158, 80, 'มอบอำนาจ', '#c0392b'), 132, 1.1) + sign2(226, 'ทนายจะยอมความ', 'ต้องมีอำนาจชัดแจ้ง', '#c0392b')),
 ('class-action-lawyer-fee-appeal', 'cfparcel', (-20, 380), lambda: BG('warehouse', 'L') + big(teaktable(132, 146, 66) + piechart(132, 72, 30, 30), 132, 1.0) + sign2(226, 'รางวัลทนาย', 'ไม่เกิน 30%', '#e07f1f')),
 ('class-action-lawyer-fee-appeal', 'cffeedesk', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(236, 146, 66) + receiptlong(224, 116) + label(256, 106, 'ฟรี', bg='#2e8a6a', fg='#fff', fs=7), 236, 1.0) + sign2(124, 'ขอรับ ≤ 2 หมื่น', 'ไม่เสียค่าธรรมเนียม', '#2e8a6a')),
 ('class-action-lawyer-fee-appeal', 'cfappeal', (-20, 380), lambda: BG('outdoor', 'L') + big(courtfront(126, 146, 96), 126, 0.95) + sign2(226, 'คดีกลุ่มอุทธรณ์ได้', 'ไม่จำกัดทุนทรัพย์', '#7a5ab0')),
 ('shop-court-evidence-list', 'evsign', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + magnifier2(122, 116) + nameplate(158, 116, 'คนอ้าง'), 132, 1.1) + sign2(226, 'ใครกล่าวอ้าง', 'คนนั้นพิสูจน์', '#3d7ea6')),
 ('shop-court-evidence-list', 'evcourt', (-20, 380), lambda: BG('court', 'R') + big(daydial(240, '7', 'วัน', 146, '#e07f1f'), 240, 1.1) + sign2(124, 'บัญชีระบุพยาน', 'ก่อนวันสืบ 7 วัน', '#e07f1f')),
 ('shop-court-evidence-list', 'evoffice', (-20, 380), lambda: BG('office', 'L') + big(checkboard(126, 146, 'บัญชีพยาน'), 126, 1.05) + sign2(226, 'ไม่อยู่ในบัญชี', 'ปกติศาลไม่รับ', '#c0392b')),
 ('class-action-trial-limitation', 'ctphone', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + archivebox(122, 116) + bigphone2(156, 116, 'นัดพร้อม'), 132, 1.05) + sign2(226, 'วันนัดพร้อม', 'นำต้นฉบับเอกสารมา', '#3d7ea6')),
 ('class-action-trial-limitation', 'ctcourt', (-20, 380), lambda: BG('court', 'R') + big(teaktable(236, 146, 66) + lawbooks(224, 116) + nameplate(256, 116, 'พยาน'), 236, 1.0) + sign2(124, 'จำเลยขาดนัด', 'ยังต้องสืบพยาน', '#e07f1f')),
 ('class-action-trial-limitation', 'ctdesk', (-20, 380), lambda: BG('gov', 'L') + big(daydial(128, '60', 'วัน', 146, '#7a5ab0'), 128, 1.3) + sign2(226, 'คดีกลุ่มล้ม', 'ฟ้องเองใน 60 วัน', '#7a5ab0')),
 ('shop-which-court-to-sue', 'wcwarehouse', (-20, 380), lambda: BG('outdoor', 'L') + big(landplot2(124, 100, 'ที่ดินร้าน'), 124, 1.0) + sign2(226, 'คดีที่ดิน', 'ฟ้องศาลที่ทรัพย์อยู่', '#2e8a6a')),
 ('shop-which-court-to-sue', 'wcglobe', (-20, 380), lambda: BG('office', 'R') + big(teaktable(236, 146, 66) + globeparcel(236, 116), 236, 1.0) + sign2(124, 'ลูกหนี้อยู่ต่างประเทศ', 'มีทรัพย์ในไทย ฟ้องได้', '#3d7ea6')),
 ('shop-which-court-to-sue', 'wccourt', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + mergefiles(132, 116), 132, 1.2) + sign2(226, 'คดีเกี่ยวเนื่อง', 'ยื่นศาลเดิม', '#7a5ab0')),
 ('shop-withdraw-amend-suit', 'wdtools', (-20, 380), lambda: BG('shop', 'L') + big(toolwall(126), 126, 1.0) + sign2(226, 'ไม่ขอส่งหมายใน 7 วัน', '= ทิ้งฟ้อง', '#c0392b')),
 ('shop-withdraw-amend-suit', 'wdcourt', (-20, 380), lambda: BG('court', 'R') + big(teaktable(236, 146, 66) + doc2(224, 84, 'ขอถอนฟ้อง', '#e07f1f') + gavel(256, 116), 236, 1.0) + sign2(124, 'มีคำให้การแล้ว', 'ถอนต้องขอศาล', '#e07f1f')),
 ('shop-withdraw-amend-suit', 'wdoffice', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'แก้คำฟ้อง', '#3d7ea6') + weekendcal(158, 116), 132, 1.05) + sign2(226, 'แก้คำฟ้อง', 'ก่อนวันสืบ 7 วัน', '#3d7ea6')),
]

# ชุด v60 (เรื่อง 300–306)
def shopcrowd(x, y=146, n=5):
    cs = ('#e85a5a', '#3d7ea6', '#f2c832', '#2e8a6a', '#a87ad8', '#e07f1f')
    g = ''
    for i in range(n):
        cx = x - (n - 1) * 11 + i * 22
        g += shadow(cx, y, 8, .1) + f'<path d="M{cx-8} {y}v-22q0-6 8-6t8 6v22z" fill="{cs[i%6]}"/><circle cx="{cx}" cy="{y-34}" r="6.4" fill="#f2c8a0"/><path d="M{cx-6} {y-36}q6-8 12 0" fill="#3a2a1a"/>'
    return g
def appphone(x, y=116):
    return bigphone2(x, y, 'แพลตฟอร์ม') + f'<rect x="{x-9}" y="{y-24}" width="18" height="12" rx="2" fill="#e8833a"/><path d="M{x-4} {y-18}l3 3l6-6" stroke="#fff" stroke-width="1.4" fill="none"/>'
RECIPES[:0] = [
 ('shop-land-register-caveat', 'lccarwash', (-20, 380), lambda: BG('outdoor', 'L') + big(carwash(124), 124, 1.0) + sign2(226, 'เจ้าพนักงานที่ดิน', 'จดทะเบียนให้', '#3d7ea6')),
 ('shop-land-register-caveat', 'lclandoff', (-20, 380), lambda: BG('gov', 'R') + big(daydial(240, '30', 'วัน', 146, '#e07f1f'), 240, 1.1) + sign2(124, 'ขออายัดที่ดิน', 'ได้ 30 วัน', '#e07f1f')),
 ('shop-land-register-caveat', 'lcredeem', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'หนังสือไถ่ถอน', '#2e8a6a') + keyonring(156, 116), 132, 1.1) + sign2(226, 'ได้หนังสือไถ่ถอน', 'ไปจดทะเบียน', '#2e8a6a')),
 ('class-action-win-claim', 'cwsalon', (-20, 380), lambda: BG('cosmetic', 'L') + big(salonchair(124), 124, 1.05) + sign2(226, 'ทนายโจทก์', 'บังคับคดีแทนทุกร้าน', '#3d7ea6')),
 ('class-action-win-claim', 'cwoffice', (-20, 380), lambda: BG('office', 'R') + big(teaktable(236, 146, 66) + doc2(224, 84, 'ขอรับเงิน', '#c0392b') + hourglass(256, 116), 236, 1.0) + sign2(124, 'ไม่ยื่นในกำหนด', 'ไม่ได้เฉลี่ย', '#c0392b')),
 ('class-action-win-claim', 'cwhall', (-20, 380), lambda: BG('court', 'L') + big(daydial(128, '15', 'วัน', 146, '#7a5ab0'), 128, 1.3) + sign2(226, 'ไม่พอใจคำสั่ง', 'ร้องศาลใน 15 วัน', '#7a5ab0')),
 ('class-action-member-optout', 'oobubbletea', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + bobacup(120, 116) + newspaper(156, 116, 'ประกาศ'), 132, 1.1) + sign2(226, 'ประกาศคดีกลุ่ม', 'บอกวันสุดท้ายที่ออกได้', '#3d7ea6')),
 ('class-action-member-optout', 'oocourt', (-20, 380), lambda: BG('court', 'R') + big(bigstop(238, 146, 'ห้ามกลับ'), 238, 0.95) + sign2(124, 'ออกจากกลุ่มแล้ว', 'กลับเข้ามาไม่ได้', '#c0392b')),
 ('class-action-member-optout', 'ooshop', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + magnifier2(122, 116) + doc2(158, 80, 'คัดค้าน', '#2e8a6a'), 132, 1.1) + sign2(226, 'อยู่ในกลุ่มต่อ', 'ตรวจและคัดค้านได้', '#2e8a6a')),
 ('judgment-debtor-asset-hunt', 'ahcafe', (-20, 380), lambda: BG('shop', 'L') + big(roaster(124), 124, 1.05) + sign2(226, 'ศาลที่ตัดสิน', 'เป็นผู้บังคับคดี', '#3d7ea6')),
 ('judgment-debtor-asset-hunt', 'ahcourt', (-20, 380), lambda: BG('court', 'R') + big(daydial(240, '15', 'วัน', 146, '#e07f1f'), 240, 1.1) + sign2(124, 'ครบเวลาจ่ายแล้ว', 'ขอบังคับใน 15 วัน', '#e07f1f')),
 ('judgment-debtor-asset-hunt', 'ahoffice', (-20, 380), lambda: BG('gov', 'L') + big(podiummic(118), 126, 1.05) + sign2(226, 'หาทรัพย์ไม่เจอ', 'ขอเรียกลูกหนี้ไต่สวน', '#7a5ab0')),
 ('class-action-settle-replace', 'csfood', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(132, 146, 66) + bowls(120, 112, 2) + piechart(160, 82, 22, 20), 132, 1.1) + sign2(226, 'เสียหายต่างกัน', 'แบ่งกลุ่มย่อยได้', '#e07f1f')),
 ('class-action-settle-replace', 'cssubstitute', (-20, 380), lambda: BG('court', 'R') + big(emptychairs(214, 3), 236, 0.95) + sign2(124, 'โจทก์ไม่มาศาล', 'สมาชิกขอเข้าแทนได้', '#3d7ea6')),
 ('class-action-settle-replace', 'csmeeting', (-20, 380), lambda: BG('gov', 'L') + big(daydial(128, '45', 'วัน', 146, '#c0392b'), 128, 1.3) + sign2(226, 'จะยอมความ', 'สมาชิกค้านได้ 45 วัน', '#c0392b')),
 ('shop-land-split-survey', 'lsplot', (-20, 380), lambda: BG('outdoor', 'L') + big(landplot2(124, 100, 'แบ่งล็อก'), 124, 1.0) + sign2(226, 'แบ่งแปลง', 'ยื่นคำขอพร้อมโฉนด', '#2e8a6a')),
 ('shop-land-split-survey', 'lsfield', (-20, 380), lambda: BG('outdoor', 'R') + big(surveytripod(210) + redpole(250), 228, 1.05) + sign2(124, 'ประกาศรังวัด', 'ล่วงหน้า ≥ 15 วัน', '#e07f1f')),
 ('shop-land-split-survey', 'lsoffice', (-20, 380), lambda: BG('outdoor', 'L') + big(shopcrowd(126, 146, 4), 126, 1.05) + sign2(226, 'เพื่อนบ้าน', 'มาระวังแนวเขต', '#3d7ea6')),
 ('class-action-shops', 'canoodle', (-20, 380), lambda: BG('noodle', 'L') + big(teaktable(132, 146, 66) + appphone(132, 116), 132, 1.05) + sign2(226, 'เสียหายต่างกัน', 'ก็เป็นกลุ่มได้', '#e07f1f')),
 ('class-action-shops', 'cacourt', (-20, 380), lambda: BG('court', 'R') + big(teaktable(236, 146, 66) + cashstack(224, 116, 'ส่วนโจทก์') + gavel(256, 116), 236, 1.0) + sign2(124, 'ค่าขึ้นศาล', 'เฉพาะส่วนโจทก์', '#3d7ea6')),
 ('class-action-shops', 'caoffice', (-20, 380), lambda: BG('outdoor', 'L') + big(shopcrowd(126), 126, 1.0) + sign2(226, 'ศาลอนุญาตแล้ว', 'วางค่าใช้จ่ายใน 7 วัน', '#7a5ab0')),
]

# ชุด v61 (เรื่อง 293–299)
def tmboard(x, y=146, t='ตราคู่แข่ง', cross=True):
    g = shadow(x, y, 20, .14) + f'<path d="M{x-14} {y}l6-34M{x+14} {y}l-6-34" stroke="#7a5a3a" stroke-width="2.6"/><g filter="{SH}"><rect x="{x-28}" y="{y-86}" width="56" height="54" rx="3" fill="#fff"/></g>'
    g += f'<circle cx="{x}" cy="{y-64}" r="14" fill="#e07f1f"/><text x="{x}" y="{y-60}" font-size="11" text-anchor="middle" fill="#fff" font-weight="900">®</text><text x="{x}" y="{y-40}" font-size="5.6" text-anchor="middle" fill="#5a3a12" font-weight="700">{t}</text>'
    if cross:
        g += f'<path d="M{x-22} {y-80}l44 42M{x+22} {y-80}l-44 42" stroke="#c0392b" stroke-width="3" stroke-linecap="round" opacity=".85"/>'
    return g
def megaphone(x, y=116):
    return f'<path d="M{x-16} {y-20}h8l20-10v28l-20-10h-8z" fill="#e07f1f"/><rect x="{x-20}" y="{y-20}" width="6" height="10" rx="1" fill="#c0392b"/><path d="M{x-10} {y-10}l2 10" stroke="#5a5f6a" stroke-width="2.4"/><path d="M{x+16} {y-24}q6 8 0 16M{x+20} {y-28}q10 12 0 24" stroke="#e07f1f" stroke-width="1.4" fill="none"/>'
def certstamp(x, y=116):
    return doc2(x, y - 36, 'ตรารับรอง', '#2e8a6a') + f'<circle cx="{x+10}" cy="{y-10}" r="8" fill="#e0b84a" stroke="#b8902a"/><path d="M{x+6} {y-10}l3 3l5-6" stroke="#fff" stroke-width="1.6" fill="none"/>'
RECIPES[:0] = [
 ('tm-opposition-final-result', 'tochili', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(132, 146, 66) + saucebottles(122, 116) + openedenv(158, 116), 132, 1.15) + sign2(226, 'เพิกถอนเครื่องหมายแล้ว', 'ต้องแจ้งเรา', '#3d7ea6')),
 ('tm-opposition-final-result', 'toboard', (-20, 380), lambda: BG('gov', 'R') + big(daydial(240, '90', 'วัน', 146, '#c0392b'), 240, 1.1) + sign2(124, 'ไม่อุทธรณ์ทัน', '= เป็นที่สุด', '#c0392b')),
 ('tm-opposition-final-result', 'toshelf', (-20, 380), lambda: BG('shop', 'L') + big(tmboard(126, 146, 'ตราของเรา', False), 126, 1.05) + sign2(226, 'ชนะถึงที่สุด', 'จดได้ ไม่ต้องประกาศซ้ำ', '#2e8a6a')),
 ('provisional-order-defend', 'pvstudio', (-20, 380), lambda: BG('office', 'L') + big(ringlight(124), 124, 1.05) + sign2(226, 'โจทก์ต่างชาติ', 'ขอให้วางประกันได้', '#3d7ea6')),
 ('provisional-order-defend', 'pvbank', (-20, 380), lambda: BG('gov', 'R') + big(frozenacct(230), 230, 1.0) + sign2(124, 'ถูกอายัดเกิน', 'ขอแก้คำสั่งได้', '#e07f1f')),
 ('provisional-order-defend', 'pvcourt', (-20, 380), lambda: BG('court', 'L') + big(daydial(128, '7', 'วัน', 146, '#2e8a6a'), 128, 1.3) + sign2(226, 'จำเลยชนะคดี', 'คำสั่งยกเลิกใน 7 วัน', '#2e8a6a')),
 ('small-claim-shop-debt', 'sctile', (-20, 380), lambda: BG('shop', 'L') + big(tilestack(126), 126, 1.15) + sign2(226, 'ทุนทรัพย์', 'คิดตามที่เรียก', '#3d7ea6')),
 ('small-claim-shop-debt', 'sccounter', (-20, 380), lambda: BG('court', 'R') + big(podiummic(222), 230, 1.0) + sign2(124, 'คดีมโนสาเร่', 'แถลงด้วยวาจาได้', '#2e8a6a')),
 ('small-claim-shop-debt', 'schall', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + gavel(122, 116) + nameplate(158, 116, 'พยาน'), 132, 1.15) + sign2(226, 'ศาลถามพยาน', 'เองก่อน', '#7a5ab0')),
 ('product-recall-plan-7days', 'rpimport', (-20, 380), lambda: BG('warehouse', 'L') + big(stockpile(126), 126, 1.1) + sign2(226, 'ส่งแผนเรียกคืน', 'ภายใน 7 วัน', '#c0392b')),
 ('product-recall-plan-7days', 'rpstudio', (-20, 380), lambda: BG('office', 'R') + big(teaktable(236, 146, 66) + megaphone(226, 116) + appphone(260, 116), 236, 0.95) + sign2(124, 'ประกาศเรียกคืน', 'ทุกช่องทางที่เคยโฆษณา', '#e07f1f')),
 ('product-recall-plan-7days', 'rpmeeting', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'ขอขยายเวลา', '#3d7ea6') + hourglass(156, 116), 132, 1.1) + sign2(226, 'ทำไม่ทัน', 'ขอขยายเวลาได้', '#3d7ea6')),
 ('digital-service-registration-id', 'drstartup', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + appphone(122, 116) + lawbooks(156, 116), 132, 1.05) + sign2(226, 'บริการดิจิทัล', 'ดูพระราชกฤษฎีกาก่อน', '#3d7ea6')),
 ('digital-service-registration-id', 'droffice', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(236, 146, 66) + doc2(224, 84, 'เอกสารขาด', '#c0392b') + hourglass(256, 116), 236, 1.0) + sign2(124, 'เอกสารขาด', 'แก้ให้ทันกำหนด', '#c0392b')),
 ('digital-service-registration-id', 'drcounter', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + bigphone2(122, 116, 'e-KYC ✓') + idcard(156, 110), 132, 1.05) + sign2(226, 'ยืนยันตัวตน e-KYC', 'สันนิษฐานว่าจริง', '#2e8a6a')),
 ('shop-missed-answer-default', 'dfaircon', (-20, 380), lambda: BG('shop', 'L') + big(acboxes(126), 126, 1.0) + sign2(226, 'ไม่ยื่นคำให้การ', 'ยังไม่แพ้ทันที', '#e07f1f')),
 ('shop-missed-answer-default', 'dfpartner', (-20, 380), lambda: BG('court', 'R') + big(teaktable(236, 146, 66) + mergefiles(236, 116), 236, 1.0) + sign2(124, 'หนี้แบ่งไม่ได้', 'รอตัดสินพร้อมกัน', '#3d7ea6')),
 ('shop-missed-answer-default', 'dfcourt', (-20, 380), lambda: BG('court', 'L') + big(emptychairs(96, 3), 126, 1.0) + sign2(226, 'ไม่มาวันสืบพยาน', '= ขาดนัดพิจารณา', '#c0392b')),
 ('tm-transfer-similar-consent', 'ttbakery', (-20, 380), lambda: BG('bakery', 'L') + big(tmboard(126, 146, 'ชื่อคล้าย'), 126, 1.05) + sign2(226, 'โอนแบรนด์ไปแล้ว', 'จดชื่อคล้ายไม่ได้', '#c0392b')),
 ('tm-transfer-similar-consent', 'ttoffice', (-20, 380), lambda: BG('office', 'R') + big(daydial(240, '60', 'วัน', 146, '#e07f1f'), 240, 1.1) + sign2(124, 'แก้คำขอโอน', 'ภายใน 60 วัน', '#e07f1f')),
 ('tm-transfer-similar-consent', 'ttassoc', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + certstamp(132, 116), 132, 1.15) + sign2(226, 'ตรารับรอง', 'ห้ามใช้กับของตัวเอง', '#7a5ab0')),
]

# ชุด v62 (เรื่อง 286–292)
def powerbanks(x, y=116, bad=True):
    g = ''
    for i in range(3):
        cx = x - 18 + i * 18
        g += f'<g filter="{SH}"><rect x="{cx-7}" y="{y-26}" width="14" height="26" rx="3" fill="{("#3a3f4a", "#e8eef4", "#3d7ea6")[i]}"/></g>' + ''.join(f'<rect x="{cx-4}" y="{y-20+k*5}" width="8" height="3" rx="1" fill="{"#e85a5a" if (bad and i == 1 and k == 0) else "#7ac08a"}"/>' for k in range(3))
    if bad:
        g += f'<path d="M{x+2} {y-38}l-6 8h6l-4 8" stroke="#e8a020" stroke-width="2" fill="none"/>'
    return g
def labbench(x, y=146):
    return teaktable(x, y, 80) + f'<rect x="{x-30}" y="{y-56}" width="8" height="26" rx="2" fill="#dff0fb" stroke="#8a94a0"/><rect x="{x-20}" y="{y-52}" width="8" height="22" rx="2" fill="#c8f0d0" stroke="#8a94a0"/><rect x="{x-34}" y="{y-58}" width="26" height="3" fill="#8a94a0"/>' + powerbanks(x + 14, 116, True)
def bungalow(x, y=146):
    return (shadow(x, y, 40, .14) + f'<rect x="{x-36}" y="{y-14}" width="72" height="6" fill="#a07a4a"/><path d="M{x-30} {y}v-14M{x+30} {y}v-14" stroke="#7a5a3a" stroke-width="3"/>'
            f'<rect x="{x-30}" y="{y-50}" width="60" height="36" fill="#d8b890"/><path d="M{x-40} {y-50}l40-26l40 26z" fill="#8a5a32"/><rect x="{x-8}" y="{y-36}" width="16" height="22" fill="#7a5030"/><rect x="{x-24}" y="{y-42}" width="12" height="10" fill="#cfe4f2"/><rect x="{x+12}" y="{y-42}" width="12" height="10" fill="#cfe4f2"/>'
            f'<path d="M{x-46} {y-2}q12-4 24 0t24 0t24 0t24 0" stroke="#6aa6d6" stroke-width="2" fill="none"/>')
RECIPES[:0] = [
 ('supplier-creditor-committee', 'crmatyard', (-20, 380), lambda: BG('outdoor', 'L') + big(piechart(124, 66, 34, 28) + woodsign(124, 146, 'หนี้ 1/4'), 124, 1.0) + sign2(226, 'หนี้รวม ¼', 'ขอเรียกประชุมได้', '#3d7ea6')),
 ('supplier-creditor-committee', 'ccroom', (-20, 380), lambda: BG('gov', 'R') + big(roundtable2(222) + nameplate(222, 116, 'ประธาน'), 228, 1.05) + sign2(124, 'เจ้าพนักงาน', 'เป็นประธานประชุม', '#2e8a6a')),
 ('supplier-creditor-committee', 'ccoffice', (-20, 380), lambda: BG('office', 'L') + big(daydial(128, '7', 'วัน', 146, '#e07f1f'), 128, 1.3) + sign2(226, 'ให้กรรมการออก', 'แจ้งก่อน 7 วัน', '#e07f1f')),
 ('commercial-building-double-penalty', 'bprooms', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'แบบแก้ไข', '#3d7ea6') + stamp(156, 116, '#3d7ea6'), 132, 1.1) + sign2(226, 'เทศบาล', 'สั่งแก้แบบได้', '#3d7ea6')),
 ('commercial-building-double-penalty', 'bpsite', (-20, 380), lambda: BG('outdoor', 'R') + big(scaffold(216, 146, 70, 70), 218, 1.0) + sign2(124, 'ห้องเช่า–ร้านค้า', 'โทษ × 2', '#c0392b')),
 ('commercial-building-double-penalty', 'bpoffice', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + camera(122, 116) + doc2(158, 80, 'สัญญาจ้างช่าง', '#2e8a6a'), 132, 1.1) + sign2(226, 'พิสูจน์ได้ว่า', 'คนอื่นทำ', '#2e8a6a')),
 ('bankrupt-shop-mail-search-hearing', 'bmparts', (-20, 380), lambda: BG('warehouse', 'L') + big(postbox(124), 124, 1.15) + sign2(226, 'จดหมายไปเจ้าพนักงาน', 'นาน 6 เดือน', '#e07f1f')),
 ('bankrupt-shop-mail-search-hearing', 'bmcourtroom', (-20, 380), lambda: BG('court', 'R') + big(teaktable(236, 146, 66) + archivebox(224, 116) + nameplate(256, 116, 'จพท.'), 236, 1.0) + sign2(124, 'คดีที่ค้างอยู่', 'เจ้าพนักงานว่าแทน', '#3d7ea6')),
 ('bankrupt-shop-mail-search-hearing', 'bmhearing', (-20, 380), lambda: BG('court', 'L') + big(podiummic(118), 126, 1.05) + sign2(226, 'ไต่สวนเปิดเผย', 'ตอบตามจริง', '#7a5ab0')),
 ('product-safety-test-ban', 'stwarehouse', (-20, 380), lambda: BG('warehouse', 'L') + big(teaktable(132, 146, 66) + powerbanks(132, 116), 132, 1.25) + sign2(226, 'อาจก่ออันตราย', 'ก็นับว่าไม่ปลอดภัย', '#c0392b')),
 ('product-safety-test-ban', 'stlab', (-20, 380), lambda: BG('office', 'R') + big(labbench(236), 236, 0.95) + sign2(124, 'ระหว่างทดสอบ', 'ห้ามขายชั่วคราว', '#e07f1f')),
 ('product-safety-test-ban', 'stoffice', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + certstamp(124, 116) + powerbanks(160, 116, False), 132, 1.05) + sign2(226, 'ทดสอบแล้วไม่อันตราย', 'เพิกถอนคำสั่ง', '#2e8a6a')),
 ('hotel-license-warning-suspend', 'rsriver', (-20, 380), lambda: BG('outdoor', 'L') + big(bungalow(124), 124, 1.05) + sign2(226, 'ยื่นทีเดียว', 'ได้หลายใบอนุญาต', '#3d7ea6')),
 ('hotel-license-warning-suspend', 'rsnotice', (-20, 380), lambda: BG('gov', 'R') + big(daydial(240, '15', 'วัน', 146, '#c0392b'), 240, 1.1) + sign2(124, 'พักใช้ใบอนุญาต', 'ครั้งละ ≤ 15 วัน', '#c0392b')),
 ('hotel-license-warning-suspend', 'rsdesk', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(132, 146, 66) + bell(122, 116) + doc2(158, 80, 'อุทธรณ์', '#2e8a6a'), 132, 1.1) + sign2(226, 'อุทธรณ์แล้ว', 'เปิดต่อได้', '#2e8a6a')),
 ('spa-land-tax-payment-refund', 'sxspa', (-20, 380), lambda: BG('cosmetic', 'L') + big(teaktable(132, 146, 66) + spatowels(132, 116), 132, 1.15) + sign2(226, 'ที่ดิน–อาคาร', 'ต่างคนต่างจ่าย', '#3d7ea6')),
 ('spa-land-tax-payment-refund', 'sxpost', (-20, 380), lambda: BG('outdoor', 'R') + big(postbox(228), 228, 1.15) + sign2(124, 'จ่ายทางไปรษณีย์', 'นับวันประทับตรา', '#e07f1f')),
 ('spa-land-tax-payment-refund', 'sxcounter', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + coins(122, 116) + label(154, 106, 'คืน ≤ 1 ปี', bg='#2e8a6a', fg='#fff', fs=5.6), 132, 1.15) + sign2(226, 'จ่ายภาษีเกิน', 'ขอคืนใน 1 ปี', '#2e8a6a')),
 ('enforcement-resume-third-party-rights', 'grgarage', (-20, 380), lambda: BG('outdoor', 'L') + big(garage(124, 146, 90), 124, 1.0) + sign2(226, 'อู่ยึดหน่วงรถ', 'สิทธิไม่ถูกลบ', '#2e8a6a')),
 ('enforcement-resume-third-party-rights', 'grlot', (-20, 380), lambda: BG('outdoor', 'R') + big(usedcar(226, 146, '#c0392b'), 226, 1.0) + sign2(124, 'เจ้าพนักงาน', 'ส่งเอกสารเองได้', '#3d7ea6')),
 ('enforcement-resume-third-party-rights', 'grcourt', (-20, 380), lambda: BG('court', 'L') + big(bigstop(126, 146, 'งด'), 126, 1.1) + sign2(226, 'งดบังคับคดี', 'รอคำสั่งศาล', '#e07f1f')),
]

# ชุด v63 (เรื่อง 279–285)
def speakers2(x, y=146):
    g = ''
    for dx, h in ((-22, 70), (22, 70)):
        cx = x + dx
        g += shadow(cx, y, 12, .12) + f'<rect x="{cx-14}" y="{y-h}" width="28" height="{h}" rx="3" fill="#2a2e38"/><circle cx="{cx}" cy="{y-h+18}" r="8" fill="#4a4f5a" stroke="#6a707a" stroke-width="2"/><circle cx="{cx}" cy="{y-20}" r="11" fill="#4a4f5a" stroke="#6a707a" stroke-width="2"/><circle cx="{cx}" cy="{y-20}" r="4" fill="#2a2e38"/>'
    return g
def goldtray(x, y=116):
    return (f'<g filter="{SH}"><rect x="{x-26}" y="{y-8}" width="52" height="8" rx="2" fill="#7a1e2e"/></g>' + ''.join(f'<circle cx="{x-16+i*11}" cy="{y-12}" r="5" fill="none" stroke="#e0b84a" stroke-width="2.4"/>' for i in range(4))
            + f'<rect x="{x-12}" y="{y-26}" width="24" height="8" rx="2" fill="#e0b84a"/><text x="{x}" y="{y-20}" font-size="4.4" text-anchor="middle" fill="#7a5a12" font-weight="700">ทอง</text>')
def tailorform(x, y=146):
    return (shadow(x, y, 12, .12) + f'<path d="M{x} {y}v-34M{x-12} {y}h24" stroke="#5a4a3a" stroke-width="3"/><path d="M{x-14} {y-34}q-4-20 2-38q12-6 24 0q6 18 2 38z" fill="#e8dcc8"/><path d="M{x-10} {y-60}h20" stroke="#c0392b" stroke-width="1.6" stroke-dasharray="2 2"/>'
            + f'<path d="M{x+18} {y-50}q16 10 6 30" stroke="#f2c832" stroke-width="2" fill="none"/><rect x="{x+20}" y="{y-24}" width="12" height="12" rx="2" fill="#a87ad8"/>')
RECIPES[:0] = [
 ('building-order-appeal', 'bashabu', (-20, 380), lambda: BG('menu:ชาบู', 'L') + big(teaktable(132, 146, 66) + hotpot(132, 116), 132, 1.15) + sign2(226, 'เทศบาลเข้าตรวจ', 'ในเวลาทำการ', '#3d7ea6')),
 ('building-order-appeal', 'baparking', (-20, 380), lambda: BG('outdoor', 'R') + big(usedcar(228, 146, '#3d7ea6'), 228, 1.0) + sign2(124, 'ที่จอดรถทำเป็นร้าน', 'ต้องคืนสภาพ', '#c0392b')),
 ('building-order-appeal', 'baoffice', (-20, 380), lambda: BG('gov', 'L') + big(daydial(128, '30', 'วัน', 146, '#e07f1f'), 128, 1.3) + sign2(226, 'ไม่เห็นด้วยคำสั่ง', 'อุทธรณ์ใน 30 วัน', '#e07f1f')),
 ('machine-public-property-damage', 'mdnoodle', (-20, 380), lambda: BG('noodle', 'L') + big(teaktable(132, 146, 66) + bowls(124, 112, 2) + crack(150, 104), 132, 1.15) + sign2(226, 'ทำให้ใช้ไม่ได้', 'ก็ผิดฐานทำให้เสียทรัพย์', '#e07f1f')),
 ('machine-public-property-damage', 'mdfactory', (-20, 380), lambda: BG('warehouse', 'R') + big(lathe2(230) + crack(240, 110), 230, 1.05) + sign2(124, 'เครื่องจักรโรงงาน', 'โทษหนักขึ้น', '#c0392b')),
 ('machine-public-property-damage', 'mdbusstop', (-20, 380), lambda: BG('outdoor', 'L') + big(busstop(124) + crack(124, 90), 124, 1.0) + sign2(226, 'ทุบศาลาสาธารณะ', 'จำคุก ≤ 5 ปี', '#c0392b')),
 ('underpay-workers-weak-seller', 'uptailor', (-20, 380), lambda: BG('shop', 'L') + big(tailorform(124), 124, 1.15) + sign2(226, 'หลอกคนงาน 10 คนขึ้นไป', 'ผิดอาญา', '#c0392b')),
 ('underpay-workers-weak-seller', 'upgold', (-20, 380), lambda: BG('gold', 'R') + big(teaktable(236, 146, 66) + goldtray(236, 116), 236, 1.05) + sign2(124, 'คนหลงลืมมาขาย', 'อย่ากดราคา', '#e07f1f')),
 ('underpay-workers-weak-seller', 'upnotebook', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + bigregister(122, 116) + camera(156, 116), 132, 1.15) + sign2(226, 'ก่อนร้องเรียน', 'เก็บหลักฐานไว้', '#2e8a6a')),
 ('shop-owner-asset-protection-order', 'bkshowroom', (-20, 380), lambda: BG('shop', 'L') + big(usedcar(124, 146, '#e07f1f'), 124, 1.0) + sign2(226, 'คำสั่งพิทักษ์ทรัพย์', '= หมายให้ยึด', '#c0392b')),
 ('shop-owner-asset-protection-order', 'bkofficeq', (-20, 380), lambda: BG('gov', 'R') + big(daydial(212, '24', 'ชม.', 146, '#c0392b') + daydial(252, '7', 'วัน', 146, '#e07f1f'), 232, 0.95) + sign2(124, 'ต้องทำใน', '24 ชม. และ 7 วัน', '#c0392b')),
 ('shop-owner-asset-protection-order', 'bkhall', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + newspaper(132, 116, 'ประชุมเจ้าหนี้'), 132, 1.15) + sign2(226, 'ประชุมครั้งแรก', 'โฆษณาก่อน 7 วัน', '#3d7ea6')),
 ('enforcement-stakeholder-rights', 'eaudio', (-20, 380), lambda: BG('shop', 'L') + big(speakers2(126), 126, 1.05) + sign2(226, 'ผู้มีส่วนได้เสีย', 'ขอดูเอกสารได้', '#3d7ea6')),
 ('enforcement-stakeholder-rights', 'eawarehouse', (-20, 380), lambda: BG('warehouse', 'R') + big(sealedcrates(226), 226, 1.0) + sign2(124, 'ยึดเกินจำเป็น', 'เจ้าหนี้รับผิด', '#c0392b')),
 ('enforcement-stakeholder-rights', 'eacourt', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + torndoc(122, 116) + gavel(156, 116), 132, 1.15) + sign2(226, 'หมายบังคับคดีผิด', 'ขอเพิกถอนได้', '#7a5ab0')),
 ('hotel-manager-duties', 'hmlobby', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(132, 146, 66) + bell(122, 116) + nameplate(156, 116, 'เจ้าของ'), 132, 1.15) + sign2(226, 'โฮสเทลเล็ก', 'เจ้าของเป็นผู้จัดการได้', '#2e8a6a')),
 ('hotel-manager-duties', 'hmcorridor', (-20, 380), lambda: BG('condo', 'R') + exitsign(240, 54) + big(teaktable(236, 146, 66) + firemap2(220, 84, 40, 30), 236, 1.0) + sign2(124, 'ติดป้าย ใบอนุญาต', 'ผังหนีไฟ', '#c0392b')),
 ('hotel-manager-duties', 'hmkitchen', (-20, 380), lambda: BG('kitchen', 'L') + big(daydial(128, '15', 'วัน', 146, '#c0392b'), 128, 1.3) + sign2(226, 'เกิดไฟไหม้', 'แจ้งใน 15 วัน', '#c0392b')),
 ('shop-build-supervisor-permit', 'bscafe', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'ใบอนุญาตก่อสร้าง', '#3d7ea6') + hardhat(158, 116), 132, 1.1) + sign2(226, 'ได้ใบอนุญาตแล้ว', 'แจ้งผู้ควบคุมงาน', '#3d7ea6')),
 ('shop-build-supervisor-permit', 'bssite', (-20, 380), lambda: BG('outdoor', 'R') + big(bigstop(238, 146, 'หยุดงาน'), 238, 0.95) + sign2(124, 'เปลี่ยนวิศวกร', 'หยุดงานก่อน', '#e07f1f')),
 ('shop-build-supervisor-permit', 'bsoffice', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + torndoc(122, 116) + doc2(158, 80, 'ใบแทน', '#2e8a6a'), 132, 1.1) + sign2(226, 'ใบอนุญาตหาย', 'ขอใบแทนใน 15 วัน', '#2e8a6a')),
]

# ชุด v64 (เรื่อง 272–278)
def pharmshelf(x, y=146):
    cs = ('#e85a5a', '#3d7ea6', '#2e8a6a', '#f2c832', '#fff')
    g = shadow(x, y, 38, .12) + f'<rect x="{x-40}" y="{y-90}" width="80" height="90" fill="#f6f6f2" stroke="#c8ccd2"/><rect x="{x-40}" y="{y-100}" width="80" height="12" rx="2" fill="#2e8a6a"/><path d="M{x-6} {y-94}h12M{x} {y-100}v12" stroke="#fff" stroke-width="3"/>'
    for r in range(3):
        g += f'<rect x="{x-38}" y="{y-60+r*27}" width="76" height="2" fill="#c8ccd2"/>' + ''.join(f'<rect x="{x-34+j*12}" y="{y-80+r*27+(j%2)*4}" width="9" height="{18-(j%2)*4}" rx="1.4" fill="{cs[(j+r)%5]}" stroke="#d0d4ce" stroke-width=".4"/>' for j in range(6))
    return g
def curtains_shop(x, y=146):
    return (shadow(x, y, 36, .12) + f'<path d="M{x-40} {y-96}h80" stroke="#8a6a4a" stroke-width="3"/>'
            + ''.join(f'<path d="M{x-38+i*19} {y-94}q4 40-2 94h16q-6-54-2-94z" fill="{c}"/>' for i, c in enumerate(('#c0392b', '#e8b860', '#3d7ea6', '#7aa86a'))))
def bigbag(x, y=116):
    return f'<path d="M{x-16} {y}l3-26h26l3 26z" fill="#a0522d"/><path d="M{x-8} {y-26}q8-14 16 0" stroke="#7a3a1a" stroke-width="2.6" fill="none"/><rect x="{x-4}" y="{y-18}" width="8" height="5" rx="1" fill="#e0b84a"/>'
RECIPES[:0] = [
 ('seizure-effects-licenses-shares', 'sepharmacy', (-20, 380), lambda: BG('shop', 'L') + big(pharmshelf(126), 126, 1.0) + sign2(226, 'ยึดแล้วโอนต่อ', 'ใช้ยันเจ้าหนี้ไม่ได้', '#c0392b')),
 ('seizure-effects-licenses-shares', 'seoffice', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + sharecerts(232, 116) + stamp(260, 116, '#c0392b'), 240, 1.0) + sign2(124, 'หุ้นบริษัทครอบครัว', 'ก็ยึดได้', '#e07f1f')),
 ('seizure-effects-licenses-shares', 'selicense', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'ใบอนุญาต', '#3d7ea6') + coins(158, 116), 132, 1.1) + sign2(226, 'ใบอนุญาตที่มีราคา', 'ยึดได้', '#3d7ea6')),
 ('nominee-asset-freeze-order', 'nmyard', (-20, 380), lambda: BG('outdoor', 'L') + big(usedcar(124, 146, '#7a5ab0'), 124, 1.0) + sign2(226, 'ถือชื่อแทนลูกหนี้', 'เจ้าหนี้ยืนยันให้ยึดได้', '#c0392b')),
 ('nominee-asset-freeze-order', 'nmregistry', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(236, 146, 66) + cashstack(224, 116, 'ประกัน') + shield(256, 112, '#2e8a6a'), 236, 1.0) + sign2(124, 'วางประกันแทน', 'ถอนคำสั่งได้', '#2e8a6a')),
 ('nominee-asset-freeze-order', 'nmwarehouse', (-20, 380), lambda: BG('office', 'L') + big(scale_debt(126, 146, 'พอดีหนี้'), 126, 1.2) + sign2(226, 'ยึดได้', 'แค่พอชำระหนี้', '#7a5ab0')),
 ('shop-land-tax-notice', 'ltnoodle', (-20, 380), lambda: BG('noodle', 'L') + big(daydial(128, '1', 'ม.ค.', 146, '#3d7ea6'), 128, 1.3) + sign2(226, 'เจ้าของวันที่ 1 ม.ค.', 'เป็นคนเสียภาษี', '#3d7ea6')),
 ('shop-land-tax-notice', 'ltoffice', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(236, 146, 66) + bigregister(226, 116) + label(256, 106, 'ผิด', bg='#c0392b', fg='#fff', fs=7), 236, 1.05) + sign2(124, 'บัญชีรายการผิด', 'ขอแก้ได้', '#e07f1f')),
 ('shop-land-tax-notice', 'ltupstairs', (-20, 380), lambda: BG('home', 'L') + big(stairs_up(124), 124, 1.0) + sign2(226, 'เปลี่ยนการใช้ตึก', 'แจ้งใน 60 วัน', '#7a5ab0')),
 ('shop-snatch-robbery', 'srmarket', (-20, 380), lambda: BG('outdoor', 'L') + big(teaktable(132, 146, 66) + bigbag(132, 116) + f'<path d="M150 70q14 6 18 20" stroke="#c0392b" stroke-width="2.4" fill="none"/><path d="M164 88l4 4l2-6" stroke="#c0392b" stroke-width="2.4" fill="none"/>', 132, 1.15) + sign2(226, 'กระชากซึ่งหน้า', '= วิ่งราวทรัพย์', '#e07f1f')),
 ('shop-snatch-robbery', 'srcounter', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(236, 146, 66) + cashdrawer_open(236, 116), 236, 1.1) + sign2(124, 'ขู่ใช้กำลัง', '= ชิงทรัพย์', '#c0392b')),
 ('shop-snatch-robbery', 'srstation', (-20, 380), lambda: BG('outdoor', 'L') + big(policebox(124), 124, 1.0) + sign2(226, 'ภาพกล้อง + พยาน', 'เก็บภายในวันนั้น', '#3d7ea6')),
 ('land-tax-arrears-seizure', 'tacurtain', (-20, 380), lambda: BG('shop', 'L') + big(curtains_shop(126), 126, 1.0) + sign2(226, 'ค้างภาษีที่ดิน', 'โอนตึกไม่ได้', '#c0392b')),
 ('land-tax-arrears-seizure', 'tamunicipal', (-20, 380), lambda: BG('gov', 'R') + big(daydial(240, '90', 'วัน', 146, '#c0392b'), 240, 1.1) + sign2(124, 'เตือนแล้ว 90 วัน', 'ยึดทรัพย์ได้', '#c0392b')),
 ('land-tax-arrears-seizure', 'taauction', (-20, 380), lambda: BG('outdoor', 'L') + big(auctionsign(126), 126, 1.05) + sign2(226, 'จ่ายครบก่อนขาย', 'ถอนการยึด', '#2e8a6a')),
 ('enforcement-officer-visit', 'eoshop', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + govenvelope(122, 116) + idcard(156, 110), 132, 1.15) + sign2(226, 'เจ้าพนักงานต้อง', 'แสดงหมายบังคับคดี', '#3d7ea6')),
 ('enforcement-officer-visit', 'eobackroom', (-20, 380), lambda: BG('home', 'R') + big(lockeddoor(228), 228, 0.95) + sign2(124, 'ที่ของคนอื่น', 'ต้องมีหมายค้น', '#c0392b')),
 ('enforcement-officer-visit', 'eostock', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + receiptlong(122, 116) + box(156, 116, 22, 18), 132, 1.2) + sign2(226, 'ของคนอื่นในร้าน', 'เตรียมหลักฐานกรรมสิทธิ์', '#2e8a6a')),
 ('garnish-customer-payments', 'gamall', (-20, 380), lambda: BG('shop', 'L') + big(groceryshelf(126), 126, 1.0) + sign2(226, 'มีข้อโต้แย้ง', 'ก็อายัดได้', '#e07f1f')),
 ('garnish-customer-payments', 'garegister', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(236, 146, 66) + doc2(224, 84, 'อายัดสิทธิ', '#c0392b') + lockedfile(256, 116), 236, 1.0) + sign2(124, 'อายัดแล้ว', 'โอนสิทธิหนีไม่ได้', '#c0392b')),
 ('garnish-customer-payments', 'gacourt', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + gavel(122, 116) + moneybag(158, 116, 'ค้าง'), 132, 1.15) + sign2(226, 'ไม่จ่ายตามอายัด', 'ร้องศาลได้', '#7a5ab0')),
]

# ชุด v65 (เรื่อง 265–271)
def pawncounter(x, y=146):
    return (shadow(x, y, 40, .14) + f'<rect x="{x-40}" y="{y-40}" width="80" height="40" fill="#8a5a32"/><rect x="{x-42}" y="{y-44}" width="84" height="5" fill="#a87048"/>'
            + ''.join(f'<path d="M{x-40+i*10} {y-44}v-40" stroke="#c8ccd2" stroke-width="1.6"/>' for i in range(9)) + f'<path d="M{x-40} {y-84}h80" stroke="#c8ccd2" stroke-width="2"/>'
            + f'<rect x="{x-30}" y="{y-60}" width="16" height="12" rx="2" fill="#3a3f4a"/><circle cx="{x}" cy="{y-54}" r="6" fill="none" stroke="#e0b84a" stroke-width="2"/><rect x="{x+12}" y="{y-62}" width="14" height="14" rx="2" fill="#e8eef4" stroke="#8a94a0"/>'
            + f'<rect x="{x-20}" y="{y-28}" width="40" height="12" rx="2" fill="#e0b84a"/><text x="{x}" y="{y-19}" font-size="6" text-anchor="middle" fill="#5a3a12" font-weight="900">รับจำนำ</text>')
def tagbox(x, y=146, t='ติดตรายึด'):
    return box(x - 18, y, 32, 26) + box(x + 16, y, 32, 26) + box(x, y - 26, 30, 22) + f'<rect x="{x-14}" y="{y-38}" width="28" height="10" rx="1" fill="#c0392b"/><text x="{x}" y="{y-31}" font-size="4.8" text-anchor="middle" fill="#fff" font-weight="700">{t}</text>'
RECIPES[:0] = [
 ('secondhand-shop-stolen-goods', 'sgcounter', (-20, 380), lambda: BG('shop', 'L') + big(pawncounter(126), 126, 1.0) + sign2(226, 'รับซื้อ/จำนำของโจร', 'ผิดได้', '#c0392b')),
 ('secondhand-shop-stolen-goods', 'sgintake', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(236, 146, 66) + magnifier2(226, 116) + idcard(258, 110), 236, 1.0) + sign2(124, 'ตรวจที่มา', 'ทุกชิ้น', '#e07f1f')),
 ('secondhand-shop-stolen-goods', 'sgpolice', (-20, 380), lambda: BG('outdoor', 'L') + big(policebox(124), 124, 1.0) + sign2(226, 'ร่วมมือตำรวจ', 'เก็บสำเนาทุกอย่าง', '#3d7ea6')),
 ('enforcement-pause-withdraw', 'egshop', (-20, 380), lambda: BG('shop', 'L') + big(tagbox(126), 126, 1.15) + sign2(226, 'ชนะคดีเงิน', 'ยึดหรืออายัดได้', '#3d7ea6')),
 ('enforcement-pause-withdraw', 'egcourt', (-20, 380), lambda: BG('court', 'R') + big(bigstop(246, 146, 'งด'), 246, 0.9) + sign2(124, 'ศาลสั่งงด', 'เจ้าพนักงานต้องหยุด', '#e07f1f')),
 ('enforcement-pause-withdraw', 'egoffice', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + hourglass(122, 116) + torndoc(156, 116), 132, 1.15) + sign2(226, 'เจ้าหนี้เพิกเฉย', 'การบังคับคดีถูกถอน', '#c0392b')),
 ('insurance-fraud-pledge-damage', 'ifstock', (-20, 380), lambda: BG('kitchen', 'L') + big(brokencabinet(124) + brokenplates(96, 150), 120, 1.1) + sign2(226, 'แกล้งพังเพื่อเคลม', 'จำคุกถึง 5 ปี', '#c0392b')),
 ('insurance-fraud-pledge-damage', 'ifpawn', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(236, 146, 66) + goldtray(236, 116) + crack(244, 104), 236, 1.05) + sign2(124, 'ทำลายของที่จำนำ', 'ผิดอาญา', '#c0392b')),
 ('insurance-fraud-pledge-damage', 'ifoffice', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'กรมธรรม์', '#3d7ea6') + camera(156, 116), 132, 1.1) + sign2(226, 'ถูกชวนเคลมปลอม', 'ปฏิเสธ + เก็บหลักฐาน', '#2e8a6a')),
 ('self-help-stray-animal', 'shgarden', (-20, 380), lambda: BG('outdoor', 'L') + big(vegbed(78, 44) + goat(134), 112, 1.45) + sign2(226, 'สัตว์กินผักเสียหาย', 'จับไว้เป็นประกันได้', '#2e8a6a')),
 ('self-help-stray-animal', 'shparking', (-20, 380), lambda: BG('outdoor', 'R') + big(bigstop(238, 146, 'พอดี'), 238, 0.95) + sign2(124, 'ใช้กำลังป้องกัน', 'เท่าที่จำเป็น', '#e07f1f')),
 ('self-help-stray-animal', 'shstaffroom', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + camera(122, 116) + bigphone2(156, 116, 'ถ่ายไว้แล้ว'), 132, 1.05) + sign2(226, 'ก่อนลงมือ', 'บันทึกหลักฐาน', '#3d7ea6')),
 ('shop-land-intrusion-markers', 'lilot', (-20, 380), lambda: BG('outdoor', 'L') + big(stall(124, 146, '#c0392b'), 124, 1.0) + sign2(226, 'มาตั้งแผงในที่ร้าน', '= บุกรุก', '#c0392b')),
 ('shop-land-intrusion-markers', 'limarker', (-20, 380), lambda: BG('outdoor', 'R') + big(redpole(218) + redpole(250) + f'<path d="M226 120h16m-4-4l4 4l-4 4" stroke="#c0392b" stroke-width="2.4" fill="none"/>', 234, 1.15) + sign2(124, 'ย้ายหมุดเขต', 'โทษหนักกว่า', '#c0392b')),
 ('shop-land-intrusion-markers', 'lipolice', (-20, 380), lambda: BG('outdoor', 'L') + big(policebox(124), 124, 1.0) + sign2(226, 'เก็บหลักฐาน', 'แล้วแจ้งความ', '#3d7ea6')),
 ('rented-shop-repair-contractor', 'rrbakery', (-20, 380), lambda: BG('bakery', 'L') + big(ladder(116, 146, 66) + toolbox2(152), 130, 1.05) + sign2(226, 'ซ่อมเร่งด่วน', 'ผู้เช่าต้องยอม', '#e07f1f')),
 ('rented-shop-repair-contractor', 'rrworkshop', (-20, 380), lambda: BG('warehouse', 'R') + big(tilestack(230), 230, 1.05) + sign2(124, 'ช่างหาวัสดุเอง', 'รับผิดแบบผู้ขาย', '#3d7ea6')),
 ('rented-shop-repair-contractor', 'rrhandover', (-20, 380), lambda: BG('shop', 'L') + big(checkboard(126, 146, 'ตรวจรับงาน'), 126, 1.05) + sign2(226, 'ตรวจรับงาน', 'พร้อมรูปถ่าย', '#2e8a6a')),
 ('seize-brand-lease-rights', 'srwarehouse', (-20, 380), lambda: BG('shop', 'L') + big(tagbox(126), 126, 1.15) + sign2(226, 'ยึดของในร้าน', 'ติดตราให้เห็น', '#c0392b')),
 ('seize-brand-lease-rights', 'srbrand', (-20, 380), lambda: BG('office', 'R') + big(tmboard(230, 146, 'แบรนด์ลูกหนี้', False), 230, 1.0) + sign2(124, 'เครื่องหมายการค้า', 'ก็ยึดได้', '#7a5ab0')),
 ('seize-brand-lease-rights', 'srlease', (-20, 380), lambda: BG('outdoor', 'L') + big(shopclosed(124, 146, 84), 124, 1.0) + sign2(226, 'สิทธิเช่าทำเลดี', 'ก็มีราคา', '#2e8a6a')),
]

# ชุด v66 (เรื่อง 258–264)
def deliveryroute(x, y=146):
    g = shadow(x, y, 46, .1) + f'<path d="M{x-50} {y-10}q30-30 50-10t50-10" stroke="#8a94a0" stroke-width="2" stroke-dasharray="4 3" fill="none"/>'
    for i, cx in enumerate((x - 50, x, x + 50)):
        g += f'<circle cx="{cx}" cy="{y-10-(i%2)*0-((i==1)*10)}" r="7" fill="{("#3d7ea6", "#e07f1f", "#2e8a6a")[i]}"/><text x="{cx}" y="{y-7-((i==1)*10)}" font-size="7" text-anchor="middle" fill="#fff" font-weight="900">{i+1}</text>'
    return g
def shieldbox(x, y=146):
    return box(x - 4, y, 40, 32) + f'<path d="M{x+22} {y-58}l14 5v10q0 10-14 16q-14-6-14-16v-10z" fill="#2e8a6a"/><path d="M{x+16} {y-44}l4 4l8-8" stroke="#fff" stroke-width="2" fill="none"/>'
RECIPES[:0] = [
 ('consignee-refuses-delivery', 'crwarehouse', (-20, 380), lambda: BG('shop', 'L') + big(parcelshelf(126), 126, 1.05) + sign2(226, 'ค่าเก็บรักษาของ', 'ต้องสมควร', '#3d7ea6')),
 ('consignee-refuses-delivery', 'crudon', (-20, 380), lambda: BG('outdoor', 'R') + big(van(228), 228, 1.0) + sign2(124, 'ผู้รับปฏิเสธ', 'ขนส่งถามผู้ส่งทันที', '#e07f1f')),
 ('consignee-refuses-delivery', 'crroute', (-20, 380), lambda: BG('outdoor', 'L') + big(threeshops(126), 126, 0.95) + sign2(226, 'ขนส่งทอดสุดท้าย', 'เรียกแทนทุกทอดได้', '#2e8a6a')),
 ('cargo-transit-insurance', 'ctkiln', (-20, 380), lambda: BG('warehouse', 'L') + big(teaktable(132, 146, 66) + potteryset(132, 116), 132, 1.2) + sign2(226, 'คุ้มครองตั้งแต่', 'รับของ → ส่งถึงผู้รับ', '#3d7ea6')),
 ('cargo-transit-insurance', 'ctoffice', (-20, 380), lambda: BG('office', 'R') + big(teaktable(236, 146, 66) + doc2(224, 84, 'กรมธรรม์', '#2e8a6a') + coins(256, 116), 236, 1.0) + sign2(124, 'ทุนประกัน', 'รวมค่าขนส่งได้', '#2e8a6a')),
 ('cargo-transit-insurance', 'ctflood', (-20, 380), lambda: BG('outdoor', 'L') + big(van(124) + label(124, 76, 'ทางเลี่ยง', bg='#7a5ab0', fg='#fff', fs=6), 124, 1.0) + sign2(226, 'เปลี่ยนเส้นทางจำเป็น', 'ยังคุ้มครอง', '#7a5ab0')),
 ('agent-termination-notice', 'atsilk', (-20, 380), lambda: BG('shop', 'L') + big(fabricrolls(124), 124, 1.05) + sign2(226, 'เลิกตั้งตัวแทนแล้ว', 'ต้องแจ้งให้รู้', '#e07f1f')),
 ('agent-termination-notice', 'atcustomer', (-20, 380), lambda: BG('home', 'R') + big(teaktable(236, 146, 66) + bigphone2(226, 116, 'สั่งของ') + receiptlong(258, 116), 236, 1.0) + sign2(124, 'ลูกค้าสุจริต', 'ร้านอาจต้องรับผิด', '#c0392b')),
 ('agent-termination-notice', 'atconsign', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + handshake2(124, 116) + nameplate(158, 116, 'ตัวการ'), 132, 1.15) + sign2(226, 'ตัวแทนค้าต่าง', 'ผลตกแก่ตัวการ', '#3d7ea6')),
 ('shop-insurance-premium-rights', 'sffryer', (-20, 380), lambda: BG('kitchen', 'L') + big(fryer(124), 124, 1.1) + sign2(226, 'ใครจ่ายเบี้ย', 'คนนั้นได้เงิน', '#3d7ea6')),
 ('shop-insurance-premium-rights', 'sfkitchen', (-20, 380), lambda: BG('kitchen', 'R') + big(teaktable(236, 146, 66) + downchart(236, 116), 236, 1.05) + sign2(124, 'เลิกขายของทอด', 'ขอลดเบี้ยได้', '#2e8a6a')),
 ('shop-insurance-premium-rights', 'sfoffice', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'บอกเลิก', '#c0392b') + torndoc(156, 116), 132, 1.1) + sign2(226, 'บริษัทประกันล้ม', 'บอกเลิกได้', '#c0392b')),
 ('credit-guarantor-claim', 'cgyard', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'ค้ำไม่จำกัด', '#7a5ab0') + coinstacks(156, 116), 132, 1.1) + sign2(226, 'ค้ำไม่จำกัด', 'รวมดอก + ค่าใช้จ่าย', '#7a5ab0')),
 ('credit-guarantor-claim', 'cgtruck', (-20, 380), lambda: BG('outdoor', 'R') + big(pickup(228), 228, 1.0) + sign2(124, 'มีหลักประกัน', 'บังคับเอาก่อนได้', '#e07f1f')),
 ('credit-guarantor-claim', 'cgoffice', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + openedenv(122, 116) + nameplate(158, 116, 'ผู้ค้ำ'), 132, 1.15) + sign2(226, 'ผู้ค้ำจ่ายแล้ว', 'ต้องบอกลูกหนี้', '#3d7ea6')),
 ('sale-option-withhold-price', 'sofurniture', (-20, 380), lambda: BG('home', 'L') + big(furnset(124), 124, 1.0) + sign2(226, 'ให้คำมั่นจะขาย', 'ตั้งเวลาให้ตอบได้', '#3d7ea6')),
 ('sale-option-withhold-price', 'socarlot', (-20, 380), lambda: BG('outdoor', 'R') + big(usedcar(228, 146, '#e8c040'), 228, 1.0) + sign2(124, 'ถูกขู่ฟ้องเอาของ', 'ยึดเงินไว้ก่อนได้', '#e07f1f')),
 ('sale-option-withhold-price', 'sofactory', (-20, 380), lambda: BG('warehouse', 'L') + big(daydial(128, '1', 'ปี', 146, '#c0392b'), 128, 1.3) + sign2(226, 'ของไม่ตรงตัวอย่าง', 'ฟ้องใน 1 ปี', '#c0392b')),
 ('paid-storage-fees-lien', 'pslocker', (-20, 380), lambda: BG('office', 'L') + big(lockers(126), 126, 1.0) + sign2(226, 'รับฝากเป็นธุรกิจ', 'ถือว่ามีค่าฝาก', '#3d7ea6')),
 ('paid-storage-fees-lien', 'psstation', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 62) + box(230, 116, 24, 20) + shield(258, 112, '#2e8a6a'), 240, 1.05) + sign2(124, 'ค้างค่าฝาก', 'ยึดของไว้ได้', '#2e8a6a')),
 ('paid-storage-fees-lien', 'psvault', (-20, 380), lambda: BG('home', 'L') + big(safe(126), 126, 1.1) + sign2(226, 'กำหนดวันคืนแล้ว', 'คืนก่อนไม่ได้', '#7a5ab0')),
]

# ชุด v67 (เรื่อง 251–257)
def signtablet(x, y=116):
    return (f'<g filter="{SH}"><rect x="{x-24}" y="{y-34}" width="48" height="34" rx="4" fill="#2a2e38"/></g><rect x="{x-20}" y="{y-30}" width="40" height="26" rx="1.4" fill="#f6f8fa"/>'
            f'<path d="M{x-14} {y-12}q5-10 9-2t8-4t9 2" stroke="#3d7ea6" stroke-width="1.6" fill="none"/><path d="M{x-16} {y-8}h32" stroke="#c8ccd2"/><path d="M{x+18} {y-30}l10-14" stroke="#5a5f6a" stroke-width="2.4" stroke-linecap="round"/>')
def warnbottle(x, y=116):
    return (f'<g filter="{SH}"><rect x="{x-10}" y="{y-32}" width="20" height="32" rx="3" fill="#e8eef4"/></g><rect x="{x-5}" y="{y-38}" width="10" height="7" fill="#3a3f4a"/>'
            f'<path d="M{x} {y-26}l7 12h-14z" fill="#f2c832" stroke="#c0392b"/><text x="{x}" y="{y-16}" font-size="7" text-anchor="middle" fill="#c0392b" font-weight="900">!</text>'
            f'<rect x="{x+14}" y="{y-14}" width="26" height="10" rx="2" fill="#c0392b"/><text x="{x+27}" y="{y-7}" font-size="4.6" text-anchor="middle" fill="#fff" font-weight="700">คำเตือน</text>')
def adphone(x, y=116):
    return bigphone2(x, y, '#โฆษณา') + f'<rect x="{x-12}" y="{y-24}" width="24" height="10" rx="2" fill="#f2c832"/><text x="{x}" y="{y-17}" font-size="4.6" text-anchor="middle" fill="#5a3a12" font-weight="700">AD</text>'
RECIPES[:0] = [
 ('sales-agent-scope', 'sapottery', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + potteryset(132, 116), 132, 1.2) + sign2(226, 'มอบเฉพาะการ', 'ทำเท่าที่จำเป็น', '#3d7ea6')),
 ('sales-agent-scope', 'sabranch', (-20, 380), lambda: BG('office', 'R') + big(teaktable(238, 146, 62) + nameplate(228, 116, 'ตัวแทน') + keyonring(256, 116), 238, 1.1) + sign2(124, 'ตัวแทน', 'ต้องทำเอง', '#e07f1f')),
 ('sales-agent-scope', 'saimport', (-20, 380), lambda: BG('warehouse', 'L') + big(teaktable(132, 146, 66) + globeparcel(132, 116), 132, 1.15) + sign2(226, 'ตัวการต่างชาติ', 'ตัวแทนรับผิดเอง', '#c0392b')),
 ('ad-warning-sponsored-label', 'awshop', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + warnbottle(118, 116), 132, 1.15) + sign2(226, 'สินค้าเสี่ยง', 'ต้องมีคำเตือน', '#c0392b')),
 ('ad-warning-sponsored-label', 'awinfluencer', (-20, 380), lambda: BG('home', 'R') + big(ringlight(236), 236, 1.0) + sign2(124, 'จ้างรีวิว', 'อาจต้องบอกว่าโฆษณา', '#e07f1f')),
 ('ad-warning-sponsored-label', 'awoffice', (-20, 380), lambda: BG('gov', 'L') + big(daydial(128, '10', 'วัน', 146, '#7a5ab0'), 128, 1.3) + sign2(226, 'ไม่เห็นด้วยคำสั่ง', 'อุทธรณ์ใน 10 วัน', '#7a5ab0')),
 ('company-register-effect', 'rgshop', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'หนังสือรับรอง', '#3d7ea6') + magnifier2(158, 116), 132, 1.1) + sign2(226, 'ก่อนให้เครดิต', 'ขอดูทะเบียนบริษัท', '#3d7ea6')),
 ('company-register-effect', 'rgregistry', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(236, 146, 66) + newspaper(236, 116, 'ราชกิจจาฯ'), 236, 1.1) + sign2(124, 'ประกาศแล้ว', 'อ้างว่าไม่รู้ไม่ได้', '#e07f1f')),
 ('company-register-effect', 'rgbackroom', (-20, 380), lambda: BG('office', 'L') + big(checkboard(126, 146, 'เรื่องต้องจด'), 126, 1.05) + sign2(226, 'เปลี่ยนกรรมการ/ที่อยู่', 'รีบจดทะเบียน', '#2e8a6a')),
 ('tm-license-registration', 'tlteashop', (-20, 380), lambda: BG('shop', 'L') + big(tmboard(112, 146, 'แบรนด์ชา', False), 112, 1.05) + sign2(226, 'จดสัญญาอนุญาต', 'ดูว่าทำให้สับสนไหม', '#3d7ea6')),
 ('tm-license-registration', 'tlbranch', (-20, 380), lambda: BG('outdoor', 'R') + big(twoshops(222), 222, 0.95) + sign2(124, 'ผู้รับอนุญาตใช้', '= เจ้าของใช้', '#2e8a6a')),
 ('tm-license-registration', 'tlboard', (-20, 380), lambda: BG('gov', 'L') + big(podiummic(118), 126, 1.05) + sign2(226, 'จะเพิกถอน', 'ให้อีกฝ่ายชี้แจงก่อน', '#7a5ab0')),
 ('e-signature-basics', 'essign', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + bigphone2(132, 116, 'ตกลงครับ - สมชาย'), 132, 1.2) + sign2(226, 'พิมพ์ชื่อในแชต', 'อาจเป็นลายเซ็น', '#3d7ea6')),
 ('e-signature-basics', 'establet', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(236, 146, 66) + signtablet(236, 116), 236, 1.1) + sign2(124, 'รู้ว่าใคร', 'และรู้ว่ายอมรับ', '#e07f1f')),
 ('e-signature-basics', 'esdispute', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + idcard(120, 110) + camera(156, 116), 132, 1.15) + sign2(226, 'เก็บหลักฐาน', 'ตัวตน + เจตนา', '#2e8a6a')),
 ('liquidation-finish-steps', 'lfoffice', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + calc(120, 104) + label(156, 106, 'จ่ายก่อน', bg='#2e8a6a', fg='#fff', fs=5.6), 132, 1.15) + sign2(226, 'ค่าชำระบัญชี', 'จ่ายก่อนหนี้อื่น', '#2e8a6a')),
 ('liquidation-finish-steps', 'lfregistry', (-20, 380), lambda: BG('gov', 'R') + big(daydial(240, '3', 'เดือน', 146, '#3d7ea6'), 240, 1.1) + sign2(124, 'รายงานผู้ชำระบัญชี', 'ทุก 3 เดือน', '#3d7ea6')),
 ('liquidation-finish-steps', 'lfend', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + archivebox(122, 116) + stamp(156, 116, '#2e8a6a'), 132, 1.15) + sign2(226, 'จดทะเบียนเสร็จ', '= จบการชำระบัญชี', '#7a5ab0')),
 ('tm-generic-notice-check', 'tgstall', (-20, 380), lambda: BG('outdoor', 'L') + big(tmboard(112, 146, 'ชื่อสามัญ'), 112, 1.05) + sign2(226, 'ดังเกินไป', 'อาจเสียความเป็นแบรนด์', '#e07f1f')),
 ('tm-generic-notice-check', 'tgpost', (-20, 380), lambda: BG('outdoor', 'R') + big(postbox(228), 228, 1.15) + sign2(124, 'ย้ายร้าน', 'อัปเดตที่อยู่ด้วย', '#3d7ea6')),
 ('tm-generic-notice-check', 'tgoffice', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'แบบคำขอ', '#c0392b') + handcuffs(158, 116), 132, 1.1) + sign2(226, 'กรอกข้อมูลเท็จ', 'มีโทษอาญา', '#c0392b')),
]

# ชุด v68 (เรื่อง 244–250)
def reservejar(x, y=116):
    return (f'<g filter="{SH}"><path d="M{x-14} {y}v-26q0-6 6-8h16q6 2 6 8v26z" fill="#dff0fb" fill-opacity=".8" stroke="#8aa0b8"/></g><rect x="{x-10}" y="{y-38}" width="20" height="6" rx="2" fill="#c8a070"/>'
            + ''.join(f'<ellipse cx="{x}" cy="{y-3-i*3}" rx="9" ry="2" fill="#e0b84a" stroke="#b8902a" stroke-width=".6"/>' for i in range(5)) + f'<rect x="{x+14}" y="{y-26}" width="24" height="10" rx="2" fill="#2e8a6a"/><text x="{x+26}" y="{y-19}" font-size="5" text-anchor="middle" fill="#fff" font-weight="700">สำรอง</text>')
def clockwait(x, y=146, t='รอ 1 ชม.'):
    return shadow(x, y, 10, .14) + f'<rect x="{x-2}" y="{y-40}" width="4" height="40" fill="#8a8f9a"/><g filter="{SH}"><circle cx="{x}" cy="{y-58}" r="20" fill="#fff"/></g><circle cx="{x}" cy="{y-58}" r="20" fill="none" stroke="#3a3f4a" stroke-width="2.4"/><path d="M{x} {y-58}v-13M{x} {y-58}l9 4" stroke="#2a2a32" stroke-width="2" stroke-linecap="round"/><rect x="{x-20}" y="{y-34}" width="40" height="10" rx="2" fill="#e07f1f"/><text x="{x}" y="{y-27}" font-size="5.4" text-anchor="middle" fill="#fff" font-weight="700">{t}</text>'
RECIPES[:0] = [
 ('shareholder-inspector-request', 'sishop', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + calc(120, 104) + magnifier2(156, 116), 132, 1.15) + sign2(226, 'ไม่มีผู้สอบบัญชี', 'ขอศาลตั้งได้', '#3d7ea6')),
 ('shareholder-inspector-request', 'siministry', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(242, 146, 62) + sharecerts(232, 116) + label(260, 104, '⅕', bg='#7a5ab0', fg='#fff', fs=8), 242, 1.05) + sign2(124, 'ถือหุ้นรวม ⅕', 'ขอให้ตั้งผู้ตรวจได้', '#7a5ab0')),
 ('shareholder-inspector-request', 'sihall', (-20, 380), lambda: BG('court', 'L') + big(daydial(128, '6', 'เดือน', 146, '#c0392b'), 128, 1.3) + sign2(226, 'ไม่เห็นด้วยมติ', 'ฟ้องใน 6 เดือน', '#c0392b')),
 ('year-end-reserve-report', 'yrflower', (-20, 380), lambda: BG('shop', 'L') + big(flowerbuckets(126), 126, 1.1) + sign2(226, 'บัญชีรับ–จ่าย', 'ลงทุกรายการ', '#2e8a6a')),
 ('year-end-reserve-report', 'yrregistry', (-20, 380), lambda: BG('gov', 'R') + big(daydial(240, '1', 'เดือน', 146, '#3d7ea6'), 240, 1.1) + sign2(124, 'ส่งงบนายทะเบียน', 'ภายใน 1 เดือน', '#3d7ea6')),
 ('year-end-reserve-report', 'yrjar', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + reservejar(124, 116), 132, 1.2) + sign2(226, 'ปันผลทุกครั้ง', 'กันสำรอง 1/20', '#e07f1f')),
 ('partner-contribution-labor', 'pcmarket', (-20, 380), lambda: BG('outdoor', 'L') + big(teaktable(132, 146, 66) + cashstack(112, 116, 'เงิน') + box(136, 116, 18, 14) + hardhat(160, 116), 132, 1.1) + sign2(226, 'ลงหุ้นได้', 'เงิน ของ หรือแรง', '#2e8a6a')),
 ('partner-contribution-labor', 'pcgarage', (-20, 380), lambda: BG('outdoor', 'R') + big(usedcar(230, 146, '#5a8ac8'), 230, 1.0) + sign2(124, 'ไม่เอารถมาตามตกลง', 'เตือนแล้วเอาออกได้', '#e07f1f')),
 ('partner-contribution-labor', 'pcnight', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + ballotbox(132, 116), 132, 1.2) + sign2(226, 'ลงหุ้นมากน้อย', 'โหวตคนละเสียง', '#7a5ab0')),
 ('unpaid-shares-call', 'uscall', (-20, 380), lambda: BG('office', 'L') + big(daydial(128, '21', 'วัน', 146, '#e07f1f'), 128, 1.3) + sign2(226, 'เรียกค่าหุ้น', 'แจ้งก่อน 21 วัน', '#e07f1f')),
 ('unpaid-shares-call', 'usboard', (-20, 380), lambda: BG('outdoor', 'R') + big(auctionsign(230), 230, 1.0) + sign2(124, 'ริบหุ้นแล้ว', 'ขายทอดตลาด', '#c0392b')),
 ('unpaid-shares-call', 'uscounter', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + sharecerts(124, 116) + nameplate(158, 116, 'กรรมการ'), 132, 1.15) + sign2(226, 'ใบหุ้น', 'กรรมการต้องลงชื่อ', '#3d7ea6')),
 ('liquidator-appointment', 'lqshop', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + archivebox(120, 116) + nameplate(156, 116, 'ผู้ชำระบัญชี'), 132, 1.15) + sign2(226, 'เลิกบริษัท', 'กรรมการชำระบัญชี', '#5a5f6a')),
 ('liquidator-appointment', 'lqregistry', (-20, 380), lambda: BG('gov', 'R') + big(daydial(240, '14', 'วัน', 146, '#c0392b'), 240, 1.1) + sign2(124, 'จดทะเบียนเลิก', 'ภายใน 14 วัน', '#c0392b')),
 ('liquidator-appointment', 'lqwarehouse', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'เซ็นร่วม', '#7a5ab0') + handshake2(158, 116), 132, 1.1) + sign2(226, 'ผู้ชำระบัญชีหลายคน', 'ต้องเซ็นร่วมกัน', '#7a5ab0')),
 ('agm-running-rules', 'agshop', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + downchart(132, 116), 132, 1.25) + sign2(226, 'ขาดทุนครึ่งทุน', 'เรียกประชุมทันที', '#c0392b')),
 ('agm-running-rules', 'aghall', (-20, 380), lambda: BG('condo', 'R') + big(clockwait(248), 248, 0.9) + sign2(124, 'คนไม่ครบ/ประธานไม่มา', 'รอ 1 ชม. ก่อน', '#e07f1f')),
 ('agm-running-rules', 'agvote', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + ballotbox(122, 116) + label(156, 104, 'ค้างหุ้น', bg='#c0392b', fg='#fff', fs=5.6), 132, 1.15) + sign2(226, 'ค้างค่าหุ้น', 'โหวตไม่ได้', '#c0392b')),
 ('board-meeting-rules', 'bmroom', (-20, 380), lambda: BG('office', 'L') + big(roundtable2(118) + emptychairs(146, 1), 126, 1.05) + sign2(226, 'ไม่ครบองค์ประชุม', 'มติไม่ผ่าน', '#c0392b')),
 ('board-meeting-rules', 'bmregistry', (-20, 380), lambda: BG('gov', 'R') + big(daydial(240, '14', 'วัน', 146, '#3d7ea6'), 240, 1.1) + sign2(124, 'เปลี่ยนกรรมการ', 'จดใน 14 วัน', '#3d7ea6')),
 ('board-meeting-rules', 'bmbranch', (-20, 380), lambda: BG('outdoor', 'L') + big(twoshops(124), 126, 0.95) + sign2(226, 'มอบอำนาจผู้จัดการ', 'ต้องทำตามคำสั่ง', '#2e8a6a')),
]

# ชุด v69 (เรื่อง 237–243)
def billdraft(x, y=116, t='ตั๋วแลกเงิน', note=''):
    g = (f'<g filter="{SH}"><rect x="{x-32}" y="{y-28}" width="64" height="28" rx="2" fill="#fff8e6"/></g><rect x="{x-32}" y="{y-28}" width="64" height="7" rx="2" fill="#b8902a"/>'
         f'<text x="{x}" y="{y-22.6}" font-size="4.8" text-anchor="middle" fill="#fff" font-weight="700">{t}</text>' + ''.join(f'<path d="M{x-28} {y-16+i*4}h{36+(i%2)*14}" stroke="#d8c8a0" stroke-width="1"/>' for i in range(3))
         + f'<path d="M{x+8} {y-6}q4-4 8 0t8 0" stroke="#3d7ea6" fill="none" stroke-width=".9"/>')
    if note:
        g += f'<rect x="{x-2}" y="{y-40}" width="36" height="10" rx="2" fill="#c0392b"/><text x="{x+16}" y="{y-33}" font-size="5" text-anchor="middle" fill="#fff" font-weight="700">{note}</text>'
    return g
def halfstamp(x, y=116):
    return billdraft(x, y, 'รับรองครึ่งเดียว') + f'<path d="M{x-32} {y-14}h64" stroke="#c0392b" stroke-width="1.4" stroke-dasharray="3 2"/><rect x="{x-10}" y="{y-26}" width="20" height="10" fill="none" stroke="#c0392b" stroke-width="1.4" transform="rotate(-10 {x} {y-21})"/>'
RECIPES[:0] = [
 ('company-statutory-meeting', 'smcafe', (-20, 380), lambda: BG('shop', 'L') + big(checkboard(126, 146, 'จองหุ้นครบ'), 126, 1.05) + sign2(226, 'ก่อนประชุมตั้งบริษัท', 'จองหุ้นให้ครบ', '#3d7ea6')),
 ('company-statutory-meeting', 'smmeeting', (-20, 380), lambda: BG('condo', 'R') + big(teaktable(240, 146, 62) + ballotbox(230, 116) + label(258, 104, '>½', bg='#2e8a6a', fg='#fff', fs=7), 240, 1.05) + sign2(124, 'มติ', 'เกินกึ่งทั้งคนและหุ้น', '#2e8a6a')),
 ('company-statutory-meeting', 'smregistry', (-20, 380), lambda: BG('gov', 'L') + big(daydial(128, '3', 'เดือน', 146, '#c0392b'), 128, 1.3) + sign2(226, 'จดทะเบียนบริษัท', 'ให้ทัน 3 เดือน', '#c0392b')),
 ('bill-holder-defenses', 'encontractor', (-20, 380), lambda: BG('warehouse', 'L') + big(teaktable(132, 146, 66) + billdraft(132, 116, 'ตั๋วที่รับโอนมา') + shield(160, 104, '#2e8a6a'), 132, 1.1) + sign2(226, 'ปัญหาคนออกตั๋ว', 'ไม่ใช่ปัญหาผู้ทรง', '#2e8a6a')),
 ('bill-holder-defenses', 'enstore', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 62) + magnifier2(240, 116), 240, 1.05) + sign2(124, 'ก่อนรับตั๋ว', 'อ่านข้อกำหนดพิเศษ', '#e07f1f')),
 ('bill-holder-defenses', 'enbank', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + billdraft(122, 116, 'ตั๋วเลยกำหนด') + hourglass(160, 116), 132, 1.1) + sign2(226, 'รับตั๋วช้า', 'สิทธิแคบลง', '#c0392b')),
 ('endorser-recovery-amount', 'rcparts', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + coinstacks(120, 116) + label(154, 104, '+ ดอก', bg='#2e8a6a', fg='#fff', fs=6), 132, 1.15) + sign2(226, 'จ่ายแทนแล้ว', 'เรียกคืนพร้อมดอก', '#2e8a6a')),
 ('endorser-recovery-amount', 'rcwarehouse', (-20, 380), lambda: BG('warehouse', 'R') + big(teaktable(240, 146, 62) + billdraft(240, 116, 'ตั๋วคืนมา'), 240, 1.05) + sign2(124, 'จ่ายแล้ว', 'เอาตั๋วกลับมา', '#3d7ea6')),
 ('endorser-recovery-amount', 'rcrain', (-20, 380), lambda: BG('outdoor', 'L') + big(bigstop(112, 146, 'เลย'), 112, 1.0) + sign2(226, 'พลาดเวลาคัดค้าน', 'ไล่เบี้ยไม่ได้', '#c0392b')),
 ('draw-bill-of-exchange', 'bxfactory', (-20, 380), lambda: BG('warehouse', 'L') + big(checkboard(126, 146, 'ตั๋ว 8 รายการ'), 126, 1.05) + sign2(226, 'เขียนให้ครบ', '8 รายการก่อนเซ็น', '#3d7ea6')),
 ('draw-bill-of-exchange', 'bxoffice', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + billdraft(240, 116, 'ขาดบางข้อ'), 240, 1.05) + sign2(124, 'ขาดบางข้อ', 'กฎหมายเติมให้', '#2e8a6a')),
 ('draw-bill-of-exchange', 'bxwarehouse', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + billdraft(132, 116, 'ข้อเกินกฎหมาย', 'ไม่มีผล'), 132, 1.15) + sign2(226, 'เขียนเกินกฎหมาย', 'ข้อนั้นไม่มีผล', '#7a5ab0')),
 ('qualified-acceptance', 'acgarage', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + billdraft(132, 116, 'ยื่นให้รับรอง'), 132, 1.15) + sign2(226, 'ยื่นให้รับรอง', 'ไม่ต้องทิ้งตั๋วไว้', '#3d7ea6')),
 ('qualified-acceptance', 'acshop', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 62) + halfstamp(240, 116), 240, 1.05) + sign2(124, 'รับรองครึ่งๆ', 'ปฏิเสธได้', '#e07f1f')),
 ('qualified-acceptance', 'acnight', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + weekendcal(122, 116) + moneybag(160, 116, 'จ่ายก่อน'), 132, 1.1) + sign2(226, 'จ่ายก่อนกำหนด', 'ผู้จ่ายเสี่ยงเอง', '#c0392b')),
 ('company-founding-memorandum', 'cfkitchen', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(132, 146, 66) + handshake2(132, 116), 132, 1.2) + sign2(226, 'ตั้งบริษัท', '2 คนก็เริ่มได้', '#2e8a6a')),
 ('company-founding-memorandum', 'cfoffice', (-20, 380), lambda: BG('office', 'R') + big(checkboard(236, 146, 'บริคณห์สนธิ'), 236, 1.0) + sign2(124, 'หนังสือบริคณห์สนธิ', '6 รายการต้องครบ', '#3d7ea6')),
 ('company-founding-memorandum', 'cfstreet', (-20, 380), lambda: BG('outdoor', 'L') + big(shopsign2(112, 146, 'ร้านสมใจ'), 112, 0.95) + sign2(226, 'ชื่อซ้ำ/คล้าย', 'อาจถูกสั่งเปลี่ยน', '#e07f1f')),
 ('bill-intervention', 'ivbakery', (-20, 380), lambda: BG('bakery', 'L') + big(teaktable(132, 146, 66) + croissants(122, 116) + handshake2(160, 116), 132, 1.1) + sign2(226, 'เข้าช่วยแก้หน้าได้', 'ยกเว้นผู้รับรอง', '#2e8a6a')),
 ('bill-intervention', 'ivoffice', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + billdraft(240, 116, 'แก้หน้า: ร้าน A'), 240, 1.05) + sign2(124, 'ระบุให้ชัด', 'ว่าแก้หน้าใคร', '#e07f1f')),
 ('bill-intervention', 'ivmarket', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + moneybag(122, 116, 'เต็ม') + stamp(156, 116, '#3d7ea6'), 132, 1.2) + sign2(226, 'จ่ายเต็มจำนวน', 'ได้สิทธิผู้ทรง', '#3d7ea6')),
]

# ชุด v70 (เรื่อง 230–236)
def treeroots(x, y=146):
    return (tree(x, y, '#5aa06a') + f'<path d="M{x} {y}q10 6 30 4t26 2M{x} {y}q-8 8-24 6" stroke="#7a5030" stroke-width="3" fill="none"/>' + crack(x + 34, y - 4)
            + f'<path d="M{x+20} {y-2}l6-4l6 4l6-4" stroke="#8a8f9a" fill="none"/>')
def boat(x, y=146):
    return (f'<rect x="{x-50}" y="{y-14}" width="100" height="14" fill="#6aa6d6"/>' + ''.join(f'<path d="M{x-48+i*20} {y-8}q5-3 10 0" stroke="#fff" fill="none"/>' for i in range(5))
            + f'<path d="M{x-36} {y-26}h72l-10 14h-52z" fill="#c0392b"/><rect x="{x-14}" y="{y-42}" width="28" height="16" fill="#f6f2e6"/><rect x="{x-10}" y="{y-38}" width="8" height="6" fill="#9ab8d0"/><rect x="{x+2}" y="{y-38}" width="8" height="6" fill="#9ab8d0"/>')
def okcheque(x, y=116):
    return bigcheque2(x, y) + f'<g transform="rotate(-12 {x+10} {y-14})"><rect x="{x-6}" y="{y-20}" width="32" height="11" rx="2" fill="none" stroke="#2e8a6a" stroke-width="1.6"/><text x="{x+10}" y="{y-11.6}" font-size="6" text-anchor="middle" fill="#2e8a6a" font-weight="900">ใช้ได้</text></g>'
RECIPES[:0] = [
 ('bank-certified-cheque', 'ccyard', (-20, 380), lambda: BG('outdoor', 'L') + big(teaktable(132, 146, 66) + okcheque(132, 116), 132, 1.2) + sign2(226, 'ธนาคารรับรองเช็ค', '= ลูกหนี้ชั้นต้น', '#2e8a6a')),
 ('bank-certified-cheque', 'ccbank', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(240, 146, 62) + okcheque(232, 116) + label(262, 92, '?', bg='#e07f1f', fg='#fff', fs=9), 240, 1.05) + sign2(124, 'ใครเป็นคนขอรับรอง', 'สำคัญมาก', '#e07f1f')),
 ('bank-certified-cheque', 'ccnight', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + bigcheque2(124, 116) + shield(160, 104, '#3d7ea6'), 132, 1.1) + sign2(226, 'ธนาคารจ่ายโดยสุจริต', 'ไม่ต้องรับผิด', '#3d7ea6')),
 ('neighbor-tree-roots', 'trroots', (-20, 380), lambda: BG('outdoor', 'L') + big(treeroots(104), 112, 1.0) + sign2(226, 'รากรุกเข้ามา', 'ตัดได้เลย', '#2e8a6a')),
 ('neighbor-tree-roots', 'trbranch', (-20, 380), lambda: BG('outdoor', 'R') + big(tree(244, 146, '#5aa06a'), 244, 1.0) + sign2(124, 'กิ่งยื่นมา', 'บอกก่อนค่อยตัด', '#e07f1f')),
 ('neighbor-tree-roots', 'trletter', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'ขอให้ตัดกิ่ง', '#3d7ea6') + weekendcal(158, 116), 132, 1.05) + sign2(226, 'ส่งหนังสือ', 'ขอให้ตัด + กำหนดวัน', '#3d7ea6')),
 ('shop-asset-mortgage', 'mkoffice', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'โฉนด', '#2e8a6a') + nameplate(156, 116, 'เจ้าของ'), 132, 1.1) + sign2(226, 'จำนองได้', 'ต้องเป็นเจ้าของ', '#2e8a6a')),
 ('shop-asset-mortgage', 'mkbank', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(240, 146, 62) + doc2(230, 84, 'สัญญาจำนอง', '#3d7ea6') + coins(260, 116), 240, 1.0) + sign2(124, 'ระบุทรัพย์', 'กับจำนวนเงินบาท', '#3d7ea6')),
 ('shop-asset-mortgage', 'mkdock', (-20, 380), lambda: BG('outdoor', 'L') + big(boat(122), 122, 1.1) + sign2(226, 'ไม่จ่ายหนี้', 'ทรัพย์ไม่หลุดเอง', '#e07f1f')),
 ('subcontract-quality', 'scfactory', (-20, 380), lambda: BG('office', 'L') + big(conveyor(126), 126, 1.15) + sign2(226, 'ส่งงานต่อได้', 'แต่ยังรับผิดเอง', '#e07f1f')),
 ('subcontract-quality', 'scwrong', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 62) + box(230, 116, 24, 20) + crack(256, 104), 240, 1.1) + sign2(124, 'งานผิด', 'ลูกค้าไม่ต้องไปคุยโรงงาน', '#c0392b')),
 ('subcontract-quality', 'screscue', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'proof', '#2e8a6a') + stamp(156, 116, '#2e8a6a'), 132, 1.1) + sign2(226, 'ก่อนผลิตทุกครั้ง', 'ขอ proof ให้ดู', '#2e8a6a')),
 ('pledge-rights-and-bills', 'pbshop', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(128, 146, 66) + sharecerts(118, 116) + openedenv(152, 116), 128, 0.95) + sign2(226, 'สิทธิมีตราสาร', 'ส่งมอบ + แจ้ง', '#3d7ea6')),
 ('pledge-rights-and-bills', 'pbbank', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(240, 146, 62) + billdraft(240, 116, 'ถึงกำหนดแล้ว'), 240, 1.05) + sign2(124, 'ตั๋วถึงกำหนด', 'เก็บเงินได้เลย', '#2e8a6a')),
 ('pledge-rights-and-bills', 'pbcafe', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + handshake2(122, 116) + archivebox(160, 116), 132, 1.1) + sign2(226, 'คืนเอกสาร', '= จำนำจบ', '#7a5ab0')),
 ('bill-partial-payment-extension', 'bhhotel', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(132, 146, 66) + moneybag(122, 116, 'ได้แล้ว') + billdraft(162, 116, 'เวนตั๋ว'), 132, 1.0) + sign2(226, 'ได้เงินแล้ว', 'ค่อยเวนตั๋ว', '#2e8a6a')),
 ('bill-partial-payment-extension', 'bhoffice', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + hourglass(230, 116) + label(258, 104, 'ผ่อน', bg='#c0392b', fg='#fff', fs=6), 240, 1.1) + sign2(124, 'ยอมผ่อนเวลา', 'เสียสิทธิไล่เบี้ย', '#c0392b')),
 ('bill-partial-payment-extension', 'bhflood', (-20, 380), lambda: BG('outdoor', 'L') + big(teaktable(132, 146, 66) + bigphone2(132, 116, 'แจ้งเหตุด่วน!'), 132, 1.2) + sign2(226, 'เหตุสุดวิสัย', 'ต้องแจ้งทันที', '#e07f1f')),
 ('mortgage-for-partner-debt', 'mpcafe', (-20, 380), lambda: BG('shop', 'L') + big(landplot2(124, 100, 'ที่ดินเรา'), 124, 1.0) + sign2(226, 'จำนองค้ำหนี้คนอื่น', 'ทรัพย์เราเสี่ยง', '#c0392b')),
 ('mortgage-for-partner-debt', 'mpbank', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(240, 146, 62) + coinstacks(230, 116) + label(258, 104, 'เรียกคืน', bg='#2e8a6a', fg='#fff', fs=5.4), 240, 1.1) + sign2(124, 'จ่ายแทนแล้ว', 'เรียกคืนได้', '#2e8a6a')),
 ('mortgage-for-partner-debt', 'mphouse', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + fourcards(132, 116), 132, 1.15) + sign2(226, 'หลายคนจำนอง', 'ระบุลำดับให้ชัด', '#7a5ab0')),
]

# ชุด v71 (เรื่อง 223–229)
def posmachine(x, y=116, bug=True):
    g = (f'<g filter="{SH}"><rect x="{x-22}" y="{y-38}" width="44" height="30" rx="3" fill="#2a2e38"/></g><rect x="{x-19}" y="{y-35}" width="38" height="24" rx="1" fill="#eaf4fb"/>'
         f'<path d="M{x-6} {y-8}h12l4 8h-20z" fill="#5a5f6a"/>' + ''.join(f'<rect x="{x-15+i*8}" y="{y-31}" width="6" height="5" rx="1" fill="{("#7ac08a", "#f2c832", "#6aa6d6", "#e85a5a")[i]}"/>' for i in range(4)))
    if bug:
        g += f'<ellipse cx="{x+4}" cy="{y-18}" rx="5" ry="4" fill="#c0392b"/><path d="M{x-2} {y-21}l-3-2M{x-2} {y-15}l-3 2M{x+10} {y-21}l3-2M{x+10} {y-15}l3 2" stroke="#c0392b"/>'
    return g
def gasgrill(x, y=146):
    return gastank(x - 26, y) + f'<path d="M{x-14} {y-24}q14-6 22 6" stroke="#5a5f6a" stroke-width="2" fill="none"/><path d="M{x+2} {y-40}q-6-10 2-18q4 8 10 2q2 10-4 16z" fill="#f29a2a"/>'
RECIPES[:0] = [
 ('custom-pos-system', 'pssbug', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + posmachine(132, 116), 132, 1.2) + sign2(226, 'บั๊กภายใน 1 ปี', 'ผู้รับจ้างต้องแก้', '#c0392b')),
 ('custom-pos-system', 'pscode', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + doc2(230, 84, '</> ซอร์สโค้ด', '#3d7ea6') + keyonring(260, 116), 240, 1.0) + sign2(124, 'จ้างทำระบบ', 'ลิขสิทธิ์เป็นของผู้ว่าจ้าง', '#3d7ea6')),
 ('custom-pos-system', 'psfix', (-20, 380), lambda: BG('office', 'L') + big(checkboard(126, 146, 'ขอบเขตงาน'), 126, 1.05) + sign2(226, 'เขียนในสัญญา', 'ขอบเขตงาน + ซอร์สโค้ด', '#2e8a6a')),
 ('shop-dog-bites', 'cdcafe', (-20, 380), lambda: BG('shop', 'L') + big(dog(112, 146, '#c89a6a', 1.7), 112, 1.0) + sign2(226, 'สัตว์ทำเสียหาย', 'เจ้าของรับผิด', '#c0392b')),
 ('shop-dog-bites', 'cdbite', (-20, 380), lambda: BG('outdoor', 'R') + big(dog(236, 146, '#c89a6a', 1.6) + label(240, 92, 'ถูกแกล้ง', bg='#e07f1f', fg='#fff', fs=6), 240, 1.0) + sign2(124, 'คนยั่วสัตว์ก่อน', 'ไล่เบี้ยได้', '#e07f1f')),
 ('shop-dog-bites', 'cdcare', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + firstaid(132, 116), 132, 1.2) + sign2(226, 'ดูแลคนเจ็บก่อน', 'ค่อยคุยเรื่องเงิน', '#2e8a6a')),
 ('seller-holds-until-paid', 'hgwalkin', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + box(120, 116, 24, 20) + cashstack(156, 116, 'จ่ายก่อน'), 132, 1.15) + sign2(226, 'ไม่ให้เครดิต', 'จ่ายก่อนค่อยส่ง', '#3d7ea6')),
 ('seller-holds-until-paid', 'hgrumor', (-20, 380), lambda: BG('outdoor', 'R') + big(auctionsign(232), 232, 1.0) + sign2(124, 'ผู้ซื้อล้มละลาย', 'ยึดของไว้ได้', '#e07f1f')),
 ('seller-holds-until-paid', 'hgletter', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'ขอหลักประกัน', '#2e8a6a') + shield(158, 104, '#2e8a6a'), 132, 1.1) + sign2(226, 'ก่อนส่งของ', 'ขอหลักประกัน', '#2e8a6a')),
 ('brand-collab-profit', 'clbooth', (-20, 380), lambda: BG('outdoor', 'L') + big(stall(124, 146, '#a87ad8'), 124, 1.0) + sign2(226, 'ไม่ตกลงสัดส่วน', 'แบ่งตามเงินที่ลง', '#7a5ab0')),
 ('brand-collab-profit', 'clrestock', (-20, 380), lambda: BG('warehouse', 'R') + big(bigstop(244, 146, 'ทักท้วง'), 244, 0.9) + sign2(124, 'อีกฝ่ายทักท้วง', 'ทำสัญญาไม่ได้', '#c0392b')),
 ('brand-collab-profit', 'clsheet', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + handshake2(122, 116) + doc2(160, 80, '1 หน้า', '#2e8a6a'), 132, 1.1) + sign2(226, 'ก่อนเริ่มคอลแลบ', 'ทำข้อตกลงหน้าเดียว', '#2e8a6a')),
 ('shared-order-split', 'gbmill', (-20, 380), lambda: BG('shop', 'L') + big(ricesacks(126), 126, 1.25) + sign2(226, 'ใครเซ็นสั่ง', 'ถูกทวงเต็มได้', '#e07f1f')),
 ('shared-order-split', 'gbunpaid', (-20, 380), lambda: BG('outdoor', 'R') + big(threeshops(230), 230, 0.9) + sign2(124, 'จ่ายแทนแล้ว', 'ไล่เบี้ยได้', '#2e8a6a')),
 ('shared-order-split', 'gbsheet', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + receiptlong(116, 116) + receiptlong(140, 116) + receiptlong(164, 116), 132, 1.05) + sign2(226, 'แยกบิลรายร้าน', 'ปลอดภัยสุด', '#3d7ea6')),
 ('gas-fire-neighbor', 'gfgrill', (-20, 380), lambda: BG('home', 'L') + big(gasgrill(130), 130, 1.4) + sign2(226, 'ครอบครองของอันตราย', '= ต้องรับผิด', '#c0392b')),
 ('gas-fire-neighbor', 'gfneighbor', (-20, 380), lambda: BG('outdoor', 'R') + big(sootwall(232, 146, 70), 232, 1.0) + sign2(124, 'ร้านข้างๆ เสียหาย', 'ต้องมีหลักฐาน', '#e07f1f')),
 ('gas-fire-neighbor', 'gfsafety', (-20, 380), lambda: BG('kitchen', 'L') + big(checkboard(126, 146, 'ตรวจถังแก๊ส'), 126, 1.05) + sign2(226, 'เปลี่ยนถังทุกครั้ง', 'ตรวจรั่วก่อน', '#2e8a6a')),
 ('shop-relocation-staff', 'rlnotice', (-20, 380), lambda: BG('shop', 'L') + big(daydial(128, '30', 'วัน', 146, '#3d7ea6'), 128, 1.3) + sign2(226, 'จะย้ายร้าน', 'ปิดประกาศ ≥ 30 วัน', '#3d7ea6')),
 ('shop-relocation-staff', 'rlfamily', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 62) + moneybag(240, 116, 'ชดเชย'), 240, 1.15) + sign2(124, 'ไม่ไปเพราะเดือดร้อน', 'ได้ค่าชดเชย', '#2e8a6a')),
 ('shop-relocation-staff', 'rlplan', (-20, 380), lambda: BG('office', 'L') + big(roundtable2(118) + emptychairs(146, 1), 126, 1.05) + sign2(226, 'ก่อนประกาศ', 'ถามพนักงานก่อน', '#7a5ab0')),
]

# ชุด v72 (เรื่อง 216–222 ค้าขาย)
def suitcases(x, y=146):
    return (shadow(x, y, 30, .14) + f'<rect x="{x-30}" y="{y-40}" width="30" height="40" rx="4" fill="#c0392b"/><path d="M{x-21} {y-40}v-6h12v6" stroke="#5a5f6a" stroke-width="2" fill="none"/><path d="M{x-24} {y-30}v24M{x-6} {y-30}v24" stroke="#8a2a1e"/>'
            f'<rect x="{x+4}" y="{y-30}" width="26" height="30" rx="4" fill="#3d7ea6"/><path d="M{x+11} {y-30}v-6h12v6" stroke="#5a5f6a" stroke-width="2" fill="none"/><rect x="{x+8}" y="{y-20}" width="18" height="8" rx="1" fill="#fff"/><text x="{x+17}" y="{y-14}" font-size="4.4" text-anchor="middle" fill="#c0392b" font-weight="700">ค้าง</text>')
def quotepaper2(x, y=116, note='หมดอายุ'):
    return doc2(x, y - 36, 'ใบเสนอราคา', '#3d7ea6') + f'<g transform="rotate(-14 {x} {y-14})"><rect x="{x-18}" y="{y-20}" width="36" height="11" rx="2" fill="none" stroke="#c0392b" stroke-width="1.6"/><text x="{x}" y="{y-11.6}" font-size="5.6" text-anchor="middle" fill="#c0392b" font-weight="900">{note}</text></g>'
def splitfront(x, y=146):
    return (shadow(x, y, 46, .12) + f'<rect x="{x-46}" y="{y-70}" width="92" height="70" fill="#f6efe2"/><path d="M{x-50} {y-70}h100l-4 12h-92z" fill="#e85a5a"/><path d="M{x} {y-58}v58" stroke="#8a6a4a" stroke-width="2" stroke-dasharray="4 3"/>'
            f'<rect x="{x-40}" y="{y-44}" width="32" height="30" fill="#cfe4f2"/><rect x="{x+8}" y="{y-44}" width="32" height="30" fill="#f2e0c8"/><text x="{x-24}" y="{y-6}" font-size="5.6" text-anchor="middle" fill="#5a3a12" font-weight="700">ร้านเรา</text><text x="{x+24}" y="{y-6}" font-size="5.6" text-anchor="middle" fill="#5a3a12" font-weight="700">เพื่อน</text>')
RECIPES[:0] = [
 ('staff-security-deposit', 'sbhire', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + cashdrawer_open(132, 116), 132, 1.2) + sign2(226, 'ห้ามเก็บเงินประกัน', 'เว้นงานดูแลเงิน', '#c0392b')),
 ('staff-security-deposit', 'sbpayslip', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + receiptlong(230, 116) + label(258, 104, '≤10%', bg='#3d7ea6', fg='#fff', fs=6.4), 240, 1.1) + sign2(124, 'หักเงินประกัน', 'ไม่เกิน 10%/เดือน', '#3d7ea6')),
 ('staff-security-deposit', 'sbreturn', (-20, 380), lambda: BG('home', 'L') + big(daydial(128, '7', 'วัน', 146, '#2e8a6a'), 128, 1.3) + sign2(226, 'พนักงานลาออก', 'คืนเงินใน 7 วัน', '#2e8a6a')),
 ('carpenter-paid-vanished', 'cpwait', (-20, 380), lambda: BG('home', 'L') + big(toolwall(126), 126, 1.0) + sign2(226, 'ช่างไม่เริ่มงาน', 'เลิกได้ไม่ต้องรอ', '#e07f1f')),
 ('carpenter-paid-vanished', 'cpghost', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + coinstacks(230, 116) + label(258, 104, '+ ดอก', bg='#2e8a6a', fg='#fff', fs=6), 240, 1.1) + sign2(124, 'เลิกสัญญาแล้ว', 'ขอเงินคืน + ดอกเบี้ย', '#2e8a6a')),
 ('carpenter-paid-vanished', 'cpletter', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'มัดจำ ≤ 30%', '#3d7ea6') + weekendcal(158, 116), 132, 1.05) + sign2(226, 'มัดจำไม่เกิน 30%', 'แบ่งงวดตามงาน', '#3d7ea6')),
 ('guesthouse-guest-unpaid', 'ghcheckout', (-20, 380), lambda: BG('condo', 'L') + big(suitcases(126), 126, 1.2) + sign2(226, 'แขกค้างค่าห้อง', 'ยึดหน่วงกระเป๋าได้', '#e07f1f')),
 ('guesthouse-guest-unpaid', 'ghstorage', (-20, 380), lambda: BG('office', 'R') + big(daydial(240, '6', 'สัปดาห์', 146, '#7a5ab0'), 240, 1.1) + sign2(124, 'เก็บ 6 สัปดาห์ + ประกาศ', 'จึงขายได้', '#7a5ab0')),
 ('guesthouse-guest-unpaid', 'ghlog', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + camera(122, 116) + nameplate(158, 116, 'พยาน'), 132, 1.15) + sign2(226, 'ตอนเก็บของ', 'ถ่ายรูป + มีพยาน', '#3d7ea6')),
 ('customer-claims-paid', 'rpice', (-20, 380), lambda: BG('shop', 'L') + big(icecart(124), 124, 1.15) + sign2(226, 'จ่ายเงินแล้ว', 'มีสิทธิได้ใบเสร็จ', '#3d7ea6')),
 ('customer-claims-paid', 'rpdispute', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + receiptlong(228, 116) + receiptlong(254, 116), 240, 1.1) + sign2(124, 'ใบเสร็จงวดใหม่', '= งวดเก่าจ่ายแล้ว', '#e07f1f')),
 ('customer-claims-paid', 'rpsystem', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 66) + calc(112, 104) + label(144, 108, 'ค้าง 2,000', bg='#c0392b', fg='#fff', fs=6), 124, 1.1) + sign2(226, 'ทุกใบเสร็จ', 'เขียนยอดค้างไว้', '#2e8a6a')),
 ('landlord-locks-shop', 'lkrent', (-20, 380), lambda: BG('shop', 'L') + big(daydial(128, '15', 'วัน', 146, '#e07f1f'), 128, 1.3) + sign2(226, 'ก่อนเลิกเช่า', 'ต้องเตือน 15 วัน', '#e07f1f')),
 ('landlord-locks-shop', 'lklocked', (-20, 380), lambda: BG('outdoor', 'R') + big(glassdoor_chain(232), 232, 1.0) + sign2(124, 'มีบุริมสิทธิ', '≠ ล็อกร้านยึดเอง', '#c0392b')),
 ('landlord-locks-shop', 'lkplan', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'แผนผ่อนค่าเช่า', '#2e8a6a') + weekendcal(158, 116), 132, 1.05) + sign2(226, 'เสนอแผนจ่าย', 'เป็นหนังสือ', '#2e8a6a')),
 ('quote-validity-expired', 'qeshop', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + quotepaper2(132, 116, 'ยืน 30 วัน'), 132, 1.15) + sign2(226, 'ยืนราคาไว้', 'ถอนไม่ได้ในเวลานั้น', '#3d7ea6')),
 ('quote-validity-expired', 'qelate', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + quotepaper2(240, 116), 240, 1.1) + sign2(124, 'ตอบตกลงช้า', '= คำเสนอใหม่', '#e07f1f')),
 ('quote-validity-expired', 'qenew', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'หมดอายุ 31 ธ.ค.', '#2e8a6a') + stamp(158, 116, '#2e8a6a'), 132, 1.1) + sign2(226, 'ในใบเสนอราคา', 'ระบุวันหมดอายุชัด', '#2e8a6a')),
 ('shop-space-sublet', 'sbfront', (-20, 380), lambda: BG('outdoor', 'L') + big(splitfront(124), 124, 1.0) + sign2(226, 'แบ่งบางส่วนให้เช่า', '= เช่าช่วง', '#e07f1f')),
 ('shop-space-sublet', 'sblandlord', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + doc2(230, 84, 'บอกเลิกเช่า', '#c0392b') + keyonring(260, 116), 240, 1.0) + sign2(124, 'ฝ่าฝืนสัญญา', 'เจ้าของบอกเลิกได้', '#c0392b')),
 ('shop-space-sublet', 'sbagreement', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'หนังสือยินยอม', '#2e8a6a') + handshake2(160, 116), 132, 1.05) + sign2(226, 'ขอหนังสือยินยอม', 'จากเจ้าของตึก', '#2e8a6a')),
]

# ชุด v73 (เรื่อง 216–222 เงินและหนี้ b47–b53)
def debtstack(x, y=116):
    return ''.join(f'<g filter="{SH}"><rect x="{x-26+i*18}" y="{y-24-i*4}" width="16" height="{24+i*4}" rx="1.4" fill="{c}"/></g><text x="{x-18+i*18}" y="{y-6}" font-size="5" text-anchor="middle" fill="#fff" font-weight="700">ก้อน{i+1}</text>' for i, c in enumerate(('#3d7ea6', '#e07f1f', '#7a5ab0')))
def househalf(x, y=146):
    return framehouse(x, y, 84) + f'<path d="M{x} {y-74}v74" stroke="#c0392b" stroke-width="2.4" stroke-dasharray="4 3"/><rect x="{x-34}" y="{y-14}" width="24" height="10" rx="2" fill="#3d7ea6"/><text x="{x-22}" y="{y-7}" font-size="5" text-anchor="middle" fill="#fff">ของเรา</text><rect x="{x+10}" y="{y-14}" width="24" height="10" rx="2" fill="#e07f1f"/><text x="{x+22}" y="{y-7}" font-size="5" text-anchor="middle" fill="#fff">ของคู่</text>'
def rings(x, y=116, broken=False):
    g = f'<circle cx="{x-6}" cy="{y-12}" r="8" fill="none" stroke="#e0b84a" stroke-width="3"/><circle cx="{x+6}" cy="{y-12}" r="8" fill="none" stroke="#c8ccd2" stroke-width="3"/><path d="M{x-8} {y-22}l2-4l3 3z" fill="#bfe0ee"/>'
    if broken:
        g += f'<path d="M{x+12} {y-24}l-4 6l4 2l-4 6" stroke="#c0392b" stroke-width="1.6" fill="none"/>'
    return g
def cards_chips(x, y=116):
    return (''.join(f'<ellipse cx="{x-16+i*3}" cy="{y-3-i*3}" rx="9" ry="3" fill="{("#c0392b", "#2e8a6a", "#3d7ea6", "#e0b84a", "#c0392b")[i]}" stroke="#fff" stroke-width=".6"/>' for i in range(5))
            + f'<g transform="rotate(-12 {x+12} {y-14})"><rect x="{x+2}" y="{y-28}" width="18" height="24" rx="2" fill="#fff" stroke="#8a94a0"/><text x="{x+11}" y="{y-12}" font-size="10" text-anchor="middle" fill="#c0392b">♥</text></g><g transform="rotate(10 {x+22} {y-14})"><rect x="{x+14}" y="{y-28}" width="18" height="24" rx="2" fill="#fff" stroke="#8a94a0"/><text x="{x+23}" y="{y-12}" font-size="10" text-anchor="middle" fill="#2a2a32">♠</text></g>')
RECIPES[:0] = [
 ('multiple-debts-payment-which-first', 'b47pick', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + debtstack(132, 116), 132, 1.2) + sign2(226, 'จ่ายไม่พอทุกก้อน', 'ระบุได้ว่าก้อนไหน', '#3d7ea6')),
 ('multiple-debts-payment-which-first', 'b47default', (-20, 380), lambda: BG('office', 'R') + big(teaktable(248, 146, 60) + weekendcal(248, 116), 248, 1.0) + sign2(124, 'ไม่ระบุ', 'ตัดก้อนถึงกำหนดก่อน', '#e07f1f')),
 ('multiple-debts-payment-which-first', 'b47interest', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + coinstacks(120, 116) + label(154, 104, 'ดอกก่อน', bg='#7a5ab0', fg='#fff', fs=6), 132, 1.15) + sign2(226, 'จ่ายไม่พอ', 'ตัดดอกก่อนต้น', '#7a5ab0')),
 ('will-community-property-over-share', 'b50whole', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 66) + doc2(124, 86, 'พินัยกรรม', '#c0392b'), 124, 1.0) + sign2(226, 'ยกสินสมรสทั้งหมด', 'เกินส่วนตัวไม่ได้', '#c0392b')),
 ('will-community-property-over-share', 'b50split', (-20, 380), lambda: BG('outdoor', 'R') + big(teaktable(244, 146, 62) + doc2(234, 86, 'สินสมรส ½', '#3d7ea6') + doc2(258, 86, 'มรดก', '#e07f1f'), 244, 0.95) + sign2(124, 'แบ่งสินสมรสก่อน', 'ค่อยแบ่งมรดก', '#3d7ea6')),
 ('will-community-property-over-share', 'b50own', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'ทรัพย์ส่วนตัว', '#2e8a6a') + keyonring(158, 116), 132, 1.1) + sign2(226, 'ยกได้', 'เฉพาะของตัวเอง', '#2e8a6a')),
 ('spouse-property-contract-revoke', 'b48gift', (-20, 380), lambda: BG('home', 'L') + big(teaktable(110, 146, 60) + rings(100, 116) + doc2(124, 86, 'ยกให้', '#e07f1f'), 110, 1.15) + sign2(226, 'ยกให้กันระหว่างสมรส', 'บอกล้างได้', '#e07f1f')),
 ('spouse-property-contract-revoke', 'b48third', (-20, 380), lambda: BG('outdoor', 'R') + big(teaktable(244, 146, 62) + doc2(234, 86, 'โฉนด', '#2e8a6a') + shield(262, 104, '#2e8a6a'), 244, 1.0) + sign2(124, 'คนซื้อต่อสุจริต', 'ไม่ถูกกระทบ', '#2e8a6a')),
 ('spouse-property-contract-revoke', 'b48prenup', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'สัญญาก่อนสมรส', '#3d7ea6') + stamp(158, 116, '#3d7ea6'), 132, 1.1) + sign2(226, 'สัญญาก่อนแต่ง', 'ต้องจดกับทะเบียนสมรส', '#3d7ea6')),
 ('adultery-divorce-compensation-paramour', 'b52affair', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + rings(124, 116, True) + moneybag(158, 116, 'ทดแทน'), 132, 1.15) + sign2(226, 'หย่าเพราะมีชู้', 'เรียกได้ทั้งสองคน', '#c0392b')),
 ('adultery-divorce-compensation-paramour', 'b52abandon', (-20, 380), lambda: BG('home', 'R') + big(lockeddoor(232), 232, 0.95) + sign2(124, 'จงใจให้ทนไม่ได้', 'เรียกค่าทดแทนได้', '#e07f1f')),
 ('adultery-divorce-compensation-paramour', 'b52installment', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + weekendcal(122, 116) + coins(158, 116), 132, 1.1) + sign2(226, 'ศาลกำหนด', 'จ่ายครั้งเดียว/เป็นงวด', '#7a5ab0')),
 ('spouse-gambling-community-property-court', 'b51gamble', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + cards_chips(128, 116), 132, 1.25) + sign2(226, 'ผลาญสินสมรส', 'ขอจัดการแต่ผู้เดียว', '#c0392b')),
 ('spouse-gambling-community-property-court', 'b51debt', (-20, 380), lambda: BG('court', 'R') + big(scale_debt(236, 146, 'หนี้ > ½'), 236, 1.0) + sign2(124, 'หนี้เกินครึ่ง', 'ขอแยกสินสมรส', '#e07f1f')),
 ('spouse-gambling-community-property-court', 'b51shop', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + keyonring(120, 116) + nameplate(156, 116, 'ดูแลร้าน'), 132, 1.15) + sign2(226, 'ขอดูแลเฉพาะร้าน', 'ถ้าดีกว่า', '#2e8a6a')),
 ('spouse-loan-prescription-after-divorce', 'b49decade', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + rings(120, 116, True) + hourglass(158, 116), 132, 1.15) + sign2(226, 'หนี้ระหว่างคู่สมรส', 'อายุความยืด 1 ปี', '#3d7ea6')),
 ('spouse-loan-prescription-after-divorce', 'b49chat', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + bigphone2(240, 116, 'ยืม 5,000 นะ'), 240, 1.15) + sign2(124, 'เกิน 2,000', 'ต้องมีหลักฐาน', '#e07f1f')),
 ('spouse-loan-prescription-after-divorce', 'b49ten', (-20, 380), lambda: BG('gov', 'L') + big(daydial(128, '10', 'ปี', 146, '#2e8a6a'), 128, 1.3) + sign2(226, 'เงินกู้ทั่วไป', 'อายุความ 10 ปี', '#2e8a6a')),
 ('child-money-guardian-account-at-adult', 'b53missing', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + piggy(132, 116), 132, 1.3) + sign2(226, 'เงินของลูก', 'เหลือต้องเก็บไว้ให้', '#3d7ea6')),
 ('child-money-guardian-account-at-adult', 'b53account', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + bigregister(230, 116) + keyonring(260, 116), 240, 1.1) + sign2(124, 'บรรลุนิติภาวะ', 'ส่งมอบพร้อมบัญชี', '#2e8a6a')),
 ('child-money-guardian-account-at-adult', 'b53deadline', (-20, 380), lambda: BG('court', 'L') + big(daydial(118, '1', 'ปี', 146, '#c0392b'), 118, 1.1) + sign2(226, 'ฟ้องผู้แทน', 'ภายใน 1 ปีหลังบรรลุ', '#c0392b')),
]

# ชุด v74 (เรื่อง 212–215)
def usdinvoice(x, y=116):
    return doc2(x, y - 36, 'INVOICE $', '#2e8a6a') + f'<circle cx="{x+14}" cy="{y-10}" r="8" fill="#e0b84a"/><text x="{x+14}" y="{y-7}" font-size="9" text-anchor="middle" fill="#7a5a12" font-weight="900">฿</text>'
def lanterns2(x, y=116):
    return f'<path d="M{x-40} {y-60}q40 14 80 0" stroke="#5a5f6a" fill="none"/>' + ''.join(f'<path d="M{x-30+i*20} {y-56+(i%2)*4}v6" stroke="#5a5f6a"/><ellipse cx="{x-30+i*20}" cy="{y-42+(i%2)*4}" rx="7" ry="9" fill="#c0392b"/><rect x="{x-34+i*20}" y="{y-52+(i%2)*4}" width="8" height="2.4" fill="#e0b84a"/><rect x="{x-34+i*20}" y="{y-34+(i%2)*4}" width="8" height="2.4" fill="#e0b84a"/>' for i in range(4))
def scratchedcar(x, y=146):
    return usedcar(x, y, '#e8eef4') + f'<path d="M{x-22} {y-26}l14 4l10-3l12 5" stroke="#c0392b" stroke-width="1.8" fill="none"/>'
RECIPES[:0] = [
 ('foreign-currency-invoice', 'fxinbox', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 66) + usdinvoice(124, 120), 124, 0.95) + sign2(226, 'บิลดอลลาร์', 'จ่ายเป็นบาทได้', '#2e8a6a')),
 ('foreign-currency-invoice', 'fxlate', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + downchart(240, 116), 240, 1.1) + sign2(124, 'จ่ายช้า', 'เสี่ยงเรทแย่ลง', '#c0392b')),
 ('foreign-currency-invoice', 'fxhotel', (-20, 380), lambda: BG('condo', 'L') + big(fxboard(126), 126, 1.05) + sign2(226, 'ในสัญญา', 'ระบุสกุลเงิน + เรท', '#3d7ea6')),
 ('carwash-staff-damage', 'cwbay', (-20, 380), lambda: BG('outdoor', 'L') + big(scratchedcar(124), 124, 1.05) + sign2(226, 'ลูกจ้างทำรถพัง', 'นายจ้างร่วมรับผิด', '#c0392b')),
 ('carwash-staff-damage', 'cwstaff', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + receiptlong(230, 116) + label(258, 104, 'มีเพดาน', bg='#e07f1f', fg='#fff', fs=5.6), 240, 1.1) + sign2(124, 'ไล่เบี้ยลูกจ้างได้', 'หักเงินเดือนมีเพดาน', '#e07f1f')),
 ('carwash-staff-damage', 'cwcheck', (-20, 380), lambda: BG('outdoor', 'L') + big(carwash(124), 124, 1.0) + sign2(226, 'ก่อนรับรถ', 'ถ่ายรูปรอบคัน', '#2e8a6a')),
 ('partner-death-shop', 'pdnoodle', (-20, 380), lambda: BG('noodle', 'L') + big(teaktable(132, 146, 66) + bowls(120, 112, 2) + tombstone_frame(158, 116), 132, 1.1) + sign2(226, 'หุ้นส่วนเสียชีวิต', '= ห้างเลิกกัน', '#5a5f6a')),
 ('partner-death-shop', 'pdfamily', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 62) + receiptlong(230, 116) + coins(258, 116), 240, 1.1) + sign2(124, 'จ่ายหนี้คนนอกก่อน', 'ค่อยแบ่งทีหลัง', '#3d7ea6')),
 ('partner-death-shop', 'pdbuyout', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + sharecerts(122, 116) + handshake2(160, 116), 132, 1.1) + sign2(226, 'ซื้อหุ้นคืน', 'ทำบันทึกกับผู้จัดการมรดก', '#2e8a6a')),
 ('supplier-late-for-festival', 'lfwarehouse', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(120, 146, 66) + weekendcal(120, 120), 120, 1.0) + sign2(226, 'ระบุวันในปฏิทิน', '= ผิดนัดทันที', '#e07f1f')),
 ('supplier-late-for-festival', 'lflatetruck', (-20, 380), lambda: BG('outdoor', 'R') + big(van(230) + label(230, 82, 'มาช้า', bg='#c0392b', fg='#fff', fs=6.4), 230, 1.0) + sign2(124, 'ส่งช้าจนไร้ประโยชน์', 'ปฏิเสธรับได้', '#c0392b')),
 ('supplier-late-for-festival', 'lfclaim', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + moneybag(120, 116, 'มัดจำ') + label(156, 104, '+ กำไร', bg='#2e8a6a', fg='#fff', fs=6), 132, 1.15) + sign2(226, 'เรียกคืนมัดจำ', '+ กำไรที่เสียไป', '#2e8a6a')),
 ('lender-sues-heirs-after-borrower-dies', 'b44gone', (-20, 380), lambda: BG('home', 'L') + big(teaktable(110, 146, 60) + tombstone_frame(110, 116), 110, 1.2) + sign2(226, 'ผู้ยืมเสียชีวิต', 'หนี้อยู่ในกองมรดก', '#5a5f6a')),
 ('lender-sues-heirs-after-borrower-dies', 'b44limit', (-20, 380), lambda: BG('office', 'R') + big(scale_debt(244, 146, '≤ มรดก'), 244, 0.95) + sign2(124, 'ทายาทจ่าย', 'ไม่เกินมรดกที่ได้', '#3d7ea6')),
 ('lender-sues-heirs-after-borrower-dies', 'b44deadline', (-20, 380), lambda: BG('court', 'L') + big(daydial(150, '1', 'ปี', 146, '#c0392b'), 150, 1.0) + sign2(226, 'ฟ้องทายาท', 'ใน 1 ปีหลังรู้', '#c0392b')),
 ('life-insurance-beneficiary-estate-creditor', 'b45creditor', (-20, 380), lambda: BG('home', 'L') + big(teaktable(110, 146, 60) + doc2(110, 86, 'ผู้รับ: ลูก', '#2e8a6a') + shield(130, 104, '#2e8a6a'), 110, 1.1) + sign2(226, 'ระบุชื่อผู้รับ', 'ไม่ใช่มรดก', '#2e8a6a')),
 ('life-insurance-beneficiary-estate-creditor', 'b45heirs', (-20, 380), lambda: BG('office', 'R') + big(teaktable(246, 146, 60) + doc2(246, 86, 'ผู้รับ: ?', '#e07f1f'), 246, 1.1) + sign2(124, 'ไม่ระบุชื่อผู้รับ', 'เป็นกองมรดก', '#e07f1f')),
 ('life-insurance-beneficiary-estate-creditor', 'b45change', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(110, 146, 60) + doc2(104, 86, 'แก้ผู้รับ', '#3d7ea6') + stamp(126, 116, '#3d7ea6'), 110, 1.1) + sign2(226, 'เปลี่ยนผู้รับประโยชน์', 'ได้ในบางกรณี', '#3d7ea6')),
 ('loan-contract-inflated-amount-interest', 'b46inflate', (-20, 380), lambda: BG('home', 'L') + big(teaktable(110, 146, 60) + doc2(110, 86, 'กู้ 100,000', '#c0392b') + label(110, 76, 'จริง 50,000', bg='#2e8a6a', fg='#fff', fs=5.4), 110, 1.1) + sign2(226, 'เขียนยอดเท็จ', 'ผิดอาญา', '#c0392b')),
 ('loan-contract-inflated-amount-interest', 'b46interest', (-20, 380), lambda: BG('office', 'R') + big(teaktable(246, 146, 60) + calc(236, 104) + label(260, 104, '15%', bg='#3d7ea6', fg='#fff', fs=7), 246, 1.1) + sign2(124, 'ดอกเกิน 15%/ปี', 'ลดเหลือ 15%', '#3d7ea6')),
 ('loan-contract-inflated-amount-interest', 'b46proof', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(110, 146, 60) + receiptlong(104, 116) + stamp(126, 116, '#2e8a6a'), 110, 1.15) + sign2(226, 'ใช้หนี้แล้ว', 'ขอใบรับลงชื่อ', '#2e8a6a')),
]

# ชุด v75 (เรื่อง 209–212)
def jointbook(x, y=116, empty=True):
    g = (f'<g filter="{SH}"><rect x="{x-20}" y="{y-28}" width="40" height="28" rx="2" fill="#2e6a8e"/></g><rect x="{x-16}" y="{y-24}" width="32" height="20" rx="1" fill="#eaf4fb"/>'
         f'<text x="{x}" y="{y-16}" font-size="4.6" text-anchor="middle" fill="#2e6a8e" font-weight="700">บัญชีร่วม</text><text x="{x}" y="{y-8}" font-size="6.4" text-anchor="middle" fill="{"#c0392b" if empty else "#2e8a6a"}" font-weight="900">{"0.00" if empty else "½ : ½"}</text>')
    return g
def wrench_box(x, y=116):
    return box(x - 8, y, 30, 22) + f'<path d="M{x+14} {y-30}l14 14" stroke="#8a94a0" stroke-width="4" stroke-linecap="round"/><circle cx="{x+12}" cy="{y-32}" r="5" fill="none" stroke="#8a94a0" stroke-width="3"/>'
RECIPES[:0] = [
 ('joint-bank-account-withdraw-death', 'b43drain', (-20, 380), lambda: BG('home', 'L') + big(teaktable(110, 146, 60) + jointbook(110, 116), 110, 1.2) + sign2(226, 'บัญชีร่วม', 'สันนิษฐานส่วนเท่ากัน', '#3d7ea6')),
 ('joint-bank-account-withdraw-death', 'b43unequal', (-20, 380), lambda: BG('office', 'R') + big(teaktable(246, 146, 60) + coinstacks(236, 116) + receiptlong(262, 116), 246, 1.05) + sign2(124, 'ใส่เงินไม่เท่ากัน', 'พิสูจน์ได้', '#e07f1f')),
 ('joint-bank-account-withdraw-death', 'b43death', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(110, 146, 60) + jointbook(110, 116, False), 110, 1.2) + sign2(226, 'ส่วนของผู้ตาย', 'เป็นมรดก', '#5a5f6a')),
 ('funeral-costs-reclaim-from-estate', 'b42who', (-20, 380), lambda: BG('home', 'L') + big(teaktable(110, 146, 60) + candles(110, 116), 110, 1.25) + sign2(226, 'คนได้มรดกมากสุด', 'ต้องจัดงานศพ', '#5a5f6a')),
 ('funeral-costs-reclaim-from-estate', 'b42advance', (-20, 380), lambda: BG('office', 'R') + big(teaktable(246, 146, 60) + receiptlong(236, 116) + label(262, 104, 'คืนก่อน', bg='#2e8a6a', fg='#fff', fs=5.6), 246, 1.1) + sign2(124, 'ออกค่าทำศพไปก่อน', 'ได้คืนก่อนหนี้อื่น', '#2e8a6a')),
 ('funeral-costs-reclaim-from-estate', 'b42debt', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(110, 146, 60) + doc2(110, 86, 'จำนอง', '#c0392b') + label(110, 76, 'อันดับ 1', bg='#c0392b', fg='#fff', fs=5.4), 110, 1.1) + sign2(226, 'หนี้จำนอง', 'ได้ก่อนค่าทำศพ', '#c0392b')),
 ('pay-debt-with-goods', 'gdhandover', (-20, 380), lambda: BG('home', 'L') + big(teaktable(122, 146, 66) + wrench_box(118, 122), 122, 1.0) + sign2(226, 'ยอมรับของแทนเงิน', '= หนี้เดิมจบ', '#2e8a6a')),
 ('pay-debt-with-goods', 'gdbroken', (-20, 380), lambda: BG('warehouse', 'R') + big(teaktable(240, 146, 62) + crackedtv(240, 116), 240, 1.15) + sign2(124, 'ของชำรุด', 'รับผิดแบบผู้ขาย', '#e07f1f')),
 ('pay-debt-with-goods', 'gdcheque', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + bigcheque2(132, 116, 'ขึ้นเงินแล้ว'), 132, 1.15) + sign2(226, 'จ่ายเป็นเช็ค', 'ขึ้นเงินได้หนี้ถึงจบ', '#3d7ea6')),
 ('renounce-inheritance-avoid-debt-rules', 'b41debt', (-20, 380), lambda: BG('home', 'L') + big(teaktable(110, 146, 60) + doc2(110, 90, 'สละมรดก', '#7a5ab0'), 110, 1.0) + sign2(226, 'สละมรดก', 'ทำเป็นหนังสือ', '#7a5ab0')),
 ('renounce-inheritance-avoid-debt-rules', 'b41partial', (-20, 380), lambda: BG('gov', 'R') + big(bigstop(244, 146, 'ถอนไม่ได้'), 244, 0.9) + sign2(124, 'สละบางส่วนไม่ได้', 'และถอนคืนไม่ได้', '#c0392b')),
 ('renounce-inheritance-avoid-debt-rules', 'b41creditor', (-20, 380), lambda: BG('court', 'L') + big(teaktable(110, 146, 60) + gavel(104, 116) + torndoc(128, 116), 110, 1.15) + sign2(226, 'สละหนีเจ้าหนี้', 'อาจถูกเพิกถอน', '#e07f1f')),
 ('heirs-split-estate-sibling-keeps-house', 'b40share', (-20, 380), lambda: BG('home', 'L') + big(teaktable(110, 146, 60) + fourcards(110, 116), 110, 1.1) + sign2(226, 'ทายาทด้วยกัน', 'สันนิษฐานส่วนเท่ากัน', '#3d7ea6')),
 ('heirs-split-estate-sibling-keeps-house', 'b40keep', (-20, 380), lambda: BG('outdoor', 'R') + big(teaktable(246, 146, 60) + fourcards(246, 116), 246, 1.0) + sign2(124, 'แยกส่วน', 'หรือขายแบ่งเงิน', '#e07f1f')),
 ('heirs-split-estate-sibling-keeps-house', 'b40deadline', (-20, 380), lambda: BG('court', 'L') + big(daydial(150, '1', 'ปี', 146, '#c0392b'), 150, 1.0) + sign2(226, 'คดีมรดก', 'ฟ้องภายใน 1 ปี', '#c0392b')),
 ('equipment-sold-twice', 'stpaid', (-20, 380), lambda: BG('shop', 'L') + big(lathe2(126), 126, 1.15) + sign2(226, 'จ่ายแล้ว', 'แต่ยังไม่ได้ครอง', '#e07f1f')),
 ('equipment-sold-twice', 'stloaded', (-20, 380), lambda: BG('outdoor', 'R') + big(pickup(232) + label(232, 80, 'ครองก่อน', bg='#2e8a6a', fg='#fff', fs=6), 232, 1.0) + sign2(124, 'ใครครองก่อนสุจริต', 'ได้ของไป', '#2e8a6a')),
 ('equipment-sold-twice', 'strefund', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + moneybag(122, 116, 'คืน') + label(156, 104, '+ ดอก', bg='#2e8a6a', fg='#fff', fs=6), 132, 1.15) + sign2(226, 'เงินคืน + ดอกเบี้ย', '+ ค่าเสียหาย', '#3d7ea6')),
 ('order-by-unauthorized-staff', 'soyard', (-20, 380), lambda: BG('warehouse', 'L') + big(teaktable(132, 146, 66) + receiptlong(116, 116) + receiptlong(140, 116) + stamp(162, 116, '#2e8a6a'), 132, 1.1) + sign2(226, 'จ่ายทุกบิล', '= ยอมให้เขาสั่ง', '#2e8a6a')),
 ('order-by-unauthorized-staff', 'sodenied', (-20, 380), lambda: BG('office', 'R') + big(bigstop(244, 146, 'ไม่รับรอง'), 244, 0.9) + sign2(124, 'บริษัทไม่รับรอง', 'ตัวแทนรับผิดเอง', '#c0392b')),
 ('order-by-unauthorized-staff', 'sopo', (-20, 380), lambda: BG('shop', 'L') + big(checkboard(126, 146, 'ผู้มีอำนาจสั่ง'), 126, 1.05) + sign2(226, 'ขอรายชื่อ', 'ผู้มีอำนาจสั่งซื้อ', '#3d7ea6')),
]

# ชุด v76 (เรื่อง 205–208)
def gownrack(x, y=146, stain=False):
    g = shadow(x, y, 36, .12) + f'<path d="M{x-38} {y}v-92M{x+38} {y}v-92M{x-42} {y-92}h84" stroke="#8a94a0" stroke-width="2.6"/>'
    for i, c in enumerate(('#e85a8a', '#7a5ab0', '#3d7ea6')):
        cx = x - 24 + i * 24
        g += f'<path d="M{cx} {y-92}v4" stroke="#5a5f6a"/><path d="M{cx-8} {y-86}h16l4 12l6 50h-36l6-50z" fill="{c}"/><path d="M{cx-4} {y-86}q4 6 8 0" stroke="#fff" fill="none" stroke-opacity=".6"/>'
    if stain:
        g += f'<ellipse cx="{x}" cy="{y-48}" rx="7" ry="5" fill="#8a5a32" opacity=".7"/>'
    return g
def trialbox(x, y=116):
    return box(x, y, 34, 24) + f'<rect x="{x-14}" y="{y-34}" width="28" height="10" rx="2" fill="#2e8a6a"/><text x="{x}" y="{y-27}" font-size="5.4" text-anchor="middle" fill="#fff" font-weight="700">ลองก่อน</text>'
RECIPES[:0] = [
 ('staff-advance-quit', 'saloan', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'ยืม 5,000', '#3d7ea6') + stamp(158, 116, '#3d7ea6'), 132, 1.1) + sign2(226, 'ยืมเกิน 2,000', 'ต้องมีหนังสือ', '#3d7ea6')),
 ('staff-advance-quit', 'saresign', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + receiptlong(230, 116) + label(258, 104, 'มีเพดาน', bg='#e07f1f', fg='#fff', fs=5.6), 240, 1.1) + sign2(124, 'หักเงินเดือนงวดสุดท้าย', 'มีเพดาน', '#e07f1f')),
 ('staff-advance-quit', 'saplan', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + cashstack(120, 116, 'เงินเดือน') + doc2(158, 80, 'ทวงหนี้', '#c0392b'), 132, 1.1) + sign2(226, 'จ่ายเงินเดือนครบ', 'แล้วทวงแยก', '#2e8a6a')),
 ('costume-rental-not-returned', 'crcounter', (-20, 380), lambda: BG('shop', 'L') + big(gownrack(124), 124, 1.0) + sign2(226, 'ก่อนส่งชุด', 'บันทึกสภาพ', '#3d7ea6')),
 ('costume-rental-not-returned', 'crstain', (-20, 380), lambda: BG('home', 'R') + big(gownrack(236, 146, True), 236, 0.95) + sign2(124, 'ใช้ตามปกติ', 'ไม่ต้องจ่าย', '#2e8a6a')),
 ('costume-rental-not-returned', 'crdeposit', (-20, 380), lambda: BG('office', 'L') + big(teaktable(128, 146, 66) + calc(116, 108) + moneyjar(150, 120, 'มัดจำ'), 128, 1.0) + sign2(226, 'หักตามจริง', 'คืนส่วนที่เหลือ', '#e07f1f')),
 ('oral-will-emergency-witness-inherit', 'b38bed', (-20, 380), lambda: BG('home', 'L') + big(teaktable(110, 146, 60) + stethoscope(104, 116) + doc2(128, 90, 'สั่งเสีย', '#7a5ab0'), 110, 1.1) + sign2(226, 'อันตรายใกล้ตาย', 'ทำด้วยวาจาได้', '#7a5ab0')),
 ('oral-will-emergency-witness-inherit', 'b38recover', (-20, 380), lambda: BG('office', 'R') + big(daydial(246, '1', 'เดือน', 146, '#e07f1f'), 246, 1.0) + sign2(124, 'หายป่วยเกิน 1 เดือน', 'พินัยกรรมสิ้นผล', '#e07f1f')),
 ('oral-will-emergency-witness-inherit', 'b38witness', (-20, 380), lambda: BG('court', 'L') + big(teaktable(166, 146, 56) + nameplate(166, 116, 'พยาน'), 166, 1.0) + sign2(226, 'พยาน', 'รับทรัพย์ไม่ได้', '#c0392b')),
 ('unregistered-partner-inheritance-share', 'b39unreg', (-20, 380), lambda: BG('home', 'L') + big(teaktable(112, 146, 60) + rings(104, 118, True) + label(128, 104, 'ไม่จด', bg='#c0392b', fg='#fff', fs=6), 112, 1.15) + sign2(226, 'ไม่จดทะเบียน', 'ไม่ใช่คู่สมรส', '#c0392b')),
 ('unregistered-partner-inheritance-share', 'b39kids', (-20, 380), lambda: BG('office', 'R') + big(teaktable(214, 146, 60) + familytree(214, 86), 214, 0.95) + sign2(124, 'มีลูก', 'ได้เท่าลูก 1 คน', '#3d7ea6')),
 ('unregistered-partner-inheritance-share', 'b39nokids', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(110, 146, 60) + piechart(96, 88, 28, 24), 110, 1.1) + sign2(226, 'ไม่มีลูกแต่มีพ่อแม่', 'ได้ครึ่งหนึ่ง', '#7a5ab0')),
 ('quasi-incompetent-gambling-parent-curator', 'b37cause', (-20, 380), lambda: BG('home', 'L') + big(teaktable(110, 146, 60) + cards_chips(106, 116), 110, 1.2) + sign2(226, 'สุรุ่ยสุร่ายเป็นอาจิณ', 'ขอศาลได้', '#c0392b')),
 ('quasi-incompetent-gambling-parent-curator', 'b37who', (-20, 380), lambda: BG('court', 'R') + big(teaktable(214, 146, 60) + familytree(214, 86), 214, 0.95) + sign2(124, 'ลูก คู่สมรส อัยการ', 'ยื่นคำร้องได้', '#3d7ea6')),
 ('quasi-incompetent-gambling-parent-curator', 'b37consent', (-20, 380), lambda: BG('office', 'L') + big(teaktable(110, 146, 60) + doc2(104, 90, 'ยินยอม', '#2e8a6a') + stamp(128, 116, '#2e8a6a'), 110, 1.1) + sign2(226, 'กู้ ค้ำ ลงทุน', 'ผู้พิทักษ์ต้องยินยอม', '#2e8a6a')),
 ('retention-of-title-sale', 'tkshowroom', (-20, 380), lambda: BG('shop', 'L') + big(scooter_r(124), 124, 1.15) + sign2(226, 'จ่ายครบก่อน', 'ถึงเป็นของผู้ซื้อ', '#3d7ea6')),
 ('retention-of-title-sale', 'tkresold', (-20, 380), lambda: BG('outdoor', 'R') + big(motorbike(236) + label(236, 90, 'ขายต่อ', bg='#e07f1f', fg='#fff', fs=6), 236, 1.1) + sign2(124, 'คนซื้อต่อสุจริต', 'อาจไม่ต้องคืน', '#e07f1f')),
 ('retention-of-title-sale', 'tkletter', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'เลขเครื่อง #A123', '#2e8a6a') + magnifier2(160, 116), 132, 1.05) + sign2(226, 'ในสัญญา', 'ใส่เลขเครื่อง', '#2e8a6a')),
 ('try-before-buy-sale', 'tstrial', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + trialbox(132, 116), 132, 1.2) + sign2(226, 'ลองก่อนซื้อ', '= ขายเผื่อชอบ', '#2e8a6a')),
 ('try-before-buy-sale', 'tsreturn', (-20, 380), lambda: BG('home', 'R') + big(daydial(244, '7', 'วัน', 146, '#e07f1f'), 244, 1.0) + sign2(124, 'เงียบเกินกำหนด', '= ซื้อแล้ว', '#e07f1f')),
 ('try-before-buy-sale', 'tsform', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'ใบรับลอง', '#3d7ea6') + weekendcal(160, 116), 132, 1.05) + sign2(226, 'ใบรับลอง', 'มีวันครบกำหนด', '#3d7ea6')),
]

# ชุด v77 (เรื่อง 202–205)
def tabbook(x, y=116):
    return (f'<g filter="{SH}"><rect x="{x-22}" y="{y-30}" width="44" height="30" rx="2" fill="#fff6c8"/></g><path d="M{x} {y-30}v30" stroke="#d8c890"/>'
            + ''.join(f'<path d="M{x-18} {y-24+i*5}h14M{x+4} {y-24+i*5}h14" stroke="#c8b860" stroke-width="1"/>' for i in range(4)) + f'<text x="{x+11}" y="{y-3}" font-size="4.4" text-anchor="middle" fill="#c0392b" font-weight="700">ค้าง</text>')
RECIPES[:0] = [
 ('won-case-enforce-10-years-seize-car', 'b36tenyears', (-20, 380), lambda: BG('court', 'L') + big(daydial(110, '10', 'ปี', 146, '#3d7ea6'), 110, 1.15) + sign2(226, 'บังคับคดีได้', 'ภายใน 10 ปี', '#3d7ea6')),
 ('won-case-enforce-10-years-seize-car', 'b36car', (-20, 380), lambda: BG('outdoor', 'R') + big(usedcar(240, 146, '#5a8ac8') + label(240, 92, 'ยึด', bg='#c0392b', fg='#fff', fs=7), 240, 1.0) + sign2(124, 'ยึดรถ', 'แจ้งนายทะเบียน', '#c0392b')),
 ('won-case-enforce-10-years-seize-car', 'b36install', (-20, 380), lambda: BG('office', 'L') + big(teaktable(172, 146, 50) + weekendcal(172, 120), 172, 0.95) + sign2(226, 'ผ่อนเป็นงวด', 'นับแยกทีละงวด', '#7a5ab0')),
 ('agent-advance-money-reimburse-interest', 'b35advance', (-20, 380), lambda: BG('home', 'L') + big(teaktable(122, 146, 60) + moneybag(122, 116, 'ทดรอง'), 122, 1.15) + sign2(226, 'รับฝากธุระ', 'ขอเงินทดรองก่อนได้', '#3d7ea6')),
 ('agent-advance-money-reimburse-interest', 'b35repay', (-20, 380), lambda: BG('office', 'R') + big(teaktable(246, 146, 60) + coinstacks(238, 116) + label(262, 104, '+ ดอก', bg='#2e8a6a', fg='#fff', fs=6), 246, 1.05) + sign2(124, 'ออกเงินไปก่อน', 'คืนพร้อมดอกเบี้ย', '#2e8a6a')),
 ('agent-advance-money-reimburse-interest', 'b35loss', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(150, 146, 44) + crackedphones(150, 122), 150, 1.0) + sign2(226, 'เสียหายไม่ใช่ความผิดเรา', 'เรียกได้', '#e07f1f')),
 ('estate-administrator-who-remove', 'b33who', (-20, 380), lambda: BG('court', 'L') + big(bigstop(110, 146, 'ห้าม'), 110, 1.0) + sign2(226, 'ผู้เยาว์/คนล้มละลาย', 'เป็นผู้จัดการไม่ได้', '#c0392b')),
 ('estate-administrator-who-remove', 'b33many', (-20, 380), lambda: BG('office', 'R') + big(teaktable(214, 146, 60) + ballotbox(214, 116), 214, 1.1) + sign2(124, 'ผู้จัดการหลายคน', 'ใช้เสียงข้างมาก', '#3d7ea6')),
 ('estate-administrator-who-remove', 'b33remove', (-20, 380), lambda: BG('court', 'L') + big(teaktable(172, 146, 50) + gavel(166, 120) + nameplate(184, 120, 'ถอน'), 172, 0.95) + sign2(226, 'ไม่ทำหน้าที่', 'ขอศาลถอนได้', '#7a5ab0')),
 ('shop-building-sold-lease', 'bsnotice', (-20, 380), lambda: BG('outdoor', 'L') + big(auctionsign(120), 120, 1.05) + sign2(226, 'ขายตึก', 'ไม่เลิกสัญญาเช่า', '#2e8a6a')),
 ('shop-building-sold-lease', 'bsnewowner', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(240, 146, 62) + doc2(230, 84, 'สัญญาเช่า 5 ปี', '#3d7ea6') + stamp(260, 116, '#3d7ea6'), 240, 1.0) + sign2(124, 'เช่าเกิน 3 ปี', 'ต้องจดทะเบียน', '#3d7ea6')),
 ('shop-building-sold-lease', 'bslease', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'สำเนาสัญญา', '#2e8a6a') + openedenv(158, 116), 132, 1.05) + sign2(226, 'ส่งสำเนาสัญญา', 'ตอบอย่างสุภาพ', '#2e8a6a')),
 ('tab-customer-prescription', 'tlnotebook', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + tabbook(132, 116), 132, 1.2) + sign2(226, 'ค่าของร้านค้า', 'อายุความ 2 ปี', '#e07f1f')),
 ('tab-customer-prescription', 'tlchat', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 62) + bigphone2(240, 116, 'โอน 500 ก่อนนะ'), 240, 1.15) + sign2(124, 'จ่ายบางส่วน', '= เริ่มนับใหม่', '#2e8a6a')),
 ('tab-customer-prescription', 'tlack', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + receiptlong(122, 116) + signtablet(160, 116), 132, 1.05) + sign2(226, 'ทุกสิ้นเดือน', 'ให้ลูกค้าเซ็นรับยอด', '#3d7ea6')),
 ('compromise-agreement-debt-settle', 'b34cut', (-20, 380), lambda: BG('home', 'L') + big(teaktable(110, 146, 60) + downchart(110, 116), 110, 1.15) + sign2(226, 'ลดหนี้แล้ว', 'ส่วนที่สละระงับไป', '#2e8a6a')),
 ('compromise-agreement-debt-settle', 'b34oral', (-20, 380), lambda: BG('court', 'R') + big(teaktable(226, 146, 60) + handshake2(226, 120), 226, 1.0) + sign2(124, 'ยอมความด้วยปาก', 'ฟ้องบังคับไม่ได้', '#c0392b')),
 ('compromise-agreement-debt-settle', 'b34write', (-20, 380), lambda: BG('office', 'L') + big(teaktable(110, 146, 60) + doc2(104, 90, 'ประนีประนอม', '#3d7ea6') + stamp(128, 116, '#3d7ea6'), 110, 1.1) + sign2(226, 'เขียนให้ชัด', 'ว่าสละสิทธิอะไร', '#3d7ea6')),
 ('used-equipment-as-is', 'ugmarket', (-20, 380), lambda: BG('outdoor', 'L') + big(antiques(124), 124, 1.0) + sign2(226, 'ขายตามสภาพ', '≠ ปกปิดได้', '#e07f1f')),
 ('used-equipment-as-is', 'ugbroken', (-20, 380), lambda: BG('office', 'R') + big(lathe2(236) + crack(246, 108), 236, 1.1) + sign2(124, 'รู้แล้วปกปิด', 'ยังต้องรับผิด', '#c0392b')),
 ('used-equipment-as-is', 'ugreceipt', (-20, 380), lambda: BG('shop', 'L') + big(checkboard(126, 146, 'ประวัติซ่อม'), 126, 1.05) + sign2(226, 'ก่อนจ่ายเงิน', 'ถามประวัติซ่อม', '#2e8a6a')),
]

# ชุด v78 (เรื่อง 199–201)
def buffet(x, y=146):
    return (teaktable(x, y, 84) + ''.join(f'<ellipse cx="{x-28+i*19}" cy="{y-32}" rx="9" ry="3" fill="#c8ccd2"/><path d="M{x-37+i*19} {y-33}a9 8 0 0 1 18 0z" fill="#d8dce2"/>' for i in range(4))
            + f'<rect x="{x-20}" y="{y-60}" width="40" height="12" rx="2" fill="#e07f1f"/><text x="{x}" y="{y-51}" font-size="5.6" text-anchor="middle" fill="#fff" font-weight="700">จัดเลี้ยง</text>')
def videophone(x, y=116):
    return bigphone2(x, y, '') + f'<path d="M{x-4} {y-30}l10 6l-10 6z" fill="#e85a5a"/><rect x="{x-9}" y="{y-14}" width="18" height="3" rx="1" fill="#c8ccd2"/><rect x="{x-9}" y="{y-14}" width="8" height="3" rx="1" fill="#e85a5a"/>'
def sso_card(x, y=116):
    return f'<g filter="{SH}"><rect x="{x-20}" y="{y-26}" width="40" height="26" rx="3" fill="#2e6a8e"/></g><circle cx="{x-10}" cy="{y-14}" r="6" fill="#eaf4fb"/><path d="M{x-2} {y-18}h16M{x-2} {y-12}h12M{x-2} {y-6}h14" stroke="#eaf4fb" stroke-width="1.6"/><text x="{x}" y="{y-28}" font-size="5" text-anchor="middle" fill="#2e6a8e" font-weight="700">ประกันสังคม</text>'
RECIPES[:0] = [
 ('catering-event-cancel', 'ckkitchenprep', (-20, 380), lambda: BG('kitchen', 'L') + big(buffet(126), 126, 1.0) + sign2(226, 'ลูกค้าเลิกจัดเลี้ยงได้', 'แต่ต้องชดใช้', '#e07f1f')),
 ('catering-event-cancel', 'ckpenaltydesk', (-20, 380), lambda: BG('court', 'R') + big(teaktable(240, 146, 62) + gavel(230, 116) + label(258, 104, 'ลด', bg='#2e8a6a', fg='#fff', fs=7), 240, 1.1) + sign2(124, 'ค่าปรับเกินส่วน', 'ศาลลดได้', '#2e8a6a')),
 ('catering-event-cancel', 'ckquotesheet', (-20, 380), lambda: BG('office', 'L') + big(checkboard(126, 146, 'ล็อกจำนวนแขก'), 126, 1.05) + sign2(226, 'มัดจำขั้นบันได', 'ล็อกจำนวนแขก', '#3d7ea6')),
 ('support-change-amount-no-waive', 'b32amount', (-20, 380), lambda: BG('court', 'L') + big(teaktable(124, 146, 56) + calc(114, 108) + receiptlong(138, 122), 124, 1.05) + sign2(226, 'ศาลดูรายได้', 'และความจำเป็นจริง', '#3d7ea6')),
 ('support-change-amount-no-waive', 'b32change', (-20, 380), lambda: BG('office', 'R') + big(teaktable(226, 146, 56) + downchart(226, 118), 226, 1.0) + sign2(124, 'รายได้เปลี่ยน', 'ขอเพิ่มหรือลดได้', '#e07f1f')),
 ('support-change-amount-no-waive', 'b32waive', (-20, 380), lambda: BG('home', 'L') + big(bigstop(160, 146, 'สละไม่ได้'), 160, 0.95) + sign2(226, 'ค่าเลี้ยงดูลูก', 'สละสิทธิไม่ได้', '#c0392b')),
 ('heir-pay-deceased-debts-limit', 'b31debt', (-20, 380), lambda: BG('home', 'L') + big(teaktable(160, 146, 50) + tombstone_frame(160, 120), 160, 1.0) + sign2(226, 'หนี้ผู้ตาย', 'ใช้จากมรดกเท่านั้น', '#5a5f6a')),
 ('heir-pay-deceased-debts-limit', 'b31nothing', (-20, 380), lambda: BG('office', 'R') + big(teaktable(226, 146, 56) + piggy(226, 120, '#c8ccd2') + label(226, 98, 'มรดก 0', bg='#5a5f6a', fg='#fff', fs=5.6), 226, 1.0) + sign2(124, 'ไม่มีมรดก', 'ทายาทไม่ต้องจ่าย', '#2e8a6a')),
 ('heir-pay-deceased-debts-limit', 'b31year', (-20, 380), lambda: BG('court', 'L') + big(daydial(160, '1', 'ปี', 146, '#c0392b'), 160, 1.0) + sign2(226, 'เจ้าหนี้ต้องฟ้อง', 'ภายใน 1 ปี', '#c0392b')),
 ('first-employee-checklist', 'fhbakery', (-20, 380), lambda: BG('bakery', 'L') + big(teaktable(132, 146, 66) + croissants(118, 116) + sso_card(156, 116), 132, 1.1) + sign2(226, 'พนักงานคนเดียว', 'ก็ต้องเข้าประกันสังคม', '#3d7ea6')),
 ('first-employee-checklist', 'fhcontribution', (-20, 380), lambda: BG('gov', 'R') + big(daydial(240, '15', 'ทุกเดือน', 146, '#e07f1f'), 240, 1.05) + sign2(124, 'ส่งเงินสมทบ', 'ภายในวันที่ 15', '#e07f1f')),
 ('first-employee-checklist', 'fhcalendar', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + weekendcal(120, 116) + receiptlong(158, 116), 132, 1.05) + sign2(226, 'ทำตามปฏิทิน', 'เก็บสลิปไว้', '#2e8a6a')),
 ('deposit-money-friend-early-withdraw', 'mdchat', (-20, 380), lambda: BG('home', 'L') + big(teaktable(160, 146, 50) + moneyjar(160, 120, 'ฝาก'), 160, 1.0) + sign2(226, 'ฝากเงิน', 'คืนครบจำนวนก็พอ', '#3d7ea6')),
 ('deposit-money-friend-early-withdraw', 'mdcal', (-20, 380), lambda: BG('office', 'R') + big(daydial(226, '1', 'ปี', 146, '#c0392b'), 226, 1.0) + sign2(124, 'ตกลงฝาก 1 ปี', 'ถอนก่อนไม่ได้', '#c0392b')),
 ('deposit-money-friend-early-withdraw', 'mdsafe', (-20, 380), lambda: BG('home', 'L') + big(teaktable(160, 146, 50) + doc2(160, 90, 'คืน 31 ธ.ค.', '#2e8a6a'), 160, 1.0) + sign2(226, 'ฝากเงิน', 'เขียนวันคืนให้ชัด', '#2e8a6a')),
 ('heir-hides-estate-disinherit', 'b30hide', (-20, 380), lambda: BG('home', 'L') + big(safe(160), 160, 0.95) + sign2(226, 'ซ่อนมรดก', 'เท่าส่วนตนไม่ได้เลย', '#c0392b')),
 ('heir-hides-estate-disinherit', 'b30unworthy', (-20, 380), lambda: BG('court', 'R') + big(teaktable(226, 146, 56) + familytree(226, 86), 226, 0.95) + sign2(124, 'ถูกกำจัดเฉพาะตัว', 'หลานรับแทนได้', '#3d7ea6')),
 ('heir-hides-estate-disinherit', 'b30cut', (-20, 380), lambda: BG('office', 'L') + big(teaktable(160, 146, 50) + doc2(160, 90, 'ตัดมรดก', '#7a5ab0'), 160, 1.0) + sign2(226, 'จะตัดมรดก', 'ต้องเป็นหนังสือ', '#7a5ab0')),
 ('repost-customer-video', 'rvphonereview', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + videophone(132, 116), 132, 1.2) + sign2(226, 'คนถ่ายคลิป', '= เจ้าของลิขสิทธิ์', '#3d7ea6')),
 ('repost-customer-video', 'rvadscreen', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + adphone(240, 116), 240, 1.15) + sign2(124, 'ยิงแอดโดยไม่ขอ', 'เสี่ยงละเมิด', '#c0392b')),
 ('repost-customer-video', 'rvpermission', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + bigphone2(132, 116, 'ขอใช้คลิปได้ไหม?'), 132, 1.2) + sign2(226, 'ขออนุญาตเป็นข้อความ', 'บอกขอบเขตการใช้', '#2e8a6a')),
]

# ชุด v79 (เรื่อง 197–199)
def parts2(x, y=116):
    return (f'<rect x="{x-24}" y="{y-14}" width="20" height="14" rx="2" fill="#c8ccd2" stroke="#8a94a0"/><circle cx="{x-14}" cy="{y-7}" r="4" fill="none" stroke="#5a5f6a" stroke-width="1.6"/><text x="{x-14}" y="{y-17}" font-size="4.6" text-anchor="middle" fill="#2e8a6a" font-weight="700">แท้</text>'
            f'<rect x="{x+4}" y="{y-14}" width="20" height="14" rx="2" fill="#e8dcc8" stroke="#a89878"/><circle cx="{x+14}" cy="{y-7}" r="4" fill="none" stroke="#8a7a5a" stroke-width="1.6"/><text x="{x+14}" y="{y-17}" font-size="4.6" text-anchor="middle" fill="#c0392b" font-weight="700">เทียบ</text>')
def boothtent(x, y=146, cancel=False):
    g = shadow(x, y, 34, .12) + f'<path d="M{x-34} {y}v-56M{x+34} {y}v-56" stroke="#8a94a0" stroke-width="2.4"/><path d="M{x-40} {y-56}l40-20l40 20z" fill="#3d7ea6"/><rect x="{x-30}" y="{y-26}" width="60" height="26" fill="#f6efe2"/><rect x="{x-20}" y="{y-50}" width="40" height="10" rx="2" fill="#fff"/><text x="{x}" y="{y-43}" font-size="5.4" text-anchor="middle" fill="#3d7ea6" font-weight="700">บูธ A12</text>'
    if cancel:
        g += f'<rect x="{x-26}" y="{y-38}" width="52" height="12" rx="2" fill="#c0392b" transform="rotate(-10 {x} {y-32})"/><text x="{x}" y="{y-29}" font-size="6.4" text-anchor="middle" fill="#fff" font-weight="900" transform="rotate(-10 {x} {y-32})">ยกเลิก</text>'
    return g
RECIPES[:0] = [
 ('lender-extends-time-guarantor-freed', 'egnote', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + hourglass(114, 120) + label(138, 106, '+1 ปี', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.1) + sign2(226, 'ยืดเวลาไม่ถามผู้ค้ำ', 'ผู้ค้ำหลุด', '#2e8a6a')),
 ('lender-extends-time-guarantor-freed', 'egfine', (-20, 380), lambda: BG('gov', 'R') + big(bigstop(240, 146, 'ใช้ไม่ได้'), 240, 0.9) + sign2(124, 'ยอมล่วงหน้าในสัญญา', 'ใช้ไม่ได้', '#c0392b')),
 ('lender-extends-time-guarantor-freed', 'egnext', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + magnifier2(124, 120), 124, 1.05) + sign2(226, 'สัญญาค้ำประกัน', 'อ่านก่อนค่อยเซ็น', '#3d7ea6')),
 ('guarantor-defenses-debt-cut-quit', 'b29defense', (-20, 380), lambda: BG('court', 'L') + big(teaktable(124, 146, 60) + shield(116, 108, '#3d7ea6') + nameplate(140, 120, 'ผู้ค้ำ'), 124, 1.1) + sign2(226, 'ข้อต่อสู้ลูกหนี้', 'คนค้ำยกได้', '#3d7ea6')),
 ('guarantor-defenses-debt-cut-quit', 'b29release', (-20, 380), lambda: BG('outdoor', 'R') + big(usedcar(240, 146, '#e8c040') + label(240, 90, 'ปล่อยแล้ว', bg='#e07f1f', fg='#fff', fs=6), 240, 1.0) + sign2(124, 'ปล่อยหลักประกัน', 'คนค้ำหลุดบางส่วน', '#e07f1f')),
 ('guarantor-defenses-debt-cut-quit', 'b29quit', (-20, 380), lambda: BG('office', 'L') + big(teaktable(182, 146, 44) + doc2(182, 92, 'บอกเลิก', '#7a5ab0'), 182, 1.0) + sign2(226, 'ค้ำต่อเนื่อง', 'บอกเลิกได้', '#7a5ab0')),
 ('ex-collector-with-receipt', 'ecdoor', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + receiptlong(124, 120), 124, 1.15) + sign2(226, 'ถือใบเสร็จร้านมา', 'ถือว่ามีสิทธิรับ', '#3d7ea6')),
 ('ex-collector-with-receipt', 'ecreply', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + camera(230, 120) + receiptlong(256, 120), 240, 1.05) + sign2(124, 'อย่าคืนใบเสร็จ', 'ถ่ายรูปไว้', '#e07f1f')),
 ('ex-collector-with-receipt', 'ecsafe', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 120, 'บัญชีร้าน 123-4'), 124, 1.1) + sign2(226, 'โอนเข้า', 'บัญชีร้านโดยตรง', '#2e8a6a')),
 ('repair-fake-parts', 'rpcounter', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(126, 146, 70) + parts2(126, 116), 126, 1.2) + sign2(226, 'บอกว่าแท้แต่ไม่แท้', '= หลอกลวง', '#c0392b')),
 ('repair-fake-parts', 'rpquotecard', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + quotepaper2(240, 116, 'อะไหล่เทียบ'), 240, 1.05) + sign2(124, 'บอกลูกค้าก่อน', '= ไม่หลอก', '#2e8a6a')),
 ('repair-fake-parts', 'rpreceipt', (-20, 380), lambda: BG('warehouse', 'L') + big(teaktable(132, 146, 66) + receiptlong(118, 116) + box(156, 116, 22, 18), 132, 1.15) + sign2(226, 'ระบุชนิดอะไหล่', 'คืนของเก่าให้ลูกค้า', '#3d7ea6')),
 ('event-booth-cancelled', 'ebfairground', (-20, 380), lambda: BG('outdoor', 'L') + big(boothtent(124, 146, True), 124, 1.05) + sign2(226, 'ผู้จัดยกเลิกเอง', 'ต้องคืนเงิน', '#c0392b')),
 ('event-booth-cancelled', 'ebrefundsign', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + doc2(240, 84, 'ไม่คืนทุกกรณี', '#c0392b'), 240, 1.05) + sign2(124, 'เขียนไม่คืนทุกกรณี', '≠ ผู้จัดผิดก็ไม่คืน', '#e07f1f')),
 ('event-booth-cancelled', 'ebchecklist', (-20, 380), lambda: BG('shop', 'L') + big(checkboard(126, 146, 'ก่อนจ่ายค่าบูธ'), 126, 1.05) + sign2(226, 'แคปผังบูธ', 'อ่านข้อคืนเงิน', '#3d7ea6')),
 ('relative-pays-debt-creditor-refuses', 'rpshop', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + cashstack(124, 120, 'จ่ายแทน'), 124, 1.15) + sign2(226, 'หนี้เงิน', 'คนอื่นจ่ายแทนได้', '#2e8a6a')),
 ('relative-pays-debt-creditor-refuses', 'rppay', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + nameplate(240, 120, 'เจ้าหนี้ตัวจริง'), 240, 1.1) + sign2(124, 'จ่ายให้', 'เจ้าหนี้ตัวจริง', '#e07f1f')),
 ('relative-pays-debt-creditor-refuses', 'rpafter', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + receiptlong(116, 120) + label(140, 106, 'ชำระแทน', bg='#3d7ea6', fg='#fff', fs=5.6), 124, 1.1) + sign2(226, 'ขอใบเสร็จ', 'ระบุว่าชำระแทน', '#3d7ea6')),
 ('deposit-friend-return-money-use', 'b28early', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + box(124, 120, 26, 20) + label(124, 92, 'ขอคืน', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.1) + sign2(226, 'ผู้ฝาก', 'เรียกคืนได้ทุกเมื่อ', '#2e8a6a')),
 ('deposit-friend-return-money-use', 'b28cost', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + receiptlong(230, 120) + coins(256, 120), 240, 1.05) + sign2(124, 'ค่าดูแลที่ควร', 'ผู้ฝากจ่าย', '#e07f1f')),
 ('deposit-friend-return-money-use', 'b28cash', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(182, 146, 44) + moneyjar(182, 122, 'ฝาก'), 182, 1.05) + sign2(226, 'ฝากเงินใช้ได้', 'แต่ต้องคืนครบ', '#3d7ea6')),
]

# ชุด v80 (เรื่อง 194–196)
def threeplots(x, y=146):
    g = ''
    for i, c in enumerate(('#8cc86a', '#9ad078', '#7ab85a')):
        cx = x - 34 + i * 34
        g += f'<path d="M{cx-15} {y}l4-16h22l4 16z" fill="{c}" stroke="#5a8a4a"/><text x="{cx}" y="{y-5}" font-size="6" text-anchor="middle" fill="#2a4a1a" font-weight="900">{i+1}</text>'
    return g + woodsign(x, y - 16, 'จำนองรวม')
def apron_tag(x, y=116):
    return f'<path d="M{x-12} {y-30}h24v8l4 22h-32l4-22z" fill="#e8833a"/><path d="M{x-6} {y-30}q6-10 12 0" stroke="#5a5f6a" fill="none" stroke-width="1.6"/><rect x="{x-8}" y="{y-18}" width="16" height="7" rx="1" fill="#fff"/><text x="{x}" y="{y-13}" font-size="3.8" text-anchor="middle" fill="#e07f1f" font-weight="700">ฝึกงาน</text>'
RECIPES[:0] = [
 ('multi-land-mortgage-buyer-redeem', 'b27plots', (-20, 380), lambda: BG('outdoor', 'L') + big(threeplots(124), 124, 1.15) + sign2(226, 'หลายแปลงค้ำหนี้ก้อนเดียว', 'ยึดได้เท่าที่จำเป็น', '#3d7ea6')),
 ('multi-land-mortgage-buyer-redeem', 'b27buy', (-20, 380), lambda: BG('gov', 'R') + big(daydial(240, '60', 'วัน', 146, '#e07f1f'), 240, 1.05) + sign2(124, 'ธนาคารต้องแจ้ง', 'ล่วงหน้า 60 วัน', '#e07f1f')),
 ('multi-land-mortgage-buyer-redeem', 'b27redeem', (-20, 380), lambda: BG('office', 'L') + big(teaktable(160, 146, 40) + openedenv(154, 124) + keyonring(170, 124), 160, 1.0) + sign2(226, 'ได้รับหนังสือแล้ว', 'ไถ่ถอนใน 60 วัน', '#2e8a6a')),
 ('intern-at-shop', 'iscounterwork', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 66) + apron_tag(112, 120) + cashdrawer_open(144, 120), 124, 0.95) + sign2(226, 'ใช้งานเหมือนพนักงาน', '= ลูกจ้าง', '#e07f1f')),
 ('intern-at-shop', 'isteenshift', (-20, 380), lambda: BG('shop', 'R') + big(bigstop(240, 146, '< 15 ปี'), 240, 0.9) + sign2(124, 'อายุต่ำกว่า 15', 'ห้ามจ้าง', '#c0392b')),
 ('intern-at-shop', 'isagreement', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'ข้อตกลงฝึกงาน', '#3d7ea6') + recipebook(158, 116), 132, 1.05) + sign2(226, 'ทำข้อตกลงฝึกงาน', 'สอนก่อนใช้งาน', '#3d7ea6')),
 ('heir-wants-share-now', 'hwdebt', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + receiptlong(116, 120) + label(140, 104, 'หนี้ค้าง', bg='#c0392b', fg='#fff', fs=5.6), 124, 1.15) + sign2(226, 'หนี้มรดกยังค้าง', 'ยังแบ่งไม่ได้', '#c0392b')),
 ('heir-wants-share-now', 'hwbooks', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + hourglass(230, 120) + coinstacks(258, 120), 240, 1.05) + sign2(124, 'ผู้จัดการมรดก', 'เก็บหนี้ให้เร็วที่สุด', '#e07f1f')),
 ('heir-wants-share-now', 'hwtrack', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + bigregister(114, 120) + magnifier2(142, 120), 124, 1.05) + sign2(226, 'ทายาทขอดู', 'บัญชีทรัพย์และหนี้', '#3d7ea6')),
 ('signed-debt-under-threat', 'sdroom', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + doc2(124, 90, 'รับสภาพหนี้', '#c0392b') + label(124, 76, 'ถูกขู่', bg='#c0392b', fg='#fff', fs=6), 124, 1.05) + sign2(226, 'ถูกขู่จนเซ็น', '= โมฆียะ', '#c0392b')),
 ('signed-debt-under-threat', 'sdletter', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + doc2(232, 86, 'บอกล้าง', '#3d7ea6') + openedenv(260, 120), 240, 1.0) + sign2(124, 'บอกล้าง', 'ทำเป็นหนังสือ', '#3d7ea6')),
 ('signed-debt-under-threat', 'sdsafe', (-20, 380), lambda: BG('home', 'L') + big(lockeddoor(122), 122, 0.95) + sign2(226, 'อยู่ในห้องปิด', 'อย่าเซ็นอะไร', '#e07f1f')),
 ('brand-fridge-loan', 'bfdelivery', (-20, 380), lambda: BG('shop', 'L') + big(fridge(124), 124, 1.0) + sign2(226, 'ใช้ฟรีแล้วคืน', '= ยืมใช้คงรูป', '#3d7ea6')),
 ('brand-fridge-loan', 'bfbrokenfridge', (-20, 380), lambda: BG('shop', 'R') + big(fridge(236, 146, False) + crack(236, 90), 236, 1.0) + sign2(124, 'ใช้ผิดเงื่อนไข', 'รับผิดเต็ม', '#c0392b')),
 ('brand-fridge-loan', 'bfrecall', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + camera(120, 116) + signtablet(160, 116), 132, 1.05) + sign2(226, 'ตอนคืนตู้', 'เซ็นรับ + ถ่ายรูป', '#2e8a6a')),
 ('loan-paid-in-goods-compound-interest', 'b26goods', (-20, 380), lambda: BG('warehouse', 'L') + big(teaktable(124, 146, 60) + box(116, 120, 22, 18) + label(140, 104, 'ราคาตลาด', bg='#3d7ea6', fg='#fff', fs=5.4), 124, 1.15) + sign2(226, 'ได้ของแทนเงิน', 'คิดตามราคาตลาด', '#3d7ea6')),
 ('loan-paid-in-goods-compound-interest', 'b26compound', (-20, 380), lambda: BG('office', 'R') + big(bigstop(240, 146, 'ห้ามทบ'), 240, 0.9) + sign2(124, 'ดอกค้างไม่ถึงปี', 'ทบต้นไม่ได้', '#c0392b')),
 ('loan-paid-in-goods-compound-interest', 'b26fees', (-20, 380), lambda: BG('home', 'L') + big(teaktable(182, 146, 44) + receiptlong(182, 122), 182, 1.05) + sign2(226, 'ค่าทำสัญญา', 'ผู้ยืมจ่าย', '#7a5ab0')),
 ('equipment-lease-breakdown', 'elbrokenmachine', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + espresso(132, 116) + crack(146, 96), 132, 1.15) + sign2(226, 'เสียระหว่างเช่า', 'ผู้ให้เช่าซ่อม', '#e07f1f')),
 ('equipment-lease-breakdown', 'elcarelog', (-20, 380), lambda: BG('kitchen', 'R') + big(toolbox2(240), 240, 1.4) + sign2(124, 'ซ่อมเล็กน้อย', 'หน้าที่ร้าน', '#3d7ea6')),
 ('equipment-lease-breakdown', 'elreturncheck', (-20, 380), lambda: BG('office', 'L') + big(checkboard(126, 146, 'คืนเครื่อง'), 126, 1.05) + sign2(226, 'ตอนคืนเครื่อง', 'ถ่ายรูป + เซ็นรับ', '#2e8a6a')),
]

# ชุด v81 (เรื่อง 192–194)
def livephone(x, y=116):
    return bigphone2(x, y, '') + f'<rect x="{x-11}" y="{y-44}" width="14" height="6" rx="1" fill="#e85a5a"/><text x="{x-4}" y="{y-39.4}" font-size="3.8" text-anchor="middle" fill="#fff" font-weight="700">LIVE</text><text x="{x}" y="{y-24}" font-size="5.6" text-anchor="middle" fill="#2e6a8e" font-weight="900">฿1,500</text><path d="M{x-6} {y-18}h12" stroke="#c8ccd2"/>'
def twopeople_doc(x, y=116):
    return doc2(x, y - 36, 'กู้ร่วม 100,000', '#3d7ea6') + f'<path d="M{x-14} {y-8}q4-4 8 0M{x+6} {y-8}q4-4 8 0" stroke="#3d7ea6" fill="none" stroke-width="1.2"/>'
RECIPES[:0] = [
 ('two-friends-borrowed-one-vanished', 'tfpen', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + twopeople_doc(124, 120), 124, 1.1) + sign2(226, 'กู้ร่วมกัน', 'รับผิดเต็มทุกคน', '#3d7ea6')),
 ('two-friends-borrowed-one-vanished', 'tfhalf', (-20, 380), lambda: BG('office', 'R') + big(bigstop(240, 146, 'ไม่จำกัด'), 240, 0.9) + sign2(124, 'เขาแบ่งครึ่งกันเอง', 'ไม่จำกัดเรา', '#e07f1f')),
 ('two-friends-borrowed-one-vanished', 'tfnext', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + doc2(124, 90, 'ร่วมกันรับผิด', '#2e8a6a'), 124, 1.05) + sign2(226, 'ในสัญญา', 'เขียนร่วมกันรับผิด', '#2e8a6a')),
 ('guarantor-demand-debtor-first', 'b25letter', (-20, 380), lambda: BG('home', 'L') + big(daydial(124, '60', 'วัน', 146, '#e07f1f'), 124, 1.1) + sign2(226, 'ต้องแจ้งคนค้ำ', 'ภายใน 60 วัน', '#e07f1f')),
 ('guarantor-demand-debtor-first', 'b25debtor', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + nameplate(240, 120, 'ทวงลูกหนี้ก่อน'), 240, 1.1) + sign2(124, 'คนค้ำขอให้', 'ไปทวงลูกหนี้ก่อน', '#3d7ea6')),
 ('guarantor-demand-debtor-first', 'b25gold', (-20, 380), lambda: BG('gold', 'L') + big(teaktable(110, 146, 56) + goldtray(110, 120), 110, 1.15) + sign2(226, 'มีของจำนำไว้', 'เอาจากของนั้นก่อน', '#b8902a')),
 ('set-off-mutual-debts', 'b24friends', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + swaparrows(124, 120), 124, 1.25) + sign2(226, 'ถึงกำหนดทั้งคู่', 'หักกลบกันได้', '#2e8a6a')),
 ('set-off-mutual-debts', 'b24old', (-20, 380), lambda: BG('office', 'R') + big(bigstop(240, 146, 'ยังเถียง'), 240, 0.9) + sign2(124, 'หนี้ยังโต้แย้งอยู่', 'หักไม่ได้', '#c0392b')),
 ('set-off-mutual-debts', 'b24salary', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(160, 146, 44) + crackedphones(160, 122), 160, 1.0) + sign2(226, 'หนี้จากการทำผิด', 'หักกลบไม่ได้', '#7a5ab0')),
 ('latest-receipt-earlier-months-paid', 'lrreceipt', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + receiptlong(114, 120) + label(140, 104, 'ล่าสุด', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'ใบเสร็จงวดล่าสุด', 'ช่วยพิสูจน์งวดก่อน', '#2e8a6a')),
 ('latest-receipt-earlier-months-paid', 'lrproof', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + doc2(240, 86, 'หนังสือใช้คืน', '#3d7ea6'), 240, 1.05) + sign2(124, 'ใช้เงินคืน', 'ต้องมีหลักฐานหนังสือ', '#3d7ea6')),
 ('latest-receipt-earlier-months-paid', 'lrreply', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + openedenv(114, 120) + receiptlong(140, 120), 124, 1.1) + sign2(226, 'ตอบเจ้าหนี้', 'เป็นหนังสือ + สำเนา', '#7a5ab0')),
 ('supplier-fire-cant-deliver', 'sffactoryfire', (-20, 380), lambda: BG('warehouse', 'L') + big(burnt(124, 146, 70, 60), 124, 1.05) + sign2(226, 'หาที่อื่นผลิตได้', 'ยังต้องส่งของ', '#e07f1f')),
 ('supplier-fire-cant-deliver', 'sfrefunddesk', (-20, 380), lambda: BG('office', 'R') + big(gastank(240), 240, 1.3) + sign2(124, 'ซัพประมาทจนไฟไหม้', 'ต้องชดใช้', '#c0392b')),
 ('supplier-fire-cant-deliver', 'sfbackupplan', (-20, 380), lambda: BG('shop', 'L') + big(checkboard(126, 146, 'แผนสำรอง'), 126, 1.05) + sign2(226, 'แจ้งลูกค้าเร็ว', 'เสนอทางเลือก', '#3d7ea6')),
 ('deceased-bank-account-heirs', 'bacounter', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + tombstone_frame(120, 116) + bankbook(150, 116), 132, 1.1) + sign2(226, 'เงินฝากผู้ตาย', 'เป็นกองมรดก', '#5a5f6a')),
 ('deceased-bank-account-heirs', 'bacourt', (-20, 380), lambda: BG('court', 'R') + big(teaktable(240, 146, 62) + gavel(230, 116) + nameplate(258, 116, 'ผู้จัดการมรดก'), 240, 1.05) + sign2(124, 'ร้องศาล', 'ตั้งผู้จัดการมรดก', '#3d7ea6')),
 ('deceased-bank-account-heirs', 'baduty', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + fourcards(132, 116), 132, 1.15) + sign2(226, 'ผู้จัดการมรดก', 'ทำเพื่อแบ่งให้ทายาท', '#2e8a6a')),
 ('live-auction-nonpayer', 'lalivestream', (-20, 380), lambda: BG('home', 'L') + big(ringlight(110) + livephone(150, 140), 128, 1.0) + sign2(226, 'ชนะประมูลไม่โอน', 'รับผิดส่วนที่ขาด', '#e07f1f')),
 ('live-auction-nonpayer', 'lareauction', (-20, 380), lambda: BG('shop', 'R') + big(bigstop(240, 146, 'ห้ามปั่น'), 240, 0.9) + sign2(124, 'ร้านแอบสู้ราคาเอง', 'ต้องห้าม', '#c0392b')),
 ('live-auction-nonpayer', 'larules', (-20, 380), lambda: BG('office', 'L') + big(checkboard(126, 146, 'กติกาประมูล'), 126, 1.05) + sign2(226, 'ปักหมุดกติกา', 'ก่อนเริ่มสู้ราคา', '#2e8a6a')),
]

# ชุด v82 (เรื่อง 190–192)
def ladingdoc(x, y=116, t='ใบตราส่ง'):
    return doc2(x, y - 36, t, '#2e6a8e') + f'<path d="M{x-8} {y-12}h16l-3 5h-10z" fill="#3d7ea6"/><path d="M{x-2} {y-12}v-6h6" stroke="#3d7ea6" fill="none"/>'
def lineframe(x, y=116):
    return bigphone2(x, y, 'บ้านยกให้ลูกคนเล็ก') + f'<rect x="{x-12}" y="{y-46}" width="10" height="5" rx="1" fill="#06c755"/><text x="{x-7}" y="{y-42.4}" font-size="3.4" text-anchor="middle" fill="#fff" font-weight="700">LINE</text>'
RECIPES[:0] = [
 ('receipt-proof-debt-payment', 'b23ask', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + doc2(124, 90, 'สัญญากู้ (คืน)', '#2e8a6a'), 124, 1.05) + sign2(226, 'จ่ายครบแล้ว', 'ขอสัญญากู้คืนได้', '#2e8a6a')),
 ('receipt-proof-debt-payment', 'b23rent', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + receiptlong(230, 120) + receiptlong(254, 120), 240, 1.1) + sign2(124, 'ใบเสร็จงวดหลัง', 'ช่วยพิสูจน์งวดก่อน', '#3d7ea6')),
 ('receipt-proof-debt-payment', 'b23split', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + debtstack(124, 120), 124, 1.15) + sign2(226, 'หนี้หลายก้อน', 'ระบุก้อนที่จ่าย', '#7a5ab0')),
 ('car-in-my-name-partner-pays', 'cnfinance', (-20, 380), lambda: BG('outdoor', 'L') + big(usedcar(124, 146, '#e85a8a') + label(124, 92, 'ชื่อเรา', bg='#3d7ea6', fg='#fff', fs=6), 124, 1.0) + sign2(226, 'ชื่อในสัญญาเช่าซื้อ', 'คือคนที่ถูกทวง', '#e07f1f')),
 ('car-in-my-name-partner-pays', 'cnclaim', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + bigphone2(240, 120, 'ผ่อนเองนะ'), 240, 1.15) + sign2(124, 'มีหลักฐานตกลงกัน', 'เรียกคืนได้', '#2e8a6a')),
 ('car-in-my-name-partner-pays', 'cnnow', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + bigregister(114, 120) + label(140, 104, 'ไฟแนนซ์', bg='#c0392b', fg='#fff', fs=5.6), 124, 1.1) + sign2(226, 'คุยไฟแนนซ์', 'ก่อนถูกยึดรถ', '#c0392b')),
 ('pay-wrong-person-partial-payment', 'b22fake', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 120, 'โอนให้ผมแทนได้'), 124, 1.15) + sign2(226, 'จ่ายผิดคน', 'หนี้ยังไม่หมด', '#c0392b')),
 ('pay-wrong-person-partial-payment', 'b22part', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + coins(230, 120) + label(258, 104, 'บางส่วน', bg='#e07f1f', fg='#fff', fs=5.6), 240, 1.1) + sign2(124, 'เจ้าหนี้', 'ไม่ต้องรับบางส่วน', '#e07f1f')),
 ('pay-wrong-person-partial-payment', 'b22gold', (-20, 380), lambda: BG('gold', 'L') + big(teaktable(110, 146, 56) + goldtray(110, 120), 110, 1.15) + sign2(226, 'เจ้าหนี้ยอมรับของแทน', 'หนี้ระงับ', '#2e8a6a')),
 ('debt-sold-collection-notice', 'b21letter', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + openedenv(124, 120), 124, 1.25) + sign2(226, 'โอนหนี้', 'ต้องแจ้งลูกหนี้เป็นหนังสือ', '#3d7ea6')),
 ('debt-sold-collection-notice', 'b21paid', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + receiptlong(230, 120) + shield(258, 108, '#2e8a6a'), 240, 1.1) + sign2(124, 'จ่ายก่อนได้รับแจ้ง', 'หลุดพ้น', '#2e8a6a')),
 ('debt-sold-collection-notice', 'b21consent', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + doc2(124, 90, 'ยินยอมโอนหนี้', '#c0392b'), 124, 1.05) + sign2(226, 'เซ็นยินยอมเฉยๆ', 'เสียข้อต่อสู้', '#c0392b')),
 ('line-message-not-a-will', 'lwphone', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + lineframe(124, 120), 124, 1.1) + sign2(226, 'ข้อความในไลน์', 'ไม่ใช่พินัยกรรม', '#c0392b')),
 ('line-message-not-a-will', 'lwhouse', (-20, 380), lambda: BG('outdoor', 'R') + big(framehouse(242, 146, 76), 242, 1.0) + sign2(124, 'ไม่มีพินัยกรรม', 'ไปตามทายาทโดยธรรม', '#3d7ea6')),
 ('line-message-not-a-will', 'lwproper', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + doc2(118, 90, 'พินัยกรรม', '#7a5ab0') + stamp(140, 120, '#7a5ab0'), 124, 1.05) + sign2(226, 'ทำพินัยกรรม', 'ให้ถูกแบบ', '#2e8a6a')),
 ('forged-altered-bill', 'fbforge', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + billdraft(132, 116, 'ลายเซ็นปลอม', 'ปลอม'), 132, 1.15) + sign2(226, 'ลายเซ็นปลอม', 'ใช้กับคนนั้นไม่ได้', '#c0392b')),
 ('forged-altered-bill', 'fbalter', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 62) + bigcheque2(240, 116, '10,000→90,000'), 240, 1.05) + sign2(124, 'แก้จำนวนเงิน', 'คือข้อสำคัญ', '#e07f1f')),
 ('forged-altered-bill', 'fbbank', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + bigcheque2(122, 116) + shield(160, 104, '#3d7ea6'), 132, 1.05) + sign2(226, 'ธนาคารจ่ายโดยสุจริต', 'ถือว่าจ่ายถูก', '#3d7ea6')),
 ('shipping-note-bill-of-lading', 'sdnote', (-20, 380), lambda: BG('warehouse', 'L') + big(teaktable(132, 146, 66) + ladingdoc(122, 116, 'ใบกำกับของ') + box(158, 116, 22, 18), 132, 1.1) + sign2(226, 'บริษัทขนส่งขอ', 'ใบกำกับของ', '#3d7ea6')),
 ('shipping-note-bill-of-lading', 'sdlading', (-20, 380), lambda: BG('outdoor', 'R') + big(portcontainers(236), 236, 1.0) + sign2(124, 'ขอใบตราส่ง', 'จากผู้ขนส่ง', '#2e8a6a')),
 ('shipping-note-bill-of-lading', 'sdpickup', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + ladingdoc(122, 116) + handshake2(160, 116), 132, 1.05) + sign2(226, 'รับของปลายทาง', 'ต้องเวนคืนใบตราส่ง', '#7a5ab0')),
]

# ชุด v83 (เรื่อง 187–189)
def ricefield2(x, y=146):
    g = f'<path d="M{x-46} {y}h92l-8-20h-76z" fill="#9ad078"/>'
    for i in range(9):
        cx = x - 38 + i * 9.5
        g += f'<path d="M{cx} {y-2}v-14M{cx} {y-10}l-3-4M{cx} {y-12}l3-4" stroke="#5a9a4a" stroke-width="1.4"/><ellipse cx="{cx+1}" cy="{y-17}" rx="1.6" ry="3" fill="#e0b840"/>'
    return g
def wagelist(x, y=116):
    return doc2(x, y - 36, 'ค่าจ้าง OT ชดเชย', '#2e8a6a') + f'<rect x="{x+4}" y="{y-14}" width="22" height="10" rx="2" fill="#2e8a6a"/><text x="{x+15}" y="{y-7}" font-size="5" text-anchor="middle" fill="#fff" font-weight="700">ได้ก่อน</text>'
RECIPES[:0] = [
 ('posthumous-child-inheritance', 'pcwomb', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + babybottle(114, 120) + label(140, 104, '310 วัน', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'คลอดใน 310 วัน', 'เป็นทายาท', '#2e8a6a')),
 ('posthumous-child-inheritance', 'pcrelatives', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + babybottle(230, 120) + hourglass(258, 120), 240, 1.1) + sign2(124, 'รอเด็กคลอด', 'ค่อยแบ่งมรดก', '#e07f1f')),
 ('posthumous-child-inheritance', 'pcdocs', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + doc2(114, 90, 'สูติบัตร', '#3d7ea6') + doc2(138, 90, 'มรณบัตร', '#5a5f6a'), 124, 1.0) + sign2(226, 'เก็บเอกสาร', 'สูติบัตร + มรณบัตร', '#3d7ea6')),
 ('landlord-preferential-tenant-goods', 'b19room', (-20, 380), lambda: BG('condo', 'L') + big(suitcases(120), 120, 1.15) + sign2(226, 'ค่าเช่าค้าง', 'มีบุริมสิทธิเหนือของ', '#e07f1f')),
 ('landlord-preferential-tenant-goods', 'b19farm', (-20, 380), lambda: BG('outdoor', 'R') + big(ricefield2(244, 146), 244, 1.4) + sign2(124, 'เช่าที่ดิน', 'รวมถึงผลผลิต', '#2e8a6a')),
 ('landlord-preferential-tenant-goods', 'b19lock', (-20, 380), lambda: BG('home', 'L') + big(bigstop(186, 146, 'ห้ามยึด'), 186, 0.85) + sign2(226, 'มีบุริมสิทธิ', 'แต่ห้ามยึดเอง', '#c0392b')),
 ('joint-borrower-each-liable', 'b20one', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + twopeople_doc(124, 120), 124, 1.1) + sign2(226, 'ลูกหนี้ร่วม', 'โดนทวงเต็มได้', '#c0392b')),
 ('joint-borrower-each-liable', 'b20split', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + coinstacks(230, 120) + label(258, 104, '½ คืน', bg='#2e8a6a', fg='#fff', fs=6), 240, 1.1) + sign2(124, 'จ่ายแทนไปแล้ว', 'เรียกส่วนเท่ากันคืน', '#2e8a6a')),
 ('joint-borrower-each-liable', 'b20share', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(178, 146, 40) + coinstacks(178, 122), 178, 1.0) + sign2(226, 'มีคนจ่ายไม่ได้', 'ที่เหลือแบกร่วม', '#7a5ab0')),
 ('bill-endorsement-rules', 'bewrite', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + billdraft(132, 116, 'สลักหลัง'), 132, 1.2) + sign2(226, 'แค่เซ็นด้านหลัง', 'ก็โอนได้', '#3d7ea6')),
 ('bill-endorsement-rules', 'berules', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 62) + billdraft(240, 116, 'โอนครึ่งเดียว', 'โมฆะ'), 240, 1.05) + sign2(124, 'โอนครึ่งเดียว', 'เป็นโมฆะ', '#c0392b')),
 ('bill-endorsement-rules', 'beprotect', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + billdraft(122, 116, 'ห้ามสลักหลังต่อ') + lockedfile(160, 116), 132, 1.05) + sign2(226, 'เขียนห้ามสลักหลังต่อ', 'ได้', '#2e8a6a')),
 ('employer-bankrupt-wage-priority', 'b18closed', (-20, 380), lambda: BG('outdoor', 'L') + big(shopclosed(122, 146, 84), 122, 1.0) + sign2(226, 'บริษัทเจ๊ง', 'เงินลูกจ้างได้ก่อน', '#2e8a6a')),
 ('employer-bankrupt-wage-priority', 'b18queue', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + wagelist(240, 120), 240, 1.05) + sign2(124, 'ค่าจ้าง OT ค่าชดเชย', 'ได้ก่อนเจ้าหนี้อื่น', '#2e8a6a')),
 ('employer-bankrupt-wage-priority', 'b18cap', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(184, 146, 44) + moneybag(184, 122, '≤1 แสน'), 184, 1.0) + sign2(226, 'ได้ก่อน', 'ไม่เกิน 1 แสนต่อคน', '#e07f1f')),
 ('build-on-mortgaged-land', 'blbuild', (-20, 380), lambda: BG('home', 'L') + big(scaffold(116, 146, 64, 70), 116, 1.05) + sign2(226, 'สร้างร้านทีหลัง', 'ร้านติดจำนองด้วย', '#e07f1f')),
 ('build-on-mortgaged-land', 'blpartial', (-20, 380), lambda: BG('gov', 'R') + big(threeplots(240), 240, 1.05) + sign2(124, 'ขายแปลงหนึ่ง', 'ต้องให้ธนาคารยอม', '#c0392b')),
 ('build-on-mortgaged-land', 'blrent', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + cashstack(122, 116, 'ค่าเช่า') + keyonring(158, 116), 132, 1.1) + sign2(226, 'ค่าเช่าจากร้าน', 'ยังเป็นของเรา', '#2e8a6a')),
 ('spouse-share-before-estate', 'sscouple', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + rings(124, 120), 124, 1.25) + sign2(226, 'ภรรยาได้', 'ครึ่งสินสมรสก่อน', '#3d7ea6')),
 ('spouse-share-before-estate', 'ssestate', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + fourcards(240, 120), 240, 1.05) + sign2(124, 'ที่เหลือ', 'ค่อยแบ่งทายาท', '#7a5ab0')),
 ('spouse-share-before-estate', 'sstable', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + doc2(112, 90, 'สินส่วนตัว', '#2e8a6a') + doc2(138, 90, 'สินสมรส', '#e07f1f'), 124, 1.0) + sign2(226, 'แยกให้ชัด', 'สินส่วนตัว–สินสมรส', '#3d7ea6')),
]

# ชุด v84 (เรื่อง 184–188)
def almsbowl(x, y=116):
    return f'<ellipse cx="{x}" cy="{y-2}" rx="12" ry="3" fill="#5a3a22"/><path d="M{x-12} {y-4}a12 12 0 0 0 24 0z" fill="#3a2a1a"/><ellipse cx="{x}" cy="{y-4}" rx="12" ry="3" fill="#6a4a2a"/><path d="M{x+14} {y-20}q12 4 10 18" stroke="#e8833a" stroke-width="6" fill="none"/>'
RECIPES[:0] = [
 ('bill-protest-recourse', 'bpprotest', (-20, 380), lambda: BG('office', 'L') + big(daydial(124, '3', 'วัน', 146, '#c0392b'), 124, 1.15) + sign2(226, 'ตั๋วถูกปฏิเสธ', 'ทำคำคัดค้านใน 3 วัน', '#c0392b')),
 ('bill-protest-recourse', 'bpnotify', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(240, 146, 62) + envelopes3(240), 240, 1.1) + sign2(124, 'แจ้งผู้สลักหลัง', 'ภายใน 4 วัน', '#e07f1f')),
 ('bill-protest-recourse', 'bpclaim', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + billdraft(132, 116, 'ไล่เบี้ยทุกคน'), 132, 1.15) + sign2(226, 'ไล่เบี้ยได้', 'ทุกคนในตั๋ว', '#2e8a6a')),
 ('bill-of-exchange-accept', 'baaccept', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + billdraft(132, 116, 'สั่งบริษัท B จ่าย'), 132, 1.2) + sign2(226, 'ตั๋วสั่งคนอื่นจ่าย', 'ยื่นให้รับรองก่อน', '#3d7ea6')),
 ('bill-of-exchange-accept', 'basign', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 62) + signtablet(240, 116), 240, 1.15) + sign2(124, 'ลงชื่อด้านหน้า', '= รับรองแล้ว', '#2e8a6a')),
 ('bill-of-exchange-accept', 'bapay', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + weekendcal(122, 116) + moneybag(160, 116, 'ใช้เงิน'), 132, 1.05) + sign2(226, 'ถึงกำหนด', 'ยื่นให้ใช้เงินวันนั้น', '#e07f1f')),
 ('second-mortgage-priority', 'smqueue', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + doc2(118, 80, 'จำนอง 1', '#3d7ea6') + doc2(146, 80, 'จำนอง 2', '#e07f1f'), 132, 1.05) + sign2(226, 'จำนองลำดับสอง', 'ได้ทีหลังลำดับแรก', '#e07f1f')),
 ('second-mortgage-priority', 'sminstall', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + weekendcal(230, 116) + coins(260, 116), 240, 1.05) + sign2(124, 'ผ่อนล้างจำนอง', 'เป็นงวดได้', '#2e8a6a')),
 ('second-mortgage-priority', 'smmulti', (-20, 380), lambda: BG('outdoor', 'L') + big(threeplots(124), 124, 1.15) + sign2(226, 'บังคับจำนอง', 'เท่าที่จำเป็น', '#3d7ea6')),
 ('monk-property-temple-or-heirs', 'mpsplit', (-20, 380), lambda: BG('outdoor', 'L') + big(temple(122), 122, 0.9) + sign2(226, 'ทรัพย์ได้มาหลังบวช', 'ตกเป็นของวัด', '#e07f1f')),
 ('monk-property-temple-or-heirs', 'mpheir', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + almsbowl(230, 120) + doc2(258, 88, 'พินัยกรรม', '#7a5ab0'), 240, 1.05) + sign2(124, 'พระทำพินัยกรรม', 'ยกให้ญาติได้', '#7a5ab0')),
 ('monk-property-temple-or-heirs', 'mpbook', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + doc2(112, 90, 'ก่อนบวช', '#3d7ea6') + doc2(138, 90, 'หลังบวช', '#e07f1f'), 124, 1.0) + sign2(226, 'แยกให้ชัด', 'ก่อนบวช–หลังบวช', '#2e8a6a')),
 ('will-heir-also-gets-rest', 'whbank', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + bankbook(124, 116), 124, 1.15) + sign2(226, 'ทรัพย์ที่ไม่ได้เขียน', 'ไปตามกฎหมาย', '#3d7ea6')),
 ('will-heir-also-gets-rest', 'whshare', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + fourcards(240, 120), 240, 1.05) + sign2(124, 'ลูกคนโต', 'ยังได้ส่วนที่เหลือด้วย', '#2e8a6a')),
 ('will-heir-also-gets-rest', 'whclear', (-20, 380), lambda: BG('gov', 'L') + big(checkboard(126, 146, 'ทรัพย์ทุกชิ้น'), 126, 1.05) + sign2(226, 'พินัยกรรม', 'เขียนให้ครบทุกทรัพย์', '#7a5ab0')),
 ('disinherit-heir-by-will-or-letter', 'ditwo', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + doc2(124, 90, 'ตัดมรดก: ลูกคนรอง', '#c0392b'), 124, 1.05) + sign2(226, 'ตัดมรดกได้', 'ต้องชัดแจ้ง', '#c0392b')),
 ('disinherit-heir-by-will-or-letter', 'dialloc', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + doc2(240, 86, 'ยกให้คนอื่นหมด', '#e07f1f'), 240, 1.05) + sign2(124, 'ยกทรัพย์หมดให้คนอื่น', '= เท่ากับตัด', '#e07f1f')),
 ('disinherit-heir-by-will-or-letter', 'diundo', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + handshake2(124, 120), 124, 1.2) + sign2(226, 'คืนดีกันแล้ว', 'ถอนการตัดได้', '#2e8a6a')),
 ('warehouse-receipt-pledge', 'wrpapers', (-20, 380), lambda: BG('shop', 'L') + big(ricesacks(126), 126, 1.3) + sign2(226, 'ฝากข้าวไว้คลัง', 'ขอเอกสารคลังได้', '#3d7ea6')),
 ('warehouse-receipt-pledge', 'wrpledge', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + ladingdoc(240, 116, 'ประทวนสินค้า'), 240, 1.05) + sign2(124, 'สลักประทวน', 'จดยอดหนี้ให้ครบ', '#e07f1f')),
 ('warehouse-receipt-pledge', 'wrsale', (-20, 380), lambda: BG('outdoor', 'L') + big(auctionsign(124), 124, 1.05) + sign2(226, 'ไม่ใช้หนี้', 'ขายได้หลังคัดค้าน 8 วัน', '#c0392b')),
]

# ชุด v85 (เรื่อง 181–184)
def ratecompare(x, y=116):
    return (f'<g filter="{SH}"><rect x="{x-30}" y="{y-30}" width="28" height="30" rx="2" fill="#fff"/><rect x="{x+2}" y="{y-30}" width="28" height="30" rx="2" fill="#fff"/></g>'
            f'<text x="{x-16}" y="{y-18}" font-size="5" text-anchor="middle" fill="#3d7ea6" font-weight="700">ดอก 3%</text><text x="{x-16}" y="{y-8}" font-size="5" text-anchor="middle" fill="#c0392b" font-weight="700">รวม 9%</text>'
            f'<text x="{x+16}" y="{y-18}" font-size="5" text-anchor="middle" fill="#3d7ea6" font-weight="700">ดอก 5%</text><text x="{x+16}" y="{y-8}" font-size="5" text-anchor="middle" fill="#2e8a6a" font-weight="700">รวม 6%</text>')
RECIPES[:0] = [
 ('oral-will-emergency-witnesses', 'owhospital', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + stethoscope(114, 120) + nameplate(140, 120, 'พยาน 2 คน'), 124, 1.1) + sign2(226, 'ใกล้ตาย', 'สั่งเสียต่อหน้าพยาน 2 คน', '#7a5ab0')),
 ('oral-will-emergency-witnesses', 'owdistrict', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(240, 146, 60) + govenvelope(230, 120) + nameplate(258, 120, 'อำเภอ'), 240, 1.1) + sign2(124, 'พยาน', 'รีบไปอำเภอทันที', '#e07f1f')),
 ('oral-will-emergency-witnesses', 'owrecover', (-20, 380), lambda: BG('home', 'L') + big(daydial(124, '1', 'เดือน', 146, '#2e8a6a'), 124, 1.1) + sign2(226, 'หายป่วยแล้ว', 'ทำใหม่ใน 1 เดือน', '#2e8a6a')),
 ('buy-mortgaged-shophouse', 'bmrisk', (-20, 380), lambda: BG('outdoor', 'L') + big(shopclosed(122, 146, 84) + label(122, 60, 'ติดจำนอง', bg='#c0392b', fg='#fff', fs=6), 122, 1.0) + sign2(226, 'ซื้อตึกแล้ว', 'จำนองยังติดตาม', '#c0392b')),
 ('buy-mortgaged-shophouse', 'bmnotice', (-20, 380), lambda: BG('office', 'R') + big(daydial(240, '60', 'วัน', 146, '#e07f1f'), 240, 1.05) + sign2(124, 'ได้หนังสือบอกกล่าว', 'ไถ่ถอนใน 60 วัน', '#e07f1f')),
 ('buy-mortgaged-shophouse', 'bmreject', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'ข้อเสนอไถ่ถอน', '#3d7ea6') + gavel(158, 116), 132, 1.05) + sign2(226, 'เจ้าหนี้ไม่รับข้อเสนอ', 'ต้องฟ้องใน 1 เดือน', '#3d7ea6')),
 ('estate-executor-inventory-one-month', 'eicourt', (-20, 380), lambda: BG('court', 'L') + big(daydial(124, '1', 'เดือน', 146, '#3d7ea6'), 124, 1.1) + sign2(226, 'ทำบัญชีทรัพย์', 'นับจากวันฟังคำสั่งศาล', '#3d7ea6')),
 ('estate-executor-inventory-one-month', 'eiwitness', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + bigregister(230, 120) + nameplate(258, 120, 'พยาน 2'), 240, 1.05) + sign2(124, 'บัญชีทรัพย์', 'มีพยานทายาท 2 คน', '#e07f1f')),
 ('estate-executor-inventory-one-month', 'eiremove', (-20, 380), lambda: BG('court', 'L') + big(teaktable(124, 146, 60) + gavel(116, 120) + nameplate(140, 120, 'ถอน'), 124, 1.15) + sign2(226, 'ไม่ทำบัญชี', 'ขอศาลถอนได้', '#c0392b')),
 ('ward-will-guardian-accounts-first', 'wgnephew', (-20, 380), lambda: BG('home', 'L') + big(bigstop(124, 146, 'ยังไม่ได้'), 124, 0.95) + sign2(226, 'ยกให้ผู้ปกครอง', 'ยังทำไม่ได้', '#c0392b')),
 ('ward-will-guardian-accounts-first', 'wgaccount', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + bigregister(230, 120) + stamp(258, 120, '#2e8a6a'), 240, 1.05) + sign2(124, 'ผู้ปกครอง', 'แถลงบัญชีให้เสร็จก่อน', '#e07f1f')),
 ('ward-will-guardian-accounts-first', 'wgwill', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + doc2(124, 90, 'พินัยกรรม', '#7a5ab0'), 124, 1.1) + sign2(226, 'แถลงเสร็จแล้ว', 'ค่อยทำพินัยกรรม', '#2e8a6a')),
 ('loan-annual-cost-rate-ask', 'lacounter', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + calc(120, 104) + doc2(156, 80, 'ค่าบริการรายปี', '#3d7ea6'), 132, 1.05) + sign2(226, 'ขอวิธีคำนวณ', 'ค่าบริการรายปี', '#3d7ea6')),
 ('loan-annual-cost-rate-ask', 'lacompare', (-20, 380), lambda: BG('office', 'R') + big(teaktable(244, 146, 62) + ratecompare(244, 116), 244, 1.3) + sign2(124, 'ดอกต่ำ', 'ไม่ได้แปลว่าถูก', '#e07f1f')),
 ('loan-annual-cost-rate-ask', 'lasign', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'สรุปค่าใช้จ่าย', '#2e8a6a') + signtablet(160, 116), 132, 1.0) + sign2(226, 'ขอเป็นหนังสือ', 'ก่อนเซ็นสัญญา', '#2e8a6a')),
 ('mortgage-release-register', 'mrpaid', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + receiptlong(122, 116) + label(150, 104, 'ผ่อนครบ', bg='#2e8a6a', fg='#fff', fs=6), 132, 1.15) + sign2(226, 'ผ่อนหมดแล้ว', 'ยังต้องไปจดไถ่ถอน', '#e07f1f')),
 ('mortgage-release-register', 'mrprescribe', (-20, 380), lambda: BG('court', 'R') + big(teaktable(240, 146, 62) + hourglass(230, 116) + label(258, 104, 'ยังได้', bg='#c0392b', fg='#fff', fs=6), 240, 1.1) + sign2(124, 'หนี้ขาดอายุความ', 'จำนองยังบังคับได้', '#c0392b')),
 ('mortgage-release-register', 'mrregister', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'จดไถ่ถอน', '#3d7ea6') + stamp(158, 116, '#3d7ea6'), 132, 1.05) + sign2(226, 'จ่ายหรือแก้จำนอง', 'ต้องจดทะเบียน', '#3d7ea6')),
 ('company-auditor-choice', 'adwho', (-20, 380), lambda: BG('office', 'L') + big(bigstop(124, 146, 'คนในห้าม'), 124, 0.95) + sign2(226, 'พนักงานบัญชีร้าน', 'สอบบัญชีเองไม่ได้', '#c0392b')),
 ('company-auditor-choice', 'adelect', (-20, 380), lambda: BG('condo', 'R') + big(teaktable(240, 146, 62) + ballotbox(230, 116) + cashstack(258, 116, 'ค่าสอบ'), 240, 1.05) + sign2(124, 'ที่ประชุมเลือก', 'และกำหนดค่าจ้าง', '#3d7ea6')),
 ('company-auditor-choice', 'adreport', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + magnifier2(122, 116) + doc2(156, 80, 'รายงานสอบบัญชี', '#2e8a6a'), 132, 1.05) + sign2(226, 'ผู้สอบบัญชีต้องบอก', 'งบตรงความจริงไหม', '#2e8a6a')),
]

# ชุด v86 (เรื่อง 177–180)
def torn_will(x, y=116):
    return (f'<g transform="rotate(-8 {x-10} {y-18})"><path d="M{x-24} {y-34}h18l-4 10l5 8l-4 16h-15z" fill="#fffaf0" stroke="#c8bfae"/></g><g transform="rotate(9 {x+10} {y-18})"><path d="M{x-2} {y-34}h22v34h-20l4-16l-5-8z" fill="#fffaf0" stroke="#c8bfae"/></g>'
            f'<text x="{x-14}" y="{y-24}" font-size="4.6" fill="#7a5ab0" font-weight="700">พินัย</text><text x="{x+4}" y="{y-24}" font-size="4.6" fill="#7a5ab0" font-weight="700">กรรม</text>')
RECIPES[:0] = [
 ('company-merger-creditors', 'mgnotice', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + mergefiles(132, 116), 132, 1.2) + sign2(226, 'สองบริษัทควบรวม', 'หนี้ค้างร้านไม่หาย', '#3d7ea6')),
 ('company-merger-creditors', 'mgobject', (-20, 380), lambda: BG('gov', 'R') + big(daydial(240, '60', 'วัน', 146, '#e07f1f'), 240, 1.05) + sign2(124, 'เจ้าหนี้คัดค้านได้', 'ภายใน 60 วัน', '#e07f1f')),
 ('company-merger-creditors', 'mgnewco', (-20, 380), lambda: BG('outdoor', 'L') + big(mergeshops(124), 124, 1.05) + sign2(226, 'บริษัทใหม่', 'รับหนี้เดิมทั้งหมด', '#2e8a6a')),
 ('bank-insider-loan-limits', 'bkfamily', (-20, 380), lambda: BG('office', 'L') + big(bigstop(124, 146, 'ห้ามกู้'), 124, 0.95) + sign2(226, 'ผู้บริหารและญาติ', 'ธนาคารห้ามให้กู้', '#c0392b')),
 ('bank-insider-loan-limits', 'bkshare', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + sharecerts(232, 116) + label(260, 104, '≤5%', bg='#3d7ea6', fg='#fff', fs=7), 240, 1.05) + sign2(124, 'ผู้ถือหุ้นใหญ่', 'กู้ไม่เกิน 5%', '#3d7ea6')),
 ('bank-insider-loan-limits', 'bkhonest', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + doc2(132, 80, 'แจ้งความเกี่ยวข้อง', '#2e8a6a'), 132, 1.1) + sign2(226, 'แจ้งความเกี่ยวข้อง', 'ตามจริง', '#2e8a6a')),
 ('shareholder-register-check', 'srwhat', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + bigregister(122, 116) + magnifier2(158, 116), 132, 1.05) + sign2(226, 'ลงเงินแล้ว', 'เช็กชื่อในทะเบียน', '#3d7ea6')),
 ('shareholder-register-check', 'srinspect', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + bigregister(240, 116) + label(240, 92, 'ฟรี', bg='#2e8a6a', fg='#fff', fs=7), 240, 1.1) + sign2(124, 'ขอดูทะเบียนผู้ถือหุ้น', 'ฟรี', '#2e8a6a')),
 ('shareholder-register-check', 'srcopy', (-20, 380), lambda: BG('gov', 'L') + big(copier2(126), 126, 1.05) + sign2(226, 'ขอสำเนา', 'ไม่เกินหน้าละ 5 บาท', '#e07f1f')),
 ('shareholder-proxy-voting', 'pvproxy', (-20, 380), lambda: BG('home', 'L') + big(luggage_trolley(110) + doc2(150, 92, 'ใบมอบฉันทะ', '#3d7ea6'), 128, 1.0) + sign2(226, 'ติดเดินทาง', 'มอบฉันทะให้โหวตแทน', '#3d7ea6')),
 ('shareholder-proxy-voting', 'pvcount', (-20, 380), lambda: BG('condo', 'R') + big(votebooth(240), 240, 0.95) + sign2(124, 'ลงคะแนนลับ', 'นับตามจำนวนหุ้น', '#7a5ab0')),
 ('shareholder-proxy-voting', 'pvconflict', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + ballotbox(124, 116) + label(154, 104, 'ได้ประโยชน์เอง', bg='#c0392b', fg='#fff', fs=5), 132, 1.1) + sign2(226, 'ได้ประโยชน์เอง', 'ห้ามโหวตเรื่องนั้น', '#c0392b')),
 ('destroy-will-loan-paper', 'ddwill', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + torn_will(124, 120), 124, 1.2) + sign2(226, 'ฉีกพินัยกรรม', 'ผิดอาญา', '#c0392b')),
 ('destroy-will-loan-paper', 'ddloan', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + torndoc(230, 120) + receiptlong(258, 120), 240, 1.1) + sign2(124, 'สัญญากู้หาย', 'หนี้ไม่หาย', '#e07f1f')),
 ('destroy-will-loan-paper', 'ddsafe', (-20, 380), lambda: BG('home', 'L') + big(safe(116) + doc2(156, 96, 'สำเนา', '#3d7ea6'), 128, 1.0) + sign2(226, 'ต้นฉบับเก็บในตู้', 'ให้ดูแค่สำเนา', '#2e8a6a')),
 ('execution-fees-who-pays', 'exyard', (-20, 380), lambda: BG('outdoor', 'L') + big(usedcar(124, 146, '#c0392b') + label(124, 92, 'ยึด', bg='#c0392b', fg='#fff', fs=7), 124, 1.0) + sign2(226, 'ค่าบังคับคดี', 'ลูกหนี้รับผิด', '#3d7ea6')),
 ('execution-fees-who-pays', 'exdelay', (-20, 380), lambda: BG('office', 'R') + big(tagbox(240), 240, 1.2) + sign2(124, 'ยึดเกินจำเป็น', 'คนก่อรับผิด', '#c0392b')),
 ('execution-fees-who-pays', 'exowe', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + receiptlong(122, 116) + label(152, 104, 'ค้าง', bg='#c0392b', fg='#fff', fs=7), 132, 1.15) + sign2(226, 'ค้างค่าธรรมเนียม', 'ถูกบังคับได้', '#e07f1f')),
]

RECIPES[:0] = [
 ('company-capital-reduction', 'crnotice', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + downchart(132, 116), 132, 1.25) + sign2(226, 'บริษัทจะลดทุน', 'หนี้ร้านเป็นยังไง', '#e07f1f')),
 ('company-capital-reduction', 'crobject', (-20, 380), lambda: BG('gov', 'R') + big(daydial(240, '30', 'วัน', 146, '#c0392b'), 240, 1.05) + sign2(124, 'เจ้าหนี้คัดค้าน', 'ภายใน 30 วัน', '#c0392b')),
 ('company-capital-reduction', 'crlate', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + sharecerts(122, 116) + label(154, 104, '2 ปี', bg='#7a5ab0', fg='#fff', fs=7), 132, 1.15) + sign2(226, 'ไม่รู้เรื่องลดทุน', 'ตามผู้ถือหุ้นได้ 2 ปี', '#7a5ab0')),
]

# ชุด v87 (เรื่อง 174–177)
def feetable(x, y=116):
    g = f'<g filter="{SH}"><rect x="{x-26}" y="{y-34}" width="52" height="34" rx="2" fill="#fff"/></g><rect x="{x-26}" y="{y-34}" width="52" height="8" rx="2" fill="#2e4a7a"/><text x="{x}" y="{y-28}" font-size="4.6" text-anchor="middle" fill="#fff" font-weight="700">ตารางค่าบริการ</text>'
    for i in range(4):
        g += f'<path d="M{x-22} {y-20+i*5}h28M{x+12} {y-20+i*5}h10" stroke="#c8ccd2" stroke-width="1.2"/>'
    return g
RECIPES[:0] = [
 ('composition-court-approval-hearing', 'hrvote', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + ballotbox(122, 116) + gavel(158, 116), 132, 1.1) + sign2(226, 'เจ้าหนี้โหวตรับแล้ว', 'ศาลยังต้องเห็นชอบ', '#3d7ea6')),
 ('composition-court-approval-hearing', 'hrexam', (-20, 380), lambda: BG('court', 'R') + big(bigstop(250, 146, 'ไต่สวนก่อน'), 250, 0.8) + sign2(124, 'ยังไม่ไต่สวน', 'ศาลพิจารณาไม่ได้', '#e07f1f')),
 ('composition-court-approval-hearing', 'hrcount', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + ballotbox(124, 116) + label(154, 104, 'ไม่นับ?', bg='#c0392b', fg='#fff', fs=6), 132, 1.1) + sign2(226, 'มีคนค้าน', 'บางเสียงอาจไม่ถูกนับ', '#7a5ab0')),
 ('bank-rate-fee-notice-scope', 'b40fee', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + feetable(240, 116), 240, 1.15) + sign2(124, 'ค่าบริการทุกชนิด', 'ต้องประกาศ', '#3d7ea6')),
 ('bank-rate-fee-notice-scope', 'b40scope', (-20, 380), lambda: BG('office', 'L') + big(bigstop(124, 146, 'ขายพ่วง'), 124, 0.95) + sign2(226, 'ธนาคาร', 'ขายได้เฉพาะที่เกี่ยว', '#c0392b')),
 ('bank-rate-fee-notice-scope', 'b40ask', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + feetable(124, 116) + magnifier2(160, 116), 132, 1.05) + sign2(226, 'ก่อนเซ็น', 'ขอดูตารางค่าบริการ', '#2e8a6a')),
 ('company-dissolution-grounds', 'cdvote', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(132, 146, 66) + ballotbox(122, 116) + label(154, 104, '¾', bg='#7a5ab0', fg='#fff', fs=9), 132, 1.15) + sign2(226, 'โหวตเลิกบริษัท', 'ต้อง 3 ใน 4', '#7a5ab0')),
 ('company-dissolution-grounds', 'cdcourt', (-20, 380), lambda: BG('office', 'R') + big(daydial(244, '1', 'ปี', 146, '#c0392b'), 244, 1.0) + sign2(124, 'หยุดทำการ 1 ปี', 'ขอศาลสั่งเลิกได้', '#c0392b')),
 ('company-dissolution-grounds', 'cdfix', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'หนังสือบริคณห์', '#3d7ea6') + gavel(158, 116), 132, 1.05) + sign2(226, 'ผิดตอนตั้งบริษัท', 'ศาลให้แก้ได้', '#2e8a6a')),
 ('insurance-claim-complaint-mediation', 'iccomp', (-20, 380), lambda: BG('gov', 'L') + big(roundtable2(118) + emptychairs(146, 1), 126, 1.05) + sign2(226, 'ร้องเรียนได้', 'นายทะเบียนไกล่เกลี่ย', '#3d7ea6')),
 ('insurance-claim-complaint-mediation', 'ichours', (-20, 380), lambda: BG('office', 'R') + big(clockwait(240, 146, 'เปิด 8:30'), 240, 0.95) + sign2(124, 'บริษัทประกัน', 'ต้องเปิดตามเวลาที่ประกาศ', '#e07f1f')),
 ('insurance-claim-complaint-mediation', 'icfin', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'งบการเงิน', '#2e8a6a') + magnifier2(158, 116), 132, 1.05) + sign2(226, 'นายทะเบียน', 'สั่งเปิดเผยข้อมูลได้', '#2e8a6a')),
 ('liquidation-creditor-claim', 'lqnotice', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + newspaper(122, 116, 'เลิกกิจการ') + receiptlong(160, 116), 132, 1.05) + sign2(226, 'บริษัทลูกค้าเลิก', 'ยื่นทวงหนี้ร้าน', '#e07f1f')),
 ('liquidation-creditor-claim', 'lqpriority', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + fourcards(240, 116), 240, 1.05) + sign2(124, 'ใช้หนี้ก่อน', 'แบ่งผู้ถือหุ้นทีหลัง', '#2e8a6a')),
 ('liquidation-creditor-claim', 'lqdeadline', (-20, 380), lambda: BG('court', 'L') + big(daydial(124, '2', 'ปี', 146, '#c0392b'), 124, 1.1) + sign2(226, 'ชำระบัญชีเสร็จ', 'ฟ้องได้ใน 2 ปี', '#c0392b')),
 ('partnership-exit-court', 'peexit', (-20, 380), lambda: BG('shop', 'L') + big(daydial(124, '6', 'เดือน', 146, '#e07f1f'), 124, 1.1) + sign2(226, 'อยากเลิกห้าง', 'บอกล่วงหน้า 6 เดือน', '#e07f1f')),
 ('partnership-exit-court', 'pebreach', (-20, 380), lambda: BG('court', 'R') + big(teaktable(240, 146, 62) + gavel(230, 116) + torndoc(258, 116), 240, 1.1) + sign2(124, 'ผิดสัญญาร้ายแรง', 'ขอศาลสั่งเลิกได้', '#c0392b')),
 ('partnership-exit-court', 'pebuyout', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + sharecerts(122, 116) + handshake2(160, 116), 132, 1.05) + sign2(226, 'ซื้อหุ้นคนที่ออก', 'ร้านไปต่อได้', '#2e8a6a')),
 ('registrar-order-fix-insurer-remove-director', 'b39fix', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(240, 146, 62) + downchart(240, 116), 240, 1.15) + sign2(124, 'ฐานะบริษัทประกันเสี่ยง', 'นายทะเบียนสั่งแก้', '#e07f1f')),
 ('registrar-order-fix-insurer-remove-director', 'b39remove', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + nameplate(132, 116, 'ผู้บริหาร (ถอด)'), 132, 1.15) + sign2(226, 'ผู้บริหารต้นเหตุ', 'ถอดถอนได้', '#c0392b')),
 ('registrar-order-fix-insurer-remove-director', 'b39meaning', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'กรมธรรม์', '#2e8a6a') + shield(158, 104, '#2e8a6a'), 132, 1.1) + sign2(226, 'เป้าหมาย', 'ปกป้องผู้เอาประกัน', '#2e8a6a')),
]

# ชุด v88 (เรื่อง 170–173)
def minutesbook(x, y=116):
    return f'<g filter="{SH}"><rect x="{x-22}" y="{y-30}" width="44" height="30" rx="2" fill="#7a1e2e"/></g><rect x="{x-18}" y="{y-26}" width="36" height="22" fill="#fffaf0"/>' + ''.join(f'<path d="M{x-14} {y-20+i*5}h28" stroke="#c8bfae"/>' for i in range(4)) + f'<text x="{x}" y="{y-32}" font-size="5" text-anchor="middle" fill="#7a1e2e" font-weight="700">สมุดรายงานการประชุม</text>'
RECIPES[:0] = [
 ('partner-manager-limits', 'pmobject', (-20, 380), lambda: BG('shop', 'L') + big(bigstop(124, 146, 'ทักท้วง'), 124, 0.95) + sign2(226, 'ผู้จัดการอีกคนทักท้วง', 'ห้ามทำต่อ', '#c0392b')),
 ('partner-manager-limits', 'pminvite', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + handshake2(230, 116) + label(258, 104, 'ทุกคนยอม', bg='#2e8a6a', fg='#fff', fs=5.4), 240, 1.1) + sign2(124, 'รับหุ้นส่วนใหม่', 'ทุกคนต้องยอม', '#2e8a6a')),
 ('partner-manager-limits', 'pmmeddle', (-20, 380), lambda: BG('warehouse', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'งานนอกสั่ง', '#7a5ab0') + nameplate(158, 116, 'ไม่ใช่ผจก.'), 132, 1.05) + sign2(226, 'ไม่ใช่ผู้จัดการ', 'ใช้หลักงานนอกสั่ง', '#7a5ab0')),
 ('unclaimed-life-insurance-money-fund', 'b38found', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + doc2(240, 86, 'กรมธรรม์พ่อ', '#2e8a6a'), 240, 1.1) + sign2(124, 'เจอกรมธรรม์', 'รีบเคลมทันที', '#2e8a6a')),
 ('unclaimed-life-insurance-money-fund', 'b38fund', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + reservejar(118, 120), 124, 1.15) + sign2(226, 'เลยอายุความ', 'เงินเข้ากองทุน', '#e07f1f')),
 ('unclaimed-life-insurance-money-fund', 'b38scam', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 120, 'จ่ายค่าตามเงินก่อน!'), 124, 1.1) + sign2(226, 'ตามเงินเอง', 'ไม่ต้องจ่ายใคร', '#c0392b')),
 ('company-director-change', 'dcpower', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + ballotbox(122, 116) + nameplate(158, 116, 'กรรมการ'), 132, 1.1) + sign2(226, 'ตั้ง/ถอดกรรมการ', 'ที่ประชุมผู้ถือหุ้น', '#3d7ea6')),
 ('company-director-change', 'dcrotate', (-20, 380), lambda: BG('condo', 'R') + big(teaktable(240, 146, 62) + nameplate(222, 116, 'ก') + nameplate(240, 116, 'ข') + nameplate(258, 116, 'ค'), 240, 1.1) + sign2(124, 'ออกตามวาระ', 'ปีละ 1 ใน 3', '#e07f1f')),
 ('company-director-change', 'dcbankrupt', (-20, 380), lambda: BG('gov', 'L') + big(auctionsign(124), 124, 1.05) + sign2(226, 'กรรมการล้มละลาย', 'พ้นตำแหน่ง', '#c0392b')),
 ('insurer-security-deposit-reserve-protect', 'b37seize', (-20, 380), lambda: BG('office', 'R') + big(safe(240), 240, 1.05) + sign2(124, 'หลักทรัพย์ที่วางไว้', 'ยึดไม่ได้', '#2e8a6a')),
 ('insurer-security-deposit-reserve-protect', 'b37reserve', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + reservejar(118, 120), 124, 1.15) + sign2(226, 'เบี้ยประกัน', 'กันเป็นเงินสำรอง', '#3d7ea6')),
 ('insurer-security-deposit-reserve-protect', 'b37priority', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + fourcards(124, 120), 124, 1.05) + sign2(226, 'ผู้ถือกรมธรรม์', 'ได้ชำระก่อน', '#2e8a6a')),
 ('company-books-minutes', 'bkyearly', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'งบดุล ?', '#c0392b') + hourglass(158, 116), 132, 1.05) + sign2(226, 'สามปีแล้ว', 'ไม่เคยเห็นงบดุล', '#c0392b')),
 ('company-books-minutes', 'bkcopy', (-20, 380), lambda: BG('office', 'R') + big(daydial(240, '3', 'วัน', 146, '#3d7ea6'), 240, 1.05) + sign2(124, 'ส่งสำเนางบ', 'ก่อนประชุม 3 วัน', '#3d7ea6')),
 ('company-books-minutes', 'bkminutes', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + minutesbook(132, 116), 132, 1.15) + sign2(226, 'มติทุกเรื่อง', 'จดลงสมุดรายงาน', '#7a5ab0')),
 ('farmer-cost-land-reform-state', 'b36cost', (-20, 380), lambda: BG('home', 'R') + big(ricefield2(244, 146), 244, 1.35) + sign2(124, 'ต้นทุนเกษตรกรสูง', 'รัฐพึงช่วยลด', '#2e8a6a')),
 ('farmer-cost-land-reform-state', 'b36debt', (-20, 380), lambda: BG('shop', 'L') + big(fertbags(120), 120, 1.25) + sign2(226, 'กู้ร้านปุ๋ย', 'ระวังดอกสูง', '#e07f1f')),
 ('farmer-cost-land-reform-state', 'b36land', (-20, 380), lambda: BG('outdoor', 'L') + big(landplot2(124, 100, 'ปฏิรูปที่ดิน'), 124, 1.0) + sign2(226, 'ไม่มีที่ดินทำกิน', 'ปฏิรูปที่ดิน', '#3d7ea6')),
 ('company-new-shares-offer', 'nsvote', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(132, 146, 66) + ballotbox(122, 116) + label(154, 104, '¾', bg='#7a5ab0', fg='#fff', fs=9), 132, 1.15) + sign2(226, 'เพิ่มทุน', 'ต้องได้ 3 ใน 4', '#7a5ab0')),
 ('company-new-shares-offer', 'nsoffer', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + sharecerts(230, 116) + label(258, 104, 'คนเดิมก่อน', bg='#2e8a6a', fg='#fff', fs=5.4), 240, 1.1) + sign2(124, 'หุ้นใหม่', 'เสนอคนเดิมก่อน', '#2e8a6a')),
 ('company-new-shares-offer', 'nsinkind', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + box(120, 116, 24, 20) + sharecerts(156, 116), 132, 1.1) + sign2(226, 'แลกหุ้นด้วยของ', 'ต้องมีมติพิเศษ', '#e07f1f')),
]

# ชุด v89 (เรื่อง 167–170)
def bigshop_small(x, y=146):
    return (shadow(x, y, 44, .12) + f'<rect x="{x-46}" y="{y-80}" width="56" height="80" fill="#e8eef4"/><rect x="{x-46}" y="{y-90}" width="56" height="12" fill="#c0392b"/><text x="{x-18}" y="{y-81}" font-size="6" text-anchor="middle" fill="#fff" font-weight="900">MEGA</text>'
            + ''.join(f'<rect x="{x-40+(k%3)*16}" y="{y-70+(k//3)*16}" width="12" height="12" fill="#9ab8d0"/>' for k in range(9))
            + f'<rect x="{x+14}" y="{y-34}" width="32" height="34" fill="#f6efe2"/><path d="M{x+12} {y-34}h36l-3 7h-30z" fill="#2e8a6a"/><text x="{x+30}" y="{y-12}" font-size="5" text-anchor="middle" fill="#5a3a12" font-weight="700">ร้านเล็ก</text>')
def ideabulb(x, y=116, t='สิ่งประดิษฐ์'):
    return f'<circle cx="{x}" cy="{y-24}" r="14" fill="#ffd84a" stroke="#e0a020" stroke-width="2"/><rect x="{x-6}" y="{y-11}" width="12" height="8" rx="1" fill="#9aa0aa"/><path d="M{x-5} {y-24}q5-8 10 0" stroke="#e0a020" fill="none" stroke-width="1.6"/><path d="M{x-20} {y-40}l-6-6M{x+20} {y-40}l6-6M{x} {y-44}v-8" stroke="#e0a020" stroke-width="2" stroke-linecap="round"/>'
RECIPES[:0] = [
 ('life-insurer-collapse-fund-pays', 'b35revoke', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + doc2(232, 84, 'กรมธรรม์', '#2e8a6a') + shield(258, 104, '#2e8a6a'), 240, 1.1) + sign2(124, 'บริษัทประกันล้ม', 'กองทุนคุ้มครอง', '#2e8a6a')),
 ('life-insurer-collapse-fund-pays', 'b35money', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + reservejar(118, 120), 124, 1.15) + sign2(226, 'กองทุน', 'กู้มาจ่ายแทนได้', '#3d7ea6')),
 ('life-insurer-collapse-fund-pays', 'b35scam', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 120, 'โอนค่าเร่งจ่าย!'), 124, 1.15) + sign2(226, 'ขอค่าเร่งจ่าย', '= สัญญาณหลอก', '#c0392b')),
 ('partner-join-leave-debts', 'pjleave', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + receiptlong(122, 116) + label(154, 104, 'หนี้เก่า', bg='#c0392b', fg='#fff', fs=6), 132, 1.15) + sign2(226, 'ออกจากหุ้นแล้ว', 'หนี้เก่ายังตาม', '#c0392b')),
 ('partner-join-leave-debts', 'pjjoin', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + handshake2(230, 116) + receiptlong(258, 116), 240, 1.1) + sign2(124, 'เข้าหุ้นใหม่', 'รับหนี้เก่าด้วย', '#e07f1f')),
 ('partner-join-leave-debts', 'pjname', (-20, 380), lambda: BG('outdoor', 'L') + big(shopsign2(112, 146, 'ห้างสมชาย'), 112, 0.95) + sign2(226, 'ให้ใช้ชื่อตัวเอง', 'รับผิดเสมือนหุ้นส่วน', '#7a5ab0')),
 ('coop-sme-monopoly-state-support', 'b34mono', (-20, 380), lambda: BG('outdoor', 'R') + big(bigshop_small(244), 244, 0.85) + sign2(124, 'ผูกขาดไม่เป็นธรรม', 'รัฐพึงขจัด', '#c0392b')),
 ('coop-sme-monopoly-state-support', 'b34compete', (-20, 380), lambda: BG('gov', 'L') + big(bigstop(124, 146, 'ห้ามแข่ง'), 124, 0.95) + sign2(226, 'รัฐ', 'ห้ามทำกิจการแข่งเอกชน', '#e07f1f')),
 ('coop-sme-monopoly-state-support', 'b34support', (-20, 380), lambda: BG('outdoor', 'L') + big(threeshops(148), 148, 0.8) + sign2(226, 'สหกรณ์ / SME', 'รัฐพึงส่งเสริม', '#2e8a6a')),
 ('elderly-poor-mother-state-help-health', 'b32health', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + firstaid(240, 116), 240, 1.15) + sign2(124, 'ผู้ยากไร้', 'รักษาฟรีตามกฎหมาย', '#2e8a6a')),
 ('elderly-poor-mother-state-help-health', 'b32mother', (-20, 380), lambda: BG('home', 'L') + big(teaktable(122, 146, 60) + babybottle(112, 122) + shield(136, 112, '#e85a8a'), 122, 1.0) + sign2(226, 'แม่ก่อนและหลังคลอด', 'ได้รับความคุ้มครอง', '#e85a8a')),
 ('elderly-poor-mother-state-help-health', 'b32elder', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + moneybag(124, 120, '60+'), 124, 1.15) + sign2(226, 'อายุ 60+ รายได้ไม่พอ', 'รัฐช่วยเหลือ', '#3d7ea6')),
 ('rice-rent-crop-lien-improve', 'b33lien', (-20, 380), lambda: BG('home', 'R') + big(ricesacks(240), 240, 1.15) + sign2(124, 'สิทธิในข้าว', 'เท่าค่าเช่าที่ค้าง', '#e07f1f')),
 ('rice-rent-crop-lien-improve', 'b33improve', (-20, 380), lambda: BG('gov', 'L') + big(roundtable2(118) + nameplate(118, 116, 'คชก.ตำบล'), 122, 1.1) + sign2(226, 'จะขึ้นค่าเช่านา', 'คชก.ตำบลชี้ขาด', '#3d7ea6')),
 ('rice-rent-crop-lien-improve', 'b33crop', (-20, 380), lambda: BG('home', 'L') + big(ricefield2(124), 124, 1.3) + sign2(226, 'อยากเปลี่ยนพืช', 'ร้อง คชก.ตำบล', '#2e8a6a')),
 ('company-meeting-challenge', 'cmnotice', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + openedenv(122, 116) + label(154, 104, 'ไม่มีแจ้ง', bg='#c0392b', fg='#fff', fs=5.6), 132, 1.15) + sign2(226, 'ไม่มีใครบอก', 'ว่ามีประชุม', '#c0392b')),
 ('company-meeting-challenge', 'cmrevoke', (-20, 380), lambda: BG('court', 'R') + big(daydial(240, '1', 'เดือน', 146, '#e07f1f'), 240, 1.05) + sign2(124, 'ขอเพิกถอนมติ', 'ภายใน 1 เดือน', '#e07f1f')),
 ('company-meeting-challenge', 'cmcall', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(132, 146, 66) + sharecerts(122, 116) + label(156, 104, '⅕', bg='#7a5ab0', fg='#fff', fs=8), 132, 1.15) + sign2(226, 'ถือหุ้นรวม ⅕', 'เรียกประชุมเองได้', '#7a5ab0')),
 ('patent-first-to-file', 'pfrace', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + ideabulb(132, 116), 132, 1.15) + sign2(226, 'คู่แข่งยื่นก่อน', 'สองสัปดาห์', '#c0392b')),
 ('patent-first-to-file', 'pfcoinventor', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + doc2(232, 84, 'คำขอสิทธิบัตร', '#2e8a6a') + stamp(258, 116, '#2e8a6a'), 240, 1.05) + sign2(124, 'ผู้ร่วมคิดไม่เซ็น', 'ยื่นในนามเราได้', '#2e8a6a')),
 ('patent-first-to-file', 'pfwho', (-20, 380), lambda: BG('gov', 'L') + big(checkboard(126, 146, 'คุณสมบัติผู้ยื่น'), 126, 1.05) + sign2(226, 'ยื่นได้', 'ถ้ามีคุณสมบัติตาม กม.', '#3d7ea6')),
]

# ชุด v90 (เรื่อง 163–166)
def vatbadge(x, y=116, t='VAT 0'):
    return f'<circle cx="{x}" cy="{y-18}" r="16" fill="#2e8a6a"/><circle cx="{x}" cy="{y-18}" r="12" fill="none" stroke="#fff" stroke-width="1.2" stroke-dasharray="2 2"/><text x="{x}" y="{y-15}" font-size="7" text-anchor="middle" fill="#fff" font-weight="900">{t}</text>'
def vegbasket(x, y=116):
    return f'<path d="M{x-16} {y-14}h32l-4 14h-24z" fill="#c8a070"/><path d="M{x-16} {y-14}q16-8 32 0" stroke="#8a5a32" fill="none" stroke-width="2"/>' + ''.join(f'<circle cx="{x-10+i*7}" cy="{y-18}" r="4" fill="{("#5aa06a", "#e85a3a", "#f29a2a", "#7ab86a")[i]}"/>' for i in range(4))
RECIPES[:0] = [
 ('vat-exempt-school-hospital-rent', 'b28rate', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(240, 146, 62) + doc2(232, 84, 'พระราชกฤษฎีกา', '#3d7ea6') + vatbadge(260, 116, '7%'), 240, 1.05) + sign2(124, 'อัตรา VAT', 'ลดได้ด้วยพระราชกฤษฎีกา', '#3d7ea6')),
 ('vat-exempt-school-hospital-rent', 'b28school', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + firstaid(112, 120) + vatbadge(140, 120, 'ยกเว้น'), 124, 1.1) + sign2(226, 'การศึกษา / รักษาพยาบาล', 'ยกเว้น VAT', '#2e8a6a')),
 ('vat-exempt-school-hospital-rent', 'b28rent', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + vegbasket(112, 120) + keyonring(140, 120), 124, 1.15) + sign2(226, 'ค่าเช่าบ้าน ผักสด', 'ยกเว้น VAT', '#2e8a6a')),
 ('bankruptcy-payback-clawback', 'pcwindow', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + moneybag(132, 116, 'ได้คืน'), 132, 1.15) + sign2(226, 'ได้เงินคืนแล้ว', 'แต่เขาล้มละลาย', '#e07f1f')),
 ('bankruptcy-payback-clawback', 'pcfraud', (-20, 380), lambda: BG('court', 'R') + big(daydial(240, '10', 'ปี', 146, '#c0392b'), 240, 1.05) + sign2(124, 'ถ้าฉ้อฉล', 'ย้อนได้ถึง 10 ปี', '#c0392b')),
 ('bankruptcy-payback-clawback', 'pcdefend', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + receiptlong(122, 116) + shield(158, 104, '#2e8a6a'), 132, 1.1) + sign2(226, 'สุจริต มีค่าตอบแทน', 'ได้รับคุ้มครอง', '#2e8a6a')),
 ('company-rehab-small-creditor-rights', 'b30what', (-20, 380), lambda: BG('court', 'R') + big(teaktable(240, 146, 62) + gavel(228, 116) + doc2(258, 84, 'แผน', '#2e8a6a'), 240, 1.05) + sign2(124, 'ฟื้นฟูกิจการ', 'ศาลสั่ง + มีแผน', '#3d7ea6')),
 ('company-rehab-small-creditor-rights', 'b30who', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + doc2(124, 90, 'ขอรับชำระหนี้', '#e07f1f'), 124, 1.1) + sign2(226, 'เจ้าหนี้รายเล็ก', 'ยื่นขอรับชำระได้', '#e07f1f')),
 ('company-rehab-small-creditor-rights', 'b30equal', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + balance2(124, 120), 124, 1.15) + sign2(226, 'เจ้าหนี้กลุ่มเดียวกัน', 'ได้เท่าเทียม', '#2e8a6a')),
 ('bank-under-control-deposit-interest', 'b31notice', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + newspaper(240, 116, 'ธปท. สั่งควบคุม'), 240, 1.1) + sign2(124, 'คำสั่งควบคุมธนาคาร', 'ต้องประกาศ', '#3d7ea6')),
 ('bank-under-control-deposit-interest', 'b31rate', (-20, 380), lambda: BG('office', 'L') + big(daydial(124, '7', 'วัน', 146, '#e07f1f'), 124, 1.1) + sign2(226, 'จะลดดอกเบี้ยฝาก', 'ประกาศก่อน 7 วัน', '#e07f1f')),
 ('bank-under-control-deposit-interest', 'b31cd', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + bankbook(124, 116), 124, 1.15) + sign2(226, 'บัตรเงินฝาก', 'ต้องมีรายการครบ', '#2e8a6a')),
 ('bank-fees-interest-bot-rules', 'b29tie', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(240, 146, 62) + doc2(232, 84, 'ประกาศ ธปท.', '#2e4a7a') + shield(258, 104, '#2e8a6a'), 240, 1.05) + sign2(124, 'ธปท.', 'ออกกติกาคุ้มครอง', '#3d7ea6')),
 ('bank-fees-interest-bot-rules', 'b29fee', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + feetable(132, 116), 132, 1.15) + sign2(226, 'ค่าบริการธนาคาร', 'ธปท. กำหนดได้', '#3d7ea6')),
 ('bank-fees-interest-bot-rules', 'b29fine', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + moneybag(122, 116, '5 แสน') + label(156, 104, '+ รายวัน', bg='#c0392b', fg='#fff', fs=5.6), 132, 1.1) + sign2(226, 'ธนาคารฝ่าฝืน', 'ปรับ ≤ 5 แสน + รายวัน', '#c0392b')),
 ('bankruptcy-secured-creditor', 'sccheck', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'จำนอง', '#3d7ea6') + label(156, 104, 'ยื่นไหม?', bg='#e07f1f', fg='#fff', fs=5.6), 132, 1.1) + sign2(226, 'มีจำนองอยู่', 'ไม่ยื่นก็บังคับได้', '#3d7ea6')),
 ('bankruptcy-secured-creditor', 'scshort', (-20, 380), lambda: BG('court', 'R') + big(teaktable(240, 146, 62) + fourcards(240, 116), 240, 1.1) + sign2(124, 'ขอส่วนที่ขาด', 'เลือก 1 ใน 4 ทาง', '#7a5ab0')),
 ('bankruptcy-secured-creditor', 'scvalue', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(132, 146, 66) + calc(120, 104) + label(156, 104, 'ตีราคา', bg='#e07f1f', fg='#fff', fs=6), 132, 1.15) + sign2(226, 'ตีราคาหลักประกันเอง', 'อาจถูกไถ่ตามราคา', '#e07f1f')),
 ('bankruptcy-trustee-demand', 'tdletter', (-20, 380), lambda: BG('home', 'L') + big(teaktable(132, 146, 66) + openedenv(122, 116) + label(154, 104, '14 วัน', bg='#c0392b', fg='#fff', fs=6), 132, 1.15) + sign2(226, 'ไม่ตอบใน 14 วัน', '= ถือว่าเป็นหนี้', '#c0392b')),
 ('bankruptcy-trustee-demand', 'tdsetoff', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 62) + swaparrows(240, 116), 240, 1.25) + sign2(124, 'เขาค้างร้านด้วย', 'หักกลบได้', '#2e8a6a')),
 ('bankruptcy-trustee-demand', 'tdcourtrain', (-20, 380), lambda: BG('court', 'L') + big(daydial(124, '14', 'วัน', 146, '#e07f1f'), 124, 1.1) + sign2(226, 'คัดค้านต่อศาล', 'ภายใน 14 วัน', '#e07f1f')),
]

# ชุด v91 (เรื่อง 160–163)
def lotteryticket(x, y=116):
    return f'<g filter="{SH}"><rect x="{x-24}" y="{y-20}" width="48" height="20" rx="2" fill="#fff6e6"/></g><rect x="{x-24}" y="{y-20}" width="48" height="6" rx="2" fill="#c0392b"/><text x="{x}" y="{y-5}" font-size="8" text-anchor="middle" fill="#2e4a7a" font-weight="900" font-family="monospace">123456</text><circle cx="{x+20}" cy="{y-24}" r="7" fill="#e0b84a"/><text x="{x+20}" y="{y-21}" font-size="7" text-anchor="middle" fill="#7a5a12" font-weight="900">฿</text>'
def taxform(x, y=116, t='ภ.ง.ด.91'):
    return doc2(x, y - 36, t, '#3d7ea6') + f'<rect x="{x+4}" y="{y-14}" width="22" height="10" rx="2" fill="#2e8a6a"/><text x="{x+15}" y="{y-7}" font-size="4.6" text-anchor="middle" fill="#fff" font-weight="700">หักได้</text>'
RECIPES[:0] = [
 ('no-double-lawsuit', 'ndpending', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + mergefiles(132, 116, True), 132, 1.2) + sign2(226, 'คดีเดิมยังค้าง', 'ฟ้องซ้อนไม่ได้', '#c0392b')),
 ('no-double-lawsuit', 'ndfinal', (-20, 380), lambda: BG('office', 'R') + big(bigstop(244, 146, 'ห้ามรื้อ'), 244, 0.9) + sign2(124, 'คดีถึงที่สุดแล้ว', 'ห้ามรื้อฟ้อง', '#c0392b')),
 ('no-double-lawsuit', 'ndbind', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + doc2(122, 80, 'คำพิพากษา', '#3d7ea6') + handshake2(160, 116), 132, 1.05) + sign2(226, 'คำพิพากษาผูกพัน', 'เฉพาะคู่ความ', '#3d7ea6')),
 ('call-supplier-into-case', 'cslawsuit', (-20, 380), lambda: BG('office', 'L') + big(conveyor(126), 126, 1.15) + sign2(226, 'ของเสียจากโรงงาน', 'เรียกซัพเข้าคดีได้', '#e07f1f')),
 ('call-supplier-into-case', 'csfile', (-20, 380), lambda: BG('court', 'R') + big(teaktable(240, 146, 62) + twoforms(240, 116), 240, 1.1) + sign2(124, 'ยื่นคำร้อง', 'พร้อมคำให้การ', '#3d7ea6')),
 ('call-supplier-into-case', 'csbound', (-20, 380), lambda: BG('office', 'L') + big(teaktable(132, 146, 66) + gavel(122, 116) + nameplate(158, 116, 'ซัพพลายเออร์'), 132, 1.1) + sign2(226, 'คำพิพากษา', 'ผูกพันซัพด้วย', '#2e8a6a')),
 ('gift-inheritance-lottery-tax-exempt', 'b27family', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + moneybag(230, 120, 'จากพ่อแม่') + label(258, 104, '≤20 ล.', bg='#2e8a6a', fg='#fff', fs=5.6), 240, 1.05) + sign2(124, 'เงินจากพ่อแม่', '≤ 20 ล้าน ยกเว้น', '#2e8a6a')),
 ('gift-inheritance-lottery-tax-exempt', 'b27inherit', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + doc2(118, 90, 'มรดก', '#7a5ab0') + vatbadge(142, 120, 'ยกเว้น'), 124, 1.05) + sign2(226, 'รับมรดก', 'ยกเว้นภาษีเงินได้', '#7a5ab0')),
 ('gift-inheritance-lottery-tax-exempt', 'b27lottery', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + lotteryticket(124, 120), 124, 1.2) + sign2(226, 'ถูกหวยรัฐบาล', 'ยกเว้นภาษี', '#e07f1f')),
 ('first-income-tax-deduct-allowance', 'b26expense', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + taxform(240, 120), 240, 1.1) + sign2(124, 'หักค่าใช้จ่ายเหมา', '50% ไม่เกิน 1 แสน', '#3d7ea6')),
 ('first-income-tax-deduct-allowance', 'b26allow', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + calc(114, 108) + label(140, 104, '60,000', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'ลดหย่อนส่วนตัว', '60,000 บาท', '#2e8a6a')),
 ('first-income-tax-deduct-allowance', 'b26rate', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + bankbook(116, 116) + label(142, 104, '15%', bg='#e07f1f', fg='#fff', fs=7), 124, 1.15) + sign2(226, 'ดอกเบี้ยเงินฝาก', 'เลือกเสีย 15% แยกได้', '#e07f1f')),
 ('court-summons-delivery', 'sdstaff', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + govenvelope(122, 116) + signtablet(160, 116), 132, 1.05) + sign2(226, 'พนักงานเซ็นรับหมาย', 'นับว่าได้รับแล้ว', '#e07f1f')),
 ('court-summons-delivery', 'sdpost', (-20, 380), lambda: BG('outdoor', 'R') + big(notice_door(240), 240, 1.0) + sign2(124, 'ปิดหมายไว้', 'มีผลเมื่อพ้น 15 วัน', '#c0392b')),
 ('court-summons-delivery', 'sdplaintiff', (-20, 380), lambda: BG('court', 'L') + big(daydial(124, '7', 'วัน', 146, '#3d7ea6'), 124, 1.1) + sign2(226, 'ฟ้องแล้ว', 'ขอส่งหมายใน 7 วัน', '#3d7ea6')),
 ('grandchild-inherit-funeral-insurance', 'b25rep', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + familytree(240, 86), 240, 1.0) + sign2(124, 'พ่อตายก่อนปู่', 'หลานรับแทนที่ได้', '#3d7ea6')),
 ('grandchild-inherit-funeral-insurance', 'b25funeral', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + candles(118, 120) + tombstone_frame(138, 120), 124, 1.15) + sign2(226, 'ได้มรดกมากสุด', 'จัดงานศพ', '#5a5f6a')),
 ('grandchild-inherit-funeral-insurance', 'b25insure', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + doc2(118, 90, 'ผู้รับประโยชน์', '#2e8a6a') + shield(142, 108, '#2e8a6a'), 124, 1.05) + sign2(226, 'ผู้รับประโยชน์', 'ได้เงินประกันทั้งหมด', '#2e8a6a')),
 ('court-fee-exemption', 'fwneed', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + piggy(132, 116, '#c8ccd2'), 132, 1.25) + sign2(226, 'เงินไม่พอ', 'วางค่าธรรมเนียมศาล', '#e07f1f')),
 ('court-fee-exemption', 'fwfile', (-20, 380), lambda: BG('court', 'R') + big(teaktable(240, 146, 62) + doc2(232, 84, 'หลักฐานฐานะ', '#3d7ea6') + receiptlong(258, 116), 240, 1.05) + sign2(124, 'ยื่นพร้อมคำฟ้อง', 'แนบหลักฐานฐานะ', '#3d7ea6')),
 ('court-fee-exemption', 'fwdecide', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + gavel(122, 116) + piechart(146, 82, 30, 26), 132, 1.05) + sign2(226, 'ศาลยกเว้น', 'ทั้งหมดหรือบางส่วน', '#2e8a6a')),
]

# ชุด v92 (เรื่อง 157–159)
def consignshelf(x, y=146):
    return groceryshelf(x, y) + f'<rect x="{x-30}" y="{y-96}" width="60" height="12" rx="2" fill="#2e8a6a"/><text x="{x}" y="{y-87}" font-size="6" text-anchor="middle" fill="#fff" font-weight="700">ของฝากขาย</text>'
RECIPES[:0] = [
 ('estate-debt-creditor-heirs-pay', 'b24claim', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + bigregister(230, 120) + receiptlong(258, 120), 240, 1.05) + sign2(124, 'ทายาท', 'ต้องบอกทรัพย์ + หนี้', '#3d7ea6')),
 ('estate-debt-creditor-heirs-pay', 'b24order', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + coinstacks(114, 120) + label(140, 104, '≤ ที่ได้', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'หลังแบ่งมรดก', 'จ่ายไม่เกินที่ได้รับ', '#2e8a6a')),
 ('estate-debt-creditor-heirs-pay', 'b24sell', (-20, 380), lambda: BG('outdoor', 'L') + big(usedcar(108, 146, '#5a8ac8') + label(108, 92, '1', bg='#e07f1f', fg='#fff', fs=8), 108, 0.9) + sign2(226, 'ขายใช้หนี้', 'รถก่อน บ้านทีหลัง', '#e07f1f')),
 ('will-change-sold-asset-heir-died', 'b23revoke', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + doc2(228, 86, 'ฉบับ 1', '#7a5ab0') + doc2(254, 86, 'ฉบับ 2', '#7a5ab0'), 240, 1.0) + sign2(124, 'มี 2 ฉบับ', 'ต้องเพิกถอนทั้งคู่', '#7a5ab0')),
 ('will-change-sold-asset-heir-died', 'b23sold', (-20, 380), lambda: BG('outdoor', 'L') + big(auctionsign(124), 124, 1.05) + sign2(226, 'ขายทรัพย์นั้นไปแล้ว', 'ข้อนั้นถูกถอน', '#e07f1f')),
 ('will-change-sold-asset-heir-died', 'b23lapse', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + tombstone_frame(116, 120) + doc2(140, 90, 'ตกไป', '#5a5f6a'), 124, 1.05) + sign2(226, 'ผู้รับตายก่อน', 'ข้อนั้นตกไป', '#5a5f6a')),
 ('shop-appeal-stay', 'asdeadline', (-20, 380), lambda: BG('court', 'L') + big(daydial(124, '1', 'เดือน', 146, '#3d7ea6'), 124, 1.1) + sign2(226, 'อ่านคำพิพากษาแล้ว', 'อุทธรณ์ใน 1 เดือน', '#3d7ea6')),
 ('shop-appeal-stay', 'asstay', (-20, 380), lambda: BG('court', 'R') + big(bigstop(244, 146, 'ทุเลา'), 244, 0.9) + sign2(124, 'ยื่นคำขอ', 'ทุเลาการบังคับคดี', '#e07f1f')),
 ('shop-appeal-stay', 'ascondition', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + lockedfile(132, 116), 132, 1.2) + sign2(226, 'ได้ทุเลาแล้ว', 'ห้ามยักย้ายทรัพย์', '#c0392b')),
 ('small-claims-shop', 'scwhat', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(132, 146, 66) + receiptlong(122, 116) + label(154, 104, '32,000', bg='#e07f1f', fg='#fff', fs=6), 132, 1.15) + sign2(226, 'ค้างไม่ถึง 4 หมื่น', 'เป็นคดีมโนสาเร่', '#e07f1f')),
 ('small-claims-shop', 'scoral', (-20, 380), lambda: BG('court', 'R') + big(podiummic(234), 240, 1.0) + sign2(124, 'ฟ้องด้วยวาจา', 'ได้', '#2e8a6a')),
 ('small-claims-shop', 'scday', (-20, 380), lambda: BG('court', 'L') + big(daydial(124, '1', 'นัด', 146, '#2e8a6a'), 124, 1.1) + sign2(226, 'จบได้', 'ในวันนัดเดียว', '#2e8a6a')),
 ('seized-goods-not-debtors', 'sgseize', (-20, 380), lambda: BG('shop', 'L') + big(consignshelf(126), 126, 0.95) + sign2(226, 'ของฝากขาย', 'ไม่ใช่ของลูกหนี้', '#2e8a6a')),
 ('seized-goods-not-debtors', 'sgdeadline', (-20, 380), lambda: BG('court', 'R') + big(daydial(240, '60', 'วัน', 146, '#c0392b'), 240, 1.05) + sign2(124, 'ร้องขัดทรัพย์', 'ภายใน 60 วัน', '#c0392b')),
 ('seized-goods-not-debtors', 'sggarnish', (-20, 380), lambda: BG('office', 'L') + big(daydial(124, '15', 'วัน', 146, '#e07f1f'), 124, 1.1) + sign2(226, 'ถูกอายัดผิดคน', 'คัดค้านใน 15 วัน', '#e07f1f')),
 ('renounce-inheritance-creditors', 'b22creditor', (-20, 380), lambda: BG('court', 'R') + big(teaktable(240, 146, 60) + gavel(230, 120) + torndoc(258, 120), 240, 1.1) + sign2(124, 'สละหนีเจ้าหนี้', 'เจ้าหนี้เพิกถอนได้', '#c0392b')),
 ('renounce-inheritance-creditors', 'b22partial', (-20, 380), lambda: BG('gov', 'L') + big(bigstop(124, 146, 'ถอนไม่ได้'), 124, 0.95) + sign2(226, 'สละบางส่วนไม่ได้', 'และถอนคืนไม่ได้', '#e07f1f')),
 ('renounce-inheritance-creditors', 'b22minor', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + doc2(124, 90, 'ขายสิทธิมรดก', '#c0392b') + label(124, 76, 'ห้าม', bg='#c0392b', fg='#fff', fs=7), 124, 1.05) + sign2(226, 'ขายสิทธิมรดกล่วงหน้า', 'ทำไม่ได้', '#c0392b')),
]

RECIPES[:0] = [
 ('shop-counterclaim-settle', 'ccanswer', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + swaparrows(132, 116), 132, 1.25) + sign2(226, 'เขาก็ค้างร้าน', 'ฟ้องแย้งได้เลย', '#2e8a6a')),
 ('shop-counterclaim-settle', 'ccamend', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 62) + doc2(232, 84, 'แก้คำให้การ', '#3d7ea6') + stamp(258, 116, '#3d7ea6'), 240, 1.05) + sign2(124, 'แก้คำให้การ', 'เพิ่มข้อต่อสู้ได้', '#3d7ea6')),
 ('shop-counterclaim-settle', 'ccsettle', (-20, 380), lambda: BG('court', 'L') + big(teaktable(132, 146, 66) + handshake2(122, 116) + gavel(160, 116), 132, 1.05) + sign2(226, 'ยอมความในศาล', 'อุทธรณ์ได้น้อยมาก', '#e07f1f')),
]

# ชุด v93 (เรื่อง 153–156)
def kidpay(x, y=116):
    return bankbook(x-30, y-32) + label(x-17, y-38, 'ชื่อลูก', bg='#2e8a6a', fg='#fff', fs=5) + coins(x+8, y) + f'<path d="M{x-2} {y-18}h8m-3-3l3 3l-3 3" stroke="#e07f1f" stroke-width="2" fill="none" stroke-linecap="round"/>'
def punchpost(x, y=146):
    return f'<rect x="{x-3}" y="{y-60}" width="6" height="60" fill="#8a8f9a"/><rect x="{x-14}" y="{y-2}" width="28" height="4" rx="2" fill="#5a5f6a"/>' + timeclock(x-13, y-96) + label(x, y-104, 'งดบำนาญ', bg='#e07f1f', fg='#fff', fs=5.4)
RECIPES[:0] = [
 ('parents-send-child-work-take-wages', 'w55work', (-20, 380), lambda: BG('shop', 'L') + big(kidapron(132), 132, 1.0) + sign2(226, 'ให้ลูกทำงาน', 'ต้องพอดีกับวัย', '#2e8a6a')),
 ('parents-send-child-work-take-wages', 'w55wages', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + piggy(230, 118) + coinstacks(258, 118), 240, 1.1) + sign2(124, 'เงินลูกที่เหลือ', 'ต้องเก็บไว้ให้ลูก', '#3d7ea6')),
 ('parents-send-child-work-take-wages', 'w55account', (-20, 380), lambda: BG('office', 'L') + big(teaktable(196, 146, 60) + kidpay(200, 118), 196, 1.1) + sign2(286, 'ค่าจ้างเด็ก', 'ต้องจ่ายให้เด็กเอง', '#e07f1f')),
 ('garnish-objection-creditor-average', 'b21object', (-20, 380), lambda: BG('gov', 'R') + big(frozenacct(242), 242, 0.95) + sign2(124, 'ถูกอายัดผิด', 'คัดค้านใน 15 วัน', '#e07f1f')),
 ('garnish-objection-creditor-average', 'b21average', (-20, 380), lambda: BG('court', 'L') + big(creditorq(124), 124, 0.9) + sign2(226, 'ยึดซ้ำไม่ได้', 'ขอเฉลี่ยแทน', '#3d7ea6')),
 ('garnish-objection-creditor-average', 'b21fresh', (-20, 380), lambda: BG('outdoor', 'L') + big(vegcrates(124) + label(124, 80, 'ขายด่วน', bg='#2e8a6a', fg='#fff', fs=6.5), 124, 1.0) + sign2(226, 'ของเสียง่าย', 'ขายได้ทันที', '#2e8a6a')),
 ('bankruptcy-claim-secured-setoff-debtors', 'b20secured', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + pinkbook(232, 118) + label(258, 96, 'จำนอง', bg='#c0392b', fg='#fff', fs=6), 240, 1.1) + sign2(124, 'ไม่แจ้งหลักประกัน', 'เสียหลักประกัน', '#c0392b')),
 ('bankruptcy-claim-secured-setoff-debtors', 'b20setoff', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + coinstacks(110, 118) + govenvelope(142, 118), 124, 1.15) + sign2(226, 'ติดเงินลูกหนี้', 'จ่ายเจ้าพนักงาน', '#3d7ea6')),
 ('bankruptcy-claim-secured-setoff-debtors', 'b20pending', (-20, 380), lambda: BG('court', 'L') + big(teaktable(124, 146, 60) + hourglass(124, 118), 124, 1.15) + sign2(226, 'คดียังค้าง', 'นับจากวันคดีจบ', '#7a5ab0')),
 ('seize-before-judgment', 'fzask', (-20, 380), lambda: BG('condo', 'L') + big(usedcar(112, 146, '#c0392b') + label(112, 88, 'ประกาศขาย', bg='#e07f1f', fg='#fff', fs=6), 112, 0.9) + sign2(226, 'เขาประกาศขายรถ', 'ยึดก่อนได้ไหม?', '#e07f1f')),
 ('seize-before-judgment', 'fzurgent', (-20, 380), lambda: BG('court', 'R') + big(siren(242), 242, 1.0) + sign2(124, 'มีเหตุฉุกเฉิน', 'ขอพิจารณาด่วน', '#c0392b')),
 ('seize-before-judgment', 'fzrisk', (-20, 380), lambda: BG('court', 'L') + big(teaktable(124, 146, 60) + balance2(124, 118), 124, 1.15) + sign2(226, 'ขอยึดโดยประมาท', 'อาจต้องชดใช้', '#c0392b')),
 ('work-family-business-unpaid-sue-parents', 'w54aunt', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(128, 146, 62) + wagelist(128, 118), 128, 1.15) + sign2(226, 'ทำงานให้นานปี', 'ถือว่าจะให้ค่าจ้าง', '#2e8a6a')),
 ('work-family-business-unpaid-sue-parents', 'w54sibling', (-20, 380), lambda: BG('home', 'L') + big(teaktable(192, 146, 56) + magnifier2(192, 118, 'พิสูจน์'), 192, 1.05) + sign2(282, 'ช่วยกันในบ้าน', 'ต้องพิสูจน์ว่าจ้าง', '#7a5ab0')),
 ('domestic-worker-fired-notice-wage', 'w52claim', (-20, 380), lambda: BG('home', 'L') + big(daydial(192, '2', 'ปี', 146, '#3d7ea6'), 192, 1.0) + sign2(282, 'งานแม่บ้าน', 'ทวงได้ใน 2 ปี', '#3d7ea6')),
 ('ss-pensioner-dies-heirs-lump-sum', 'w53father', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + photoframe_bw(110, 84) + sso_card(142, 118), 124, 1.1) + sign2(226, 'ตายใน 5 ปี', 'ทายาทได้บำเหน็จ', '#3d7ea6')),
 ('ss-pensioner-dies-heirs-lump-sum', 'w53backwork', (-20, 380), lambda: BG('office', 'R') + big(punchpost(242), 242, 1.05) + sign2(124, 'กลับไปทำงาน', 'บำนาญถูกงด', '#e07f1f')),
 ('ss-pensioner-dies-heirs-lump-sum', 'w53disabled', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 62) + doc2(110, 86, 'ทุพพลภาพ', '#7a5ab0') + doc2(140, 86, 'ชราภาพ', '#2e8a6a'), 124, 1.05) + sign2(226, 'ได้สองสิทธิ', 'รับบำเหน็จแทน', '#2e8a6a')),
 ('shop-default-retrial', 'drsummons', (-20, 380), lambda: BG('shop', 'L') + big(mailbox(124, 146, '#c0392b') + label(124, 70, 'หมายศาล', bg='#c0392b', fg='#fff', fs=6), 124, 1.05) + sign2(226, 'หมายศาลมา', 'ตอบใน 15 วัน', '#c0392b')),
 ('shop-default-retrial', 'drretrial', (-20, 380), lambda: BG('court', 'R') + big(daydial(240, '15', 'วัน', 146, '#e07f1f'), 240, 1.05) + sign2(124, 'ขอพิจารณาใหม่', 'ภายใน 15 วัน', '#e07f1f')),
 ('shop-default-retrial', 'drrelief', (-20, 380), lambda: BG('court', 'L') + big(bigstop(124, 146, 'งดบังคับ'), 124, 0.95) + sign2(226, 'ศาลสั่ง', 'งดบังคับคดีไว้ก่อน', '#2e8a6a')),
]

# ชุด v94 (เรื่อง 152–154)
def openlock(x, y=146, t='3 ปี'):
    return (shadow(x, y, 22, .14) + f'<rect x="{x-3}" y="{y-40}" width="6" height="40" fill="#8a8f9a"/><rect x="{x-16}" y="{y-3}" width="32" height="3" rx="1.5" fill="#5a5f6a"/>'
            f'<path d="M{x-10} {y-62}v-12q0-12 12-12t12 12v4" stroke="#8a94a0" stroke-width="5" fill="none" stroke-linecap="round"/>'
            f'<g filter="{SH}"><rect x="{x-18}" y="{y-64}" width="36" height="28" rx="4" fill="#e8b83a"/></g><circle cx="{x}" cy="{y-53}" r="3.4" fill="#5a3a12"/><rect x="{x-1.4}" y="{y-52}" width="2.8" height="8" fill="#5a3a12"/>'
            + label(x, y-24, t, bg='#2e8a6a', fg='#fff', fs=6.5))
def garagehold(x, y=146):
    return carlift(x, y) + usedcar(x, y-34, '#5a8ac8').replace('<ellipse', '<ellipse opacity="0"', 1) + label(x, y-92, 'ยึดไว้ก่อน', bg='#e07f1f', fg='#fff', fs=6)
def bigkey(x, y=116, t='คืนแล้ว'):
    return (f'<circle cx="{x-10}" cy="{y-14}" r="9" fill="none" stroke="#c8a040" stroke-width="4"/><path d="M{x-1} {y-14}h24v6m-6-6v5" stroke="#c8a040" stroke-width="4" fill="none" stroke-linecap="round"/>'
            + label(x+6, y-32, t, bg='#5a5f6a', fg='#fff', fs=6))
RECIPES[:0] = [
 ('bankrupt-auto-discharge-3-years-pause', 'b19auto', (-20, 380), lambda: BG('condo', 'R') + big(openlock(242), 242, 1.05) + sign2(124, 'บุคคลธรรมดา', 'ปลดเองเมื่อครบ 3 ปี', '#2e8a6a')),
 ('bankrupt-auto-discharge-3-years-pause', 'b19pause', (-20, 380), lambda: BG('gov', 'L') + big(clockwait(124, 146, 'หยุดนับ'), 124, 1.05) + sign2(226, 'ไม่ร่วมมือ', 'หยุดนับได้ ≤ 2 ปี', '#e07f1f')),
 ('bankrupt-auto-discharge-3-years-pause', 'b19salary', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(124, 146, 60) + wok(112, 118) + coinstacks(146, 118), 124, 1.15) + sign2(226, 'เงินเดือน', 'ต้องเหลือพอกินพอใช้', '#3d7ea6')),
 ('bankrupt-debtor-duties-travel-penalty', 'b18travel', (-20, 380), lambda: BG('outdoor', 'R') + big(suitcases(250) + label(236, 92, 'ขออนุญาต', bg='#7a5ab0', fg='#fff', fs=6), 242, 1.05) + sign2(124, 'ไปต่างประเทศ', 'ต้องขออนุญาตก่อน', '#7a5ab0')),
 ('bankrupt-debtor-duties-travel-penalty', 'b18report', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + doc2(116, 86, 'รายงานทรัพย์', '#3d7ea6') + stamp(146, 116, '#3d7ea6'), 124, 1.05) + sign2(226, 'ได้ทรัพย์ใหม่', 'ต้องรายงานเป็นหนังสือ', '#3d7ea6')),
 ('bankrupt-debtor-duties-travel-penalty', 'b18creditor', (-20, 380), lambda: BG('court', 'L') + big(batonpass(124), 124, 1.15) + sign2(226, 'โจทก์ไม่ช่วย', 'ตั้งเจ้าหนี้อื่นแทน', '#e07f1f')),
 ('debtor-composition-vote', 'cpoffer', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + piechart(96, 70) + label(144, 66, '30%', bg='#e07f1f', fg='#fff', fs=7), 124, 1.05) + sign2(226, 'ขอจ่าย 30%', 'มีใครค้ำบ้าง?', '#e07f1f')),
 ('debtor-composition-vote', 'cpvote', (-20, 380), lambda: BG('gov', 'R') + big(votebooth(232) + ballotbox(268, 146) + label(250, 52, '¾ ของยอดหนี้', bg='#3d7ea6', fg='#fff', fs=6), 246, 0.95) + sign2(124, 'ต้องได้เสียง', '3 ใน 4 ของยอดหนี้', '#3d7ea6')),
 ('debtor-composition-vote', 'cpdefault', (-20, 380), lambda: BG('court', 'L') + big(teaktable(124, 146, 60) + torndoc(110, 84) + gavel(146, 118), 124, 1.15) + sign2(226, 'ผิดนัดประนอมหนี้', 'ขอให้ล้มละลายได้', '#c0392b')),
 ('debt-time-limit-child-spouse-tax', 'b17spouse', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + rings(232, 118) + doc2(258, 88, 'ใบหย่า', '#7a5ab0'), 240, 1.15) + sign2(124, 'หนี้สามีภรรยา', 'ยืดถึง 1 ปีหลังหย่า', '#7a5ab0')),
 ('debt-time-limit-child-spouse-tax', 'b17minor', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(118, 146, 56) + babybottle(102, 118) + hourglass(126, 118), 112, 1.2) + sign2(226, 'ผู้เยาว์ไม่มีผู้แทน', 'ยืดถึง 1 ปีหลังมี', '#3d7ea6')),
 ('debt-time-limit-child-spouse-tax', 'b17tax', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + taxform(118, 118, 'ค่าภาษี') + label(146, 84, '10 ปี', bg='#c0392b', fg='#fff', fs=7), 124, 1.1) + sign2(226, 'ค่าภาษีอากร', 'อายุความ 10 ปี', '#c0392b')),
 ('retention-right-garage-hold', 'b17garage', (-20, 380), lambda: BG('warehouse', 'L') + big(garagehold(124), 124, 0.95) + sign2(226, 'ค้างค่าซ่อม', 'อู่ยึดรถไว้ได้', '#e07f1f')),
 ('retention-right-garage-hold', 'b17watch', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 60) + tomorrowcal(240, 118), 240, 1.15) + sign2(124, 'หนี้ยังไม่ถึงกำหนด', 'ยึดหน่วงไม่ได้', '#c0392b')),
 ('retention-right-garage-hold', 'b17rent', (-20, 380), lambda: BG('outdoor', 'L') + big(teaktable(194, 146, 58) + bigkey(190, 118), 194, 1.1) + sign2(284, 'คืนของไปแล้ว', 'สิทธิยึดหน่วงจบ', '#5a5f6a')),
 ('supplier-rehab-plan', 'rhstay', (-20, 380), lambda: BG('office', 'L') + big(shieldbox(118), 124, 1.05) + sign2(226, 'ฟ้องตอนนี้', 'ศาลให้งดไว้ก่อน', '#2e8a6a')),
 ('supplier-rehab-plan', 'rhclaim', (-20, 380), lambda: BG('kitchen', 'R') + big(daydial(240, '1', 'เดือน', 146, '#3d7ea6'), 240, 1.05) + sign2(124, 'ยื่นขอรับชำระหนี้', 'ภายใน 1 เดือน', '#3d7ea6')),
 ('supplier-rehab-plan', 'rhplan', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(124, 146, 60) + doc2(112, 86, 'สัญญาค้ำ', '#c0392b') + stamp(146, 116, '#c0392b'), 124, 1.05) + sign2(226, 'แผนผ่านแล้ว', 'คนค้ำยังต้องรับผิด', '#c0392b')),
 ('union-dismissal-complaint-lrc-reinstate', 'w51move', (-20, 380), lambda: BG('outdoor', 'L') + big(protestsign(124, 146, 'ร้อง ครส.') + label(124, 90, '60 วัน', bg='#c0392b', fg='#fff', fs=6.5), 124, 1.1) + sign2(226, 'ถูกเลิกจ้างเพราะสหภาพ', 'ร้องภายใน 60 วัน', '#c0392b')),
 ('union-dismissal-complaint-lrc-reinstate', 'w51back', (-20, 380), lambda: BG('warehouse', 'R') + big(teaktable(240, 146, 60) + hardhat(232, 118) + label(254, 96, 'กลับมาทำงาน', bg='#2e8a6a', fg='#fff', fs=5.6), 240, 1.15) + sign2(124, 'ครส. สั่ง', 'รับกลับเข้าทำงาน', '#2e8a6a')),
 ('union-dismissal-complaint-lrc-reinstate', 'w51criminal', (-20, 380), lambda: BG('court', 'L') + big(teaktable(194, 146, 58) + handcuffs(186, 118) + label(214, 92, '① ครส.', bg='#7a5ab0', fg='#fff', fs=6.5), 194, 1.1) + sign2(284, 'จะฟ้องอาญา', 'ต้องร้อง ครส. ก่อน', '#7a5ab0')),
]

# ชุด v95 (เรื่อง 149–151)
def scanbox(x, y=146):
    return copier2(x, y) + f'<rect x="{x-14}" y="{y-58}" width="28" height="14" rx="1" fill="#fffdf6" stroke="#d8dee4"/><path d="M{x-10} {y-53}h20M{x-10} {y-49}h14" stroke="#3d7ea6"/><path d="M{x-24} {y-41}h48" stroke="#7af0a0" stroke-width="2" opacity=".85"/>' + label(x, y-66, 'สแกน PDF', bg='#3d7ea6', fg='#fff', fs=5.6)
def emailphone(x, y=116):
    return bigphone2(x, y, 'แจ้งทางอีเมล') + f'<rect x="{x-9}" y="{y-26}" width="18" height="12" rx="1.5" fill="#fff" stroke="#2e8a6a"/><path d="M{x-9} {y-26}l9 7l9-7" stroke="#2e8a6a" fill="none" stroke-width="1.2"/>'
RECIPES[:0] = [
 ('e-scan-notice-records', 'snscan', (-20, 380), lambda: BG('office', 'L') + big(scanbox(124), 124, 1.15) + sign2(226, 'สแกนเก็บแทนกระดาษ', 'ต้องตามหลักเกณฑ์', '#3d7ea6')),
 ('e-scan-notice-records', 'snnotice', (-20, 380), lambda: BG('condo', 'R') + big(teaktable(240, 146, 60) + emailphone(240, 118), 240, 1.1) + sign2(124, 'บอกกล่าว', 'ทางอีเมลได้', '#2e8a6a')),
 ('e-scan-notice-records', 'sncert', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + certstamp(122, 118), 124, 1.1) + sign2(226, 'ใบรับรอง', 'ต้องตรวจสอบได้', '#7a5ab0')),
 ('fraud-transfer-revoke-deadline', 'b16buyer', (-20, 380), lambda: BG('outdoor', 'L') + big(bungalow(124) + shield(168, 108, '#2e8a6a') + label(124, 60, 'ซื้อสุจริต', bg='#2e8a6a', fg='#fff', fs=6), 128, 0.95) + sign2(226, 'คนซื้อต่อสุจริต', 'ไม่ถูกเพิกถอน', '#2e8a6a')),
 ('fraud-transfer-revoke-deadline', 'b16crowd', (-20, 380), lambda: BG('gov', 'R') + big(shopcrowd(244, 146, 4) + label(244, 70, 'ได้ทุกเจ้าหนี้', bg='#3d7ea6', fg='#fff', fs=6), 244, 0.95) + sign2(124, 'เพิกถอนแล้ว', 'ทรัพย์กลับมาให้ทุกคน', '#3d7ea6')),
 ('fraud-transfer-revoke-deadline', 'b16clock', (-20, 380), lambda: BG('home', 'L') + big(daydial(124, '1', 'ปี', 146, '#c0392b'), 124, 1.1) + sign2(226, 'รู้เรื่องแล้ว', 'ฟ้องภายใน 1 ปี', '#c0392b')),
 ('labour-court-missed-hearing-struck-off', 'w50missed', (-20, 380), lambda: BG('court', 'L') + big(emptychairs(96, 3) + label(124, 92, 'โจทก์ไม่มา', bg='#c0392b', fg='#fff', fs=6), 124, 1.05) + sign2(226, 'โจทก์ไม่มาศาล', 'คดีถูกจำหน่าย', '#c0392b')),
 ('labour-court-missed-hearing-struck-off', 'w50sick', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + medcert(232, 118) + label(258, 92, '7 วัน', bg='#2e8a6a', fg='#fff', fs=6.5), 240, 1.1) + sign2(124, 'แถลงเหตุใน 7 วัน', 'ขอพิจารณาใหม่', '#2e8a6a')),
 ('labour-court-missed-hearing-struck-off', 'w50default', (-20, 380), lambda: BG('court', 'L') + big(teaktable(194, 146, 58) + gavel(190, 118) + label(212, 92, 'ฝ่ายเดียว', bg='#e07f1f', fg='#fff', fs=6), 194, 1.1) + sign2(284, 'จำเลยไม่มา', 'ตัดสินฝ่ายเดียว', '#e07f1f')),
 ('consumer-contract-precheck', 'ccform', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + receiptprinter(118, 118) + magnifier2(146, 118, 'ครบไหม'), 124, 1.15) + sign2(226, 'ใบเสร็จร้านเรา', 'ข้อความครบไหม?', '#3d7ea6')),
 ('consumer-contract-precheck', 'ccask', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(240, 146, 60) + govenvelope(232, 118) + doc2(258, 86, 'ขอความเห็น', '#2e8a6a'), 240, 1.1) + sign2(124, 'ส่งแบบฟอร์มไป สคบ.', 'ขอความเห็นก่อนได้', '#2e8a6a')),
 ('consumer-contract-precheck', 'ccfine', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(124, 146, 60) + receiptlong(118, 118) + label(146, 84, 'เกินจริง', bg='#c0392b', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'ใบเสร็จเกินจำนวน', 'มีโทษ', '#c0392b')),
 ('creditor-sue-debtors-debtor', 'b15lazy', (-20, 380), lambda: BG('condo', 'L') + big(sofa2(124, 146, '#7ab8a0', 76) + label(124, 80, 'ลูกหนี้นิ่งเฉย', bg='#e07f1f', fg='#fff', fs=6), 124, 1.0) + sign2(226, 'ลูกหนี้ไม่ทวงเงิน', 'เจ้าหนี้ใช้สิทธิแทน', '#e07f1f')),
 ('creditor-sue-debtors-debtor', 'b15court', (-20, 380), lambda: BG('court', 'R') + big(witnessbench(242) + govenvelope(242, 100) + label(242, 64, 'หมายเรียก', bg='#3d7ea6', fg='#fff', fs=6), 242, 1.0) + sign2(124, 'ฟ้องแทน', 'ต้องเรียกลูกหนี้เข้าคดี', '#3d7ea6')),
 ('creditor-sue-debtors-debtor', 'b15defense', (-20, 380), lambda: BG('home', 'L') + big(teaktable(194, 146, 58) + lockedfile(194, 118), 194, 1.15) + sign2(284, 'สิทธิเฉพาะตัว', 'ใช้แทนไม่ได้', '#7a5ab0')),
 ('teen-worker-wage-paid-to-parents', 'w49parent', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(124, 146, 60) + payslips(104, 118) + label(146, 88, 'ให้เด็ก', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'ค่าจ้างเด็ก', 'ต้องจ่ายให้เด็กเอง', '#2e8a6a')),
 ('teen-worker-wage-paid-to-parents', 'w49advance', (-20, 380), lambda: BG('outdoor', 'R') + big(bigstop(244, 146, 'ห้ามหัก'), 244, 0.9) + sign2(124, 'เงินล่วงหน้า', 'ห้ามหักค่าจ้างเด็ก', '#c0392b')),
 ('teen-worker-wage-paid-to-parents', 'w49later', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(194, 146, 58) + birthdaycake(194, 118, '20'), 194, 1.15) + sign2(284, 'ผู้เยาว์', 'ยืด 1 ปีหลังบรรลุ', '#7a5ab0')),
 ('guarantor-paid-subrogation', 'b14guar', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + doc2(110, 86, 'สิทธิเจ้าหนี้', '#2e8a6a') + coinstacks(146, 118), 124, 1.05) + sign2(226, 'ค้ำแล้วจ่ายแทน', 'รับช่วงสิทธิ', '#2e8a6a')),
 ('guarantor-paid-subrogation', 'b14house', (-20, 380), lambda: BG('outdoor', 'R') + big(bungalow(242) + label(242, 60, 'ปลดจำนอง', bg='#3d7ea6', fg='#fff', fs=6), 242, 0.95) + sign2(124, 'ใช้เงินปลดจำนอง', 'ได้สิทธิเจ้าหนี้', '#3d7ea6')),
 ('guarantor-paid-subrogation', 'b14insure', (-20, 380), lambda: BG('warehouse', 'L') + big(scratchedcar(196) + label(196, 86, 'จ่ายเต็มราคา', bg='#3d7ea6', fg='#fff', fs=6), 196, 0.8) + sign2(290, 'จ่ายเต็มราคาแล้ว', 'ได้สิทธิในทรัพย์', '#3d7ea6')),
]

# ชุด v96 (เรื่อง 147–149)
def brokenparcel(x, y=146):
    return (shadow(x, y, 26, .14) + f'<g filter="{SH}"><path d="M{x-26} {y}v-30l6-6h40l6 6v30z" fill="#d8a868"/></g><path d="M{x-26} {y-30}h52" stroke="#b8884a" stroke-width="1.4"/>'
            f'<path d="M{x-4} {y-36}l4 10-5 8 6 9-3 9" stroke="#5a3a12" stroke-width="1.6" fill="none"/>' + label(x+4, y-46, 'ระวังแตก', bg='#c0392b', fg='#fff', fs=5.4) + brokenplates(x+40, y+2))
RECIPES[:0] = [
 ('copyright-teaching-license', 'tlshelf', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + lawbooks(112, 118) + magnifier2(146, 118, 'ฉบับไทย?') + label(124, 80, 'พบ 0 เล่ม', bg='#c0392b', fg='#fff', fs=6), 124, 1.1) + sign2(226, 'หาฉบับแปลไทย', 'ไม่มีเลย', '#c0392b')),
 ('copyright-teaching-license', 'tlpermit', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(240, 146, 60) + doc2(230, 86, 'อนุญาตแปล', '#3d7ea6') + coinstacks(258, 118), 240, 1.05) + sign2(124, 'ค่าตอบแทน', 'อธิบดีกำหนด', '#3d7ea6')),
 ('copyright-teaching-license', 'tlprice', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + lawbooks(124, 118) + label(124, 80, 'ฉบับแปลของเจ้าของ', bg='#7a5ab0', fg='#fff', fs=5.6), 124, 1.15) + sign2(226, 'เจ้าของออกฉบับแปลเอง', 'สิทธิจบ', '#7a5ab0')),
 ('lay-judge-labour-court-workday', 'w48workday', (-20, 380), lambda: BG('court', 'L') + big(teaktable(124, 146, 60) + gavel(112, 118) + label(146, 90, '= วันทำงาน', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'ไปนั่งศาล', 'นับเป็นวันทำงาน', '#2e8a6a')),
 ('lay-judge-labour-court-workday', 'w48apply', (-20, 380), lambda: BG('condo', 'R') + big(teaktable(240, 146, 60) + birthdaycake(232, 118, '30') + doc2(260, 88, 'เสนอชื่อ', '#3d7ea6'), 240, 1.1) + sign2(124, 'อายุ 30 ขึ้นไป', 'ผ่านการเสนอชื่อ', '#3d7ea6')),
 ('lay-judge-labour-court-workday', 'w48absent', (-20, 380), lambda: BG('condo', 'L') + big(emptychairs(166, 3) + label(194, 92, 'ขาด 3 ครั้ง', bg='#c0392b', fg='#fff', fs=6), 194, 1.0) + sign2(284, 'ขาด 3 ครั้งติด', 'พ้นตำแหน่ง', '#c0392b')),
 ('creditor-claim-assets-damages', 'b13seize', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(124, 146, 60) + bankbook(100, 86) + receiptlong(146, 118) + label(124, 76, 'เงินที่คนอื่นค้าง', bg='#3d7ea6', fg='#fff', fs=5.6), 124, 1.1) + sign2(226, 'ยึดได้', 'รวมเงินที่คนอื่นค้าง', '#3d7ea6')),
 ('creditor-claim-assets-damages', 'b13damage', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 60) + brokenvase(236, 118) + label(240, 92, 'คาดเห็นได้?', bg='#e07f1f', fg='#fff', fs=6), 240, 1.2) + sign2(124, 'เสียหายพิเศษ', 'ต้องคาดเห็นได้', '#e07f1f')),
 ('creditor-claim-assets-damages', 'b13courier', (-20, 380), lambda: BG('outdoor', 'L') + big(brokenparcel(184), 194, 1.0) + sign2(284, 'คนส่งของทำพัง', 'ลูกหนี้รับผิด', '#c0392b')),
 ('patent-appeal-committee', 'pcreject', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + doc2(108, 86, 'ยกคำขอ', '#c0392b') + ideabulb(146, 118, 'สิทธิบัตร'), 124, 1.05) + sign2(226, 'คำขอถูกยก', 'อุทธรณ์ใน 60 วัน', '#c0392b')),
 ('patent-appeal-committee', 'pcevidence', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + doc2(230, 86, 'พยานเพิ่ม', '#3d7ea6') + magnifier2(258, 118, 'ผลทดสอบ'), 240, 1.05) + sign2(124, 'ยื่นพยานเพิ่ม', 'ได้ไหม?', '#3d7ea6')),
 ('patent-appeal-committee', 'pccourt', (-20, 380), lambda: BG('court', 'L') + big(daydial(124, '60', 'วัน', 146, '#7a5ab0'), 124, 1.1) + sign2(226, 'ไม่เห็นด้วย', 'ฟ้องศาลใน 60 วัน', '#7a5ab0')),
 ('unpaid-wages-two-year-limit', 'w47arrears', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + wagelist(118, 118) + label(146, 84, '2 ปี', bg='#e07f1f', fg='#fff', fs=7), 124, 1.15) + sign2(226, 'ค่าจ้างค้าง', 'อายุความ 2 ปี', '#e07f1f')),
 ('unpaid-wages-two-year-limit', 'w47ack', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + doc2(232, 86, 'รับว่าค้างจริง', '#2e8a6a') + stamp(258, 116, '#2e8a6a'), 240, 1.05) + sign2(124, 'เขียนรับหนี้', 'อายุความนับใหม่', '#2e8a6a')),
 ('unpaid-wages-two-year-limit', 'w47inspect', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(194, 146, 58) + govenvelope(186, 118) + label(214, 90, '60 วัน', bg='#3d7ea6', fg='#fff', fs=6.5), 194, 1.1) + sign2(284, 'ร้องตรวจแรงงาน', 'สั่งภายใน 60 วัน', '#3d7ea6')),
 ('creditor-refuses-payment-deposit', 'b12refuse', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(124, 146, 60) + cashstack(118, 118, '฿') + label(146, 88, 'ไม่รับ!', bg='#c0392b', fg='#fff', fs=6.5), 124, 1.2) + sign2(226, 'ไม่รับเงินไม่มีเหตุ', 'เจ้าหนี้ผิดนัด', '#c0392b')),
 ('creditor-refuses-payment-deposit', 'b12notice', (-20, 380), lambda: BG('warehouse', 'R') + big(teaktable(240, 146, 60) + bigphone2(240, 118, 'เงินพร้อมแล้ว'), 240, 1.1) + sign2(124, 'บอกว่าเงินพร้อม', 'ก็พอแล้ว', '#2e8a6a')),
 ('creditor-refuses-payment-deposit', 'b12office', (-20, 380), lambda: BG('gov', 'L') + big(safe(194) + label(194, 94, 'วางทรัพย์', bg='#2e8a6a', fg='#fff', fs=6), 194, 1.1) + sign2(284, 'วางทรัพย์', 'หลุดพ้นจากหนี้', '#2e8a6a')),
 ('tm-exam-order-steps', 'eqletter', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + doc2(110, 86, 'สั่งให้แก้', '#e07f1f') + hourglass(146, 118), 124, 1.05) + sign2(226, 'นายทะเบียนสั่งแก้', 'มีเวลา 60 วัน', '#e07f1f')),
 ('tm-exam-order-steps', 'eqqueue', (-20, 380), lambda: BG('outdoor', 'R') + big(tmboard(244, 146, 'ตราเรา', False) + label(244, 52, 'ไม่คล้าย', bg='#3d7ea6', fg='#fff', fs=6), 244, 0.95) + sign2(124, 'เห็นว่าไม่คล้าย', 'อุทธรณ์ใน 60 วัน', '#3d7ea6')),
 ('tm-exam-order-steps', 'eqrevoke', (-20, 380), lambda: BG('court', 'L') + big(bigstop(124, 146, 'ถอนประกาศ'), 124, 0.95) + sign2(226, 'ถอนคำสั่งประกาศ', 'อุทธรณ์ได้', '#7a5ab0')),
]

# ชุด v97 (เรื่อง 144–147)
def splithouse(x, y=146, a='ของคู่สมรส', b='ของคนก่อหนี้'):
    return (bungalow(x, y) + f'<path d="M{x} {y-80}v80" stroke="#c0392b" stroke-width="2.6" stroke-dasharray="5 3"/>'
            + label(x-22, y-90, a, bg='#3d7ea6', fg='#fff', fs=5) + label(x+24, y-90, b, bg='#c0392b', fg='#fff', fs=5))
def nightstop(x, y=146):
    return busstop(x, y) + f'<circle cx="{x+24}" cy="{y-82}" r="9" fill="#fff6c8"/><circle cx="{x+28}" cy="{y-85}" r="8" fill="#fff" opacity="0"/>' + label(x, y-70, '02:00 น.', bg='#2a2a48', fg='#ffd84a', fs=6)
RECIPES[:0] = [
 ('women-night-shift-midnight-6am-safety', 'w46alone', (-20, 380), lambda: BG('outdoor', 'L') + big(nightstop(124), 124, 0.95) + sign2(226, 'กะดึกเสี่ยงอันตราย', 'ร้องตรวจแรงงานได้', '#7a5ab0')),
 ('women-night-shift-midnight-6am-safety', 'w46order', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + doc2(232, 86, 'คำสั่งตรวจแรงงาน', '#3d7ea6') + stamp(258, 116, '#3d7ea6'), 240, 1.05) + sign2(124, 'มีคำสั่งแล้ว', 'นายจ้างต้องทำตาม', '#3d7ea6')),
 ('women-night-shift-midnight-6am-safety', 'w46store', (-20, 380), lambda: BG('shop', 'L') + big(shieldbox(186) + label(194, 120, 'ประเมินความเสี่ยง', bg='#fff6dc', fg='#2e8a6a', fs=5), 194, 1.05) + sign2(284, 'ไม่ได้ห้ามทุกกรณี', 'ดูความเสี่ยงเป็นเรื่องๆ', '#2e8a6a')),
 ('loan-no-due-date-default', 'b11ask', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + doc2(110, 86, 'สัญญากู้', '#e07f1f') + label(110, 122, 'ไม่มีวันคืน', bg='#fff6dc', fg='#c0392b', fs=5) + coinstacks(146, 118), 124, 1.05) + sign2(226, 'ไม่กำหนดวันคืน', 'ทวงได้ทันที', '#e07f1f')),
 ('loan-no-due-date-default', 'b11calendar', (-20, 380), lambda: BG('condo', 'R') + big(teaktable(240, 146, 60) + bigcal(215, 74, 'มี.ค.', ('15',)), 240, 1.05) + sign2(124, 'กำหนดวันแน่นอน', 'ไม่ต้องเตือนก่อน', '#3d7ea6')),
 ('loan-no-due-date-default', 'b11flood', (-20, 380), lambda: BG('outdoor', 'L') + big(flooded_shop(156), 196, 0.9) + sign2(286, 'เหตุสุดวิสัย', 'ยังไม่ผิดนัด', '#2e8a6a')),
 ('work-rules-grievance-complaint-process', 'w45rules', (-20, 380), lambda: BG('office', 'L') + big(shopcrowd(124, 146, 5) + label(124, 64, '≥ 10 คน', bg='#3d7ea6', fg='#fff', fs=6.5), 124, 0.95) + sign2(226, 'ลูกจ้าง 10 คนขึ้นไป', 'ต้องมีข้อบังคับ', '#3d7ea6')),
 ('work-rules-grievance-complaint-process', 'w45complain', (-20, 380), lambda: BG('kitchen', 'R') + big(mailbox(244, 146, '#3d7ea6') + label(244, 66, 'กล่องร้องทุกข์', bg='#3d7ea6', fg='#fff', fs=5.6), 244, 1.05) + sign2(124, 'ต้องมี', 'ช่องทางร้องทุกข์', '#3d7ea6')),
 ('work-rules-grievance-complaint-process', 'w45change', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(194, 146, 58) + megaphone(194, 118) + label(194, 82, 'ประกาศใหม่', bg='#e07f1f', fg='#fff', fs=6), 194, 1.1) + sign2(284, 'แก้ข้อบังคับ', 'ต้องประกาศใหม่', '#e07f1f')),
 ('hide-assets-from-creditor', 'b6deed', (-20, 380), lambda: BG('outdoor', 'L') + big(bungalow(124) + label(124, 60, 'โอนหนีหนี้', bg='#c0392b', fg='#fff', fs=6), 124, 0.95) + sign2(226, 'โอนหนีเจ้าหนี้', 'ผิดอาญา', '#c0392b')),
 ('hide-assets-from-creditor', 'b6court', (-20, 380), lambda: BG('court', 'L') + big(teaktable(194, 146, 58) + doc2(182, 86, 'หนี้ปลอม', '#c0392b') + handcuffs(212, 118), 194, 1.05) + sign2(284, 'แกล้งเป็นหนี้ปลอม', 'ผิดอาญา', '#c0392b')),
 ('teen-parttime-night-ot-pay-direct', 'w44night', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(124, 146, 60) + digiclock(124, 96, '22:00') + label(124, 88, 'ต่ำกว่า 18 เลิก', bg='#7a5ab0', fg='#fff', fs=5.4), 124, 1.1) + sign2(226, 'ต่ำกว่า 18', 'ห้ามทำหลัง 4 ทุ่ม', '#7a5ab0')),
 ('teen-parttime-night-ot-pay-direct', 'w44ot', (-20, 380), lambda: BG('shop', 'R') + big(bigstop(244, 146, 'ห้าม OT'), 244, 0.9) + sign2(124, 'ต่ำกว่า 18', 'ห้ามทำล่วงเวลา', '#c0392b')),
 ('teen-parttime-night-ot-pay-direct', 'w44pay', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(194, 146, 58) + payslips(176, 118) + label(212, 88, 'ให้เด็กเอง', bg='#2e8a6a', fg='#fff', fs=6), 194, 1.1) + sign2(284, 'ค่าจ้าง', 'ต้องจ่ายให้เด็กเอง', '#2e8a6a')),
 ('spouse-personal-debt-seizure', 'b5wallet', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + wallet(118, 118) + label(140, 90, 'ของตัวเองก่อน', bg='#3d7ea6', fg='#fff', fs=5.6), 124, 1.15) + sign2(226, 'หนี้ส่วนตัว', 'ใช้ของตัวเองก่อน', '#3d7ea6')),
 ('spouse-personal-debt-seizure', 'b5split', (-20, 380), lambda: BG('gov', 'R') + big(splithouse(242), 242, 0.95) + sign2(124, 'ยึดได้เฉพาะ', 'ส่วนของคนก่อหนี้', '#e07f1f')),
 ('spouse-personal-debt-seizure', 'b5court', (-20, 380), lambda: BG('court', 'L') + big(teaktable(194, 146, 58) + rings(184, 118) + coinstacks(212, 118), 194, 1.15) + sign2(284, 'หนี้ร่วม', 'ใช้ทรัพย์ทั้งสองฝ่าย', '#7a5ab0')),
 ('work-hours-8-break-1hour-lunch', 'w43long', (-20, 380), lambda: BG('warehouse', 'L') + big(daydial(124, '8', 'ชม./วัน', 146, '#3d7ea6'), 124, 1.1) + sign2(226, 'เวลาทำงานปกติ', 'ไม่เกินวันละ 8 ชม.', '#3d7ea6')),
 ('work-hours-8-break-1hour-lunch', 'w43break', (-20, 380), lambda: BG('kitchen', 'R') + big(teaktable(240, 146, 60) + bowls(232, 118, 2) + label(240, 90, 'พัก 1 ชม.', bg='#2e8a6a', fg='#fff', fs=6), 240, 1.2) + sign2(124, 'พักกลางวัน', 'อย่างน้อย 1 ชั่วโมง', '#2e8a6a')),
 ('work-hours-8-break-1hour-lunch', 'w43swap', (-20, 380), lambda: BG('office', 'L') + big(daydial(194, '9', 'ชม./วัน', 146, '#e07f1f'), 194, 1.0) + sign2(284, 'ย้ายเวลาได้', 'ไม่เกินวันละ 9 ชม.', '#e07f1f')),
]

# ชุด v98 (เรื่อง 139–143)
def ricesacks(x, y=146):
    g = shadow(x, y, 34, .14)
    for dx, c in ((-18, '#f6efdc'), (16, '#efe4c8')):
        g += f'<g filter="{SH}"><path d="M{x+dx-15} {y}v-34q0-6 4-8h22q4 2 4 8v34z" fill="{c}"/></g><path d="M{x+dx-9} {y-42}q9 -6 18 0" stroke="#c8a86a" stroke-width="2" fill="none"/><rect x="{x+dx-11}" y="{y-26}" width="22" height="12" rx="1.5" fill="#2e8a6a"/><text x="{x+dx}" y="{y-17.6}" font-size="5.4" text-anchor="middle" fill="#fff" font-weight="800">ข้าว 5 กก.</text>'
    return g + f'<path d="M{x-3} {y-52}q4 -8 10 0" stroke="#e07f1f" stroke-width="2" fill="none"/><path d="M{x+7} {y-52}l-1 -5M{x+7} {y-52}l-5 -1" stroke="#e07f1f" stroke-width="2" stroke-linecap="round"/>'
def bigcard(x, y=116, c='#c0392b'):
    return (f'<g transform="rotate(-8 {x} {y-14})"><g filter="{SH}"><rect x="{x-24}" y="{y-30}" width="48" height="30" rx="3.5" fill="{c}"/></g><rect x="{x-18}" y="{y-22}" width="11" height="8" rx="1.5" fill="#e8c04a"/>'
            f'<text x="{x+2}" y="{y-6}" font-size="5.4" fill="#fff" font-family="monospace">**** 4417</text></g>')
RECIPES[:0] = [
 ('borrow-goods-repay-kind', 'b3rice', (-20, 380), lambda: BG('kitchen', 'L') + big(ricesacks(124) + label(124, 84, 'คืนชนิดเดียวกัน', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.1) + sign2(226, 'ยืมของหมดเปลือง', 'คืนชนิดเดียวกัน', '#2e8a6a')),
 ('borrow-goods-repay-kind', 'b3store', (-20, 380), lambda: BG('shop', 'R') + big(groceryshelf(242) + label(242, 40, 'ราคาตลาด', bg='#e07f1f', fg='#fff', fs=6), 242, 0.9) + sign2(124, 'รับของแทนเงิน', 'คิดตามราคาตลาด', '#e07f1f')),
 ('borrow-goods-repay-kind', 'b3note', (-20, 380), lambda: BG('home', 'L') + big(teaktable(194, 146, 58) + doc2(182, 86, 'สัญญากู้', '#3d7ea6') + label(214, 92, '> 2,000', bg='#3d7ea6', fg='#fff', fs=6), 194, 1.05) + sign2(284, 'กู้เกิน 2,000 บาท', 'ต้องมีหนังสือ', '#3d7ea6')),
 ('borrowed-item-damage', 'b1deal', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(194, 146, 70) + handshake2(194, 118), 194, 0.8) + sign2(284, 'ทำบันทึกชดใช้', 'จบในครั้งเดียว', '#2e8a6a')),
 ('deposit-item-lost', 'b2ride', (-20, 380), lambda: BG('outdoor', 'R') + big(motorbike(240) + label(240, 74, 'ของฝาก เอาไปขี่', bg='#c0392b', fg='#fff', fs=5.6), 240, 1.05) + sign2(124, 'เอาของฝากไปใช้', 'รับผิดแม้เหตุสุดวิสัย', '#c0392b')),
 ('deposit-item-lost', 'b2return', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(194, 146, 58) + jewelbox(186, 118) + label(210, 92, 'คืนทายาท', bg='#7a5ab0', fg='#fff', fs=6), 194, 1.2) + sign2(284, 'ผู้ฝากตาย', 'คืนให้ทายาท', '#7a5ab0')),
 ('force-majeure-closure-ss-unemployment', 'w40slow', (-20, 380), lambda: BG('warehouse', 'L') + big(lockedforklift(124) + label(124, 66, 'จ่าย ≥ 75%', bg='#e07f1f', fg='#fff', fs=6.5), 124, 1.0) + sign2(226, 'หยุดเพราะเหตุธุรกิจ', 'จ่ายอย่างน้อย 75%', '#e07f1f')),
 ('force-majeure-closure-ss-unemployment', 'w40laidoff', (-20, 380), lambda: BG('office', 'L') + big(teaktable(194, 146, 58) + bigcal(169, 74, 'ว่างงาน', ('8',)), 194, 1.05) + sign2(284, 'ว่างงาน', 'ได้เงินตั้งแต่วันที่ 8', '#3d7ea6')),
 ('pregnant-fired-equal-pay-women', 'w42fired', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + torndoc(102, 84) + babybottle(146, 118) + label(124, 76, 'ห้ามเลิกจ้าง', bg='#c0392b', fg='#fff', fs=6), 124, 1.1) + sign2(226, 'ตั้งครรภ์', 'นายจ้างห้ามเลิกจ้าง', '#c0392b')),
 ('pregnant-fired-equal-pay-women', 'w42pay', (-20, 380), lambda: BG('kitchen', 'R') + big(teaktable(240, 146, 60) + balance2(240, 118), 240, 1.15) + sign2(124, 'งานเท่ากัน', 'ค่าจ้างเท่ากัน', '#2e8a6a')),
 ('pregnant-fired-equal-pay-women', 'w42hire', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(194, 146, 58) + doc2(182, 86, 'รับสมัครงาน', '#3d7ea6') + label(214, 92, 'ชาย = หญิง', bg='#3d7ea6', fg='#fff', fs=6), 194, 1.05) + sign2(284, 'รับคนเข้าทำงาน', 'ชายหญิงเท่าเทียม', '#3d7ea6')),
 ('refuse-overtime-consent-holiday-work', 'w39daily', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(124, 146, 60) + digiclock(124, 96, '18:00') + label(124, 88, 'OT ถามก่อน', bg='#3d7ea6', fg='#fff', fs=5.6), 124, 1.1) + sign2(226, 'ทำ OT', 'ต้องยินยอมเป็นคราวๆ', '#3d7ea6')),
 ('refuse-overtime-consent-holiday-work', 'w39holiday', (-20, 380), lambda: BG('outdoor', 'L') + big(teaktable(194, 146, 70) + holidaycal(194, 118), 194, 0.8) + sign2(284, 'วันหยุดห้ามทำงาน', 'เว้นกิจการที่กำหนด', '#e07f1f')),
 ('retaliation-witness-complaint-fired', 'w41witness', (-20, 380), lambda: BG('court', 'L') + big(witnessbox(124) + shield(152, 104, '#7a5ab0'), 128, 1.1) + sign2(226, 'ไปเป็นพยาน', 'นายจ้างห้ามกลั่นแกล้ง', '#7a5ab0')),
 ('retaliation-witness-complaint-fired', 'w41deadline', (-20, 380), lambda: BG('gov', 'R') + big(daydial(240, '60', 'วัน', 146, '#c0392b'), 240, 1.05) + sign2(124, 'ร้อง กรส.', 'ภายใน 60 วัน', '#c0392b')),
 ('retaliation-witness-complaint-fired', 'w41result', (-20, 380), lambda: BG('court', 'L') + big(teaktable(194, 146, 58) + hardhat(182, 118) + coinstacks(212, 118), 194, 1.15) + sign2(284, 'ผลคำสั่ง', 'รับกลับ หรือจ่ายค่าเสียหาย', '#2e8a6a')),
 ('spouse-joint-debt', 'b4home', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + gradcap(110, 118) + stethoscope(144, 118), 124, 1.2) + sign2(226, 'ค่าเรียนลูก ค่ารักษา', '= หนี้ร่วม', '#7a5ab0')),
 ('spouse-joint-debt', 'b4card', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 60) + bigcard(240, 118) + label(240, 80, 'รูดคนเดียว', bg='#e07f1f', fg='#fff', fs=6), 240, 1.1) + sign2(124, 'ใช้คนเดียว', 'อาจไม่ใช่หนี้ร่วม', '#e07f1f')),
 ('spouse-joint-debt', 'b4shop', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(194, 146, 58) + bowls(184, 116, 2) + label(194, 84, 'ร้านของเราสองคน', bg='#3d7ea6', fg='#fff', fs=5.6), 194, 1.15) + sign2(284, 'ทำมาหากินด้วยกัน', 'เป็นหนี้ร่วม', '#3d7ea6')),
 ('ss-medical-hospital-emergency-other', 'w38cover', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(194, 146, 64) + stethoscope(184, 118) + firstaid(210, 118), 194, 0.9) + sign2(284, 'สิทธิรวมถึง', 'ส่งเสริมสุขภาพ ป้องกันโรค', '#2e8a6a')),
 ('bankruptcy-daily-life-discharge', 'b0salary', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + cashstack(110, 118, '฿') + govenvelope(144, 118) + label(124, 82, 'เงินเลี้ยงชีพ', bg='#3d7ea6', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'ขอเงินเลี้ยงชีพ', 'ที่เหลือส่งคืน', '#3d7ea6')),
]

# ชุด v99 (เรื่อง 136–139)
RECIPES[:0] = [
 ('bankruptcy-daily-life-discharge', 'b0travel', (-20, 380), lambda: BG('outdoor', 'R') + big(teaktable(240, 146, 60) + passportdesk(230, 118) + planewin(240, 82, 30, 18) + label(240, 76, 'ขออนุญาตก่อน', bg='#7a5ab0', fg='#fff', fs=5.6), 240, 1.15) + sign2(124, 'ไปต่างประเทศ', 'ต้องขออนุญาต', '#7a5ab0')),
 ('bankruptcy-daily-life-discharge', 'b0discharge', (-20, 380), lambda: BG('court', 'L') + big(teaktable(194, 146, 64) + coinstacks(186, 118) + label(212, 100, '50%', bg='#2e8a6a', fg='#fff', fs=7), 194, 0.95) + sign2(284, 'จ่ายเจ้าหนี้ 50%', 'ขอปลดล้มละลายได้', '#2e8a6a')),
 ('loan-shark-debt-buyer', 'b9note', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + doc2(108, 86, 'กู้ 50,000', '#c0392b') + magnifier2(146, 118, 'จริง 20,000'), 124, 1.05) + sign2(226, 'เขียนยอดกู้เกินจริง', 'ก็ผิดกฎหมาย', '#c0392b')),
 ('loan-shark-debt-buyer', 'b9buyer', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 60) + doc2(228, 86, 'รับซื้อหนี้', '#c0392b') + handcuffs(258, 118), 240, 1.1) + sign2(124, 'รับซื้อหนี้มาทวง', 'โทษเท่ากัน', '#c0392b')),
 ('loan-shark-debt-buyer', 'b9court', (-20, 380), lambda: BG('court', 'L') + big(teaktable(194, 146, 64) + gavel(184, 118) + label(212, 100, 'รอลงอาญา+', bg='#7a5ab0', fg='#fff', fs=5.6), 194, 0.95) + sign2(284, 'รอลงอาญา', 'ยังมีมาตรการเพิ่ม', '#7a5ab0')),
 ('training-leave-bond-stay-penalty', 'w37leave', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + doc2(108, 86, 'ใบลาอบรม', '#3d7ea6') + gradcap(146, 118), 124, 1.1) + sign2(226, 'ลาไปอบรม', 'ตามกฎกระทรวง', '#3d7ea6')),
 ('training-leave-bond-stay-penalty', 'w37bond', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(240, 146, 60) + receiptlong(232, 118) + label(256, 90, 'ปรับ 500,000 ↓', bg='#e07f1f', fg='#fff', fs=5.6), 240, 1.15) + sign2(124, 'ค่าปรับสูงเกินส่วน', 'ศาลลดได้', '#e07f1f')),
 ('training-leave-bond-stay-penalty', 'w37paid', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(194, 146, 64) + cashstack(186, 118, '฿') + stamp(212, 116, '#5a5f6a'), 194, 0.95) + sign2(284, 'จ่ายไปแล้ว', 'ขอลดคืนไม่ได้', '#5a5f6a')),
 ('bankruptcy-judgment-effect', 'b8meeting', (-20, 380), lambda: BG('condo', 'L') + big(emptychairs(96, 3) + label(124, 92, 'ไม่มีใครมา', bg='#5a5f6a', fg='#fff', fs=6), 124, 1.05) + sign2(226, 'ไม่มีใครมาประชุม', 'ก็พิพากษาได้', '#5a5f6a')),
 ('bankruptcy-judgment-effect', 'b8enforce', (-20, 380), lambda: BG('court', 'R') + big(teaktable(240, 146, 60) + doc2(228, 86, 'ข้อประนอม', '#3d7ea6') + gavel(258, 118), 240, 1.1) + sign2(124, 'ผิดข้อประนอม', 'ขอศาลบังคับได้', '#3d7ea6')),
 ('bankruptcy-judgment-effect', 'b8airport', (-20, 380), lambda: BG('outdoor', 'L') + big(suitcases(214) + label(198, 92, 'หนีคดี', bg='#c0392b', fg='#fff', fs=6), 198, 0.95) + sign2(284, 'หนีคดี', 'ขังได้ ≤ 6 เดือน', '#c0392b')),
 ('strike-when-legal-demand-mediation', 'w36demand', (-20, 380), lambda: BG('warehouse', 'L') + big(protestsign(124, 146, 'ข้อเรียกร้อง') + doc2(150, 104, 'หนังสือ', '#3d7ea6'), 128, 1.1) + sign2(226, 'เริ่มที่', 'ข้อเรียกร้องเป็นหนังสือ', '#3d7ea6')),
 ('strike-when-legal-demand-mediation', 'w36mediate', (-20, 380), lambda: BG('gov', 'R') + big(daydial(240, '5', 'วัน', 146, '#2e8a6a'), 240, 1.05) + sign2(124, 'ไกล่เกลี่ย', 'ภายใน 5 วัน', '#2e8a6a')),
 ('strike-when-legal-demand-mediation', 'w36ban', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(194, 146, 64) + doc2(180, 92, 'ข้อตกลง', '#2e8a6a') + label(214, 104, 'ห้ามหยุดงาน', bg='#c0392b', fg='#fff', fs=5.6), 194, 0.9) + sign2(284, 'ทำตามข้อตกลงอยู่', 'ห้ามนัดหยุดงาน', '#c0392b')),
 ('bankruptcy-composition', 'b7file', (-20, 380), lambda: BG('home', 'L') + big(daydial(124, '7', 'วัน', 146, '#e07f1f'), 124, 1.1) + sign2(226, 'ยื่นขอประนอมหนี้', 'ภายใน 7 วัน', '#e07f1f')),
 ('bankruptcy-composition', 'b7court', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + certstamp(238, 118), 240, 1.1) + sign2(124, 'ต้องให้', 'ศาลเห็นชอบก่อน', '#2e8a6a')),
 ('bankruptcy-composition', 'b7default', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(194, 146, 64) + torndoc(176, 90) + gavel(214, 118), 194, 0.9) + sign2(284, 'ผิดนัดข้อประนอม', 'ศาลยกเลิกได้', '#c0392b')),
 ('ss-quit-freelance-section-39-40', 'w35m39', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(124, 146, 60) + sso_card(116, 118) + label(144, 92, '6 เดือน', bg='#3d7ea6', fg='#fff', fs=6.5), 124, 1.15) + sign2(226, 'ต่อมาตรา 39', 'ภายใน 6 เดือน', '#3d7ea6')),
 ('ss-quit-freelance-section-39-40', 'w35m40', (-20, 380), lambda: BG('outdoor', 'R') + big(teaktable(240, 146, 60) + appphone(240, 118), 240, 1.1) + sign2(124, 'ไม่ใช่ลูกจ้าง', 'สมัครมาตรา 40', '#2e8a6a')),
 ('ss-quit-freelance-section-39-40', 'w35back', (-20, 380), lambda: BG('office', 'L') + big(teaktable(194, 146, 64) + sso_card(184, 118) + label(212, 100, 'ม.33', bg='#e07f1f', fg='#fff', fs=7), 194, 0.95) + sign2(284, 'กลับเป็นลูกจ้าง', 'เข้ามาตรา 33', '#e07f1f')),
]

# ชุด v100 (เรื่อง 132–135)
def oldpath(x, y=146, t='ทางเลิกใช้แล้ว'):
    g = f'<path d="M{x-46} {y}l18-26h56l18 26z" fill="#c8b48a"/><path d="M{x-30} {y-4}l10-16M{x+30} {y-4}l-10-16" stroke="#a8946a" stroke-width="1.4"/>'
    g += ''.join(f'<path d="M{x+dx} {y-dy}l-3-7M{x+dx} {y-dy}l0-9M{x+dx} {y-dy}l3-7" stroke="#5a9a4a" stroke-width="1.8" stroke-linecap="round"/>' for dx, dy in ((-24, 4), (-8, 14), (6, 6), (20, 16), (30, 3)))
    return g + f'<path d="M{x+44} {y}v-40" stroke="#8a5a32" stroke-width="3"/>' + label(x+44, y-46, t, bg='#5a5f6a', fg='#fff', fs=5.6)
RECIPES[:0] = [
 ('labour-case-appeal-law-only-15days', 'w34law', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + lawbooks(124, 118) + label(124, 82, 'เฉพาะข้อกฎหมาย', bg='#7a5ab0', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'อุทธรณ์ได้', 'เฉพาะข้อกฎหมาย', '#7a5ab0')),
 ('labour-case-appeal-law-only-15days', 'w34deadline', (-20, 380), lambda: BG('court', 'R') + big(daydial(240, '15', 'วัน', 146, '#e07f1f'), 240, 1.05) + sign2(124, 'อุทธรณ์', 'ภายใน 15 วัน', '#e07f1f')),
 ('labour-case-appeal-law-only-15days', 'w34court', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(194, 146, 64) + doc2(180, 92, 'ข้อเท็จจริงเดิม', '#3d7ea6') + lockedfile(214, 118), 194, 0.9) + sign2(284, 'ศาลอุทธรณ์', 'ถือข้อเท็จจริงเดิม', '#3d7ea6')),
 ('labour-court-mediation-settle', 'w33first', (-20, 380), lambda: BG('court', 'L') + big(teaktable(124, 146, 64) + handshake2(124, 118) + label(124, 86, 'ไกล่เกลี่ย', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.05) + sign2(226, 'นัดวันแรก', 'ศาลไกล่เกลี่ยก่อน', '#2e8a6a')),
 ('labour-court-mediation-settle', 'w33private', (-20, 380), lambda: BG('condo', 'R') + big(closeddoor(242, 146, 'คุยลับ'), 242, 0.95) + sign2(124, 'ไม่อยากเล่าต่อหน้า', 'ขอคุยลับได้', '#7a5ab0')),
 ('labour-court-mediation-settle', 'w33trial', (-20, 380), lambda: BG('office', 'L') + big(teaktable(194, 146, 64) + tomorrowcal(194, 118), 194, 0.9) + sign2(284, 'ตกลงไม่ได้', 'นัดสืบพยานทันที', '#e07f1f')),
 ('missing-person-property', 'uxhome', (-20, 380), lambda: BG('home', 'L') + big(bungalow(124) + label(124, 60, 'ผู้จัดการทรัพย์', bg='#3d7ea6', fg='#fff', fs=6), 124, 0.95) + sign2(226, 'หายครบ 1 ปี', 'ขอตั้งผู้จัดการทรัพย์', '#3d7ea6')),
 ('missing-person-property', 'uxcourt', (-20, 380), lambda: BG('gov', 'R') + big(daydial(240, '5', 'ปี', 146, '#7a5ab0'), 240, 1.05) + sign2(124, 'หายไป 5 ปี', 'ขอให้เป็นคนสาบสูญ', '#7a5ab0')),
 ('missing-person-property', 'uxdoor', (-20, 380), lambda: BG('outdoor', 'L') + big(suitcases(198) + label(184, 92, 'กลับมาแล้ว', bg='#2e8a6a', fg='#fff', fs=6), 184, 0.85)),
 ('superficies-term-end', 'vtcafe', (-20, 380), lambda: BG('outdoor', 'L') + big(cafefront(82, 146, 84) + label(124, 64, 'ร้านของเรา', bg='#2e8a6a', fg='#fff', fs=6), 124, 0.95) + sign2(226, 'ร้านเป็นของเรา', 'แม้ที่ดินเป็นของคนอื่น', '#2e8a6a')),
 ('superficies-term-end', 'vtletter', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + doc2(230, 86, 'แจ้งเลิกสิทธิ', '#e07f1f') + label(258, 100, '1 ปี', bg='#e07f1f', fg='#fff', fs=7), 240, 1.1) + sign2(124, 'มีค่าเช่า', 'ต้องบอกล่วงหน้า 1 ปี', '#e07f1f')),
 ('superficies-term-end', 'vtsold', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(194, 146, 64) + cashstack(184, 118, '฿') + label(214, 100, 'ไม่ขาย', bg='#7a5ab0', fg='#fff', fs=6), 194, 0.95) + sign2(284, 'เจ้าของที่ขอซื้อ', 'ผู้ทรงสิทธิไม่ขายได้', '#7a5ab0')),
 ('sue-employer-labour-court-free-oral', 'w32free', (-20, 380), lambda: BG('court', 'L') + big(teaktable(124, 146, 60) + piggy(116, 118) + label(144, 90, '0 บาท', bg='#2e8a6a', fg='#fff', fs=7), 124, 1.15) + sign2(226, 'ฟ้องศาลแรงงาน', 'ไม่เสียค่าธรรมเนียม', '#2e8a6a')),
 ('sue-employer-labour-court-free-oral', 'w32oral', (-20, 380), lambda: BG('warehouse', 'R') + big(podiummic(236), 240, 1.0) + sign2(124, 'เขียนไม่คล่อง', 'แถลงด้วยวาจาได้', '#3d7ea6')),
 ('sue-employer-labour-court-free-oral', 'w32union', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(194, 146, 64) + megaphone(190, 118) + label(214, 100, 'ฟ้องแทน', bg='#e07f1f', fg='#fff', fs=6), 194, 0.9) + sign2(284, 'สหภาพหรือเจ้าหน้าที่', 'ฟ้องแทนได้', '#e07f1f')),
 ('servitude-changes', 'jwplots', (-20, 380), lambda: BG('outdoor', 'L') + big(threeplots(124) + label(124, 70, 'ทางผ่านยังอยู่', bg='#3d7ea6', fg='#fff', fs=6), 124, 1.0) + sign2(226, 'แบ่งแปลงแล้ว', 'ภาระจำยอมยังอยู่ทุกส่วน', '#3d7ea6')),
 ('servitude-changes', 'jwgate', (-20, 380), lambda: BG('condo', 'R') + big(irongate(220) + label(240, 66, 'ห้ามขยายทาง', bg='#c0392b', fg='#fff', fs=6), 240, 1.05) + sign2(124, 'ความต้องการเปลี่ยน', 'เพิ่มภาระไม่ได้', '#c0392b')),
 ('servitude-changes', 'jwroad', (-20, 380), lambda: BG('home', 'L') + big(oldpath(184), 194, 0.95) + sign2(284, 'หมดประโยชน์แล้ว', 'ภาระจำยอมสิ้นไป', '#5a5f6a')),
 ('ss-old-age-pension-or-lump', 'w31years', (-20, 380), lambda: BG('gov', 'L') + big(daydial(124, '180', 'เดือน', 146, '#2e8a6a'), 124, 1.1) + sign2(226, 'ส่งครบ 180 เดือน', 'ได้บำนาญ', '#2e8a6a')),
 ('ss-old-age-pension-or-lump', 'w31still', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + hardhat(232, 118) + label(256, 96, 'ยังทำงาน', bg='#e07f1f', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'ยังทำงานอยู่', 'ได้เมื่อออกจากงาน', '#e07f1f')),
 ('ss-old-age-pension-or-lump', 'w31lump', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(194, 146, 64) + coinstacks(184, 118) + label(214, 100, 'ก้อนเดียว', bg='#3d7ea6', fg='#fff', fs=6), 194, 0.95) + sign2(284, 'ส่งไม่ครบ 180', 'ได้บำเหน็จก้อนเดียว', '#3d7ea6')),
]

# ชุด v101 (เรื่อง 130–133)
def brokenfence(x, y=146):
    return (fence(x-46, x+46, y, '#d8b888') + f'<path d="M{x+6} {y-30}l8 10l-6 8l10 12" stroke="#c0392b" stroke-width="2.2" fill="none"/><path d="M{x+16} {y-2}l8-4l3 4z" fill="#b8986a"/>'
            + label(x-20, y-38, 'ส่วนที่ได้', bg='#7a5ab0', fg='#fff', fs=5.6) + label(x+24, y-38, 'ชำรุด', bg='#c0392b', fg='#fff', fs=5.6))
RECIPES[:0] = [
 ('usufruct-costs-repairs', 'ktbills', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + doc2(230, 86, 'ภาษีที่ดิน', '#3d7ea6') + receiptlong(258, 118), 240, 1.1) + sign2(124, 'ระหว่างมีสิทธิ', 'ผู้ทรงสิทธิจ่ายภาษี', '#3d7ea6')),
 ('usufruct-costs-repairs', 'ktkeys', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(194, 146, 64) + bigkey(190, 118, 'ใช้ตามปกติ'), 194, 0.9) + sign2(284, 'เสื่อมเพราะใช้ตามควร', 'ไม่ต้องชดใช้', '#2e8a6a')),
 ('teen-worker-wage-paid-to-parent', 'twdeposit', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + cashstack(116, 118, '฿') + label(140, 90, 'ห้ามเก็บประกัน', bg='#c0392b', fg='#fff', fs=5.6), 124, 1.15) + sign2(226, 'ลูกจ้างเด็ก', 'ห้ามเรียกเงินประกัน', '#c0392b')),
 ('teen-worker-wage-paid-to-parent', 'twbank', (-20, 380), lambda: BG('outdoor', 'R') + big(atm(242) + label(242, 70, 'บัญชีเด็ก', bg='#2e8a6a', fg='#fff', fs=6), 242, 1.0) + sign2(124, 'ค่าจ้าง', 'จ่ายให้เด็กโดยตรง', '#2e8a6a')),
 ('teen-worker-wage-paid-to-parent', 'twready', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + bankbook(108, 86) + label(142, 96, 'ชื่อเด็ก', bg='#3d7ea6', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'เปิดบัญชี', 'ชื่อเด็กเอง', '#3d7ea6')),
 ('co-owner-partition-debts', 'fmtable', (-20, 380), lambda: BG('kitchen', 'R') + big(teaktable(240, 146, 60) + coinstacks(232, 118) + label(256, 94, 'หักส่วนน้อง', bg='#e07f1f', fg='#fff', fs=5.6), 240, 1.15) + sign2(124, 'น้องติดเงินพี่', 'หักจากส่วนน้องก่อน', '#e07f1f')),
 ('co-owner-partition-debts', 'fmfence', (-20, 380), lambda: BG('outdoor', 'L') + big(brokenfence(194), 194, 1.0) + sign2(284, 'ส่วนที่ได้ชำรุด', 'คนอื่นรับผิดเหมือนผู้ขาย', '#7a5ab0')),
 ('equal-pay-women-same-job', 'epshelf', (-20, 380), lambda: BG('warehouse', 'L') + big(groceryshelf(124) + label(124, 40, 'งานเดียวกัน', bg='#2e8a6a', fg='#fff', fs=6), 124, 0.9) + sign2(226, 'งานเท่ากัน', 'จ่ายเท่ากัน', '#2e8a6a')),
 ('equal-pay-women-same-job', 'eplog', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 64) + doc2(108, 86, 'ยอดงาน ชาย', '#3d7ea6') + doc2(140, 86, 'ยอดงาน หญิง', '#e07f1f'), 124, 1.05) + sign2(226, 'จดยอดงาน', 'รายวันเทียบกัน', '#3d7ea6')),
 ('ss-unemployment-benefit-conditions', 'w30months', (-20, 380), lambda: BG('gov', 'L') + big(daydial(124, '6', 'เดือน', 146, '#3d7ea6'), 124, 1.1) + sign2(226, 'ว่างงาน', 'ต้องส่งครบ 6 เดือน', '#3d7ea6')),
 ('ss-unemployment-benefit-conditions', 'w30fired', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + torndoc(222, 84) + label(254, 96, 'ผิดร้ายแรง', bg='#c0392b', fg='#fff', fs=6), 240, 1.1) + sign2(124, 'ถูกไล่ออกเพราะผิด', 'ไม่ได้เงินทดแทน', '#c0392b')),
 ('ss-unemployment-benefit-conditions', 'w30report', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(194, 146, 64) + sso_card(184, 118) + label(212, 100, 'ทุกเดือน', bg='#2e8a6a', fg='#fff', fs=6), 194, 0.9) + sign2(284, 'ขึ้นทะเบียนแล้ว', 'รายงานตัวทุกเดือน', '#2e8a6a')),
 ('factory-fire-no-75-pay', 'ffash', (-20, 380), lambda: BG('warehouse', 'R') + big(warehouse_fire(206) + label(241, 66, 'เหตุสุดวิสัย?', bg='#c0392b', fg='#fff', fs=6), 241, 1.0) + sign2(124, 'อ้างเหตุสุดวิสัย', 'ต้องพิสูจน์', '#c0392b')),
 ('factory-fire-no-75-pay', 'ffwait', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + doc2(112, 86, 'ประกาศหยุดงาน', '#3d7ea6') + stamp(146, 116, '#3d7ea6'), 124, 1.05) + sign2(226, 'ขอให้ประกาศ', 'เป็นหนังสือ', '#3d7ea6')),
 ('possession-presumptions', 'qcfield', (-20, 380), lambda: BG('outdoor', 'L') + big(landplot2(124, 100, 'ครอบครองอยู่'), 124, 1.0) + sign2(226, 'ผู้ครอบครอง', 'สันนิษฐานว่าสุจริต', '#2e8a6a')),
 ('possession-presumptions', 'qcoffice', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(240, 146, 60) + pinkbook(232, 118) + label(256, 96, 'มีชื่อ', bg='#3d7ea6', fg='#fff', fs=6.5), 240, 1.15) + sign2(124, 'มีชื่อในทะเบียน', 'สันนิษฐานว่ามีสิทธิ', '#3d7ea6')),
 ('possession-presumptions', 'qcshed', (-20, 380), lambda: BG('court', 'L') + big(teaktable(194, 146, 64) + handcuffs(182, 118) + hourglass(212, 118), 194, 0.9) + sign2(284, 'ได้มาโดยทำผิด', 'รอพ้นอายุความอาญา', '#c0392b')),
 ('ss-maternity-benefit-claim', 'w29months', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + babybottle(108, 118) + sso_card(138, 118) + label(124, 84, 'ส่งครบ 5 เดือน', bg='#e07f1f', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'ใช้สิทธิคลอด', 'ต้องส่งครบ 5 เดือน', '#e07f1f')),
 ('ss-maternity-benefit-claim', 'w29husband', (-20, 380), lambda: BG('condo', 'R') + big(teaktable(240, 146, 60) + sso_card(230, 118) + babybottle(258, 118), 240, 1.15) + sign2(124, 'ภรรยาไม่มีสิทธิ', 'สามีใช้แทนได้', '#3d7ea6')),
 ('ss-maternity-benefit-claim', 'w29allowance', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(194, 146, 64) + coinstacks(184, 118) + label(212, 100, '50% · 90 วัน', bg='#2e8a6a', fg='#fff', fs=5.6), 194, 0.95) + sign2(284, 'หยุดงานคลอด', 'ได้ 50% 90 วัน', '#2e8a6a')),
]

# ชุด v102 (เรื่อง 127–129)
def beadtray(x, y=116):
    cs = ('#e85a5a', '#3d7ea6', '#f2c832', '#2e8a6a', '#a87ad8', '#e07f1f')
    g = f'<g filter="{SH}"><rect x="{x-24}" y="{y-8}" width="48" height="8" rx="2" fill="#c8945a"/></g>'
    g += ''.join(f'<circle cx="{x-19+(i%8)*5.4:.1f}" cy="{y-10-(i//8)*3.6:.1f}" r="2.1" fill="{cs[i%6]}"/>' for i in range(22))
    return g + f'<path d="M{x+18} {y-12}q8-16 14-4" stroke="#8a5a32" stroke-width="1" fill="none"/>' + ''.join(f'<circle cx="{x+20+i*2.4:.1f}" cy="{y-16-i*1.4:.1f}" r="1.6" fill="{cs[i%6]}"/>' for i in range(5))
RECIPES[:0] = [
 ('ss-sick-not-work-related-pay', 'w28months', (-20, 380), lambda: BG('gov', 'L') + big(daydial(124, '3', 'เดือน', 146, '#3d7ea6'), 124, 1.1) + sign2(226, 'ส่งสมทบ', 'ครบ 3 เดือนก่อนป่วย', '#3d7ea6')),
 ('ss-sick-not-work-related-pay', 'w28hospital', (-20, 380), lambda: BG('outdoor', 'R') + big(ambulance(242), 242, 0.95) + sign2(124, 'ค่ารักษา ค่ายา', 'ค่ารถพยาบาล', '#2e8a6a')),
 ('ss-sick-not-work-related-pay', 'w28income', (-20, 380), lambda: BG('home', 'L') + big(teaktable(194, 146, 64) + medcert(184, 118) + label(212, 100, 'ได้ 50%', bg='#2e8a6a', fg='#fff', fs=6.5), 194, 0.9) + sign2(284, 'แพทย์สั่งหยุด', 'ได้เงินทดแทน 50%', '#2e8a6a')),
 ('public-land-no-claim', 'pzriver', (-20, 380), lambda: BG('outdoor', 'L') + big(boat(124) + label(124, 92, 'ที่ชายตลิ่ง', bg='#3d7ea6', fg='#fff', fs=6), 124, 1.05) + sign2(226, 'ที่ชายตลิ่ง ทางน้ำ', 'เป็นสาธารณสมบัติ', '#3d7ea6')),
 ('public-land-no-claim', 'pzshack', (-20, 380), lambda: BG('home', 'R') + big(tinshed(206, 146, 70) + label(241, 90, 'อยู่มา 30 ปี', bg='#c0392b', fg='#fff', fs=6), 241, 1.0) + sign2(124, 'อยู่นานแค่ไหน', 'ก็อ้างอายุความไม่ได้', '#c0392b')),
 ('public-land-no-claim', 'pzoffice', (-20, 380), lambda: BG('gov', 'L') + big(govbuilding(150, 146, 88) + label(194, 54, 'ยึดไม่ได้', bg='#c0392b', fg='#fff', fs=6), 194, 0.8) + sign2(284, 'ชนะคดีแล้ว', 'ยึดทรัพย์แผ่นดินไม่ได้', '#c0392b')),
 ('renew-contract-gaps-count-service', 'w27renew', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 64) + doc2(108, 86, 'สัญญา 1', '#3d7ea6') + doc2(140, 86, 'สัญญา 2', '#3d7ea6') + label(124, 124, 'นับรวม', bg='#2e8a6a', fg='#fff', fs=5.6), 124, 1.05) + sign2(226, 'เว้นช่วงต่อสัญญา', 'อายุงานยังนับรวม', '#3d7ea6')),
 ('renew-contract-gaps-count-service', 'w27switch', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 60) + hardhat(230, 118) + label(256, 96, 'หน้าที่ใหม่', bg='#2e8a6a', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'เปลี่ยนหน้าที่', 'อายุงานยังนับรวม', '#2e8a6a')),
 ('renew-contract-gaps-count-service', 'w27severance', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(194, 146, 64) + coinstacks(184, 118) + label(212, 100, '≥ 120 วัน', bg='#e07f1f', fg='#fff', fs=6), 194, 0.95) + sign2(284, 'อายุงานครบ 120 วัน', 'มีค่าชดเชย', '#e07f1f')),
 ('land-charge-income', 'hxfield', (-20, 380), lambda: BG('outdoor', 'L') + big(ricefield2(124) + label(124, 92, 'ตลอดชีวิตผู้รับ', bg='#7a5ab0', fg='#fff', fs=6), 124, 1.05) + sign2(226, 'ไม่กำหนดเวลา', 'อยู่ตลอดชีวิตผู้รับ', '#7a5ab0')),
 ('land-charge-income', 'hxdesk', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(240, 146, 60) + pinkbook(232, 118) + label(256, 96, 'โอนไม่ได้', bg='#c0392b', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'ภาระติดพัน', 'โอนไม่ได้แม้ทางมรดก', '#c0392b')),
 ('land-charge-income', 'hxcourt', (-20, 380), lambda: BG('court', 'L') + big(teaktable(182, 146, 56) + gavel(174, 118) + label(194, 98, 'ตั้งผู้รักษาทรัพย์', bg='#3d7ea6', fg='#fff', fs=5.4), 182, 0.85)),
 ('good-faith-acquirer', 'zkcar', (-20, 380), lambda: BG('condo', 'L') + big(usedcar(114, 146, '#2e8a6a') + label(114, 88, 'ซื้อสุจริต', bg='#2e8a6a', fg='#fff', fs=6), 114, 0.9) + sign2(226, 'ซื้อสุจริต เสียเงินซื้อ', 'สิทธิไม่เสีย', '#2e8a6a')),
 ('good-faith-acquirer', 'zkshop', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 60) + cashstack(232, 118, '฿') + receiptlong(256, 118), 240, 1.15) + sign2(124, 'รับเงินโดยสุจริต', 'ไม่ต้องคืนเงินนั้น', '#2e8a6a')),
 ('good-faith-acquirer', 'zkhall', (-20, 380), lambda: BG('court', 'L') + big(auctionsign(184), 194, 0.85) + sign2(284, 'ซื้อจากขายทอดตลาด', 'สิทธิไม่เสีย', '#3d7ea6')),
 ('manager-sales-no-overtime-pay', 'w26title', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + nameplate(108, 118, 'ผู้จัดการ') + magnifier2(146, 118, 'อำนาจจริง'), 124, 1.15) + sign2(226, 'ชื่อตำแหน่งไม่พอ', 'ต้องดูอำนาจจริง', '#7a5ab0')),
 ('manager-sales-no-overtime-pay', 'w26sales', (-20, 380), lambda: BG('condo', 'R') + big(teaktable(240, 146, 60) + coinstacks(232, 118) + label(256, 96, 'ค่าคอม', bg='#e07f1f', fg='#fff', fs=6.5), 240, 1.15) + sign2(124, 'เซลส์รับค่าคอม', 'ไม่ได้ค่าโอที', '#e07f1f')),
 ('manager-sales-no-overtime-pay', 'w26holiday', (-20, 380), lambda: BG('home', 'L') + big(teaktable(194, 146, 70) + holidaycal(194, 118), 194, 0.8) + sign2(284, 'ตกลงจ่ายสูงกว่า', 'ต้องจ่ายตามนั้น', '#2e8a6a')),
 ('homework-beads-unpaid', 'hwtable', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(124, 146, 60) + beadtray(124, 118), 124, 1.2) + sign2(226, 'ทำงานที่บ้าน', 'ก็มีกฎหมายดูแล', '#3d7ea6')),
 ('homework-beads-unpaid', 'hwcount', (-20, 380), lambda: BG('warehouse', 'R') + big(sealedcrates(208) + label(242, 102, 'ส่งงาน 500 ชิ้น', bg='#e07f1f', fg='#fff', fs=6), 242, 1.1) + sign2(124, 'ส่งงานแล้ว', 'ต้องได้ค่าแรง', '#e07f1f')),
 ('homework-beads-unpaid', 'hwnext', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 64) + doc2(106, 86, 'จดจำนวนชิ้น', '#2e8a6a') + beadtray(144, 118), 124, 1.05) + sign2(226, 'จดจำนวนชิ้น', 'ทุกครั้งที่ส่งงาน', '#2e8a6a')),
]

# ชุด v103 (เรื่อง 125–129 ที่เหลือ)
RECIPES[:0] = [
 ('personal-leave-child-doctor', 'plslip', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + medcert(232, 118) + label(256, 96, 'ได้ค่าจ้าง', bg='#2e8a6a', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'ลากิจ 2 วันแรก', 'ต้องได้ค่าจ้าง', '#2e8a6a')),
 ('personal-leave-child-doctor', 'plmix', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 64) + doc2(108, 86, 'ลากิจ', '#3d7ea6') + doc2(140, 86, 'ลาป่วย', '#e07f1f') + label(124, 124, 'เลือกให้ถูก', bg='#3d7ea6', fg='#fff', fs=5.6), 124, 1.05) + sign2(226, 'เลือก', 'ประเภทลาให้ถูก', '#3d7ea6')),
 ('work-rules-late-fine-line', 'wrline', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 60) + megaphone(232, 118) + doc2(260, 88, 'ระเบียบใหม่', '#e07f1f'), 240, 1.1) + sign2(124, 'แก้ระเบียบ', 'ต้องประกาศให้รู้', '#e07f1f')),
 ('work-rules-late-fine-line', 'wrcalm', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(124, 146, 60) + doc2(108, 86, 'ข้อบังคับ', '#3d7ea6') + magnifier2(146, 118, 'ฉบับจริง'), 124, 1.1) + sign2(226, 'ขอดู', 'ข้อบังคับฉบับจริง', '#3d7ea6')),
 ('salary-paid-late-interest', 'slpayday', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(124, 146, 60) + bigcal(99, 74, 'เงินเดือน', ('25',)), 124, 1.05) + sign2(226, 'ค่าจ้าง', 'ต้องจ่ายตามกำหนด', '#3d7ea6')),
 ('salary-paid-late-interest', 'slinterest', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(240, 146, 60) + coinstacks(232, 118) + label(256, 94, '15% ต่อปี', bg='#c0392b', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'จ่ายช้า', 'ดอกเบี้ย 15% ต่อปี', '#c0392b')),
 ('salary-paid-late-interest', 'slask', (-20, 380), lambda: BG('outdoor', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 118, 'เงินเข้า 25'), 124, 1.05) + sign2(226, 'จดวันเงินเข้า', 'ทุกเดือน', '#2e8a6a')),
 ('suspended-during-investigation-pay', 'w25order', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + doc2(112, 86, 'ข้อบังคับ: พักงาน', '#7a5ab0') + stamp(146, 116, '#7a5ab0'), 124, 1.05) + sign2(226, 'สั่งพักงาน', 'ต้องมีข้อบังคับรองรับ', '#7a5ab0')),
 ('suspended-during-investigation-pay', 'w25half', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + cashstack(232, 118, '½') + label(256, 94, '≥ 50%', bg='#e07f1f', fg='#fff', fs=6.5), 240, 1.15) + sign2(124, 'ระหว่างพักงาน', 'ได้อย่างน้อยครึ่งหนึ่ง', '#e07f1f')),
 ('suspended-during-investigation-pay', 'w25clear', (-20, 380), lambda: BG('court', 'L') + big(teaktable(194, 146, 64) + coinstacks(184, 118) + label(212, 100, 'เต็ม + ดอกเบี้ย', bg='#2e8a6a', fg='#fff', fs=5.6), 194, 0.9) + sign2(284, 'สอบแล้วไม่ผิด', 'ได้เต็มพร้อมดอกเบี้ย', '#2e8a6a')),
 ('abandoned-items-animals', 'rwcurb', (-20, 380), lambda: BG('outdoor', 'L') + big(sofa2(124, 146, '#c8a070', 76) + label(124, 80, 'ทิ้งแล้ว', bg='#5a5f6a', fg='#fff', fs=6), 124, 1.0) + sign2(226, 'เจ้าของตั้งใจทิ้ง', 'ของนั้นไม่มีเจ้าของ', '#5a5f6a')),
 ('abandoned-items-animals', 'rwforest', (-20, 380), lambda: BG('outdoor', 'L') + big(goat(190) + label(190, 108, 'ผู้ทำเป็นเจ้าของ', bg='#2e8a6a', fg='#fff', fs=5.6), 190, 1.4)),
 ('heavy-lifting-women-hazard-work', 'w24sack', (-20, 380), lambda: BG('warehouse', 'L') + big(sealedcrates(90) + label(124, 104, 'น้ำหนักมีเพดาน', bg='#e07f1f', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'ยกของหนัก', 'มีเพดานน้ำหนัก', '#e07f1f')),
 ('heavy-lifting-women-hazard-work', 'w24scaffold', (-20, 380), lambda: BG('condo', 'R') + big(scaffold(204, 146, 74, 80) + label(241, 56, 'ห้ามหญิงทำ', bg='#c0392b', fg='#fff', fs=6), 241, 1.0) + sign2(124, 'นั่งร้านสูง 10 เมตร', 'ห้ามหญิงทำ', '#c0392b')),
 ('heavy-lifting-women-hazard-work', 'w24night', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(194, 146, 64) + digiclock(194, 100, '00:30'), 194, 0.9) + sign2(284, 'กะหลังเที่ยงคืน', 'สั่งเปลี่ยนได้', '#7a5ab0')),
 ('mixed-materials-ownership', 'mzsite', (-20, 380), lambda: BG('home', 'L') + big(cementbags(92) + label(124, 104, 'วัสดุของคนอื่น', bg='#7a5ab0', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'สร้างในที่ตัวเอง', 'เป็นเจ้าของ แต่ใช้ค่าวัสดุ', '#7a5ab0')),
 ('mixed-materials-ownership', 'mzgold', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 60) + goldtray(240, 118) + label(240, 92, 'หลอมรวมแล้ว', bg='#e0a020', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'รวมกันแยกไม่ได้', 'เป็นเจ้าของรวมตามมูลค่า', '#e0a020')),
 ('mixed-materials-ownership', 'mztailor', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(194, 146, 66) + doc2(178, 92, 'ค่าผ้า 200', '#5a5f6a') + doc2(210, 92, 'ค่าแรง 3,000', '#3d7ea6'), 194, 0.9) + sign2(284, 'ค่าแรงเกินค่าผ้ามาก', 'ช่างเป็นเจ้าของ', '#3d7ea6')),
 ('songkran-holiday-on-day-off', 'sgsunday', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(240, 146, 60) + holidaycal(240, 118), 240, 1.05) + sign2(124, 'สงกรานต์ตรงวันหยุด', 'ต้องหยุดชดเชย', '#3d7ea6')),
 ('songkran-holiday-on-day-off', 'sgcheck', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 118, 'ประกาศวันหยุด'), 124, 1.05) + sign2(226, 'ถ่ายรูป', 'ประกาศวันหยุดเก็บไว้', '#2e8a6a')),
]

# ชุด v104 (เรื่อง 120–124)
RECIPES[:0] = [
 ('pregnant-employee-work-limits', 'w23lift', (-20, 380), lambda: BG('warehouse', 'L') + big(cementbags(92) + label(124, 104, 'เกิน 15 กก. ห้าม', bg='#e07f1f', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'ตั้งครรภ์ ห้ามยกของ', 'เกิน 15 กิโล', '#e07f1f')),
 ('pregnant-employee-work-limits', 'w23night', (-20, 380), lambda: BG('condo', 'R') + big(teaktable(240, 146, 60) + digiclock(240, 98, '22:00') + label(240, 90, 'ห้าม OT', bg='#7a5ab0', fg='#fff', fs=6), 240, 1.1) + sign2(124, 'ห้ามกะดึก', 'โอที และวันหยุด', '#7a5ab0')),
 ('pregnant-employee-work-limits', 'w23doctor', (-20, 380), lambda: BG('home', 'L') + big(teaktable(194, 146, 64) + babybottle(184, 118) + label(212, 100, 'ห้ามเลิกจ้าง', bg='#c0392b', fg='#fff', fs=6), 194, 0.95) + sign2(284, 'ตั้งครรภ์', 'ห้ามเลิกจ้าง', '#c0392b')),
 ('fake-medical-cert-sick-leave', 'fmclinic', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + medcert(112, 118) + stethoscope(144, 118), 124, 1.15) + sign2(226, 'ลาป่วย', 'เท่าที่ป่วยจริง', '#2e8a6a')),
 ('fake-medical-cert-sick-leave', 'fmforged', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + medcert(230, 118) + handcuffs(258, 118) + label(230, 82, 'ใบปลอม', bg='#c0392b', fg='#fff', fs=6), 240, 1.1) + sign2(124, 'ใช้ใบรับรองปลอม', 'ผิดอาญา', '#c0392b')),
 ('labor-inspector-powers-visit', 'w22visit', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + doc2(110, 86, 'บันทึกตรวจ', '#3d7ea6') + digiclock(144, 100, '10:00'), 124, 1.05) + sign2(226, 'พนักงานตรวจแรงงาน', 'เข้าตรวจในเวลาทำการ', '#3d7ea6')),
 ('labor-inspector-powers-visit', 'w22call', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(240, 146, 60) + govenvelope(230, 118) + doc2(258, 88, 'สั่งให้แก้', '#3d7ea6'), 240, 1.1) + sign2(124, 'เรียกชี้แจง', 'และสั่งให้แก้ได้', '#3d7ea6')),
 ('labor-inspector-powers-visit', 'w22appeal', (-20, 380), lambda: BG('court', 'L') + big(teaktable(194, 146, 64) + doc2(180, 92, 'อุทธรณ์', '#7a5ab0') + coinstacks(214, 118), 194, 0.9) + sign2(284, 'อุทธรณ์ได้', 'แต่ต้องทำตามก่อน', '#7a5ab0')),
 ('drunk-at-work-fired', 'ddtest', (-20, 380), lambda: BG('kitchen', 'R') + big(teaktable(240, 146, 60) + doc2(228, 86, 'ผลตรวจ', '#3d7ea6') + doc2(256, 86, 'ข้อบังคับ', '#7a5ab0'), 240, 1.05) + sign2(124, 'ขอดู', 'ผลตรวจและข้อบังคับ', '#3d7ea6')),
 ('workplace-fight-fired', 'wfline', (-20, 380), lambda: BG('outdoor', 'L') + big(bigstop(124, 146, 'ห้ามต่อย'), 124, 0.95) + sign2(226, 'ต่อยกันในที่ทำงาน', 'มักถือว่าร้ายแรง', '#c0392b')),
 ('workplace-fight-fired', 'wfinjury', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + firstaid(230, 118) + handcuffs(258, 118), 240, 1.15) + sign2(124, 'ต่อยจนบาดเจ็บ', 'ผิดอาญาด้วย', '#c0392b')),
 ('employee-welfare-fund-claim', 'w21fund', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + piggy(114, 118) + coinstacks(146, 118) + label(124, 84, 'กองทุนสงเคราะห์', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.1) + sign2(226, 'กองทุนสงเคราะห์', 'ช่วยลูกจ้าง', '#2e8a6a')),
 ('employee-welfare-fund-claim', 'w21paid', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(240, 146, 60) + doc2(228, 86, 'ระเบียบกองทุน', '#3d7ea6') + cashstack(258, 118, '฿'), 240, 1.05) + sign2(124, 'จ่ายตาม', 'ระเบียบของกองทุน', '#3d7ea6')),
 ('employee-welfare-fund-claim', 'w21chase', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(194, 146, 64) + coinstacks(184, 118) + label(212, 100, '+15%', bg='#c0392b', fg='#fff', fs=7), 194, 0.95) + sign2(284, 'รัฐไล่เบี้ยนายจ้าง', 'บวกดอก 15%', '#c0392b')),
 ('work-rules-english-only', 'wehandbook', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(124, 146, 64) + doc2(108, 86, 'English', '#5a5f6a') + doc2(140, 86, 'ฉบับไทย', '#2e8a6a'), 124, 1.05) + sign2(226, '10 คนขึ้นไป', 'ต้องมีฉบับไทย', '#2e8a6a')),
 ('work-rules-english-only', 'wewarning', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 60) + doc2(232, 86, 'English only', '#5a5f6a') + label(256, 100, 'ขอฉบับไทย', bg='#e07f1f', fg='#fff', fs=6), 240, 1.05) + sign2(124, 'ก่อนเซ็น', 'ขอฉบับภาษาไทย', '#e07f1f')),
 ('labor-inspector-complaint-steps', 'w20form', (-20, 380), lambda: BG('home', 'L') + big(daydial(124, '60', 'วัน', 146, '#3d7ea6'), 124, 1.1) + sign2(226, 'เจ้าหน้าที่ต้องสั่ง', 'ภายใน 60 วัน', '#3d7ea6')),
 ('labor-inspector-complaint-steps', 'w20order', (-20, 380), lambda: BG('outdoor', 'R') + big(daydial(240, '30', 'วัน', 146, '#e07f1f'), 240, 1.05) + sign2(124, 'คำสั่งให้จ่าย', 'ภายใน 30 วัน', '#e07f1f')),
 ('welfare-committee-50staff', 'w19table', (-20, 380), lambda: BG('office', 'L') + big(shopcrowd(124, 146, 5) + label(124, 64, '≥ 50 คน', bg='#3d7ea6', fg='#fff', fs=6.5), 124, 0.95) + sign2(226, 'ลูกจ้าง 50 คน', 'ต้องมีกรรมการสวัสดิการ', '#3d7ea6')),
 ('welfare-committee-50staff', 'w19canteen', (-20, 380), lambda: BG('kitchen', 'R') + big(teaktable(240, 146, 64) + bowls(230, 116, 2) + label(240, 88, 'โรงอาหาร', bg='#2e8a6a', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'กรรมการ', 'ตรวจดูสวัสดิการได้', '#2e8a6a')),
 ('welfare-committee-50staff', 'w19clock', (-20, 380), lambda: BG('condo', 'L') + big(daydial(194, '3', 'เดือน', 146, '#7a5ab0'), 194, 0.95) + sign2(284, 'ประชุม', 'อย่างน้อยทุก 3 เดือน', '#7a5ab0')),
]

# ชุด v105 (เรื่อง 114–120)
RECIPES[:0] = [
 ('employee-post-criticize-company', 'eppost', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 118, 'โพสต์ระบาย'), 124, 1.05) + sign2(226, 'โพสต์ว่าบริษัท', 'ความผิดดูที่ข้อความ', '#7a5ab0')),
 ('employee-post-criticize-company', 'epdefame', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + megaphone(232, 118) + doc2(260, 88, 'ข่าวลือ', '#c0392b'), 240, 1.1) + sign2(124, 'กล่าวหาลอยๆ', 'เสี่ยงหมิ่นประมาท', '#c0392b')),
 ('ordination-leave-pay-days', 'oltemple', (-20, 380), lambda: BG('outdoor', 'L') + big(temple(124) + label(124, 64, 'ลาบวช', bg='#e0a020', fg='#fff', fs=6.5), 124, 1.05) + sign2(226, 'ลากิจได้', 'อย่างน้อย 3 วัน', '#e0a020')),
 ('ordination-leave-pay-days', 'olpay', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(240, 146, 60) + almsbowl(230, 118) + label(256, 96, '3 วัน/ปี', bg='#2e8a6a', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'จ่ายค่าจ้างเต็ม', 'ไม่เกิน 3 วัน/ปี', '#2e8a6a')),
 ('employee-register-payslip-records', 'w18reg', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + doc2(112, 86, 'ทะเบียนลูกจ้าง', '#3d7ea6') + label(146, 100, '15 วัน', bg='#3d7ea6', fg='#fff', fs=6.5), 124, 1.05) + sign2(226, 'ทำทะเบียนลูกจ้าง', 'ภายใน 15 วัน', '#3d7ea6')),
 ('employee-register-payslip-records', 'w18slip', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 60) + payslips(222, 118) + label(256, 96, 'เซ็นรับ', bg='#2e8a6a', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'จ่ายเงิน', 'ต้องมีเอกสารให้เซ็น', '#2e8a6a')),
 ('employee-register-payslip-records', 'w18box', (-20, 380), lambda: BG('warehouse', 'L') + big(archivebox(182) + archivebox(208, 146) + label(194, 112, 'เก็บ ≥ 2 ปี', bg='#7a5ab0', fg='#fff', fs=6), 194, 1.15) + sign2(284, 'เก็บเอกสาร', 'อย่างน้อย 2 ปี', '#7a5ab0')),
 ('domestic-maid-verbal-hire', 'mdkitchen', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(124, 146, 60) + wok(124, 118) + label(124, 84, 'ตกลงปากเปล่า', bg='#3d7ea6', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'จ้างปากเปล่า', 'ก็เป็นสัญญาจ้าง', '#3d7ea6')),
 ('domestic-maid-verbal-hire', 'mdnotice', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + bigcal(215, 74, 'เงินเดือน', ('30',)), 240, 1.05) + sign2(124, 'บอกเลิกก่อน', 'วันจ่ายเงินเดือน', '#e07f1f')),
 ('social-security-fund-where-money-goes', 'sffund', (-20, 380), lambda: BG('gov', 'L') + big(safe(124) + label(124, 92, 'กองทุนประกันสังคม', bg='#3d7ea6', fg='#fff', fs=5.6), 124, 1.15) + sign2(226, 'เงินสมทบ', 'อยู่ในกองทุนประกันสังคม', '#3d7ea6')),
 ('social-security-fund-where-money-goes', 'sfthree', (-20, 380), lambda: BG('condo', 'R') + big(teaktable(240, 146, 64) + coinstacks(240, 118) + label(240, 90, 'ลูกจ้าง·นายจ้าง·รัฐ', bg='#2e8a6a', fg='#fff', fs=5.4), 240, 1.15) + sign2(124, 'สมทบ', '3 ฝ่าย', '#2e8a6a')),
 ('labour-central-court-six-provinces', 'lccentral', (-20, 380), lambda: BG('court', 'L') + big(teaktable(124, 146, 60) + thaimap(102, 64) + label(140, 74, 'ศาลแรงงานกลาง', bg='#3d7ea6', fg='#fff', fs=5.4), 124, 1.05) + sign2(226, 'ปทุมธานี', 'อยู่ศาลแรงงานกลาง', '#3d7ea6')),
 ('labour-central-court-six-provinces', 'lchome', (-20, 380), lambda: BG('outdoor', 'R') + big(busstop(242) + label(242, 74, 'ศาลใกล้บ้าน', bg='#e07f1f', fg='#fff', fs=6), 242, 0.95) + sign2(124, 'ฟ้องศาลใกล้บ้าน', 'ต้องแสดงว่าสะดวก', '#e07f1f')),
 ('child-residence-custody-stepparent', 'n55agree', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 64) + doc2(108, 86, 'บันทึกหย่า', '#7a5ab0') + doc2(140, 86, 'ลูกอยู่กับใคร', '#3d7ea6'), 124, 1.05) + sign2(226, 'หย่ายินยอม', 'เขียนตกลงเรื่องลูก', '#7a5ab0')),
 ('labour-court-record-read-fingerprint', 'lrread', (-20, 380), lambda: BG('court', 'L') + big(teaktable(124, 146, 60) + doc2(112, 86, 'บันทึกคำเบิกความ', '#3d7ea6') + label(146, 100, 'อ่านให้ฟัง', bg='#3d7ea6', fg='#fff', fs=5.6), 124, 1.05) + sign2(226, 'ขอให้', 'อ่านบันทึกให้ฟัง', '#3d7ea6')),
 ('labour-court-record-read-fingerprint', 'lrfix', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + doc2(230, 86, 'บันทึก', '#e07f1f') + magnifier2(258, 118, 'ไม่ตรง'), 240, 1.05) + sign2(124, 'ไม่ตรง', 'ขอแก้ก่อนลงชื่อ', '#e07f1f')),
 ('child-out-of-wedlock-claim-father-house', 'n54sold', (-20, 380), lambda: BG('outdoor', 'R') + big(bungalow(240) + shield(276, 104, '#2e8a6a') + label(240, 60, 'ซื้อสุจริต', bg='#2e8a6a', fg='#fff', fs=6), 244, 0.95) + sign2(124, 'คนซื้อสุจริต', 'ไม่ถูกกระทบ', '#2e8a6a')),
 ('child-out-of-wedlock-claim-father-house', 'n54proof', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(194, 146, 64) + doc2(194, 92, 'หนังสือรับรองบุตร', '#3d7ea6'), 194, 0.9) + sign2(284, 'มีเอกสารของพ่อ', 'ถือว่าเป็นลูก', '#3d7ea6')),
 ('labour-witness-summons-self-serve', 'lwcourt', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + lawbooks(124, 118) + label(124, 82, 'ป.วิ.แพ่ง', bg='#7a5ab0', fg='#fff', fs=6.5), 124, 1.15) + sign2(226, 'ศาลแรงงาน', 'ใช้ ป.วิ.แพ่งได้', '#7a5ab0')),
 ('labour-witness-summons-self-serve', 'lwdaylight', (-20, 380), lambda: BG('kitchen', 'R') + big(teaktable(240, 146, 60) + govenvelope(230, 118) + label(256, 96, 'กลางวันเท่านั้น', bg='#e07f1f', fg='#fff', fs=5.6), 240, 1.15) + sign2(124, 'ส่งหมายพยาน', 'ตอนกลางวันเท่านั้น', '#e07f1f')),
 ('buy-house-owned-by-minor-court-permission', 'n53sell', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + pinkbook(112, 118) + gavel(146, 118) + label(124, 84, 'ศาลอนุญาต', bg='#c0392b', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'ขายบ้านของเด็ก', 'ต้องให้ศาลอนุญาต', '#c0392b')),
 ('buy-house-owned-by-minor-court-permission', 'n53buyer', (-20, 380), lambda: BG('court', 'L') + big(teaktable(194, 146, 64) + doc2(180, 92, 'คำสั่งศาล', '#2e8a6a') + magnifier2(214, 118, 'ขอดู'), 194, 0.9) + sign2(284, 'ซื้อบ้านของเด็ก', 'ขอดูคำสั่งศาล', '#2e8a6a')),
]

# ชุด v106 (เรื่อง 106–113)
RECIPES[:0] = [
 ('sale-redemption-built-house-redeemed', 'n52redeem', (-20, 380), lambda: BG('outdoor', 'L') + big(bungalow(124) + label(124, 60, 'สร้างบนที่ขายฝาก', bg='#7a5ab0', fg='#fff', fs=5.6), 124, 0.95) + sign2(226, 'ที่ดินมีเงื่อนไข', 'ใช้หลักลาภมิควรได้', '#7a5ab0')),
 ('boss-asks-false-testimony-confess', 'bfconfess', (-20, 380), lambda: BG('court', 'R') + big(witnessbox(242) + label(242, 96, 'บอกความจริง', bg='#2e8a6a', fg='#fff', fs=6), 242, 1.1) + sign2(124, 'แจ้งความจริง', 'ก่อนศาลพิพากษา', '#2e8a6a')),
 ('labour-case-missed-hearing-7days', 'lhmiss', (-20, 380), lambda: BG('gov', 'R') + big(emptychairs(212, 3) + label(240, 92, 'ไม่มา ไม่แจ้ง', bg='#c0392b', fg='#fff', fs=6), 240, 1.05) + sign2(124, 'ไม่มาไม่แจ้ง', 'คดีถูกจำหน่าย', '#c0392b')),
 ('divorce-pending-who-stays-house', 'n51sold', (-20, 380), lambda: BG('home', 'R') + big(bungalow(242) + label(242, 60, 'แอบขายหนี', bg='#c0392b', fg='#fff', fs=6), 242, 0.95) + sign2(124, 'ขายบ้านหนี', 'ถือเสมือนยังอยู่', '#c0392b')),
 ('divorce-pending-who-stays-house', 'n51split', (-20, 380), lambda: BG('condo', 'L') + big(splithouse(194, 146, 'ครึ่งหนึ่ง', 'ครึ่งหนึ่ง'), 194, 0.85) + sign2(284, 'หย่าแล้ว', 'แบ่งสินสมรสเท่ากัน', '#7a5ab0')),
 ('minister-order-end-strike', 'msreplace', (-20, 380), lambda: BG('warehouse', 'R') + big(bigstop(244, 146, 'ห้ามขัดขวาง'), 244, 0.85) + sign2(124, 'นายจ้างส่งคนแทน', 'ห้ามขัดขวาง', '#c0392b')),
 ('co-owners-shared-servitude-path', 'n50brother', (-20, 380), lambda: BG('outdoor', 'L') + big(oldpath(116, 146, 'ใช้ร่วมกัน'), 124, 1.05) + sign2(226, 'คนหนึ่งใช้ทาง', 'ถือว่าทุกคนใช้', '#3d7ea6')),
 ('co-owners-shared-servitude-path', 'n50tenyears', (-20, 380), lambda: BG('outdoor', 'R') + big(daydial(240, '10', 'ปี', 146, '#2e8a6a'), 240, 1.05) + sign2(124, 'ใช้เป็นทาง 10 ปี', 'ได้ภาระจำยอม', '#2e8a6a')),
 ('sell-marital-house-spouse-refuses', 'n49refuse', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + pinkbook(110, 118) + doc2(142, 88, 'ขอศาลอนุญาต', '#3d7ea6'), 124, 1.1) + sign2(226, 'คู่สมรสไม่ยอมเซ็น', 'ขอศาลอนุญาตแทน', '#3d7ea6')),
 ('sell-marital-house-spouse-refuses', 'n49unable', (-20, 380), lambda: BG('gov', 'R') + big(hospitalbed(240) + label(240, 90, 'ศาลสั่งแทน', bg='#3d7ea6', fg='#fff', fs=6), 240, 1.1) + sign2(124, 'ให้ความยินยอมไม่ได้', 'ศาลสั่งแทน', '#3d7ea6')),
 ('sell-marital-house-spouse-refuses', 'n49secret', (-20, 380), lambda: BG('court', 'L') + big(teaktable(194, 146, 64) + doc2(180, 92, 'เพิกถอน', '#c0392b') + hourglass(214, 118), 194, 0.9) + sign2(284, 'แอบขาย', 'ฟ้องเพิกถอนใน 1 ปี', '#c0392b')),
 ('employee-council-name-misuse', 'ecflyer', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + doc2(112, 86, 'ใบปลิวสภาฯ', '#7a5ab0') + label(146, 100, 'ต้องจดทะเบียน', bg='#7a5ab0', fg='#fff', fs=5.4), 124, 1.05) + sign2(226, 'ใช้ชื่อสภาลูกจ้าง', 'ต้องจดตามกฎหมาย', '#7a5ab0')),
 ('employee-council-name-misuse', 'ecstate', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(240, 146, 64) + handshake2(240, 118) + label(240, 86, 'สหพันธ์', bg='#2e8a6a', fg='#fff', fs=6), 240, 1.05) + sign2(124, 'สหพันธ์รัฐวิสาหกิจ', 'เข้าร่วมได้', '#2e8a6a')),
 ('neighbor-overhang-airspace-ac', 'n48remove', (-20, 380), lambda: BG('condo', 'R') + big(fence(204, 278, 146, '#d8c8a8') + ac_unit(232, 92) + label(244, 80, 'ยื่นเข้ามา', bg='#e07f1f', fg='#fff', fs=6), 240, 1.1) + sign2(124, 'สอดเข้ามาโดยมิชอบ', 'ขัดขวางได้', '#e07f1f')),
 ('lay-judge-employee-workday', 'ljcourtday', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 60) + gavel(232, 118) + label(256, 96, '= วันทำงาน', bg='#2e8a6a', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'วันไปศาล', 'นับเป็นวันทำงาน', '#2e8a6a')),
 ('used-house-hidden-defect-one-year', 'n47leak', (-20, 380), lambda: BG('home', 'L') + big(leakstain(124, 70) + pail(124) + label(150, 116, 'ซ่อนอยู่', bg='#e07f1f', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'ชำรุดซ่อนอยู่', 'ผู้ขายรับผิด', '#e07f1f')),
 ('used-house-hidden-defect-one-year', 'n47year', (-20, 380), lambda: BG('kitchen', 'L') + big(daydial(194, '1', 'ปี', 146, '#c0392b'), 194, 0.9) + sign2(284, 'พบชำรุด', 'ฟ้องภายใน 1 ปี', '#c0392b')),
 ('inherit-land-register-heir-30-days', 'n46single', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + doc2(112, 86, 'ประกาศมรดก', '#3d7ea6') + label(146, 100, '30 วัน', bg='#3d7ea6', fg='#fff', fs=6.5), 124, 1.05) + sign2(226, 'ยื่นหลักฐานมรดก', 'ประกาศ 30 วัน', '#3d7ea6')),
 ('inherit-land-register-heir-30-days', 'n46deed', (-20, 380), lambda: BG('kitchen', 'R') + big(teaktable(240, 146, 60) + pinkbook(232, 118) + label(256, 96, 'อยู่กับพี่', bg='#e07f1f', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'โฉนดอยู่กับพี่', 'เรียกคืนได้', '#e07f1f')),
 ('bank-outsource-staff-branch-hours', 'w40hours', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(124, 146, 60) + digiclock(124, 98, '08:30') + label(124, 90, 'ธปท. กำหนด', bg='#3d7ea6', fg='#fff', fs=6), 124, 1.1) + sign2(226, 'วันเวลาเปิดสาขา', 'ธปท. กำหนด', '#3d7ea6')),
 ('bank-outsource-staff-branch-hours', 'w40notice', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + doc2(124, 86, 'เปิด 08:30–15:30', '#2e8a6a'), 124, 1.1) + sign2(226, 'เวลาเปิด-ปิด', 'ต้องติดประกาศ', '#2e8a6a')),
 ('insurer-director-qualification-banned', 'w39double', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + nameplate(108, 118, 'บริษัท A') + nameplate(142, 118, 'บริษัท B') + label(124, 90, 'ห้ามนั่งสองที่', bg='#c0392b', fg='#fff', fs=5.6), 124, 1.15) + sign2(226, 'กรรมการสองบริษัท', 'ห้าม', '#c0392b')),
 ('insurer-director-qualification-banned', 'w39politic', (-20, 380), lambda: BG('court', 'L') + big(podiummic(120) + label(124, 70, 'ตำแหน่งการเมือง', bg='#c0392b', fg='#fff', fs=5.6), 124, 1.0) + sign2(226, 'ตำแหน่งการเมือง', 'ต้องห้าม', '#c0392b')),
 ('dangerous-old-building-next-door', 'n45lean', (-20, 380), lambda: BG('warehouse', 'L') + big(wornhouse(80) + label(124, 58, 'อาคารอันตราย', bg='#e07f1f', fg='#fff', fs=6), 124, 1.0) + sign2(226, 'อาคารอันตราย', 'เขตสั่งแก้ได้', '#e07f1f')),
 ('dangerous-old-building-next-door', 'n45ignore', (-20, 380), lambda: BG('shop', 'R') + big(scaffold(204, 146, 74, 80) + label(241, 56, 'สั่งรื้อ', bg='#c0392b', fg='#fff', fs=6.5), 241, 1.0) + sign2(124, 'ไม่แก้ไข', 'เขตสั่งรื้อได้', '#c0392b')),
]

# ชุด v107 (เรื่อง 99–105)
RECIPES[:0] = [
 ('insurer-under-control-staff-duty', 'w38hand', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + doc2(110, 86, 'เอกสารบริษัท', '#e07f1f') + stamp(144, 116, '#e07f1f') + label(124, 124, 'ส่งมอบทันที', bg='#e07f1f', fg='#fff', fs=5.4), 124, 1.05) + sign2(226, 'เอกสาร ดวงตรา', 'ส่งมอบทันที', '#e07f1f')),
 ('insurer-under-control-staff-duty', 'w38statement', (-20, 380), lambda: BG('gov', 'L') + big(podiummic(120) + label(124, 70, 'ให้ถ้อยคำ', bg='#3d7ea6', fg='#fff', fs=6), 124, 1.0) + sign2(226, 'คณะกรรมการ', 'เรียกให้ถ้อยคำได้', '#3d7ea6')),
 ('landlord-lockout-remove-tenant-items', 'n43lock', (-20, 380), lambda: BG('condo', 'L') + big(door204(124, 146, 'ห้องเช่า', False) + padlock(134, 116) + label(124, 60, 'เปลี่ยนกุญแจ', bg='#c0392b', fg='#fff', fs=6), 124, 1.0) + sign2(226, 'เปลี่ยนกุญแจขังผู้เช่า', 'อาจเป็นบุกรุก', '#c0392b')),
 ('controlled-bank-executive-pay-cut', 'w37cut', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(124, 146, 60) + cashstack(116, 118, '฿') + label(144, 92, 'ลดได้ ↓', bg='#e07f1f', fg='#fff', fs=6.5), 124, 1.15) + sign2(226, 'ค่าตอบแทนเกินควร', 'สั่งลดได้', '#e07f1f')),
 ('controlled-bank-executive-pay-cut', 'w37fire', (-20, 380), lambda: BG('court', 'L') + big(teaktable(124, 146, 60) + torndoc(104, 84) + label(140, 96, 'เลิกจ้าง', bg='#c0392b', fg='#fff', fs=6), 124, 1.1) + sign2(226, 'ก่อความเสียหาย', 'เลิกจ้างได้', '#c0392b')),
 ('worker-state-office-good-service', 'w36unfair', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + balance2(124, 118), 124, 1.15) + sign2(226, 'เจ้าหน้าที่รัฐ', 'ไม่เลือกปฏิบัติ', '#3d7ea6')),
 ('worker-state-office-good-service', 'w36better', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 118, 'บริการออนไลน์'), 124, 1.05) + sign2(226, 'ธรรมาภิบาล', 'สะดวก รวดเร็ว', '#2e8a6a')),
 ('house-built-not-match-permit-plan', 'n42order', (-20, 380), lambda: BG('home', 'R') + big(daydial(240, '30', 'วัน', 146, '#e07f1f'), 240, 1.05) + sign2(124, 'สั่งให้แก้', 'ไม่น้อยกว่า 30 วัน', '#e07f1f')),
 ('condo-pet-ban-rules-change-vote', 'n41rule', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(124, 146, 60) + doc2(112, 86, 'ข้อบังคับคอนโด', '#7a5ab0') + label(146, 100, 'สัตว์เลี้ยง?', bg='#7a5ab0', fg='#fff', fs=5.6), 124, 1.05) + sign2(226, 'กติกาสัตว์เลี้ยง', 'มาจากข้อบังคับคอนโด', '#7a5ab0')),
 ('condo-pet-ban-rules-change-vote', 'n41notice', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + ballotbox(240, 118) + label(240, 86, 'เกินครึ่ง', bg='#3d7ea6', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'แก้ข้อบังคับ', 'ต้องใช้มติเกินครึ่ง', '#3d7ea6')),
 ('child-education-free-12-years-worker', 'w35small', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + babybottle(110, 118) + gradcap(140, 118) + label(124, 86, 'รัฐดูแล', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.2) + sign2(226, 'เด็กเล็ก', 'รัฐต้องดูแลพัฒนา', '#2e8a6a')),
 ('child-education-free-12-years-worker', 'w35adult', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + lawbooks(124, 118) + label(124, 82, 'เรียนรู้ตลอดชีวิต', bg='#3d7ea6', fg='#fff', fs=5.6), 124, 1.15) + sign2(226, 'ผู้ใหญ่', 'เรียนรู้ตลอดชีวิต', '#3d7ea6')),
 ('legal-aid-worker-lawsuit-poor', 'w34cost', (-20, 380), lambda: BG('court', 'L') + big(teaktable(124, 146, 60) + piggy(118, 118) + label(144, 92, 'ไม่แพงเกิน', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'กระบวนการยุติธรรม', 'ไม่แพงเกินสมควร', '#2e8a6a')),
 ('legal-aid-worker-lawsuit-poor', 'w34shield', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + shield(124, 118, '#3d7ea6'), 124, 1.15) + sign2(226, 'เจ้าหน้าที่', 'ห้ามถูกแทรกแซง', '#3d7ea6')),
 ('found-buried-treasure-own-land', 'n40reward', (-20, 380), lambda: BG('outdoor', 'R') + big(treasurejar(240) + label(240, 96, 'รางวัล 1/3', bg='#e0a020', fg='#fff', fs=6), 240, 1.1) + sign2(124, 'ผู้เก็บได้', 'รางวัลหนึ่งในสาม', '#e0a020')),
 ('media-worker-censor-freedom', 'w33close', (-20, 380), lambda: BG('outdoor', 'L') + big(teaktable(124, 146, 60) + megaphone(124, 118) + label(124, 84, 'ห้ามขู่ปิด', bg='#c0392b', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'ขู่ปิดสื่อ', 'ห้าม', '#c0392b')),
 ('media-worker-censor-freedom', 'w33state', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(124, 146, 60) + newspaper(124, 118, 'สื่อรัฐ'), 124, 1.15) + sign2(226, 'สื่อของรัฐ', 'เสรี + ดูภารกิจ', '#3d7ea6')),
 ('landlord-enter-rental-inspect-repair', 'n39weekly', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + digiclock(124, 98, '10:00') + label(124, 90, 'นัดก่อน', bg='#3d7ea6', fg='#fff', fs=6), 124, 1.1) + sign2(226, 'เจ้าของเข้าตรวจ', 'ในเวลาที่สมควร', '#3d7ea6')),
 ('landlord-enter-rental-inspect-repair', 'n39long', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(194, 146, 64) + wrench(182, 96) + hourglass(212, 118), 194, 0.9) + sign2(284, 'ซ่อมนานเกินควร', 'เลิกเช่าได้', '#c0392b')),
 ('buy-house-with-tenant-lease-binds', 'n38stay', (-20, 380), lambda: BG('outdoor', 'L') + big(bungalow(124) + label(124, 60, 'ผู้เช่ายังอยู่', bg='#2e8a6a', fg='#fff', fs=6), 124, 0.95) + sign2(226, 'โอนบ้านแล้ว', 'สัญญาเช่าไม่จบ', '#2e8a6a')),
 ('buy-house-with-tenant-lease-binds', 'n38long', (-20, 380), lambda: BG('warehouse', 'R') + big(daydial(240, '3', 'ปี', 146, '#e07f1f'), 240, 1.05) + sign2(124, 'ไม่จดทะเบียน', 'บังคับได้ 3 ปี', '#e07f1f')),
 ('buy-house-with-tenant-lease-binds', 'n38check', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(194, 146, 64) + doc2(180, 92, 'สัญญาเช่า', '#3d7ea6') + cashstack(214, 118, '฿'), 194, 0.9) + sign2(284, 'ขอดู', 'สัญญาเช่า + เงินประกัน', '#3d7ea6')),
 ('accused-theft-at-work-presumed-innocent', 'w32label', (-20, 380), lambda: BG('warehouse', 'L') + big(teaktable(124, 146, 60) + handcuffs(116, 118) + label(140, 92, 'ยังไม่ผิด', bg='#7a5ab0', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'ก่อนศาลตัดสิน', 'ห้ามทำเหมือนคนผิด', '#7a5ab0')),
 ('accused-theft-at-work-presumed-innocent', 'w32bail', (-20, 380), lambda: BG('court', 'L') + big(teaktable(124, 146, 60) + doc2(110, 86, 'คำร้องขอประกัน', '#3d7ea6') + coinstacks(146, 118), 124, 1.05) + sign2(226, 'ขอประกันตัว', 'ต้องได้รับการพิจารณา', '#3d7ea6')),
]

# ชุด v108 (เรื่อง 93–98)
RECIPES[:0] = [
 ('forced-labor-assembly-whistleblower-constitution', 'w31assembly', (-20, 380), lambda: BG('outdoor', 'L') + big(protestsign(124, 146, 'ชุมนุมสงบ') + label(124, 72, 'ไม่มีอาวุธ', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.35) + sign2(226, 'ชุมนุม', 'โดยสงบ ไม่มีอาวุธ', '#2e8a6a')),
 ('forced-labor-assembly-whistleblower-constitution', 'w31whistle', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + govenvelope(110, 118) + shield(144, 118, '#3d7ea6'), 124, 1.15) + sign2(226, 'ชี้เบาะแส', 'มีกฎหมายคุ้มครอง', '#3d7ea6')),
 ('boundary-fence-wall-shared-repair', 'n37repair', (-20, 380), lambda: BG('home', 'L') + big(fence(80, 168, 146, '#9a6a3a') + label(124, 112, 'รั้วร่วม', bg='#7a5ab0', fg='#fff', fs=6.5), 124, 1.15) + sign2(226, 'รั้วบนแนวเขต', 'เป็นของรวม', '#7a5ab0')),
 ('boundary-fence-wall-shared-repair', 'n37rebuild', (-20, 380), lambda: BG('outdoor', 'L') + big(fence(152, 236, 146, '#9a6a3a') + label(194, 112, 'ตกลงก่อนรื้อ', bg='#e07f1f', fg='#fff', fs=6), 194, 1.0) + sign2(284, 'ของรวม', 'ควรตกลงก่อนรื้อ', '#e07f1f')),
 ('village-roads-parks-developer-duty', 'n36park', (-20, 380), lambda: BG('condo', 'L') + big(swing(124) + label(124, 88, 'สวนในแผนผัง', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'สวนในแผนผัง', 'เป็นภาระจำยอม', '#2e8a6a')),
 ('village-roads-parks-developer-duty', 'n36handover', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(194, 146, 64) + doc2(180, 92, 'โอนให้นิติฯ', '#3d7ea6') + stamp(212, 116, '#3d7ea6'), 194, 0.9) + sign2(284, 'รับโอนสาธารณูปโภค', 'ผ่านนิติบุคคลหมู่บ้าน', '#3d7ea6')),
 ('bank-employee-leak-customer-secret', 'w30audit', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + lockedfile(124, 118) + label(124, 82, 'ความลับลูกค้า', bg='#c0392b', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'รู้เพราะหน้าที่', 'ห้ามเปิดเผย', '#c0392b')),
 ('bank-employee-leak-customer-secret', 'w30allowed', (-20, 380), lambda: BG('court', 'L') + big(teaktable(124, 146, 60) + govenvelope(110, 118) + doc2(142, 88, 'หมายศาล', '#2e8a6a'), 124, 1.1) + sign2(226, 'ตามหมาย/หน้าที่', 'เปิดเผยได้', '#2e8a6a')),
 ('house-built-over-boundary-encroach', 'n35good', (-20, 380), lambda: BG('outdoor', 'L') + big(bungalow(124) + label(124, 60, 'ล้ำโดยสุจริต', bg='#2e8a6a', fg='#fff', fs=6), 124, 0.95) + sign2(226, 'ล้ำโดยสุจริต', 'บ้านยังเป็นของเรา', '#2e8a6a')),
 ('house-built-over-boundary-encroach', 'n35whole', (-20, 380), lambda: BG('home', 'L') + big(teaktable(194, 146, 64) + coinstacks(184, 118) + label(212, 100, 'ค่าที่ดิน', bg='#e07f1f', fg='#fff', fs=6), 194, 0.95) + sign2(284, 'สร้างผิดแปลง', 'ต้องใช้ค่าที่ดิน', '#e07f1f')),
 ('constitution-worker-rights-equality', 'w29equal', (-20, 380), lambda: BG('gov', 'R') + big(shopcrowd(244, 146, 4) + label(244, 70, 'เท่าเทียม', bg='#3d7ea6', fg='#fff', fs=6), 244, 0.95) + sign2(124, 'เลือกปฏิบัติไม่เป็นธรรม', 'ทำไม่ได้', '#c0392b')),
 ('constitution-worker-rights-equality', 'w29union', (-20, 380), lambda: BG('warehouse', 'L') + big(protestsign(124, 146, 'สหภาพ') + megaphone(150, 140), 128, 1.35) + sign2(226, 'รวมเป็นสหภาพ', 'เป็นเสรีภาพ', '#3d7ea6')),
 ('constitution-worker-rights-equality', 'w29job', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + hardhat(110, 118) + gradcap(142, 118) + label(124, 86, 'เลือกอาชีพได้', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.2) + sign2(226, 'ประกอบอาชีพ', 'เป็นเสรีภาพ', '#2e8a6a')),
 ('developer-contract-controlled-clauses', 'n34what', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(124, 146, 60) + doc2(112, 86, 'สัญญาซื้อขาย', '#3d7ea6') + label(146, 100, 'ตามแบบที่คุม', bg='#3d7ea6', fg='#fff', fs=5.4), 124, 1.05) + sign2(226, 'สัญญาเขียนเอง', 'ต้องตามแบบที่คุม', '#3d7ea6')),
 ('developer-contract-controlled-clauses', 'n34unfair', (-20, 380), lambda: BG('court', 'L') + big(teaktable(194, 146, 64) + torndoc(176, 90) + label(212, 100, 'ถือว่าไม่มี', bg='#c0392b', fg='#fff', fs=6), 194, 0.9) + sign2(284, 'ข้อที่ห้ามใช้', 'ถือว่าไม่มี', '#c0392b')),
 ('caregiver-abandon-elderly-child', 'w28child', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + babybottle(116, 118) + label(140, 92, 'เด็ก ≤ 9 ปี', bg='#c0392b', fg='#fff', fs=6), 124, 1.2) + sign2(226, 'ทอดทิ้งเด็ก ≤ 9 ปี', 'จำคุก ≤ 3 ปี', '#c0392b')),
 ('caregiver-abandon-elderly-child', 'w28result', (-20, 380), lambda: BG('kitchen', 'L') + big(hospitalbed(124) + label(124, 90, 'โทษหนักขึ้น', bg='#c0392b', fg='#fff', fs=6), 124, 1.1) + sign2(226, 'ตายหรือสาหัส', 'โทษหนักขึ้น', '#c0392b')),
 ('work-allowance-tax-exempt', 'w27sso', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + sso_card(116, 118) + label(142, 92, 'ยกเว้นภาษี', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'ประโยชน์ทดแทน', 'ยกเว้นภาษี', '#2e8a6a')),
 ('work-allowance-tax-exempt', 'w27injury', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + taxform(116, 118, 'ภ.ง.ด.') + label(144, 92, 'ยกเว้น', bg='#2e8a6a', fg='#fff', fs=6.5), 124, 1.15) + sign2(226, 'เงินประกันภัย', 'ยกเว้นภาษี', '#2e8a6a')),
 ('condo-committee-call-meeting', 'n33board', (-20, 380), lambda: BG('condo', 'L') + big(shopcrowd(124, 146, 5) + label(124, 64, '3–9 คน · 2 ปี', bg='#3d7ea6', fg='#fff', fs=6), 124, 0.95) + sign2(226, 'กรรมการ 3–9 คน', 'วาระ 2 ปี', '#3d7ea6')),
 ('condo-committee-call-meeting', 'n33duty', (-20, 380), lambda: BG('shop', 'R') + big(daydial(240, '6', 'เดือน', 146, '#7a5ab0'), 240, 1.05) + sign2(124, 'กรรมการต้องประชุม', 'ทุก 6 เดือน', '#7a5ab0')),
 ('outsource-worker-equal-benefit-fund', 'w26audit', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(124, 146, 60) + doc2(112, 86, 'งบกองทุน', '#3d7ea6') + label(146, 100, '120 วัน', bg='#3d7ea6', fg='#fff', fs=6.5), 124, 1.05) + sign2(226, 'งบกองทุน', 'ส่ง สตง. ใน 120 วัน', '#3d7ea6')),
 ('land-title-apply-wrong-issued', 'n32apply', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + pinkbook(116, 118) + label(142, 92, 'ขอออกโฉนด', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'มีสิทธิครอบครอง', 'ขอออกโฉนดได้', '#2e8a6a')),
 ('land-title-apply-wrong-issued', 'n32transfer', (-20, 380), lambda: BG('court', 'R') + big(teaktable(240, 146, 60) + doc2(230, 86, 'น.ส.3 ก.', '#3d7ea6') + label(258, 100, 'โอนได้', bg='#2e8a6a', fg='#fff', fs=6.5), 240, 1.05) + sign2(124, 'รับรองทำประโยชน์แล้ว', 'โอนได้', '#2e8a6a')),
]

# ชุด v109 (เรื่อง 89–92)
def hedgerow(x, y=146, w=90):
    g = shadow(x, y, w*.5, .14)
    g += ''.join(f'<circle cx="{x-w/2+10+i*14:.0f}" cy="{y-16-(i%2)*4}" r="14" fill="{("#4a9a5a","#5aaa6a")[i%2]}"/>' for i in range(int(w/14)))
    return g + f'<rect x="{x-w/2}" y="{y-10}" width="{w}" height="10" fill="#3a8a4a"/>'
RECIPES[:0] = [
 ('split-land-no-road-boundary-tree', 'n31split', (-20, 380), lambda: BG('outdoor', 'L') + big(threeplots(124) + label(124, 70, 'ขอทางผ่านฟรี', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.0) + sign2(226, 'แบ่งแล้วไม่มีทางออก', 'ขอทางผ่านได้ฟรี', '#2e8a6a')),
 ('split-land-no-road-boundary-tree', 'n31agree', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(194, 146, 64) + doc2(180, 92, 'ยกเว้นสิทธิ', '#3d7ea6') + stamp(212, 116, '#3d7ea6'), 194, 0.9) + sign2(284, 'ตกลงยกเว้นสิทธิ', 'ต้องจดทะเบียน', '#3d7ea6')),
 ('rental-aircon-broken-notify-first', 'raheat', (-20, 380), lambda: BG('condo', 'L') + big(ac_unit(124, 70) + drips(118, 92, 3) + label(124, 118, 'แอร์เสีย แจ้งก่อน', bg='#e07f1f', fg='#fff', fs=6), 124, 1.2) + sign2(226, 'ของในห้องเสีย', 'แจ้งเจ้าของก่อน', '#e07f1f')),
 ('minimum-wage-committee-who-sets', 'w25board', (-20, 380), lambda: BG('office', 'R') + big(shopcrowd(244, 146, 3) + label(244, 70, 'สามฝ่าย', bg='#3d7ea6', fg='#fff', fs=6.5), 244, 1.0) + sign2(124, 'คณะกรรมการค่าจ้าง', 'ไตรภาคี ฝ่ายละ 5', '#3d7ea6')),
 ('minimum-wage-committee-who-sets', 'w25vote', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + ballotbox(124, 118) + label(124, 86, 'มติ 2/3', bg='#7a5ab0', fg='#fff', fs=6.5), 124, 1.15) + sign2(226, 'กำหนดค่าแรง', 'มติ 2 ใน 3', '#7a5ab0')),
 ('minimum-wage-committee-who-sets', 'w25welfare', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + certstamp(122, 118), 124, 1.1) + sign2(226, 'แรงงานฝีมือ', 'มีอัตราเฉพาะ', '#2e8a6a')),
 ('tenant-painted-walls-restore', 'tpwall', (-20, 380), lambda: BG('home', 'L') + big(paintset(124) + label(124, 108, 'ขอก่อน', bg='#e07f1f', fg='#fff', fs=6.5), 124, 1.3) + sign2(226, 'ทาสี เจาะผนัง', 'ต้องขอเจ้าของก่อน', '#e07f1f')),
 ('tenant-painted-walls-restore', 'tprestore', (-20, 380), lambda: BG('condo', 'R') + big(paintset(232) + pail(258) + label(244, 106, 'ทำคืนสภาพ', bg='#3d7ea6', fg='#fff', fs=6), 244, 1.25) + sign2(124, 'เจ้าของเรียก', 'ต้องทำคืนสภาพ', '#3d7ea6')),
 ('possession-house-tenant-abandon', 'n30relative', (-20, 380), lambda: BG('home', 'L') + big(bungalow(124) + label(124, 60, 'ญาติอยู่แทน', bg='#2e8a6a', fg='#fff', fs=6), 124, 0.95) + sign2(226, 'ให้ญาติอยู่แทน', 'เรายังครอบครองอยู่', '#2e8a6a')),
 ('labour-lay-judge-object-service', 'w24mail', (-20, 380), lambda: BG('court', 'L') + big(teaktable(124, 146, 60) + nameplate(112, 118, 'ผู้พิพากษาสมทบ') + gavel(146, 118), 124, 1.2) + sign2(226, 'ผู้พิพากษาสมทบ', '= เจ้าพนักงานตุลาการ', '#7a5ab0')),
 ('will-typed-on-phone-video-valid', 'f55note', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 118, 'พินัยกรรมในมือถือ'), 124, 1.05) + sign2(226, 'ไม่ตรงแบบ', 'ไม่เป็นพินัยกรรม', '#c0392b')),
 ('will-typed-on-phone-video-valid', 'f55print', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + doc2(230, 86, 'พินัยกรรม', '#3d7ea6') + label(258, 100, 'พยาน 2 คน', bg='#3d7ea6', fg='#fff', fs=6), 240, 1.05) + sign2(124, 'พิมพ์แล้วเซ็น', 'ต้องมีพยาน 2 คน', '#3d7ea6')),
 ('union-registrar-order-federation', 'w23fed', (-20, 380), lambda: BG('warehouse', 'L') + big(teaktable(124, 146, 64) + handshake2(124, 118) + label(124, 86, '2 สหภาพ', bg='#3d7ea6', fg='#fff', fs=6), 124, 1.05) + sign2(226, '2 สหภาพขึ้นไป', 'รวมเป็นสหพันธ์ได้', '#3d7ea6')),
 ('union-registrar-order-federation', 'w23member', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + receiptlong(116, 118) + label(144, 92, 'ปรับ', bg='#c0392b', fg='#fff', fs=7), 124, 1.15) + sign2(226, 'ฝ่าฝืน', 'มีโทษปรับ', '#c0392b')),
 ('power-attorney-sell-house-limits', 'n29paper', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(124, 146, 60) + doc2(110, 86, 'หนังสือมอบอำนาจ', '#3d7ea6') + pinkbook(146, 118), 124, 1.05) + sign2(226, 'ขายบ้านแทน', 'ต้องมีหนังสือมอบอำนาจ', '#3d7ea6')),
 ('power-attorney-sell-house-limits', 'n29general', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 60) + doc2(232, 86, 'มอบอำนาจทั่วไป', '#5a5f6a') + label(256, 100, 'ขายบ้านไม่ได้', bg='#c0392b', fg='#fff', fs=5.6), 240, 1.05) + sign2(124, 'อำนาจทั่วไป', 'ขายบ้านไม่ได้', '#c0392b')),
 ('power-attorney-sell-house-limits', 'n29exceed', (-20, 380), lambda: BG('court', 'L') + big(teaktable(194, 146, 64) + torndoc(176, 90) + pinkbook(212, 118), 194, 0.9) + sign2(284, 'ทำเกินอำนาจ', 'ไม่ผูกพันเจ้าของ', '#c0392b')),
 ('neighbor-cut-shared-hedge', 'nhstump', (-20, 380), lambda: BG('outdoor', 'L') + big(hedgerow(124) + label(124, 102, 'รั้วต้นไม้ร่วม', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'รั้วต้นไม้แนวเขต', 'เป็นของร่วม', '#2e8a6a')),
 ('neighbor-cut-shared-hedge', 'nhfence', (-20, 380), lambda: BG('outdoor', 'R') + big(fence(204, 280, 146, '#9a6a3a') + label(242, 104, 'ทำรั้วแทน', bg='#e07f1f', fg='#fff', fs=6), 242, 1.15) + sign2(124, 'ตัดไปแล้ว', 'ต้องทำรั้วแทน', '#e07f1f')),
 ('adopt-child-age-consent-register', 'o55niece', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + birthdaycake(116, 118, '25') + label(144, 92, '+15 ปี', bg='#7a5ab0', fg='#fff', fs=6.5), 124, 1.15) + sign2(226, 'ผู้รับบุตรบุญธรรม', 'อายุ 25 + แก่กว่า 15 ปี', '#7a5ab0')),
 ('adopt-child-age-consent-register', 'o55stepchild', (-20, 380), lambda: BG('kitchen', 'R') + big(teaktable(240, 146, 60) + birthdaycake(232, 118, '15') + label(258, 92, 'ยินยอมเอง', bg='#3d7ea6', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'เด็กอายุ 15 ขึ้นไป', 'ต้องยินยอมเอง', '#3d7ea6')),
 ('sso-order-appeal-labour-court', 'w22deny', (-20, 380), lambda: BG('warehouse', 'R') + big(daydial(240, '30', 'วัน', 146, '#e07f1f'), 240, 1.05) + sign2(124, 'ไม่พอใจคำสั่ง สปส.', 'อุทธรณ์ใน 30 วัน', '#e07f1f')),
 ('sso-order-appeal-labour-court', 'w22court', (-20, 380), lambda: BG('court', 'L') + big(teaktable(124, 146, 60) + gavel(116, 118) + label(144, 92, '30 วัน', bg='#c0392b', fg='#fff', fs=6.5), 124, 1.15) + sign2(226, 'แพ้อุทธรณ์', 'ฟ้องศาลใน 30 วัน', '#c0392b')),
 ('sso-order-appeal-labour-court', 'w22stay', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + sso_card(116, 118) + label(142, 92, 'ยังไม่ทุเลา', bg='#7a5ab0', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'ยื่นอุทธรณ์', 'ไม่ทุเลาคำสั่งเอง', '#7a5ab0')),
]

# ชุด v110 (เรื่อง 87–89)
def slopewater(x, y=146):
    return (f'<path d="M{x-50} {y}v-46l100 40v6z" fill="#7ab86a"/><path d="M{x-50} {y-46}l100 40" stroke="#5a9a4a" stroke-width="2"/>'
            f'<path d="M{x-40} {y-38}q20 10 40 14t44 16" stroke="#5aa8d8" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M{x+26} {y-12}l10 4l-4-9" stroke="#3a88c8" stroke-width="2.4" fill="none"/>')
RECIPES[:0] = [
 ('notice-by-line-chat-legal-effect', 'f54lease', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 118, 'แจ้งเลิกเช่าทางไลน์'), 124, 1.05) + sign2(226, 'บอกกล่าวทางไลน์', 'ใช้ได้', '#2e8a6a')),
 ('notice-by-line-chat-legal-effect', 'f54debt', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + doc2(230, 86, 'แคปแชต', '#3d7ea6') + receiptprinter(258, 118), 240, 1.1) + sign2(124, 'ข้อความเรียกดูได้', 'ถือว่าเป็นหนังสือ', '#3d7ea6')),
 ('neighbor-landfill-flood-drain', 'nlslope', (-20, 380), lambda: BG('outdoor', 'L') + big(slopewater(124) + label(104, 84, 'ไหลตามธรรมชาติ', bg='#3d7ea6', fg='#fff', fs=5.6), 124, 1.1) + sign2(226, 'น้ำไหลตามธรรมชาติ', 'ที่ต่ำต้องรับน้ำ', '#3d7ea6')),
 ('neighbor-landfill-flood-drain', 'nldrain', (-20, 380), lambda: BG('outdoor', 'R') + big(water(206, 278, 132) + drain(242, 146) + label(242, 110, 'ขอทางระบาย', bg='#e07f1f', fg='#fff', fs=6), 242, 1.15) + sign2(124, 'น้ำท่วมเสียหาย', 'ขอทำทางระบายได้', '#e07f1f')),
 ('father-register-child-mother-refuses', 'o54notice', (-20, 380), lambda: BG('home', 'L') + big(daydial(124, '60', 'วัน', 146, '#7a5ab0'), 124, 1.1) + sign2(226, 'แม่ไม่ตอบใน 60 วัน', 'ถือว่าไม่ยินยอม', '#7a5ab0')),
 ('father-register-child-mother-refuses', 'o54final', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(194, 146, 64) + doc2(180, 92, 'จดทะเบียนรับบุตร', '#2e8a6a') + stamp(214, 116, '#2e8a6a'), 194, 0.9) + sign2(284, 'จดทะเบียนแล้ว', 'ถอนไม่ได้', '#2e8a6a')),
 ('alluvial-land-bad-faith-build', 'n28bank', (-20, 380), lambda: BG('home', 'L') + big(landplot2(124, 100, 'ที่งอกริมน้ำ') + water(74, 174, 140), 124, 1.0) + sign2(226, 'ที่งอกริมตลิ่ง', 'เป็นของเจ้าของที่ติดตลิ่ง', '#2e8a6a')),
 ('alluvial-land-bad-faith-build', 'n28island', (-20, 380), lambda: BG('gov', 'R') + big(boat(240) + label(240, 92, 'เกาะ = ของแผ่นดิน', bg='#3d7ea6', fg='#fff', fs=5.6), 240, 1.05) + sign2(124, 'เกาะกลางแม่น้ำ', 'เป็นของแผ่นดิน', '#3d7ea6')),
 ('alluvial-land-bad-faith-build', 'n28shed', (-20, 380), lambda: BG('court', 'L') + big(tinshed(160, 146, 68) + label(194, 94, 'ต้องรื้อคืน', bg='#c0392b', fg='#fff', fs=6), 194, 0.85) + sign2(284, 'สร้างโดยไม่สุจริต', 'ต้องรื้อคืน', '#c0392b')),
 ('union-member-retaliation-crime', 'w21threat', (-20, 380), lambda: BG('warehouse', 'L') + big(teaktable(124, 146, 60) + megaphone(124, 118) + label(124, 84, 'ห้ามขู่', bg='#c0392b', fg='#fff', fs=6.5), 124, 1.15) + sign2(226, 'ขู่ให้เข้า/ออกสหภาพ', 'มีความผิด', '#c0392b')),
 ('union-member-retaliation-crime', 'w21merge', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 64) + handshake2(124, 118) + label(124, 86, 'ควบรวม', bg='#3d7ea6', fg='#fff', fs=6.5), 124, 1.05) + sign2(226, 'นายจ้างเดียวกัน', 'ควบรวมสหภาพได้', '#3d7ea6')),
 ('neighbor-septic-pit-boundary', 'nsmeasure', (-20, 380), lambda: BG('home', 'L') + big(pit(110, 146, 50) + fence(140, 176, 146, '#9a6a3a') + label(124, 112, 'ห่าง ≥ 2 เมตร', bg='#e07f1f', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'หลุมโสโครก', 'ห่างแนวเขต 2 เมตร', '#e07f1f')),
 ('neighbor-septic-pit-boundary', 'nsseep', (-20, 380), lambda: BG('condo', 'R') + big(fence(204, 280, 146, '#9a6a3a') + drips(236, 120, 3) + label(242, 104, 'ต้องกันซึม', bg='#c0392b', fg='#fff', fs=6), 242, 1.15) + sign2(124, 'ขุดใกล้แนวเขต', 'ต้องกันน้ำซึม', '#c0392b')),
 ('farm-tenant-dies-sold-sublease', 'n27sold', (-20, 380), lambda: BG('outdoor', 'L') + big(ricefield2(124) + label(124, 92, 'ผู้เช่าทำต่อได้', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.05) + sign2(226, 'ขายนาแล้ว', 'ผู้เช่ายังเช่าต่อได้', '#2e8a6a')),
 ('farm-tenant-dies-sold-sublease', 'n27sub', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(194, 146, 64) + doc2(180, 92, 'สัญญาเช่านา', '#2e8a6a') + label(214, 104, 'ครบฤดู', bg='#2e8a6a', fg='#fff', fs=6), 194, 0.9) + sign2(284, 'เช่าช่วงครบฤดู', 'ขอเป็นผู้เช่าได้', '#2e8a6a')),
 ('deny-paternity-husband-one-year', 'o53apart', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(124, 146, 60) + rings(112, 118) + babybottle(142, 118), 124, 1.2) + sign2(226, 'เกิดระหว่างสมรส', 'ถือว่าเป็นลูกสามี', '#7a5ab0')),
 ('deny-paternity-husband-one-year', 'o53registered', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 60) + doc2(232, 86, 'สูติบัตร', '#3d7ea6') + label(256, 100, 'แจ้งเกิดเอง', bg='#c0392b', fg='#fff', fs=5.6), 240, 1.05) + sign2(124, 'แจ้งเกิดเองว่าเป็นลูก', 'ฟ้องปฏิเสธไม่ได้', '#c0392b')),
 ('deny-paternity-husband-one-year', 'o53deadline', (-20, 380), lambda: BG('kitchen', 'L') + big(daydial(194, '1', 'ปี', 146, '#e07f1f'), 194, 0.9) + sign2(284, 'ฟ้องไม่รับเป็นลูก', 'ใน 1 ปีนับแต่รู้', '#e07f1f')),
 ('account-used-to-order-app-mistake-cancel', 'f53typo', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 118, 'สั่งผิด กดยกเลิก'), 124, 1.05) + sign2(226, 'กรอกผิด', 'แจ้งทันที ถอนได้', '#2e8a6a')),
 ('selling-obscene-clips-group-online', 'f52sell', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + lockedfile(112, 118) + handcuffs(146, 118) + label(124, 84, 'ห้ามขาย', bg='#c0392b', fg='#fff', fs=6.5), 124, 1.15) + sign2(226, 'ขายสิ่งลามก', 'จำคุก ≤ 3 ปี', '#c0392b')),
 ('selling-obscene-clips-group-online', 'f52link', (-20, 380), lambda: BG('warehouse', 'R') + big(teaktable(240, 146, 60) + bigphone2(240, 118, 'แชร์แหล่งซื้อ'), 240, 1.05) + sign2(124, 'บอกแหล่งซื้อ', 'ก็มีความผิด', '#c0392b')),
 ('marriage-fraud-duress-annulment', 'o52fraud', (-20, 380), lambda: BG('court', 'L') + big(teaktable(124, 146, 60) + rings(112, 118) + torndoc(132, 84), 124, 1.15) + sign2(226, 'ถูกหลอกถึงขนาด', 'สมรสเป็นโมฆียะ', '#7a5ab0')),
 ('marriage-fraud-duress-annulment', 'o52duress', (-20, 380), lambda: BG('court', 'R') + big(daydial(240, '1', 'ปี', 146, '#c0392b'), 240, 1.05) + sign2(124, 'ถูกข่มขู่', 'เพิกถอนใน 1 ปีหลังพ้นภัย', '#c0392b')),
 ('marriage-fraud-duress-annulment', 'o52mistake', (-20, 380), lambda: BG('office', 'L') + big(teaktable(194, 146, 64) + rings(184, 118) + label(212, 100, '90 วัน', bg='#e07f1f', fg='#fff', fs=6.5), 194, 0.95) + sign2(284, 'สำคัญผิดตัวคู่สมรส', 'เพิกถอนใน 90 วัน', '#e07f1f')),
]

# ชุด v111 (เรื่อง 84–87)
def wreathstand(x, y=146, t='ค่าทำศพ'):
    return (shadow(x, y, 16, .14) + f'<path d="M{x} {y-50}l-14 50M{x} {y-50}l14 50M{x} {y-50}v50" stroke="#7a5a3a" stroke-width="2.4"/>'
            + wreath(x, y-62).replace('r="14"', 'r="20"') + label(x, y-22, t, bg='#5a5f6a', fg='#fff', fs=6))
RECIPES[:0] = [
 ('lease-ended-still-living-return', 'n26stay', (-20, 380), lambda: BG('condo', 'L') + big(door204(124, 146, 'ห้องเช่า', True) + label(124, 60, 'ยังอยู่ต่อ', bg='#3d7ea6', fg='#fff', fs=6), 124, 1.0) + sign2(226, 'หมดสัญญา เจ้าของเงียบ', 'เป็นเช่าไม่มีกำหนด', '#3d7ea6')),
 ('lease-ended-still-living-return', 'n26return', (-20, 380), lambda: BG('home', 'L') + big(teaktable(194, 146, 64) + bigkey(190, 118, 'คืนห้อง'), 194, 0.9) + sign2(284, 'ไม่มีบันทึกสภาพ', 'ถือว่ารับไปสภาพดี', '#e07f1f')),
 ('essential-service-dispute-committee', 'w20hosp', (-20, 380), lambda: BG('outdoor', 'R') + big(ambulance(242) + label(242, 70, 'กิจการจำเป็น', bg='#3d7ea6', fg='#fff', fs=6), 242, 0.95) + sign2(124, 'กิจการจำเป็น', 'กรรมการตัดสินข้อพิพาท', '#3d7ea6')),
 ('essential-service-dispute-committee', 'w20unfair', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + hardhat(116, 118) + label(142, 92, 'รับกลับ', bg='#2e8a6a', fg='#fff', fs=6.5), 124, 1.15) + sign2(226, 'เลิกจ้างไม่เป็นธรรม', 'สั่งรับกลับได้', '#2e8a6a')),
 ('essential-service-dispute-committee', 'w20inspect', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + doc2(110, 86, 'บันทึกตรวจ', '#7a5ab0') + magnifier2(146, 118, 'ตรวจ'), 124, 1.05) + sign2(226, 'กรรมการ', 'เข้าตรวจได้', '#7a5ab0')),
 ('minor-marriage-parent-consent-void', 'o51consent', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + rings(110, 118) + doc2(142, 88, 'หนังสือยินยอม', '#7a5ab0'), 124, 1.1) + sign2(226, 'ผู้เยาว์จะสมรส', 'ต้องได้ความยินยอม', '#7a5ab0')),
 ('minor-marriage-parent-consent-void', 'o51court', (-20, 380), lambda: BG('court', 'R') + big(teaktable(240, 146, 60) + rings(230, 118) + gavel(258, 118) + label(240, 86, 'ขอศาลอนุญาต', bg='#3d7ea6', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'พ่อแม่ไม่ยอม', 'ขอศาลอนุญาตได้', '#3d7ea6')),
 ('minor-marriage-parent-consent-void', 'o51void', (-20, 380), lambda: BG('gov', 'L') + big(daydial(194, '1', 'ปี', 146, '#c0392b'), 194, 0.9) + sign2(284, 'ไม่ได้ยินยอม', 'เพิกถอนได้ใน 1 ปี', '#c0392b')),
 ('labour-court-lay-judge-no-local-court', 'w19layjudge', (-20, 380), lambda: BG('court', 'L') + big(teaktable(124, 146, 64) + nameplate(108, 118, 'ฝ่ายลูกจ้าง') + nameplate(142, 118, 'ฝ่ายนายจ้าง'), 124, 1.25) + sign2(226, 'ผู้พิพากษาสมทบ', 'ตัวแทนสองฝ่าย', '#3d7ea6')),
 ('labour-court-lay-judge-no-local-court', 'w19silent', (-20, 380), lambda: BG('warehouse', 'L') + big(witnessbox(124) + label(124, 96, 'ศาลเรียกพยาน', bg='#7a5ab0', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'จำเลยเงียบ', 'ศาลเรียกพยานเองได้', '#7a5ab0')),
 ('fake-news-panic-share-online', 'f51dam', (-20, 380), lambda: BG('outdoor', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 118, 'เขื่อนแตกแล้ว!') , 124, 1.05) + sign2(226, 'แกล้งบอกความเท็จ', 'คนแตกตื่น = ผิด', '#c0392b')),
 ('fake-news-panic-share-online', 'f51mom', (-20, 380), lambda: BG('kitchen', 'R') + big(teaktable(240, 146, 60) + bigphone2(240, 118, 'แชร์ต่อ'), 240, 1.05) + sign2(124, 'ไม่รู้ว่าเท็จ', 'อาจขาดเจตนา', '#e07f1f')),
 ('condo-neighbor-noise-night', 'cnlog', (-20, 380), lambda: BG('condo', 'R') + big(teaktable(240, 146, 60) + digiclock(240, 98, '23:40') + label(240, 90, 'อัดเสียงไว้', bg='#3d7ea6', fg='#fff', fs=6), 240, 1.1) + sign2(124, 'อัดเสียงไว้', 'พร้อมวันเวลา', '#3d7ea6')),
 ('rented-house-damaged-rent-cut', 'n24fire', (-20, 380), lambda: BG('home', 'L') + big(warehouse_fire(89) + label(124, 72, 'เสียหายหมด', bg='#c0392b', fg='#fff', fs=6), 124, 1.0) + sign2(226, 'บ้านเช่าเสียหายหมด', 'สัญญาระงับ', '#c0392b')),
 ('online-defamation-court-order-remove-publish', 'f50post', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + megaphone(114, 118) + doc2(146, 88, 'โพสต์หมิ่น', '#c0392b'), 124, 1.1) + sign2(226, 'หมิ่นด้วยการโฆษณา', 'โทษหนักขึ้น', '#c0392b')),
 ('online-defamation-court-order-remove-publish', 'f50order', (-20, 380), lambda: BG('court', 'R') + big(teaktable(240, 146, 60) + newspaper(240, 118, 'ประกาศคำพิพากษา'), 240, 1.15) + sign2(124, 'ศาลสั่ง', 'ลบ + ประกาศคำพิพากษา', '#3d7ea6')),
 ('online-defamation-court-order-remove-publish', 'f50heir', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(194, 146, 64) + doc2(180, 92, 'ร้องทุกข์แทน', '#7a5ab0') + photoframe_bw(214, 84), 194, 0.9) + sign2(284, 'ผู้เสียหายตาย', 'ลูกร้องทุกข์แทนได้', '#7a5ab0')),
 ('disabled-off-duty-sso-income', 'w18claim', (-20, 380), lambda: BG('gov', 'R') + big(daydial(240, '3/15', 'เดือน', 146, '#3d7ea6'), 240, 1.05) + sign2(124, 'ส่งสมทบ', '≥ 3 ใน 15 เดือน', '#3d7ea6')),
 ('disabled-off-duty-sso-income', 'w18income', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(124, 146, 60) + cashstack(116, 118, '50%') + label(142, 92, '≤ 50%', bg='#2e8a6a', fg='#fff', fs=6.5), 124, 1.15) + sign2(226, 'ขาดรายได้', '≤ 50% ของค่าจ้าง', '#2e8a6a')),
 ('disabled-off-duty-sso-income', 'w18family', (-20, 380), lambda: BG('gov', 'L') + big(wreathstand(124), 124, 1.1) + sign2(226, 'เสียชีวิต', 'ได้ค่าทำศพ', '#5a5f6a')),
 ('bought-house-kitchen-encroaches', 'bktalk', (-20, 380), lambda: BG('shop', 'R') + big(surveytripod(240) + label(240, 90, 'รังวัดก่อน', bg='#e07f1f', fg='#fff', fs=6), 240, 1.3) + sign2(124, 'อย่ารีบรื้อ', 'ขอรังวัดก่อน', '#e07f1f')),
 ('bigamy-second-marriage-void-rights', 'o50found', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + rings(110, 118) + rings(142, 118) + label(124, 88, 'โมฆะ', bg='#c0392b', fg='#fff', fs=7), 124, 1.15) + sign2(226, 'สมรสซ้อน', 'เป็นโมฆะ', '#c0392b')),
 ('bigamy-second-marriage-void-rights', 'o50property', (-20, 380), lambda: BG('warehouse', 'R') + big(splithouse(242, 146, 'ครึ่ง', 'ครึ่ง'), 242, 0.95) + sign2(124, 'ทำมาหาได้ร่วมกัน', 'แบ่งคนละครึ่ง', '#7a5ab0')),
 ('work-rules-handbook-10staff', 'w17book', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + doc2(112, 86, 'ข้อบังคับ', '#3d7ea6') + label(146, 100, '10 คน', bg='#3d7ea6', fg='#fff', fs=6.5), 124, 1.05) + sign2(226, 'ลูกจ้าง 10 คน', 'ต้องมีข้อบังคับ', '#3d7ea6')),
 ('work-rules-handbook-10staff', 'w17board', (-20, 380), lambda: BG('outdoor', 'R') + big(teaktable(240, 146, 60) + filetower(240, 118) + label(240, 76, '≥ 8 เรื่อง', bg='#2e8a6a', fg='#fff', fs=6.5), 240, 1.05) + sign2(124, 'ต้องมีอย่างน้อย', '8 เรื่อง', '#2e8a6a')),
 ('work-rules-handbook-10staff', 'w17ten', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(194, 146, 64) + megaphone(190, 118), 194, 0.9) + sign2(284, 'แก้ข้อบังคับ', 'ต้องประกาศ', '#e07f1f')),
]

# ชุด v112 (เรื่อง 82–84)
RECIPES[:0] = [
 ('quit-job-section39-ends-when', 'w17miss', (-20, 380), lambda: BG('gov', 'R') + big(daydial(240, '3', 'เดือน', 146, '#c0392b'), 240, 1.05) + sign2(124, 'ขาดส่ง 3 เดือนติด', 'มาตรา 39 สิ้นสุด', '#c0392b')),
 ('quit-job-section39-ends-when', 'w17flood', (-20, 380), lambda: BG('outdoor', 'L') + big(flooded_shop(84) + label(124, 70, 'ขอขยาย 15 วัน', bg='#3d7ea6', fg='#fff', fs=6), 124, 0.95) + sign2(226, 'มีเหตุจำเป็น', 'ขอขยายใน 15 วัน', '#3d7ea6')),
 ('e-signature-otp-shared-contract-misuse', 'f49otp', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 118, 'OTP 482913'), 124, 1.05) + sign2(226, 'OTP หลุด', 'แจ้งผู้ให้บริการทันที', '#c0392b')),
 ('e-signature-otp-shared-contract-misuse', 'f49partner', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + lockedfile(240, 118) + label(240, 82, 'ห้ามคนอื่นใช้', bg='#e07f1f', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'ต้องระวัง', 'ไม่ให้คนอื่นใช้', '#e07f1f')),
 ('e-signature-otp-shared-contract-misuse', 'f49proof', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(194, 146, 64) + doc2(180, 92, 'ลายเซ็นอิเล็กฯ', '#3d7ea6') + stamp(214, 116, '#3d7ea6'), 194, 0.9) + sign2(284, 'ต้องระบุตัวได้', 'จึงเป็นลายเซ็น', '#3d7ea6')),
 ('divorce-grounds-court-one-year', 'o49affair', (-20, 380), lambda: BG('home', 'L') + big(daydial(124, '1', 'ปี', 146, '#c0392b'), 124, 1.1) + sign2(226, 'คู่สมรสมีชู้', 'ฟ้องใน 1 ปีนับแต่รู้', '#c0392b')),
 ('divorce-grounds-court-one-year', 'o49apart', (-20, 380), lambda: BG('condo', 'R') + big(splithouse(242, 146, 'อยู่คนละที่', '3 ปี+'), 242, 0.95) + sign2(124, 'แยกกันอยู่เกิน 3 ปี', 'ฟ้องหย่าได้', '#7a5ab0')),
 ('condo-upstairs-leak-who-pays', 'cuclaim', (-20, 380), lambda: BG('kitchen', 'R') + big(leakstain(236, 70) + pail(232) + doc2(262, 96, 'รายงานนิติ', '#3d7ea6'), 244, 1.15) + sign2(124, 'ขอรายงานสาเหตุ', 'จากนิติบุคคล', '#3d7ea6')),
 ('adverse-possession-10-years', 'n23farm', (-20, 380), lambda: BG('outdoor', 'L') + big(ricefield2(124) + label(124, 92, 'ครบ 10 ปี', bg='#2e8a6a', fg='#fff', fs=6.5), 124, 1.05) + sign2(226, 'ครอบครองโดยสงบ', 'ครบ 10 ปี', '#2e8a6a')),
 ('adverse-possession-10-years', 'n23relay', (-20, 380), lambda: BG('outdoor', 'R') + big(teaktable(240, 146, 64) + swaparrows(240, 118) + label(240, 84, 'นับเวลารวมได้', bg='#3d7ea6', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'ซื้อต่อจากคนเดิม', 'นับเวลารวมได้', '#3d7ea6')),
 ('romance-scam-online-lover-transfer', 'f48parcel', (-20, 380), lambda: BG('warehouse', 'L') + big(sealedcrates(90) + label(124, 104, 'ภาษีพัสดุปลอม', bg='#c0392b', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'เรียกภาษีพัสดุปลอม', 'ฉ้อโกง', '#c0392b')),
 ('romance-scam-online-lover-transfer', 'f48profile', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 60) + photoframe_bw(232, 84) + label(258, 100, 'รูปคนอื่น', bg='#c0392b', fg='#fff', fs=6), 240, 1.1) + sign2(124, 'ใช้รูปคนอื่น', 'โทษหนักขึ้น', '#c0392b')),
 ('romance-scam-online-lover-transfer', 'f48report', (-20, 380), lambda: BG('court', 'L') + big(daydial(194, '3', 'เดือน', 146, '#e07f1f'), 194, 0.9) + sign2(284, 'ความผิดยอมความได้', 'ร้องทุกข์ใน 3 เดือน', '#e07f1f')),
 ('outsource-equal-benefits', 'w16badge', (-20, 380), lambda: BG('warehouse', 'L') + big(teaktable(124, 146, 60) + hardhat(116, 118) + label(140, 92, 'นายจ้าง = โรงงาน', bg='#3d7ea6', fg='#fff', fs=5.6), 124, 1.15) + sign2(226, 'ทำงานในสายผลิต', 'โรงงานคือนายจ้าง', '#3d7ea6')),
 ('outsource-equal-benefits', 'w16canteen', (-20, 380), lambda: BG('kitchen', 'R') + big(teaktable(240, 146, 64) + bowls(230, 116, 2) + label(240, 88, 'ได้เท่ากัน', bg='#2e8a6a', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'งานเดียวกัน', 'สวัสดิการต้องเป็นธรรม', '#2e8a6a')),
 ('landlord-enters-room-no-notice', 'leletter', (-20, 380), lambda: BG('condo', 'R') + big(teaktable(240, 146, 60) + bigphone2(240, 118, 'ภาพกล้อง 14:05'), 240, 1.05) + sign2(124, 'เก็บหลักฐาน', 'ภาพจากกล้อง', '#3d7ea6')),
 ('engagement-broken-ring-dowry-return', 'o48groom', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + jewelbox(112, 118) + rings(142, 118) + label(124, 86, 'ไม่ต้องคืน', bg='#7a5ab0', fg='#fff', fs=6), 124, 1.2) + sign2(226, 'ฝ่ายชายผิดสัญญา', 'ของหมั้นไม่ต้องคืน', '#7a5ab0')),
 ('co-owned-land-sell-partition', 'n22siblings', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + pinkbook(116, 118) + label(142, 92, 'ชื่อ 3 คน', bg='#3d7ea6', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'ชื่อร่วมในโฉนด', 'สันนิษฐานว่าเท่ากัน', '#3d7ea6')),
 ('co-owned-land-sell-partition', 'n22sell', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(240, 146, 60) + pinkbook(230, 118) + doc2(258, 88, 'ทุกคนยินยอม', '#e07f1f'), 240, 1.1) + sign2(124, 'ขายทั้งแปลง', 'ต้องยินยอมทุกคน', '#e07f1f')),
 ('co-owned-land-sell-partition', 'n22split', (-20, 380), lambda: BG('shop', 'L') + big(threeplots(194), 194, 0.8) + sign2(284, 'อยากแยกส่วน', 'เรียกให้แบ่งได้', '#2e8a6a')),
 ('seller-died-before-land-transfer', 'o47heirs', (-20, 380), lambda: BG('court', 'R') + big(teaktable(240, 146, 60) + pinkbook(230, 118) + gavel(258, 118) + label(240, 86, 'บังคับโอน', bg='#3d7ea6', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'ทายาทไม่ยอมโอน', 'ขอศาลบังคับได้', '#3d7ea6')),
 ('retirement-severance-age60', 'w15cake', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(124, 146, 60) + birthdaycake(114, 118, '60') + coinstacks(146, 118), 124, 1.15) + sign2(226, 'เกษียณ', 'ได้ค่าชดเชย', '#2e8a6a')),
 ('retirement-severance-age60', 'w15letter', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + doc2(232, 86, 'ขอเกษียณ', '#3d7ea6') + label(258, 100, 'อายุ 60', bg='#3d7ea6', fg='#fff', fs=6.5), 240, 1.05) + sign2(124, 'อายุครบ 60', 'ขอเกษียณเองได้', '#3d7ea6')),
 ('retirement-severance-age60', 'w15money', (-20, 380), lambda: BG('home', 'L') + big(teaktable(194, 146, 64) + birthdaycake(186, 118, '60') + label(214, 100, 'ขอได้', bg='#2e8a6a', fg='#fff', fs=6.5), 194, 0.95) + sign2(284, 'กำหนดเกษียณเกิน 60', 'ขอที่ 60 ได้', '#3d7ea6')),
]

# ชุด v113 (เรื่อง 80–82)
RECIPES[:0] = [
 ('loan-app-upfront-fee-scam', 'f47unlock', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 118, 'โอนค่าปลดล็อกก่อน'), 124, 1.05) + sign2(226, 'โอนก่อนได้เงินกู้', 'ฉ้อโกง', '#c0392b')),
 ('loan-app-upfront-fee-scam', 'f47bank', (-20, 380), lambda: BG('outdoor', 'R') + big(atm(242) + label(242, 70, 'ธนาคารปลอม', bg='#c0392b', fg='#fff', fs=6), 242, 1.0) + sign2(124, 'แอบอ้างเป็นธนาคาร', 'โทษหนักขึ้น', '#c0392b')),
 ('land-possession-dispute-1year', 'n21farm', (-20, 380), lambda: BG('outdoor', 'L') + big(ricefield2(124) + label(124, 92, 'ยึดถือเพื่อตน', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.05) + sign2(226, 'ยึดถือเพื่อตน', '= มีสิทธิครอบครอง', '#2e8a6a')),
 ('land-possession-dispute-1year', 'n21court', (-20, 380), lambda: BG('court', 'L') + big(daydial(194, '1', 'ปี', 146, '#c0392b'), 194, 0.9) + sign2(284, 'ถูกแย่งการครอบครอง', 'ฟ้องคืนภายใน 1 ปี', '#c0392b')),
 ('condo-balcony-laundry-rules', 'cbbalcony', (-20, 380), lambda: BG('condo', 'L') + big(clothesline(90, 158, 98) + label(124, 84, 'ตามข้อบังคับ', bg='#3d7ea6', fg='#fff', fs=6), 124, 1.1) + sign2(226, 'ระเบียงห้องเรา', 'ใช้ตามข้อบังคับ', '#3d7ea6')),
 ('condo-balcony-laundry-rules', 'cbletter', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + doc2(230, 86, 'ข้อบังคับ ข้อ 12', '#3d7ea6') + magnifier2(258, 118, 'ข้อไหน'), 240, 1.05) + sign2(124, 'ขอดู', 'ข้อบังคับข้อที่อ้าง', '#3d7ea6')),
 ('workplace-relocation-rights', 'w14notice', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + doc2(112, 86, 'ประกาศย้ายที่ทำงาน', '#3d7ea6') + label(146, 100, '30 วัน', bg='#3d7ea6', fg='#fff', fs=6.5), 124, 1.05) + sign2(226, 'ย้ายที่ทำงาน', 'ประกาศก่อน 30 วัน', '#3d7ea6')),
 ('workplace-relocation-rights', 'w14map', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + thaimap(218, 64) + label(258, 76, 'ไกลบ้าน', bg='#e07f1f', fg='#fff', fs=6), 240, 1.05) + sign2(124, 'กระทบครอบครัว', 'แจ้งไม่ไปใน 30 วัน', '#e07f1f')),
 ('workplace-relocation-rights', 'w14board', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(194, 146, 64) + doc2(180, 92, 'คำร้อง', '#7a5ab0') + nameplate(214, 118, 'กรรมการ'), 194, 0.95) + sign2(284, 'นายจ้างค้าน', 'ต้องยื่นคณะกรรมการ', '#7a5ab0')),
 ('usufruct-collect-rent-rights', 'n20rent', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + cashstack(116, 118, '฿') + label(142, 92, 'ค่าเช่า', bg='#2e8a6a', fg='#fff', fs=6.5), 124, 1.15) + sign2(226, 'สิทธิเก็บกิน', 'เก็บค่าเช่าได้', '#2e8a6a')),
 ('usufruct-collect-rent-rights', 'n20care', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + wrench(232, 96) + label(256, 96, 'ดูแลให้ดี', bg='#3d7ea6', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'ผู้ทรงสิทธิเก็บกิน', 'ต้องดูแลทรัพย์ให้ดี', '#3d7ea6')),
 ('usufruct-collect-rent-rights', 'n20pass', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(194, 146, 64) + bigkey(190, 118, 'ตายแล้วจบ'), 194, 0.9) + sign2(284, 'ให้คนอื่นใช้ได้', 'แต่ตายแล้วสิทธิจบ', '#5a5f6a')),
 ('secondhand-copyright-goods', 'shshelf', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + lawbooks(124, 118) + label(124, 82, 'ของแท้มือสอง', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'ของแท้ได้มาโดยชอบ', 'ขายต่อได้', '#2e8a6a')),
 ('secondhand-copyright-goods', 'shlibrary', (-20, 380), lambda: BG('gov', 'R') + big(copier2(240) + label(240, 90, 'ไม่หากำไร', bg='#3d7ea6', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'ห้องสมุดทำซ้ำได้', 'ถ้าไม่หากำไร', '#3d7ea6')),
 ('secondhand-copyright-goods', 'shrepeat', (-20, 380), lambda: BG('court', 'L') + big(teaktable(124, 146, 60) + handcuffs(116, 118) + label(142, 92, '× 2', bg='#c0392b', fg='#fff', fs=7), 124, 1.15) + sign2(226, 'ผิดซ้ำใน 5 ปี', 'โทษสองเท่า', '#c0392b')),
 ('roommate-rent-joint-liability', 'rmcontract', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + doc2(112, 86, 'สัญญาเช่า 2 คน', '#e07f1f') + label(146, 100, 'เรียกเต็ม', bg='#e07f1f', fg='#fff', fs=6), 124, 1.05) + sign2(226, 'เป็นลูกหนี้ร่วม', 'ถูกเรียกเต็มจำนวน', '#e07f1f')),
 ('roommate-rent-joint-liability', 'rmclaim', (-20, 380), lambda: BG('kitchen', 'R') + big(teaktable(240, 146, 64) + coinstacks(232, 118) + label(240, 88, 'เรียกคืนได้', bg='#2e8a6a', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'จ่ายแทนเพื่อน', 'เรียกคืนส่วนเขาได้', '#2e8a6a')),
 ('prize-lucky-draw-pay-tax-scam', 'f46car', (-20, 380), lambda: BG('outdoor', 'L') + big(usedcar(114, 146, '#e07f1f') + label(114, 88, 'รางวัลปลอม', bg='#c0392b', fg='#fff', fs=6), 114, 0.9) + sign2(226, 'จ่ายก่อนรับรางวัล', 'ฉ้อโกง', '#c0392b')),
 ('prize-lucky-draw-pay-tax-scam', 'f46mass', (-20, 380), lambda: BG('warehouse', 'R') + big(shopcrowd(244, 146, 4) + label(244, 70, 'หลอกคนมาก', bg='#c0392b', fg='#fff', fs=6), 244, 0.95) + sign2(124, 'หลอกคนจำนวนมาก', 'โทษหนักขึ้น', '#c0392b')),
 ('prize-lucky-draw-pay-tax-scam', 'f46check', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(194, 146, 64) + coinstacks(184, 118) + label(212, 100, 'ไม่ต้องโอนก่อน', bg='#2e8a6a', fg='#fff', fs=5.6), 194, 0.95) + sign2(284, 'รางวัลจริง', 'ไม่ต้องโอนเงินก่อน', '#2e8a6a')),
 ('lend-car-friend-crash-owner-liable', 'o46trip', (-20, 380), lambda: BG('warehouse', 'L') + big(scratchedcar(118) + label(118, 86, 'คนครอบครองรถ', bg='#e07f1f', fg='#fff', fs=6), 118, 0.9) + sign2(226, 'คนครอบครองรถ', 'ต้องรับผิด', '#e07f1f')),
 ('tenant-died-deposit-family', 'tdstuff', (-20, 380), lambda: BG('court', 'R') + big(archivebox(230) + archivebox(256) + label(243, 112, 'เป็นมรดก', bg='#7a5ab0', fg='#fff', fs=6), 243, 1.2) + sign2(124, 'ของในห้อง', 'เป็นมรดก', '#7a5ab0')),
 ('superficies-build-on-rented-land', 'n19house', (-20, 380), lambda: BG('office', 'L') + big(bungalow(124) + label(124, 60, 'บ้านเป็นของเรา', bg='#2e8a6a', fg='#fff', fs=6), 124, 0.95) + sign2(226, 'สิทธิเหนือพื้นดิน', 'บ้านเป็นของเรา', '#2e8a6a')),
 ('superficies-build-on-rented-land', 'n19family', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(240, 146, 60) + familytree(212, 76) + label(258, 76, 'ส่งต่อมรดกได้', bg='#3d7ea6', fg='#fff', fs=5.6), 240, 1.05) + sign2(124, 'สิทธิเหนือพื้นดิน', 'ส่งต่อมรดกได้', '#3d7ea6')),
 ('superficies-build-on-rented-land', 'n19end', (-20, 380), lambda: BG('kitchen', 'L') + big(bungalow(194) + label(194, 60, 'รื้อ หรือ ขาย', bg='#e07f1f', fg='#fff', fs=6), 194, 0.8) + sign2(284, 'หมดสิทธิ', 'รื้อ หรือขายให้เจ้าของที่', '#e07f1f')),
]

# ชุด v114 (เรื่อง 79–80)
def waterjugs(x, y=146):
    g = shadow(x, y, 34, .14)
    for dx, c in ((-24, '#3d7ea6'), (0, '#c0392b'), (24, '#2e8a6a')):
        g += f'<g filter="{SH}"><path d="M{x+dx-10} {y}v-30q0-6 6-8v-6h8v6q6 2 6 8v30z" fill="#d8ecf6" opacity=".95"/></g><rect x="{x+dx-6}" y="{y-42}" width="12" height="5" rx="1" fill="{c}"/><rect x="{x+dx-10}" y="{y-22}" width="20" height="9" fill="{c}"/>'
    return g
def robotarm(x, y=146):
    return (shadow(x, y, 24, .14) + f'<rect x="{x-20}" y="{y-12}" width="40" height="12" rx="3" fill="#5a5f6a"/><circle cx="{x}" cy="{y-14}" r="7" fill="#e8b83a"/>'
            f'<path d="M{x} {y-14}l-14-36l30-16" stroke="#e8b83a" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="{x-14}" cy="{y-50}" r="5" fill="#5a5f6a"/>'
            f'<path d="M{x+16} {y-66}l8-6M{x+16} {y-66}l9 4" stroke="#5a5f6a" stroke-width="3" stroke-linecap="round"/>')
RECIPES[:0] = [
 ('refill-branded-container', 'rfdepot', (-20, 380), lambda: BG('shop', 'L') + big(waterjugs(124) + label(124, 92, 'ขวดแบรนด์อื่น', bg='#c0392b', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'เติมขวดแบรนด์อื่น', 'ทำให้หลงเชื่อ ผิด', '#c0392b')),
 ('refill-branded-container', 'rftruck', (-20, 380), lambda: BG('outdoor', 'R') + big(tarptruck(244) + label(240, 90, 'ยึดแล้ว รายงาน 3 วัน', bg='#3d7ea6', fg='#fff', fs=5.6), 242, 0.95) + sign2(124, 'ยึดของแล้ว', 'รายงานอธิบดีใน 3 วัน', '#3d7ea6')),
 ('refill-branded-container', 'rfblock', (-20, 380), lambda: BG('gov', 'L') + big(bigstop(124, 146, 'ห้ามขัดขวาง'), 124, 0.9) + sign2(226, 'ขัดขวางเจ้าหน้าที่', 'คุกได้ถึง 1 ปี', '#c0392b')),
 ('machine-layoff-special-severance', 'w13robot', (-20, 380), lambda: BG('warehouse', 'L') + big(robotarm(124) + label(150, 116, 'แจ้ง 60 วัน', bg='#e07f1f', fg='#fff', fs=6), 124, 1.2) + sign2(226, 'ใช้เครื่องจักรแทนคน', 'แจ้งก่อน 60 วัน', '#e07f1f')),
 ('machine-layoff-special-severance', 'w13calc', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 64) + coinstacks(232, 118) + label(240, 88, '+15 วัน/ปี', bg='#2e8a6a', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'ทำงานเกิน 6 ปี', 'เพิ่ม 15 วันต่อปี', '#2e8a6a')),
 ('machine-layoff-special-severance', 'w13notice', (-20, 380), lambda: BG('kitchen', 'L') + big(daydial(194, '360', 'วัน', 146, '#3d7ea6'), 194, 0.9) + sign2(284, 'ค่าชดเชยพิเศษ', 'สูงสุด 360 วัน', '#3d7ea6')),
 ('fake-buyer-receive-money-link-seller', 'f45link', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 118, 'กดลิงก์รับเงิน'), 124, 1.05) + sign2(226, 'ลิงก์รับเงินปลอม', 'เป็นฉ้อโกง', '#c0392b')),
 ('fake-buyer-receive-money-link-seller', 'f45brand', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + appphone(240, 118) + label(240, 76, 'แอปปลอม', bg='#c0392b', fg='#fff', fs=6), 240, 1.05) + sign2(124, 'ปลอมเป็นแอปดัง', 'โทษหนักขึ้น', '#c0392b')),
 ('fake-buyer-receive-money-link-seller', 'f45card', (-20, 380), lambda: BG('court', 'L') + big(teaktable(194, 146, 64) + bigcard(194, 118), 194, 0.9) + sign2(284, 'ใช้บัตรคนอื่น', 'มีโทษ', '#c0392b')),
 ('barter-swap-items-defect-rules', 'o45phone', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 64) + swaparrows(124, 118) + label(124, 84, 'แลกของกัน', bg='#3d7ea6', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'แลกของกัน', 'ใช้กฎซื้อขาย', '#3d7ea6')),
 ('barter-swap-items-defect-rules', 'o45topup', (-20, 380), lambda: BG('kitchen', 'R') + big(teaktable(240, 146, 60) + cashstack(232, 118, '฿') + label(256, 92, 'เงินเติม', bg='#2e8a6a', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'เงินที่เติมให้', 'ใช้กฎเรื่องราคา', '#2e8a6a')),
 ('barter-swap-items-defect-rules', 'o45stolen', (-20, 380), lambda: BG('outdoor', 'L') + big(teaktable(194, 146, 64) + handcuffs(184, 118) + label(212, 100, 'ของโจร', bg='#c0392b', fg='#fff', fs=6), 194, 0.9) + sign2(284, 'ได้ของขโมยมา', 'อีกฝ่ายรับผิด', '#c0392b')),
 ('unfair-employment-terms', 'w12bond', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + receiptlong(116, 118) + label(144, 92, 'ศาลลดได้', bg='#e07f1f', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'ค่าปรับเกินควร', 'ศาลลดได้', '#e07f1f')),
 ('pay-someone-else-debt-reclaim', 'o44dad', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + cashstack(116, 118, '฿') + label(142, 92, 'จ่ายแทน', bg='#2e8a6a', fg='#fff', fs=6.5), 124, 1.15) + sign2(226, 'คนนอก', 'จ่ายหนี้แทนได้', '#2e8a6a')),
 ('pay-someone-else-debt-reclaim', 'o44refuse', (-20, 380), lambda: BG('office', 'L') + big(teaktable(194, 146, 64) + cashstack(184, 118, '฿') + label(212, 100, 'ลูกหนี้ห้าม', bg='#c0392b', fg='#fff', fs=6), 194, 0.95) + sign2(284, 'ลูกหนี้ห้าม', 'จ่ายขืนใจไม่ได้', '#c0392b')),
 ('landlord-died-lease-heirs', 'ldhouse', (-20, 380), lambda: BG('outdoor', 'L') + big(bungalow(124) + label(124, 60, 'สัญญาเช่ายังอยู่', bg='#2e8a6a', fg='#fff', fs=6), 124, 0.95) + sign2(226, 'เจ้าของบ้านตาย', 'สัญญาเช่าไม่จบ', '#2e8a6a')),
 ('landlord-died-lease-heirs', 'ldrentpay', (-20, 380), lambda: BG('condo', 'R') + big(teaktable(240, 146, 60) + bankbook(226, 86) + label(258, 96, 'บัญชีเดียว', bg='#3d7ea6', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'ขอเลขบัญชีเดียว', 'เป็นหนังสือ', '#3d7ea6')),
 ('id-card-copy-misused-forged-loan', 'f44loan', (-20, 380), lambda: BG('warehouse', 'L') + big(teaktable(124, 146, 60) + doc2(112, 86, 'สัญญากู้', '#c0392b') + label(146, 100, 'ลายเซ็นปลอม', bg='#c0392b', fg='#fff', fs=5.6), 124, 1.05) + sign2(226, 'ลงชื่อปลอม', 'ผิดปลอมเอกสาร', '#c0392b')),
 ('id-card-copy-misused-forged-loan', 'f44use', (-20, 380), lambda: BG('court', 'R') + big(teaktable(240, 146, 60) + doc2(230, 86, 'เอกสารปลอม', '#c0392b') + handcuffs(258, 118), 240, 1.1) + sign2(124, 'ใช้ของปลอม', 'โทษเท่าคนปลอม', '#c0392b')),
 ('habitation-right-live-free', 'n18mom', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + doc2(112, 86, 'บอกเลิกล่วงหน้า', '#3d7ea6') + bigkey(146, 118, 'อาศัย'), 124, 1.05) + sign2(226, 'สิทธิอาศัยไม่มีกำหนด', 'เลิกได้แต่บอกก่อน', '#3d7ea6')),
 ('habitation-right-live-free', 'n18family', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(240, 146, 60) + familytree(212, 76) + label(258, 76, 'ส่งต่อไม่ได้', bg='#c0392b', fg='#fff', fs=5.6), 240, 1.05) + sign2(124, 'สิทธิอาศัย', 'ส่งต่อมรดกไม่ได้', '#c0392b')),
 ('habitation-right-live-free', 'n18end', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(194, 146, 64) + wrench(186, 96) + label(212, 100, 'ไม่ต้องซ่อม', bg='#5a5f6a', fg='#fff', fs=6), 194, 0.9) + sign2(284, 'ผู้ให้อาศัย', 'ไม่ต้องซ่อมแซม', '#5a5f6a')),
 ('design-patent-filing', 'dsstudio', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + doc2(112, 86, 'ภาพ 6 ด้าน', '#3d7ea6') + label(146, 100, 'ระบุผลิตภัณฑ์', bg='#3d7ea6', fg='#fff', fs=5.4), 124, 1.05) + sign2(226, 'ภาพครบทุกด้าน', 'ระบุผลิตภัณฑ์ให้ชัด', '#3d7ea6')),
 ('design-patent-filing', 'dsabroad', (-20, 380), lambda: BG('warehouse', 'R') + big(teaktable(240, 146, 60) + globe2(240, 118) + label(240, 80, '6 เดือน', bg='#e07f1f', fg='#fff', fs=6.5), 240, 1.15) + sign2(124, 'ยื่นต่างประเทศแล้ว', 'ยื่นไทยตามใน 6 เดือน', '#e07f1f')),
 ('design-patent-filing', 'dscopy', (-20, 380), lambda: BG('court', 'L') + big(teaktable(124, 146, 64) + doc2(108, 86, 'แบบเรา', '#2e8a6a') + doc2(140, 86, 'ของก๊อป', '#c0392b'), 124, 1.05) + sign2(226, 'รู้แล้วยังก๊อป', 'เรียกค่าเสียหายได้', '#c0392b')),
]

# ชุด v115 (เรื่อง 76–78)
RECIPES[:0] = [
 ('sell-car-under-hire-purchase-down', 'o43down', (-20, 380), lambda: BG('outdoor', 'L') + big(usedcar(114, 146, '#3d7ea6') + label(114, 88, 'รถของไฟแนนซ์', bg='#3d7ea6', fg='#fff', fs=6), 114, 0.9) + sign2(226, 'ยังผ่อนอยู่', 'รถเป็นของไฟแนนซ์', '#3d7ea6')),
 ('sell-car-under-hire-purchase-down', 'o43default', (-20, 380), lambda: BG('warehouse', 'R') + big(usedcar(244, 146, '#c0392b') + label(244, 88, 'ค้าง 2 งวด', bg='#c0392b', fg='#fff', fs=6), 244, 0.9) + sign2(124, 'ค้างผ่อน 2 งวด', 'ยึดรถได้', '#c0392b')),
 ('sell-car-under-hire-purchase-down', 'o43embezzle', (-20, 380), lambda: BG('court', 'L') + big(teaktable(194, 146, 64) + bigkey(190, 118, 'แอบขายต่อ'), 194, 0.9) + sign2(284, 'แอบขายรถต่อ', 'อาจเป็นยักยอก', '#c0392b')),
 ('rented-house-sold-new-owner', 'rhsign', (-20, 380), lambda: BG('home', 'L') + big(bungalow(124) + label(124, 60, 'ขายแล้ว เช่าต่อ', bg='#2e8a6a', fg='#fff', fs=6), 124, 0.95) + sign2(226, 'ขายบ้านเช่า', 'สัญญาเช่ายังอยู่', '#2e8a6a')),
 ('rented-house-sold-new-owner', 'rhdeposit', (-20, 380), lambda: BG('condo', 'R') + big(teaktable(240, 146, 60) + cashstack(232, 118, 'มัดจำ') + label(256, 92, 'เจ้าของใหม่รับ', bg='#3d7ea6', fg='#fff', fs=5.6), 240, 1.15) + sign2(124, 'เจ้าของใหม่', 'รับหน้าที่คืนเงินประกัน', '#3d7ea6')),
 ('recovery-scam-fake-lawyer-get-money-back', 'f43page', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 118, 'รับตามเงินคืน'), 124, 1.05) + sign2(226, 'ตามเงินคืนปลอม', 'ฉ้อโกงซ้ำ', '#c0392b')),
 ('recovery-scam-fake-lawyer-get-money-back', 'f43lawyer', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 60) + nameplate(232, 118, 'ทนาย?') + label(258, 96, 'ปลอม', bg='#c0392b', fg='#fff', fs=6.5), 240, 1.2) + sign2(124, 'อ้างเป็นทนาย', 'โทษหนักขึ้น', '#c0392b')),
 ('recovery-scam-fake-lawyer-get-money-back', 'f43free', (-20, 380), lambda: BG('gov', 'L') + big(policebox(194) + label(194, 120, 'แจ้งความฟรี', bg='#2e8a6a', fg='#fff', fs=6), 194, 0.8) + sign2(284, 'แจ้งความ', 'ไม่ต้องจ่ายใคร', '#2e8a6a')),
 ('patent-annual-fee', 'afledger', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + ideabulb(116, 118, 'สิทธิบัตร') + label(146, 92, 'ปีที่ 5', bg='#3d7ea6', fg='#fff', fs=6.5), 124, 1.1) + sign2(226, 'เริ่มจ่ายปีที่ห้า', 'ภายใน 60 วัน', '#3d7ea6')),
 ('patent-annual-fee', 'afprepay', (-20, 380), lambda: BG('kitchen', 'R') + big(teaktable(240, 146, 60) + cashstack(232, 118, '฿') + label(256, 92, 'ขอคืนไม่ได้', bg='#e07f1f', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'จ่ายล่วงหน้าแล้ว', 'ขอเงินคืนไม่ได้', '#e07f1f')),
 ('patent-annual-fee', 'afinherit', (-20, 380), lambda: BG('court', 'L') + big(teaktable(124, 146, 60) + doc2(110, 86, 'ข้อมูลเท็จ', '#c0392b') + handcuffs(146, 118), 124, 1.1) + sign2(226, 'ให้ข้อมูลเท็จตอนขอ', 'มีโทษอาญา', '#c0392b')),
 ('company-merger-employee-transfer', 'w11refuse', (-20, 380), lambda: BG('office', 'L') + big(teaktable(194, 146, 64) + doc2(180, 92, 'ไม่ยินยอมโอน', '#3d7ea6') + hardhat(214, 118), 194, 0.9) + sign2(284, 'ไม่ยินยอมโอนย้าย', 'ยังอยู่กับนายจ้างเดิม', '#3d7ea6')),
 ('void-house-sale-return-fruits', 'rfcourt', (-20, 380), lambda: BG('court', 'L') + big(teaktable(124, 146, 60) + pinkbook(114, 118) + gavel(146, 118) + label(124, 84, 'คืนบ้าน', bg='#7a5ab0', fg='#fff', fs=6.5), 124, 1.15) + sign2(226, 'สัญญาเป็นโมฆะ', 'คืนตามลาภมิควรได้', '#7a5ab0')),
 ('void-house-sale-return-fruits', 'rfrent', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + cashstack(232, 118, '฿') + label(256, 92, 'ค่าเช่าเก็บได้', bg='#2e8a6a', fg='#fff', fs=5.6), 240, 1.15) + sign2(124, 'ผู้ครอบครองสุจริต', 'ได้ดอกผล', '#2e8a6a')),
 ('used-car-online-deposit-scam', 'f42block', (-20, 380), lambda: BG('outdoor', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 118, 'โอนมัดจำรถก่อน'), 124, 1.05) + sign2(226, 'รถไม่มีจริง', 'เป็นฉ้อโกง', '#c0392b')),
 ('used-car-online-deposit-scam', 'f42photo', (-20, 380), lambda: BG('condo', 'R') + big(teaktable(240, 146, 60) + photoframe_bw(232, 84) + label(258, 100, 'รูปรถคนอื่น', bg='#c0392b', fg='#fff', fs=5.6), 240, 1.1) + sign2(124, 'แอบอ้างรถคนอื่น', 'โทษหนักขึ้น', '#c0392b')),
 ('used-car-online-deposit-scam', 'f42check', (-20, 380), lambda: BG('warehouse', 'L') + big(usedcar(194, 146, '#2e8a6a') + label(194, 88, 'ดูรถ + เล่ม', bg='#2e8a6a', fg='#fff', fs=6), 194, 0.75) + sign2(284, 'ดูรถและเล่มทะเบียน', 'ก่อนโอนเงิน', '#2e8a6a')),
 ('moving-truck-items-broken-carrier', 'o42gold', (-20, 380), lambda: BG('outdoor', 'R') + big(tarptruck(244) + label(240, 90, 'ไม่บอกว่ามีค่า', bg='#e07f1f', fg='#fff', fs=5.6), 242, 0.95) + sign2(124, 'ไม่บอกว่าของมีค่า', 'ขนส่งไม่ต้องรับผิด', '#e07f1f')),
 ('consumer-preaction-protection', 'cpnotice', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + govenvelope(114, 118) + label(142, 92, 'มีผลทันที', bg='#3d7ea6', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'คำสั่งศาลแจ้งแล้ว', 'มีผลทันที', '#3d7ea6')),
 ('consumer-preaction-protection', 'cpcancel', (-20, 380), lambda: BG('shop', 'R') + big(daydial(240, '15', 'วัน', 146, '#e07f1f'), 240, 1.05) + sign2(124, 'ไม่ฟ้องใน 15 วัน', 'คำสั่งยกเลิก', '#e07f1f')),
 ('consumer-preaction-protection', 'cpenforce', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(124, 146, 60) + govenvelope(112, 118) + gavel(146, 118) + label(124, 84, 'หมายบังคับคดี', bg='#c0392b', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'แพ้คดีแล้ว', 'อาจโดนบังคับคดีทันที', '#c0392b')),
 ('business-leave-maternity-pay', 'w6leave', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + doc2(112, 86, 'ใบลากิจ', '#3d7ea6') + label(146, 100, '3 วัน/ปี', bg='#3d7ea6', fg='#fff', fs=6), 124, 1.05) + sign2(226, 'ลากิจ', 'ได้ค่าจ้าง 3 วันต่อปี', '#3d7ea6')),
 ('business-leave-maternity-pay', 'w6trip', (-20, 380), lambda: BG('condo', 'L') + big(suitcases(208) + label(194, 92, 'ไปทำงานวันหยุด', bg='#2e8a6a', fg='#fff', fs=5.6), 194, 0.85) + sign2(284, 'เดินทางไปทำงาน', 'ได้ค่าจ้าง', '#2e8a6a')),
 ('sms-phishing-link-card-data-stolen', 'f41parcel', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 118, 'SMS: พัสดุค้าง'), 124, 1.05) + sign2(226, 'SMS หลอกเอาเงิน', 'เป็นฉ้อโกง', '#c0392b')),
 ('sms-phishing-link-card-data-stolen', 'f41bank', (-20, 380), lambda: BG('gov', 'R') + big(atm(242) + label(242, 70, 'SMS ธนาคารปลอม', bg='#c0392b', fg='#fff', fs=5.6), 242, 1.0) + sign2(124, 'ปลอมเป็นธนาคาร', 'โทษหนักขึ้น', '#c0392b')),
 ('sms-phishing-link-card-data-stolen', 'f41steps', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(194, 146, 64) + bigcard(194, 118), 194, 0.9) + sign2(284, 'อายัดบัตรทันที', 'และปฏิเสธรายการ', '#2e8a6a')),
]

# ชุด v116 (เรื่อง 74–76)
RECIPES[:0] = [
 ('notice-next-payday-calc', 'w5cal', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + bigcal(99, 74, 'เงินออก', ('30',)), 124, 1.05) + sign2(226, 'บอกก่อนวันเงินออก', 'มีผลรอบหน้า', '#3d7ea6')),
 ('notice-next-payday-calc', 'w5pay', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 60) + cashstack(232, 118, '฿') + label(256, 92, 'จ่ายแทน', bg='#e07f1f', fg='#fff', fs=6.5), 240, 1.15) + sign2(124, 'ให้ออกทันที', 'ต้องจ่ายค่าจ้างแทน', '#e07f1f')),
 ('notice-next-payday-calc', 'w5probe', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(194, 146, 64) + doc2(180, 92, 'ทดลองงาน', '#7a5ab0') + hourglass(214, 118), 194, 0.9) + sign2(284, 'ทดลองงาน', 'ก็ต้องบอกล่วงหน้า', '#7a5ab0')),
 ('dangerous-goods-warning', 'dgsuspect', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + warnbottle(112, 118) + firstaid(142, 118) + label(124, 76, 'แจ้ง สคบ.', bg='#c0392b', fg='#fff', fs=6.5), 124, 1.15) + sign2(226, 'สินค้าทำคนเจ็บ', 'แจ้ง สคบ. โดยเร็ว', '#c0392b')),
 ('dangerous-goods-warning', 'dgrecall', (-20, 380), lambda: BG('warehouse', 'R') + big(sealedcrates(208) + label(242, 102, 'เรียกคืน 5 วัน', bg='#e07f1f', fg='#fff', fs=6), 242, 1.1) + sign2(124, 'เรียกคืนสินค้าแล้ว', 'รายงานใน 5 วัน', '#e07f1f')),
 ('dangerous-goods-warning', 'dgban', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + megaphone(124, 118) + label(124, 84, 'ห้ามขาย', bg='#c0392b', fg='#fff', fs=6.5), 124, 1.15) + sign2(226, 'สั่งห้ามขายแล้ว', 'ประกาศใน 3 วัน', '#c0392b')),
 ('conditional-land-house-built', 'clgift', (-20, 380), lambda: BG('outdoor', 'L') + big(bungalow(124) + label(124, 60, 'ที่ดินมีเงื่อนไข', bg='#7a5ab0', fg='#fff', fs=6), 124, 0.95) + sign2(226, 'สร้างบนที่มีเงื่อนไข', 'ใช้หลักลาภมิควรได้', '#7a5ab0')),
 ('car-insurance-claim-subrogation-third', 'o41claim', (-20, 380), lambda: BG('outdoor', 'L') + big(scratchedcar(118) + label(118, 86, 'ประกันจ่ายแล้ว', bg='#3d7ea6', fg='#fff', fs=6), 118, 0.9) + sign2(226, 'ประกันจ่ายแล้ว', 'ไล่เบี้ยคู่กรณีได้', '#3d7ea6')),
 ('car-insurance-claim-subrogation-third', 'o41direct', (-20, 380), lambda: BG('kitchen', 'R') + big(teaktable(240, 146, 60) + doc2(230, 86, 'กรมธรรม์คู่กรณี', '#2e8a6a') + label(258, 100, 'เรียกตรง', bg='#2e8a6a', fg='#fff', fs=6), 240, 1.05) + sign2(124, 'เรียกจาก', 'ประกันคู่กรณีได้ตรง', '#2e8a6a')),
 ('car-insurance-claim-subrogation-third', 'o41deny', (-20, 380), lambda: BG('court', 'L') + big(teaktable(194, 146, 64) + torndoc(176, 90) + label(212, 100, 'ประมาทร้ายแรง', bg='#c0392b', fg='#fff', fs=5.6), 194, 0.9) + sign2(284, 'ประมาทร้ายแรง', 'ประกันไม่ต้องจ่าย', '#c0392b')),
 ('patent-application-drafting', 'padraft', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + doc2(110, 86, 'คำขอสิทธิบัตร', '#3d7ea6') + ideabulb(146, 118, 'วิธีทำ'), 124, 1.05) + sign2(226, 'เขียนให้', 'คนในสาขาทำตามได้', '#3d7ea6')),
 ('patent-application-drafting', 'pasplit', (-20, 380), lambda: BG('gov', 'R') + big(daydial(240, '120', 'วัน', 146, '#e07f1f'), 240, 1.05) + sign2(124, 'ถูกสั่งแยกคำขอ', 'ยื่นใน 120 วัน', '#e07f1f')),
 ('patent-application-drafting', 'pasecret', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(124, 146, 60) + lockedfile(116, 118) + label(144, 92, '90 วัน', bg='#c0392b', fg='#fff', fs=6.5), 124, 1.15) + sign2(226, 'ไม่ส่งเอกสารใน 90 วัน', 'คำขอหลุด', '#c0392b')),
 ('late-wage-interest-surcharge', 'w4wait', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(124, 146, 60) + coinstacks(116, 118) + label(144, 92, '15%/ปี', bg='#e07f1f', fg='#fff', fs=6.5), 124, 1.15) + sign2(226, 'จ่ายค่าจ้างช้า', 'ดอกเบี้ย 15% ต่อปี', '#e07f1f')),
 ('late-wage-interest-surcharge', 'w4calc', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + bigcal(215, 74, 'ทุก 7 วัน', ('7', '14')), 240, 1.05) + sign2(124, 'จงใจไม่จ่าย', 'เพิ่ม 15% ทุก 7 วัน', '#c0392b')),
 ('late-wage-interest-surcharge', 'w4office', (-20, 380), lambda: BG('gov', 'L') + big(safe(194) + label(194, 94, 'วางเงินแล้ว', bg='#2e8a6a', fg='#fff', fs=6), 194, 0.95) + sign2(284, 'วางเงินต่ออธิบดี', 'ดอกเบี้ยหยุด', '#2e8a6a')),
 ('land-survey-zone-must-report', 'lsnotice', (-20, 380), lambda: BG('warehouse', 'L') + big(teaktable(124, 146, 60) + doc2(110, 86, 'ประกาศเดินสำรวจ', '#3d7ea6') + magnifier2(146, 118, 'แผนที่'), 124, 1.05) + sign2(226, 'ดูแผนที่', 'ท้ายประกาศก่อน', '#3d7ea6')),
 ('land-survey-zone-must-report', 'lspoint', (-20, 380), lambda: BG('outdoor', 'R') + big(surveytripod(240) + label(240, 90, 'แจ้งตามเวลา', bg='#e07f1f', fg='#fff', fs=6), 240, 1.3) + sign2(124, 'แจ้งสิทธิ', 'ภายในเวลาที่ประกาศ', '#e07f1f')),
 ('fake-pool-villa-booking-deposit-scam', 'f40arrive', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 118, 'จองพูลวิลล่า'), 124, 1.05) + sign2(226, 'มัดจำที่พักไม่มีจริง', 'เป็นฉ้อโกง', '#c0392b')),
 ('fake-pool-villa-booking-deposit-scam', 'f40clone', (-20, 380), lambda: BG('court', 'R') + big(teaktable(240, 146, 60) + photoframe_bw(232, 84) + label(258, 100, 'เพจปลอม', bg='#c0392b', fg='#fff', fs=6), 240, 1.1) + sign2(124, 'ปลอมเพจที่พักจริง', 'โทษหนักขึ้น', '#c0392b')),
 ('buy-buffalo-cattle-must-register', 'o40lead', (-20, 380), lambda: BG('home', 'L') + big(goat(124) + label(124, 108, 'ไม่จดทะเบียน', bg='#c0392b', fg='#fff', fs=6), 124, 1.4) + sign2(226, 'ซื้อสัตว์ใหญ่ไม่จดทะเบียน', 'เป็นโมฆะ', '#c0392b')),
 ('subcontractor-wage-chain', 'w3money', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 60) + wagelist(234, 118) + label(258, 92, 'ทั้งสาย', bg='#3d7ea6', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'OT ค่าชดเชย', 'เรียกได้ทั้งสาย', '#3d7ea6')),
 ('subcontractor-wage-chain', 'w3office', (-20, 380), lambda: BG('office', 'L') + big(teaktable(194, 146, 64) + swaparrows(194, 118) + label(194, 84, 'ไล่เบี้ยคืน', bg='#2e8a6a', fg='#fff', fs=6), 194, 0.9) + sign2(284, 'จ่ายแทนแล้ว', 'ไล่เบี้ยคืนได้', '#2e8a6a')),
 ('state-allotted-land-baijong', 'safarm', (-20, 380), lambda: BG('shop', 'R') + big(ricefield2(240) + label(240, 92, 'ได้เอกสารสิทธิ', bg='#2e8a6a', fg='#fff', fs=6), 240, 1.05) + sign2(124, 'ทำประโยชน์ครบ', 'ได้เอกสารสิทธิ', '#2e8a6a')),
]

# ชุด v117 (เรื่อง 72–74)
RECIPES[:0] = [
 ('remote-access-app-fake-agency-drain', 'f39install', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 118, 'ติดตั้งแอปรีโมต'), 124, 1.05) + sign2(226, 'อ้างหน่วยงานให้โอน', 'เป็นฉ้อโกง', '#c0392b')),
 ('remote-access-app-fake-agency-drain', 'f39elder', (-20, 380), lambda: BG('condo', 'R') + big(teaktable(240, 146, 60) + photoframe_bw(232, 84) + label(258, 100, 'ผู้สูงอายุ', bg='#c0392b', fg='#fff', fs=6), 240, 1.1) + sign2(124, 'อาศัยความอ่อนแอ', 'โทษหนักขึ้น', '#c0392b')),
 ('certification-mark-rules', 'cmloom', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + certstamp(108, 118) + doc2(142, 88, 'หนังสืออนุญาต', '#3d7ea6'), 124, 1.05) + sign2(226, 'อนุญาตใช้ตรารับรอง', 'ต้องเป็นหนังสือ', '#3d7ea6')),
 ('certification-mark-rules', 'cmowner', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + certstamp(238, 118) + label(240, 80, 'ใช้เองไม่ได้', bg='#c0392b', fg='#fff', fs=6), 240, 1.1) + sign2(124, 'เจ้าของตรารับรอง', 'ใช้เองไม่ได้', '#c0392b')),
 ('certification-mark-rules', 'cmrules', (-20, 380), lambda: BG('gov', 'L') + big(daydial(124, '60', 'วัน', 146, '#7a5ab0'), 124, 1.1) + sign2(226, 'ร้านเสียหาย', 'อุทธรณ์ได้ใน 60 วัน', '#7a5ab0')),
 ('bought-used-car-seized-seller-liable', 'o39finance', (-20, 380), lambda: BG('outdoor', 'L') + big(usedcar(114, 146, '#5a5f6a') + label(114, 88, 'ถูกยึด', bg='#e07f1f', fg='#fff', fs=6.5), 114, 0.9) + sign2(226, 'มีสิทธิอยู่ก่อน', 'ผู้ขายต้องรับผิด', '#e07f1f')),
 ('bought-used-car-seized-seller-liable', 'o39knew', (-20, 380), lambda: BG('warehouse', 'R') + big(teaktable(240, 146, 60) + doc2(230, 86, 'ติดไฟแนนซ์', '#5a5f6a') + magnifier2(258, 118, 'รู้แล้ว'), 240, 1.05) + sign2(124, 'รู้อยู่แล้วตอนซื้อ', 'ผู้ขายไม่ต้องรับผิด', '#5a5f6a')),
 ('manager-sales-no-ot', 'w2office', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + nameplate(110, 118, 'ผู้จัดการ') + doc2(142, 88, 'อำนาจจ้าง', '#7a5ab0'), 124, 1.1) + sign2(226, 'ต้องมีอำนาจจริง', 'จ้าง/เลิกจ้างได้', '#7a5ab0')),
 ('manager-sales-no-ot', 'w2sales', (-20, 380), lambda: BG('outdoor', 'R') + big(motorbike(240) + label(240, 74, 'งานนอกสถานที่', bg='#e07f1f', fg='#fff', fs=6), 240, 1.05) + sign2(124, 'งานนอกสถานที่', 'ได้ค่าตอบแทนแทน', '#e07f1f')),
 ('duress-signed-contract-voidable', 'o38threat', (-20, 380), lambda: BG('court', 'L') + big(teaktable(124, 146, 60) + torndoc(104, 84) + label(140, 96, 'บอกล้างได้', bg='#c0392b', fg='#fff', fs=6), 124, 1.1) + sign2(226, 'ขู่ภัยร้ายแรง', 'สัญญาบอกล้างได้', '#c0392b')),
 ('duress-signed-contract-voidable', 'o38right', (-20, 380), lambda: BG('kitchen', 'R') + big(teaktable(240, 146, 60) + govenvelope(232, 118) + label(256, 92, 'ทวงตามสิทธิ', bg='#5a5f6a', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'ขู่ฟ้องตามสิทธิ', 'ไม่ใช่การข่มขู่', '#5a5f6a')),
 ('duress-signed-contract-voidable', 'o38deadline', (-20, 380), lambda: BG('home', 'L') + big(daydial(194, '1', 'ปี', 146, '#e07f1f'), 194, 0.9) + sign2(284, 'บอกล้างได้', 'ใน 1 ปีหลังพ้นการขู่', '#e07f1f')),
 ('crypto-forex-investment-group-scam', 'f38profit', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 118, 'กำไร +300%'), 124, 1.05) + sign2(226, 'กำไรปลอมให้โอนเพิ่ม', 'เป็นฉ้อโกง', '#c0392b')),
 ('crypto-forex-investment-group-scam', 'f38group', (-20, 380), lambda: BG('shop', 'R') + big(shopcrowd(244, 146, 4) + label(244, 70, 'ชวนคนมาก', bg='#c0392b', fg='#fff', fs=6), 244, 0.95) + sign2(124, 'ชวนคนจำนวนมาก', 'ฉ้อโกงประชาชน', '#c0392b')),
 ('consumer-trial-appeal', 'ctnotice', (-20, 380), lambda: BG('court', 'L') + big(emptychairs(96, 3) + label(124, 92, 'ขาดนัด', bg='#e07f1f', fg='#fff', fs=6.5), 124, 1.05) + sign2(226, 'ขาดนัด', 'ถือว่าสละสิทธินัดนั้น', '#e07f1f')),
 ('consumer-trial-appeal', 'cthearing', (-20, 380), lambda: BG('court', 'R') + big(podiummic(236) + label(240, 70, 'รอศาลอนุญาต', bg='#3d7ea6', fg='#fff', fs=6), 240, 1.0) + sign2(124, 'ทนายจะถามพยาน', 'ต้องรอศาลอนุญาต', '#3d7ea6')),
 ('consumer-trial-appeal', 'ctappeal', (-20, 380), lambda: BG('gov', 'L') + big(daydial(124, '1', 'เดือน', 146, '#3d7ea6'), 124, 1.1) + sign2(226, 'อุทธรณ์คดีผู้บริโภค', 'ภายใน 1 เดือน', '#3d7ea6')),
 ('condo-registered-land-locked', 'crlock', (-20, 380), lambda: BG('condo', 'R') + big(teaktable(240, 146, 60) + pinkbook(232, 118) + padlock(254, 98) + label(240, 82, 'จำนองเพิ่มไม่ได้', bg='#c0392b', fg='#fff', fs=5.6), 240, 1.15) + sign2(124, 'ที่ดินคอนโด', 'จำนองเพิ่มไม่ได้', '#c0392b')),
 ('rent-due-date-defect-notice', 'rdroom', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + bigcal(99, 74, 'ค่าเช่า', ('31',)), 124, 1.05) + sign2(226, 'ไม่กำหนดวันจ่าย', 'จ่ายสิ้นเดือน', '#3d7ea6')),
 ('rent-due-date-defect-notice', 'rdleak', (-20, 380), lambda: BG('kitchen', 'R') + big(leakstain(236, 70) + pail(240) + label(260, 116, 'แจ้งโดยพลัน', bg='#e07f1f', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'ห้องชำรุด', 'แจ้งเจ้าของโดยพลัน', '#e07f1f')),
 ('gift-with-burden-child-not-pay', 'o37unpaid', (-20, 380), lambda: BG('warehouse', 'L') + big(teaktable(124, 146, 60) + pinkbook(110, 118) + doc2(142, 88, 'ภาระ: เลี้ยงพ่อ', '#c0392b'), 124, 1.1) + sign2(226, 'ไม่ทำตามภาระ', 'เรียกบ้านคืนได้', '#c0392b')),
 ('gift-with-burden-child-not-pay', 'o37third', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(240, 146, 60) + doc2(232, 86, 'คนอื่นเรียกเอง', '#5a5f6a') + label(258, 100, 'พ่อเรียกไม่ได้', bg='#5a5f6a', fg='#fff', fs=5.4), 240, 1.05) + sign2(124, 'คนอื่นเรียกเอง', 'พ่อเรียกคืนไม่ได้', '#5a5f6a')),
 ('gift-with-burden-child-not-pay', 'o37value', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(194, 146, 64) + pinkbook(184, 118) + coinstacks(212, 118), 194, 0.9) + sign2(284, 'ภาระเกินราคาบ้าน', 'จ่ายเท่าราคาบ้าน', '#3d7ea6')),
 ('consumer-lawsuit-filing', 'clcounter', (-20, 380), lambda: BG('shop', 'L') + big(podiummic(120) + label(124, 70, 'ฟ้องปากเปล่า', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.0) + sign2(226, 'ฟ้องปากเปล่าได้', 'ไม่ต้องจ้างทนาย', '#2e8a6a')),
 ('consumer-lawsuit-filing', 'clfoundation', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + doc2(232, 86, 'หนังสือลูกค้า', '#3d7ea6') + stamp(258, 116, '#3d7ea6'), 240, 1.05) + sign2(124, 'มูลนิธิจะยอมความ', 'ต้องมีหนังสือลูกค้า', '#3d7ea6')),
 ('consumer-lawsuit-filing', 'clevidence', (-20, 380), lambda: BG('outdoor', 'L') + big(teaktable(124, 146, 60) + doc2(110, 86, 'สืบพยานไว้ก่อน', '#7a5ab0') + hourglass(146, 118), 124, 1.05) + sign2(226, 'กลัวหลักฐานหาย', 'ขอสืบไว้ก่อน', '#7a5ab0')),
]

# ชุด v118 (เรื่อง 70–72)
RECIPES[:0] = [
 ('concert-ticket-resale-fake-qr-scam', 'f37ghost', (-20, 380), lambda: BG('outdoor', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 118, 'บัตรคอนเสิร์ต QR'), 124, 1.05) + sign2(226, 'ขายบัตรที่ไม่มีจริง', 'เป็นฉ้อโกง', '#c0392b')),
 ('annual-leave-carryover-pay', 'w1beach', (-20, 380), lambda: BG('home', 'L') + big(suitcases(138) + label(124, 92, 'พักร้อน ≥ 6 วัน', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.0) + sign2(226, 'ทำงานครบ 1 ปี', 'พักร้อน ≥ 6 วัน', '#2e8a6a')),
 ('annual-leave-carryover-pay', 'w1desk', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + coinstacks(232, 118) + label(256, 94, 'จ่ายค่าวันหยุด', bg='#e07f1f', fg='#fff', fs=5.6), 240, 1.15) + sign2(124, 'ไม่ให้หยุด', 'ต้องจ่ายค่าทำงานวันหยุด', '#e07f1f')),
 ('wage-payment-form-place', 'w0coupon', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + cashstack(116, 118, '฿') + label(142, 90, 'เงินบาทเท่านั้น', bg='#3d7ea6', fg='#fff', fs=5.6), 124, 1.15) + sign2(226, 'ค่าจ้าง', 'ต้องจ่ายเป็นเงินบาท', '#3d7ea6')),
 ('wage-payment-form-place', 'w0bank', (-20, 380), lambda: BG('outdoor', 'R') + big(atm(242) + label(242, 70, 'ยินยอมแล้ว', bg='#3d7ea6', fg='#fff', fs=6), 242, 1.0) + sign2(124, 'จ่ายที่อื่น', 'ต้องได้รับความยินยอม', '#3d7ea6')),
 ('wage-payment-form-place', 'w0timeline', (-20, 380), lambda: BG('kitchen', 'L') + big(daydial(194, '3', 'วัน', 146, '#c0392b'), 194, 0.9) + sign2(284, 'ถูกเลิกจ้าง', 'ต้องได้เงินใน 3 วัน', '#c0392b')),
 ('trial-purchase-return-deadline-buyer', 'o36try', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + doc2(110, 86, 'ขายเผื่อชอบ', '#3d7ea6') + hourglass(146, 118), 124, 1.1) + sign2(226, 'ลองก่อนซื้อ', 'คือขายเผื่อชอบ', '#3d7ea6')),
 ('trial-purchase-return-deadline-buyer', 'o36notime', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(194, 146, 64) + bigcal(169, 74, 'ผู้ขายกำหนด', ('15',)), 194, 0.85) + sign2(284, 'ไม่มีกำหนดลองใช้', 'ผู้ขายกำหนดได้', '#3d7ea6')),
 ('task-job-like-review-deposit-scam', 'f36task', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 118, 'กดไลก์ได้เงิน'), 124, 1.05) + sign2(226, 'ให้โอนก่อนจึงถอนได้', 'คือหลอก', '#c0392b')),
 ('task-job-like-review-deposit-scam', 'f36public', (-20, 380), lambda: BG('warehouse', 'R') + big(shopcrowd(244, 146, 4) + label(244, 70, 'หลอกประชาชน', bg='#c0392b', fg='#fff', fs=6), 244, 0.95) + sign2(124, 'หลอกต่อประชาชน', 'โทษหนักขึ้น', '#c0392b')),
 ('old-possessor-title-no-sk1', 'opproof', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + doc2(230, 86, 'หลักฐานก่อน 2497', '#7a5ab0') + photoframe_bw(258, 84), 240, 1.05) + sign2(124, 'ต้องพิสูจน์', 'อยู่มาก่อนปี 2497', '#7a5ab0')),
 ('e-service-business-license', 'esstart', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + doc2(110, 86, 'พ.ร.ฎ. บริการออนไลน์', '#3d7ea6') + magnifier2(146, 118, 'เช็ก'), 124, 1.05) + sign2(226, 'เช็ก พ.ร.ฎ.', 'ก่อนเปิดบริการ', '#3d7ea6')),
 ('e-service-business-license', 'esrules', (-20, 380), lambda: BG('gov', 'R') + big(daydial(240, '90', 'วัน', 146, '#e07f1f'), 240, 1.05) + sign2(124, 'ไม่แก้ใน 90 วัน', 'ถูกถอนชื่อ', '#e07f1f')),
 ('e-service-business-license', 'espenalty', (-20, 380), lambda: BG('court', 'L') + big(teaktable(124, 146, 60) + handcuffs(116, 118) + label(142, 92, '≤ 3 ปี', bg='#c0392b', fg='#fff', fs=6.5), 124, 1.15) + sign2(226, 'ไม่มีใบอนุญาต', 'จำคุกถึง 3 ปี', '#c0392b')),
 ('work-break-weekly-off', 'w9calendar', (-20, 380), lambda: BG('kitchen', 'R') + big(teaktable(240, 146, 60) + bigcal(215, 74, 'วันหยุด', ('7', '14')), 240, 1.05) + sign2(124, 'วันหยุดห่างกัน', 'ไม่เกิน 6 วัน', '#3d7ea6')),
 ('work-break-weekly-off', 'w9hotel', (-20, 380), lambda: BG('shop', 'L') + big(daydial(194, '4', 'สัปดาห์', 146, '#2e8a6a'), 194, 0.9) + sign2(284, 'สะสมวันหยุดได้', 'แต่ใน 4 สัปดาห์', '#2e8a6a')),
 ('title-resurvey-area-differs', 'tsfamily', (-20, 380), lambda: BG('outdoor', 'L') + big(landplot2(124, 100, 'ตามที่ทำประโยชน์'), 124, 1.0) + sign2(226, 'ออกโฉนด', 'ตามเนื้อที่ทำประโยชน์', '#2e8a6a')),
 ('romance-scam-fake-profile-money', 'f35sick', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 118, 'ป่วย ขอยืมเงิน'), 124, 1.05) + sign2(226, 'แต่งเรื่องเท็จให้โอน', 'เป็นฉ้อโกง', '#c0392b')),
 ('romance-scam-fake-profile-money', 'f35fake', (-20, 380), lambda: BG('condo', 'R') + big(teaktable(240, 146, 60) + photoframe_bw(232, 84) + label(258, 100, 'โปรไฟล์ปลอม', bg='#c0392b', fg='#fff', fs=5.6), 240, 1.1) + sign2(124, 'แสดงตนเป็นคนอื่น', 'โทษหนักขึ้น', '#c0392b')),
 ('romance-scam-fake-profile-money', 'f35elder', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(194, 146, 64) + photoframe_bw(182, 86) + label(214, 100, 'ผู้สูงวัย', bg='#c0392b', fg='#fff', fs=6), 194, 0.9) + sign2(284, 'หลอกคนจิตใจอ่อนแอ', 'โทษหนักขึ้น', '#c0392b')),
 ('copyright-officer-raid', 'crshop', (-20, 380), lambda: BG('warehouse', 'L') + big(teaktable(124, 146, 60) + doc2(110, 86, 'บัตรเจ้าหน้าที่', '#3d7ea6') + magnifier2(146, 118, 'ดูบัตร'), 124, 1.05) + sign2(226, 'ดูบัตรเจ้าหน้าที่ก่อน', 'แล้วให้ความร่วมมือ', '#3d7ea6')),
 ('copyright-officer-raid', 'crseize', (-20, 380), lambda: BG('court', 'R') + big(archivebox(230) + archivebox(256) + label(243, 112, 'เฉพาะที่เกี่ยว', bg='#e07f1f', fg='#fff', fs=5.6), 243, 1.2) + sign2(124, 'ยึดได้แค่', 'ของที่เกี่ยวกับความผิด', '#e07f1f')),
 ('copyright-officer-raid', 'crcinema', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 118, 'ห้ามอัดในโรง'), 124, 1.05) + sign2(226, 'อัดหนังในโรง', 'คุกสูงสุด 4 ปี', '#c0392b')),
 ('agent-self-deal-follow-orders-account', 'o35self', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(124, 146, 60) + doc2(110, 86, 'ขายของตัวเอง', '#7a5ab0') + label(146, 100, 'ต้องยินยอม', bg='#7a5ab0', fg='#fff', fs=5.6), 124, 1.05) + sign2(226, 'ตัวแทนขายของตัวเองให้', 'ต้องได้รับยินยอม', '#7a5ab0')),
]

# ชุด v119 (เรื่อง 68–69)
RECIPES[:0] = [
 ('patent-compulsory-license', 'clopen', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + ideabulb(112, 118, 'สิทธิบัตร') + doc2(142, 88, 'คำยินยอม', '#2e8a6a'), 124, 1.1) + sign2(226, 'บันทึกยินยอมแล้ว', 'ใครขอก็ต้องให้', '#2e8a6a')),
 ('patent-compulsory-license', 'clidle', (-20, 380), lambda: BG('warehouse', 'R') + big(lockedforklift(244) + label(244, 70, 'ไม่ใช้ 3–4 ปี', bg='#e07f1f', fg='#fff', fs=6), 244, 1.0) + sign2(124, 'ไม่ใช้สิทธิ 3–4 ปี', 'ขอใช้สิทธิได้', '#e07f1f')),
 ('patent-compulsory-license', 'clfee', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + coinstacks(116, 118) + label(144, 92, 'ค่าตอบแทน', bg='#3d7ea6', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'ใช้สิทธิแล้ว', 'เจ้าของยังได้ค่าตอบแทน', '#3d7ea6')),
 ('partnership-friends-shop-liability', 'o34labor', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + hardhat(112, 118) + coinstacks(144, 118) + label(124, 84, 'หุ้นแรงงาน', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'ลงหุ้นด้วยแรงงาน', 'ก็ได้', '#2e8a6a')),
 ('partnership-friends-shop-liability', 'o34leave', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(194, 146, 64) + doc2(180, 92, 'หนี้เก่า', '#c0392b') + coinstacks(214, 118), 194, 0.9) + sign2(284, 'ออกจากหุ้นแล้ว', 'หนี้เก่ายังต้องรับผิด', '#c0392b')),
 ('loan-app-threat-contacts-shame', 'f34contacts', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 118, 'ส่งหาทุกรายชื่อ'), 124, 1.05) + sign2(226, 'ขู่ประจานให้จ่าย', 'ผิดฐานข่มขืนใจ', '#c0392b')),
 ('loan-app-threat-contacts-shame', 'f34threat', (-20, 380), lambda: BG('condo', 'R') + big(teaktable(240, 146, 60) + megaphone(240, 118) + label(240, 84, 'ข่มขู่', bg='#c0392b', fg='#fff', fs=6.5), 240, 1.15) + sign2(124, 'ขู่ให้กลัว', 'ก็มีความผิด', '#c0392b')),
 ('labor-inspector-weekly-ot', 'w8clinic', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + medcert(112, 118) + stethoscope(144, 118), 124, 1.15) + sign2(226, 'ลาทำหมัน', 'ตามที่แพทย์กำหนด', '#2e8a6a')),
 ('labor-inspector-weekly-ot', 'w8week', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + bigcal(215, 74, 'วันลา', ('3',)), 240, 1.05) + sign2(124, 'วันลา', 'นับเป็นวันทำงาน', '#3d7ea6')),
 ('auction-house-land-tax-arrears', 'ahled', (-20, 380), lambda: BG('outdoor', 'L') + big(bungalow(124) + label(124, 60, 'แจ้งท้องถิ่นก่อน', bg='#3d7ea6', fg='#fff', fs=6), 124, 0.95) + sign2(226, 'ก่อนขายทอดตลาด', 'แจ้งท้องถิ่น', '#3d7ea6')),
 ('auction-house-land-tax-arrears', 'ahcheck', (-20, 380), lambda: BG('court', 'R') + big(auctionsign(232) + label(242, 70, 'ถามยอดภาษี', bg='#e07f1f', fg='#fff', fs=6), 240, 0.95) + sign2(124, 'ถามยอดภาษีค้าง', 'ก่อนยกป้าย', '#e07f1f')),
 ('work-tenure-piecerate', 'w7renew', (-20, 380), lambda: BG('warehouse', 'L') + big(teaktable(124, 146, 64) + doc2(108, 86, 'ช่วง 1', '#3d7ea6') + doc2(140, 86, 'ช่วง 2', '#3d7ea6') + label(124, 124, 'นับรวม', bg='#2e8a6a', fg='#fff', fs=5.6), 124, 1.05) + sign2(226, 'จ้างเป็นช่วงๆ', 'นับอายุงานรวม', '#3d7ea6')),
 ('work-tenure-piecerate', 'w7piece', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 60) + beadtray(240, 118) + label(240, 86, 'ค่าเฉลี่ย', bg='#2e8a6a', fg='#fff', fs=6), 240, 1.2) + sign2(124, 'จ้างรายชิ้น', 'ใช้ค่าเฉลี่ยงวดก่อน', '#2e8a6a')),
 ('tm-registrar-revoke', 'rvrenew', (-20, 380), lambda: BG('office', 'L') + big(daydial(124, '60', 'วัน', 146, '#e07f1f'), 124, 1.1) + sign2(226, 'นายทะเบียนสั่งแก้', 'มีเวลา 60 วัน', '#e07f1f')),
 ('tm-registrar-revoke', 'rvmoved', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + govenvelope(232, 118) + label(256, 92, '15 วัน', bg='#e07f1f', fg='#fff', fs=6.5), 240, 1.15) + sign2(124, 'แจ้งชี้แจง', 'ภายใน 15 วัน', '#e07f1f')),
 ('tm-registrar-revoke', 'rvappeal', (-20, 380), lambda: BG('court', 'L') + big(tmboard(124, 146, 'ตราเรา', False) + label(124, 52, 'อุทธรณ์ 60 วัน', bg='#7a5ab0', fg='#fff', fs=6), 124, 0.9) + sign2(226, 'อุทธรณ์ต่อคณะกรรมการ', 'ภายใน 60 วัน', '#7a5ab0')),
 ('hire-service-civil-rules-skill-absence', 'o33substitute', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(124, 146, 64) + swaparrows(124, 118) + label(124, 84, 'ต้องขอก่อน', bg='#3d7ea6', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'ส่งคนอื่นมาทำแทน', 'ต้องขออนุญาตก่อน', '#3d7ea6')),
 ('hire-service-civil-rules-skill-absence', 'o33skill', (-20, 380), lambda: BG('kitchen', 'R') + big(teaktable(240, 146, 60) + wrench(232, 96) + label(256, 96, 'ฝีมือไม่ถึง', bg='#c0392b', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'อ้างฝีมือแต่ไม่มี', 'เลิกจ้างได้', '#c0392b')),
 ('hire-service-civil-rules-skill-absence', 'o33renew', (-20, 380), lambda: BG('outdoor', 'L') + big(teaktable(194, 146, 64) + doc2(194, 92, 'สัญญาใหม่', '#2e8a6a'), 194, 0.9) + sign2(284, 'ทำต่อแล้วเงียบ', 'เป็นสัญญาใหม่', '#2e8a6a')),
 ('false-ad-supplement-cream-page', 'f33cure', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + warnbottle(116, 118) + label(142, 90, 'หายขาด 100%?', bg='#c0392b', fg='#fff', fs=5.6), 124, 1.2) + sign2(226, 'อ้างผลเกินจริง', 'ผิดกฎหมาย', '#c0392b')),
 ('false-ad-supplement-cream-page', 'f33label', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(240, 146, 60) + warnbottle(232, 118) + label(256, 92, 'ฉลากเท็จ', bg='#c0392b', fg='#fff', fs=6), 240, 1.2) + sign2(124, 'ฉลากเท็จ', 'มีโทษจำคุก', '#c0392b')),
 ('false-ad-supplement-cream-page', 'f33repeat', (-20, 380), lambda: BG('home', 'L') + big(teaktable(194, 146, 64) + handcuffs(184, 118) + label(212, 100, '× 2', bg='#c0392b', fg='#fff', fs=7), 194, 0.95) + sign2(284, 'ทำผิดซ้ำ', 'โทษหนักขึ้นเท่าตัว', '#c0392b')),
]

# ชุด v120 (เรื่อง 65–67)
RECIPES[:0] = [
 ('tm-own-name-transfer', 'onfront', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + nameplate(124, 118, 'ร้านสมชาย') + label(124, 88, 'ชื่อตัวเอง', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.25) + sign2(226, 'ใช้ชื่อสกุลตัวเอง', 'โดยสุจริตได้', '#2e8a6a')),
 ('tm-own-name-transfer', 'onhandover', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(240, 146, 60) + doc2(230, 86, 'โอนคำขอ', '#3d7ea6') + govenvelope(258, 118), 240, 1.1) + sign2(124, 'โอนคำขอจดทะเบียน', 'แจ้งนายทะเบียนด้วย', '#3d7ea6')),
 ('tm-own-name-transfer', 'oncertificate', (-20, 380), lambda: BG('office', 'L') + big(daydial(124, '60', 'วัน', 146, '#e07f1f'), 124, 1.1) + sign2(226, 'ค่าธรรมเนียมจด', 'ชำระใน 60 วัน', '#e07f1f')),
 ('rent-car-pawn-embezzle', 'f32car', (-20, 380), lambda: BG('outdoor', 'L') + big(usedcar(114, 146, '#e07f1f') + label(114, 88, 'รถเช่า → จำนำ', bg='#c0392b', fg='#fff', fs=6), 114, 0.9) + sign2(226, 'เอารถเช่าไปจำนำ', 'เป็นยักยอก', '#c0392b')),
 ('rent-car-pawn-embezzle', 'f32fakeid', (-20, 380), lambda: BG('condo', 'R') + big(teaktable(240, 146, 60) + bigcard(240, 118, '#3d7ea6') + label(240, 80, 'บัตรปลอม', bg='#c0392b', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'ใช้บัตรปลอมเช่า', 'อาจเป็นฉ้อโกง', '#c0392b')),
 ('rent-car-pawn-embezzle', 'f32pawn', (-20, 380), lambda: BG('shop', 'L') + big(pawncounter(194) + label(194, 92, 'รับจำนำ', bg='#c0392b', fg='#fff', fs=6), 194, 0.85) + sign2(284, 'คนรับจำนำ', 'อาจผิดรับของโจร', '#c0392b')),
 ('insurance-nondisclosure-claim-deny', 'o32hide', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + doc2(110, 86, 'ใบสมัครประกัน', '#c0392b') + medcert(144, 118), 124, 1.1) + sign2(226, 'ปกปิดข้อสำคัญ', 'บริษัทบอกล้างได้', '#c0392b')),
 ('closed-finance-mortgage-no-setoff', 'n40setoff', (-20, 380), lambda: BG('court', 'L') + big(teaktable(124, 146, 60) + doc2(112, 86, 'ซื้อหนี้ทีหลัง', '#c0392b') + label(146, 100, 'หักไม่ได้', bg='#c0392b', fg='#fff', fs=6), 124, 1.05) + sign2(226, 'ซื้อหนี้หลังเกิดเหตุ', 'หักกลบไม่ได้', '#c0392b')),
 ('closed-finance-mortgage-no-setoff', 'n40protect', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + doc2(110, 86, 'ผู้ชำระบัญชี', '#3d7ea6') + magnifier2(146, 118, 'ตรวจ'), 124, 1.05) + sign2(226, 'ทุกช่องทาง', 'ตรวจกับผู้ชำระบัญชี', '#3d7ea6')),
 ('unpaid-trial-admin-job-scam', 'taad', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 118, 'ทดลองงานฟรี 7 วัน'), 124, 1.05) + sign2(226, 'หลอกให้ทำงานฟรี', 'อาจผิดอาญา', '#c0392b')),
 ('unpaid-trial-admin-job-scam', 'tagroup', (-20, 380), lambda: BG('outdoor', 'R') + big(shopcrowd(244, 146, 4) + label(244, 70, 'รวมผู้เสียหาย', bg='#3d7ea6', fg='#fff', fs=6), 244, 0.95) + sign2(124, 'รวมผู้เสียหาย', 'แจ้งความพร้อมกัน', '#3d7ea6')),
 ('insurer-foreclosed-house-sell-5y', 'n39extend', (-20, 380), lambda: BG('warehouse', 'L') + big(teaktable(124, 146, 60) + doc2(110, 86, 'ขอขยายเวลา', '#3d7ea6') + hourglass(146, 118), 124, 1.1) + sign2(226, 'ขยายเวลาถือทรัพย์', 'นายทะเบียนอนุญาต', '#3d7ea6')),
 ('insurer-foreclosed-house-sell-5y', 'n39npa', (-20, 380), lambda: BG('condo', 'L') + big(bungalow(124) + label(124, 60, 'บ้าน NPA', bg='#2e8a6a', fg='#fff', fs=6.5), 124, 0.95) + sign2(226, 'ซื้อบ้าน NPA', 'ตรวจเอกสารก่อน', '#2e8a6a')),
 ('hire-purchase-return-default-two', 'o31paper', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(124, 146, 64) + handshake2(124, 118) + label(124, 86, 'ปากเปล่า = โมฆะ', bg='#c0392b', fg='#fff', fs=5.6), 124, 1.05) + sign2(226, 'เช่าซื้อปากเปล่า', 'เป็นโมฆะ', '#c0392b')),
 ('hire-purchase-return-default-two', 'o31seize', (-20, 380), lambda: BG('outdoor', 'L') + big(usedcar(194, 146, '#c0392b') + label(194, 88, 'ขาด 2 งวดติด', bg='#c0392b', fg='#fff', fs=6), 194, 0.75) + sign2(284, 'ขาดผ่อน 2 งวดติด', 'ถูกบอกเลิกได้', '#c0392b')),
 ('hacked-account-borrow-friends', 'f31hack', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 118, 'เพื่อนขอยืมเงิน'), 124, 1.05) + sign2(226, 'แอบอ้างเป็นเพื่อน', 'โทษหนักขึ้น', '#c0392b')),
 ('hacked-account-borrow-friends', 'f31elder', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 60) + photoframe_bw(232, 84) + label(258, 100, 'เด็ก/ผู้ป่วย', bg='#c0392b', fg='#fff', fs=5.6), 240, 1.1) + sign2(124, 'หลอกเด็กหรือผู้ป่วย', 'โทษหนักขึ้น', '#c0392b')),
 ('competition-inspection-visit', 'civisit', (-20, 380), lambda: BG('warehouse', 'L') + big(teaktable(124, 146, 60) + nameplate(112, 118, 'เจ้าหน้าที่') + magnifier2(146, 118, 'ดูบัตร'), 124, 1.2) + sign2(226, 'ขอดูบัตรก่อน', 'แล้วให้ความร่วมมือ', '#3d7ea6')),
 ('competition-inspection-visit', 'cisecret', (-20, 380), lambda: BG('court', 'R') + big(teaktable(240, 146, 60) + lockedfile(240, 118) + label(240, 82, 'ห้ามเปิดเผย', bg='#c0392b', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'ข้อมูลลับรั่ว', 'คนเปิดเผยมีโทษ', '#c0392b')),
 ('competition-inspection-visit', 'cisettle', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + nameplate(110, 118, 'กรรมการ') + handcuffs(146, 118), 124, 1.2) + sign2(226, 'กรรมการสั่งหรือละเลย', 'รับโทษด้วย', '#c0392b')),
 ('cat-boarding-implied-fee', 'cbcat', (-20, 380), lambda: BG('condo', 'L') + big(cat(124, 146, '#e8a05a', 1.3) + label(124, 92, 'รับฝากแมว', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.1) + sign2(226, 'รับฝากเป็นอาชีพ', 'มีค่าฝาก', '#2e8a6a')),
 ('cat-boarding-implied-fee', 'cbcollar', (-20, 380), lambda: BG('home', 'R') + big(cat(240, 146, '#8a8f9a', 1.3) + label(240, 92, 'ต้องระวังมาก', bg='#e07f1f', fg='#fff', fs=6), 240, 1.1) + sign2(124, 'รับเงินค่าฝากแล้ว', 'ต้องระวังมาก', '#e07f1f')),
 ('pharmacist-tiktok-customer-meds', 'ptreport', (-20, 380), lambda: BG('gov', 'R') + big(teaktable(240, 146, 60) + bigphone2(240, 118, 'แคปคลิปไว้'), 240, 1.05) + sign2(124, 'เก็บหลักฐาน', 'ก่อนขอให้ลบ', '#3d7ea6')),
]

# ชุด v121 (เรื่อง 64–65)
RECIPES[:0] = [
 ('mediator-fairness', 'mfroom', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + balance2(124, 118) + label(124, 80, 'เป็นกลาง', bg='#3d7ea6', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'ผู้ไกล่เกลี่ย', 'ต้องเป็นกลางและอิสระ', '#3d7ea6')),
 ('mediator-fairness', 'mfobject', (-20, 380), lambda: BG('gov', 'R') + big(emptychairs(222, 2) + label(240, 92, 'ไม่มา 2 ครั้ง', bg='#c0392b', fg='#fff', fs=6), 240, 1.1) + sign2(124, 'ไม่มาเกินสองครั้ง', 'ถอดถอนได้', '#c0392b')),
 ('mediator-fairness', 'mfnew', (-20, 380), lambda: BG('court', 'L') + big(teaktable(124, 146, 60) + doc2(110, 86, 'เอกสารเดิม', '#2e8a6a') + swaparrows(146, 118), 124, 1.1) + sign2(226, 'ตั้งผู้ไกล่เกลี่ยใหม่', 'ใช้เอกสารเดิมได้', '#2e8a6a')),
 ('creditor-default-refuses-take', 'o30refuse', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + cashstack(116, 118, '฿') + label(142, 90, 'ไม่ยอมรับ', bg='#c0392b', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'เจ้าหนี้ไม่ยอมรับเงิน', 'เจ้าหนี้ผิดนัด', '#c0392b')),
 ('creditor-default-refuses-take', 'o30pickup', (-20, 380), lambda: BG('warehouse', 'R') + big(sealedcrates(208) + label(242, 102, 'ของพร้อมแล้ว', bg='#2e8a6a', fg='#fff', fs=6), 242, 1.1) + sign2(124, 'แจ้งว่าของพร้อม', 'ก็พอแล้ว', '#2e8a6a')),
 ('creditor-default-refuses-take', 'o30ready', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(194, 146, 64) + hourglass(184, 118) + label(212, 100, 'ยังไม่พร้อม', bg='#5a5f6a', fg='#fff', fs=6), 194, 0.95) + sign2(284, 'ลูกหนี้ยังไม่พร้อม', 'เจ้าหนี้ยังไม่ผิดนัด', '#5a5f6a')),
 ('community-check-local-project-corruption', 'n38graft', (-20, 380), lambda: BG('outdoor', 'L') + big(scaffold(87, 146, 74, 80) + label(124, 56, 'ทุจริต?', bg='#c0392b', fg='#fff', fs=6.5), 124, 1.0) + sign2(226, 'ทุจริตโครงการ', 'ชุมชนช่วยต้าน', '#c0392b')),
 ('community-check-local-project-corruption', 'n38plan', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + ballotbox(124, 118) + label(124, 86, 'ชุมชนร่วมตัดสิน', bg='#2e8a6a', fg='#fff', fs=5.6), 124, 1.15) + sign2(226, 'โครงการกระทบชุมชน', 'ร่วมตัดสินใจ', '#2e8a6a')),
 ('bought-car-flooded-before-delivery', 'bflot', (-20, 380), lambda: BG('condo', 'L') + big(usedcar(114, 146, '#3d7ea6') + water(64, 168, 128) + label(114, 86, 'ท่วมก่อนส่ง', bg='#e07f1f', fg='#fff', fs=6), 114, 0.9) + sign2(226, 'รถคันเฉพาะ', 'ภัยตกผู้ซื้อ', '#e07f1f')),
 ('bought-car-flooded-before-delivery', 'bfwarn', (-20, 380), lambda: BG('outdoor', 'R') + big(flooded_shop(204) + label(244, 70, 'ผู้ขายประมาท', bg='#3d7ea6', fg='#fff', fs=6), 244, 0.95) + sign2(124, 'ผู้ขายประมาท', 'ผลอาจต่างไป', '#3d7ea6')),
 ('wrong-transfer-refund-scam-trick', 'f29call', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 118, 'โอนผิด ช่วยโอนคืน'), 124, 1.05) + sign2(226, 'ขอให้โอนไปบัญชีอื่น', 'ระวังมิจฉาชีพ', '#c0392b')),
 ('wrong-transfer-refund-scam-trick', 'f29keep', (-20, 380), lambda: BG('court', 'R') + big(teaktable(240, 146, 60) + coinstacks(230, 118) + handcuffs(258, 118), 240, 1.15) + sign2(124, 'เก็บเงินที่โอนผิด', 'เป็นยักยอก', '#c0392b')),
 ('wrong-transfer-refund-scam-trick', 'f29goodfaith', (-20, 380), lambda: BG('home', 'L') + big(teaktable(194, 146, 64) + coinstacks(184, 118) + label(212, 100, 'คืนเท่าที่เหลือ', bg='#2e8a6a', fg='#fff', fs=5.6), 194, 0.95) + sign2(284, 'รับไว้โดยสุจริต', 'คืนเท่าที่ยังเหลือ', '#2e8a6a')),
 ('petty-patent-check', 'ppstall', (-20, 380), lambda: BG('warehouse', 'L') + big(teaktable(124, 146, 60) + ideabulb(116, 118, 'อนุสิทธิบัตร') + label(146, 92, 'ยังไม่ตรวจ', bg='#e07f1f', fg='#fff', fs=6), 124, 1.1) + sign2(226, 'อนุสิทธิบัตร', 'ยังไม่ได้ตรวจว่าใหม่', '#e07f1f')),
 ('petty-patent-check', 'pplab', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + doc2(230, 86, 'งานเก่า', '#5a5f6a') + magnifier2(258, 118, 'ไม่ใหม่'), 240, 1.05) + sign2(124, 'ไม่ใหม่จริง', 'เสี่ยงถูกเพิกถอน', '#c0392b')),
 ('petty-patent-check', 'ppswitch', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(124, 146, 64) + swaparrows(124, 118) + label(124, 84, 'วันยื่นเดิม', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'เปลี่ยนประเภทคำขอ', 'ยังได้วันยื่นเดิม', '#2e8a6a')),
 ('no-refund-paid-knowing-illegal', 'o29know', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(124, 146, 60) + cashstack(116, 118, '฿') + label(142, 90, 'รู้แต่ยังจ่าย', bg='#5a5f6a', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'รู้ว่าไม่ต้องจ่ายแต่จ่าย', 'ขอคืนไม่ได้', '#5a5f6a')),
 ('no-refund-paid-knowing-illegal', 'o29old', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + hourglass(230, 118) + receiptlong(256, 118) + label(240, 82, 'ขาดอายุความ', bg='#5a5f6a', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'จ่ายหนี้ขาดอายุความ', 'ขอคืนไม่ได้', '#5a5f6a')),
 ('no-refund-paid-knowing-illegal', 'o29bribe', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(194, 146, 64) + cashstack(184, 118, '฿') + handcuffs(214, 118), 194, 0.9) + sign2(284, 'จ่ายเรื่องผิดกฎหมาย', 'ขอคืนไม่ได้', '#c0392b')),
 ('neighbor-religious-ritual-home-noise', 'n37noise', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + megaphone(124, 118) + label(124, 84, 'ไม่รบกวน', bg='#3d7ea6', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'ทุกศาสนา', 'ไม่ขัดความสงบ', '#3d7ea6')),
 ('neighbor-religious-ritual-home-noise', 'n37rules', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + doc2(112, 86, 'กติกาเดียวกัน', '#3d7ea6') + balance2(146, 118), 124, 1.05) + sign2(226, 'กติกาเดียวกัน', 'ใช้กับทุกศาสนา', '#3d7ea6')),
 ('group-fund-admin-misuse', 'gftable', (-20, 380), lambda: BG('condo', 'R') + big(teaktable(240, 146, 60) + receiptlong(228, 118) + doc2(258, 88, 'ตารางสลิป', '#3d7ea6'), 240, 1.1) + sign2(124, 'รวมสลิป', 'ทำเป็นตาราง', '#3d7ea6')),
 ('cancel-notice-cannot-withdraw', 'cntalk', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 64) + handshake2(240, 118) + label(240, 86, 'ตกลงใหม่', bg='#2e8a6a', fg='#fff', fs=6), 240, 1.05) + sign2(124, 'อยากทำต่อ', 'ต้องตกลงใหม่', '#2e8a6a')),
]

# ชุด v122 (เรื่อง 62–63)
RECIPES[:0] = [
 ('revoke-gift-ungrateful-child', 'o28abuse', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + pinkbook(116, 118) + label(142, 90, 'เรียกคืนได้', bg='#c0392b', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'ลูกทำร้าย/ไม่เลี้ยงดู', 'เรียกของให้คืนได้', '#c0392b')),
 ('revoke-gift-ungrateful-child', 'o28deadline', (-20, 380), lambda: BG('court', 'R') + big(daydial(240, '6', 'เดือน', 146, '#e07f1f'), 240, 1.05) + sign2(124, 'รู้เหตุแล้ว', 'ฟ้องภายใน 6 เดือน', '#e07f1f')),
 ('reshipping-parcel-job-stolen-goods', 'rslabel', (-20, 380), lambda: BG('warehouse', 'L') + big(sealedcrates(90) + label(124, 104, 'รับแล้วส่งต่อ', bg='#c0392b', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'รับพัสดุแล้วส่งต่อ', 'อาจผิดรับของโจร', '#c0392b')),
 ('reshipping-parcel-job-stolen-goods', 'rspolice', (-20, 380), lambda: BG('gov', 'R') + big(policebox(242) + label(242, 120, 'ปรึกษาทนาย', bg='#3d7ea6', fg='#fff', fs=6), 242, 0.8) + sign2(124, 'หยุดรับทันที', 'ปรึกษาทนาย', '#3d7ea6')),
 ('new-housing-rule-public-hearing', 'n36burden', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + handcuffs(116, 118) + label(142, 92, 'เฉพาะผิดร้ายแรง', bg='#7a5ab0', fg='#fff', fs=5.6), 124, 1.15) + sign2(226, 'โทษอาญา', 'เฉพาะผิดร้ายแรง', '#7a5ab0')),
 ('new-housing-rule-public-hearing', 'n36read', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(124, 146, 60) + lawbooks(124, 118) + label(124, 82, 'อ่านง่าย', bg='#2e8a6a', fg='#fff', fs=6.5), 124, 1.15) + sign2(226, 'ตัวบทกฎหมาย', 'เข้าถึงง่าย เข้าใจง่าย', '#2e8a6a')),
 ('graduation-photo-ceremony-cancelled', 'gpflood', (-20, 380), lambda: BG('outdoor', 'L') + big(flooded_shop(84) + label(124, 70, 'งานยกเลิก', bg='#5a5f6a', fg='#fff', fs=6), 124, 0.95) + sign2(226, 'ไม่มีใครผิด', 'ไม่ได้ค่าจ้าง', '#5a5f6a')),
 ('fake-rider-official-theft', 'f28porch', (-20, 380), lambda: BG('condo', 'L') + big(archivebox(116) + archivebox(142) + label(128, 112, 'พัสดุหน้าบ้าน', bg='#c0392b', fg='#fff', fs=6), 128, 1.25) + sign2(226, 'หยิบพัสดุหน้าบ้าน', 'เป็นลักทรัพย์', '#c0392b')),
 ('fake-rider-official-theft', 'f28fake', (-20, 380), lambda: BG('outdoor', 'R') + big(motorbike(240) + label(240, 74, 'ไรเดอร์ปลอม', bg='#c0392b', fg='#fff', fs=6), 240, 1.05) + sign2(124, 'ปลอมตัวมาขโมย', 'โทษหนักขึ้น', '#c0392b')),
 ('fake-rider-official-theft', 'f28night', (-20, 380), lambda: BG('court', 'L') + big(teaktable(194, 146, 64) + handcuffs(184, 118) + label(212, 100, '≤ 7 ปี', bg='#c0392b', fg='#fff', fs=6.5), 194, 0.95) + sign2(284, 'เข้าหลายเหตุหนัก', 'โทษถึง 7 ปี', '#c0392b')),
 ('arbitration-hearing-steps', 'ahstart', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + govenvelope(116, 118) + label(142, 92, 'เริ่มนับ', bg='#3d7ea6', fg='#fff', fs=6.5), 124, 1.15) + sign2(226, 'อีกฝ่ายได้รับหนังสือ', 'เริ่มนับวันแล้ว', '#3d7ea6')),
 ('arbitration-hearing-steps', 'ahdefault', (-20, 380), lambda: BG('kitchen', 'R') + big(emptychairs(222, 2) + label(240, 92, 'เงียบ ≠ ยอม', bg='#e07f1f', fg='#fff', fs=6), 240, 1.1) + sign2(124, 'อีกฝ่ายเงียบ', 'ไม่ได้แปลว่ายอม', '#e07f1f')),
 ('arbitration-hearing-steps', 'ahsettle', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 64) + handshake2(124, 118) + label(124, 86, 'ชี้ขาดตามยอม', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.05) + sign2(226, 'ตกลงกันได้', 'ขอคำชี้ขาดตามยอม', '#2e8a6a')),
 ('villa-friends-damage-joint', 'vfsign', (-20, 380), lambda: BG('outdoor', 'L') + big(teaktable(124, 146, 60) + doc2(112, 86, 'ลงชื่อ 4 คน', '#e07f1f') + label(146, 100, 'รับผิดร่วม', bg='#e07f1f', fg='#fff', fs=6), 124, 1.05) + sign2(226, 'ลงชื่อร่วมกัน', 'รับผิดร่วมกัน', '#e07f1f')),
 ('villa-friends-damage-joint', 'vfsplit', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 64) + coinstacks(240, 118) + label(240, 88, 'แบ่งเท่าๆ กัน', bg='#3d7ea6', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'ในกลุ่มเพื่อน', 'แบ่งจ่ายเท่ากัน', '#3d7ea6')),
 ('tm-madrid-international', 'mdglobe', (-20, 380), lambda: BG('warehouse', 'L') + big(teaktable(124, 146, 60) + globe2(124, 118) + label(124, 80, 'ต้องมีคำขอไทยก่อน', bg='#c0392b', fg='#fff', fs=5.4), 124, 1.15) + sign2(226, 'ไม่มีคำขอในไทย', 'ยื่นมาดริดไม่ได้', '#c0392b')),
 ('tm-madrid-international', 'mdbase', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 60) + globe2(232, 118) + torndoc(250, 86), 240, 1.15) + sign2(124, 'ฐานในไทยล้ม', 'ต่างประเทศสะเทือน', '#e07f1f')),
 ('tm-madrid-international', 'mdinbound', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + globe2(116, 118) + label(144, 90, 'วันยื่นต้นทาง', bg='#3d7ea6', fg='#fff', fs=5.6), 124, 1.15) + sign2(226, 'ยื่นเข้าไทย', 'นับวันยื่นที่ต้นทาง', '#3d7ea6')),
 ('shop-threat-delete-review', 'stproof', (-20, 380), lambda: BG('condo', 'R') + big(teaktable(240, 146, 60) + bigphone2(240, 118, 'แคปรีวิวไว้'), 240, 1.05) + sign2(124, 'อย่าลบเพราะกลัว', 'แคปหลักฐานก่อน', '#3d7ea6')),
 ('online-seller-false-origin-weight', 'f27durian', (-20, 380), lambda: BG('shop', 'L') + big(vegcrates(124) + label(124, 80, 'แหล่งที่มาเท็จ', bg='#c0392b', fg='#fff', fs=6), 124, 1.0) + sign2(226, 'โกหกแหล่งที่มา', 'ผิดกฎหมาย', '#c0392b')),
 ('online-seller-false-origin-weight', 'f27weight', (-20, 380), lambda: BG('kitchen', 'R') + big(teaktable(240, 146, 60) + balance2(240, 118) + label(240, 80, 'ตาชั่งโกง', bg='#c0392b', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'ตาชั่งผิดอัตรา', 'เอาเปรียบ ผิด', '#c0392b')),
 ('online-seller-false-origin-weight', 'f27fraud', (-20, 380), lambda: BG('office', 'L') + big(teaktable(194, 146, 64) + cashstack(184, 118, '฿') + label(212, 100, 'ฉ้อโกง', bg='#c0392b', fg='#fff', fs=6.5), 194, 0.95) + sign2(284, 'หลอกเอาเงิน', 'เป็นฉ้อโกง', '#c0392b')),
 ('hired-work-destroyed-maker-dies', 'o27artist', (-20, 380), lambda: BG('court', 'L') + big(teaktable(194, 146, 64) + doc2(180, 92, 'ส่วนที่ใช้ได้', '#3d7ea6') + coinstacks(214, 118), 194, 0.9) + sign2(284, 'ช่างเสียชีวิต', 'จ่ายตามส่วนที่ใช้ได้', '#3d7ea6')),
]

# ชุด v123 (เรื่อง 60–62)
RECIPES[:0] = [
 ('ethnic-community-traditional-home-protect', 'n35privacy', (-20, 380), lambda: BG('outdoor', 'L') + big(bungalow(124) + label(124, 60, 'บ้านดั้งเดิม', bg='#2e8a6a', fg='#fff', fs=6), 124, 0.95) + sign2(226, 'ชุมชนดั้งเดิม', 'อยู่สงบ ไม่ถูกรบกวน', '#2e8a6a')),
 ('ethnic-community-traditional-home-protect', 'n35deal', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + doc2(112, 86, 'ข้อตกลงก่อนรื้อ', '#3d7ea6') + stamp(146, 116, '#3d7ea6'), 124, 1.05) + sign2(226, 'ตกลงเป็นหนังสือ', 'ก่อนรื้อ', '#3d7ea6')),
 ('utility-fee-burden-public-ownership', 'n34fee', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + receiptlong(116, 118) + label(144, 90, 'ค่าน้ำ ค่าไฟ', bg='#e07f1f', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'ค่าบริการสาธารณะ', 'ห้ามแพงเกินควร', '#e07f1f')),
 ('utility-fee-burden-public-ownership', 'n34own', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + piechart(96, 70) + label(144, 66, '≥ 51%', bg='#3d7ea6', fg='#fff', fs=7), 124, 1.05) + sign2(226, 'โครงข่ายพื้นฐาน', 'รัฐถือ ≥ 51%', '#3d7ea6')),
 ('stolen-phone-bank-transfer', 'sphour', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 118, 'ระงับซิม + แอป'), 124, 1.05) + sign2(226, 'ภายใน 1 ชั่วโมงแรก', 'ระงับทุกอย่าง', '#c0392b')),
 ('stolen-phone-bank-transfer', 'spbank', (-20, 380), lambda: BG('outdoor', 'R') + big(atm(242) + label(242, 70, 'ขอรายการโอน', bg='#3d7ea6', fg='#fff', fs=6), 242, 1.0) + sign2(124, 'ขอรายการโอน', 'เป็นหนังสือ', '#3d7ea6')),
 ('state-commission-copyright', 'scclient', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + doc2(112, 86, 'สัญญาโอนสิทธิ์', '#3d7ea6') + label(146, 100, 'เป็นหนังสือ', bg='#3d7ea6', fg='#fff', fs=6), 124, 1.05) + sign2(226, 'อยากเก็บลิขสิทธิ์', 'ต้องเขียนเป็นหนังสือ', '#3d7ea6')),
 ('state-commission-copyright', 'scposter', (-20, 380), lambda: BG('warehouse', 'R') + big(daydial(240, '50', 'ปี', 146, '#7a5ab0'), 240, 1.05) + sign2(124, 'นับ 50 ปี', 'จากวันโฆษณาครั้งแรก', '#7a5ab0')),
 ('state-commission-copyright', 'scarchive', (-20, 380), lambda: BG('court', 'L') + big(copier2(124) + label(124, 90, 'มีขอบเขต', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'ทำซ้ำเพื่อราชการ', 'ได้ แต่มีขอบเขต', '#2e8a6a')),
 ('hotel-sign-not-responsible', 'hscamera', (-20, 380), lambda: BG('condo', 'R') + big(safe(242) + label(242, 94, 'ฝาก + บอกราคา', bg='#e07f1f', fg='#fff', fs=6), 242, 1.1) + sign2(124, 'ของมีค่า', 'ฝากและบอกราคา', '#e07f1f')),
 ('defame-deceased-online-court', 'f26post', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 118, 'โพสต์ใส่ร้ายผู้ตาย'), 124, 1.05) + sign2(226, 'ใส่ร้ายผู้ตาย', 'ก็เป็นหมิ่นประมาท', '#c0392b')),
 ('defame-deceased-online-court', 'f26family', (-20, 380), lambda: BG('home', 'L') + big(teaktable(194, 146, 64) + photoframe_bw(182, 86) + label(214, 100, 'ร้องทุกข์แทน', bg='#7a5ab0', fg='#fff', fs=5.6), 194, 0.9) + sign2(284, 'ผู้ตายถูกหมิ่น', 'ลูกร้องทุกข์แทนได้', '#7a5ab0')),
 ('court-order-perform-third-party', 'o26transfer', (-20, 380), lambda: BG('court', 'L') + big(teaktable(124, 146, 60) + pinkbook(114, 118) + gavel(146, 118) + label(124, 84, 'คำพิพากษาแทน', bg='#3d7ea6', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'ไม่ยอมโอน', 'ใช้คำพิพากษาแทน', '#3d7ea6')),
 ('court-order-perform-third-party', 'o26contractor', (-20, 380), lambda: BG('outdoor', 'R') + big(scaffold(204, 146, 74, 80) + label(241, 56, 'จ้างคนอื่นแทน', bg='#e07f1f', fg='#fff', fs=6), 241, 1.0) + sign2(124, 'ผู้รับจ้างทิ้งงาน', 'จ้างคนอื่นทำแทนได้', '#e07f1f')),
 ('patent-opposition-90days', 'poboard', (-20, 380), lambda: BG('warehouse', 'L') + big(teaktable(124, 146, 60) + newspaper(124, 118, 'ประกาศคำขอ') + label(124, 84, '90 วัน', bg='#3d7ea6', fg='#fff', fs=6.5), 124, 1.15) + sign2(226, 'เห็นประกาศแล้ว', 'เริ่มนับ 90 วัน', '#3d7ea6')),
 ('patent-opposition-90days', 'polab', (-20, 380), lambda: BG('kitchen', 'R') + big(labbench(240) + label(240, 76, 'ยื่นเองใน 180 วัน', bg='#2e8a6a', fg='#fff', fs=5.6), 240, 1.05) + sign2(124, 'ค้านสำเร็จ', 'ยื่นเองใน 180 วัน', '#2e8a6a')),
 ('patent-opposition-90days', 'porebut', (-20, 380), lambda: BG('gov', 'L') + big(daydial(124, '90', 'วัน', 146, '#c0392b'), 124, 1.1) + sign2(226, 'ไม่โต้แย้งใน 90 วัน', 'คำขอหลุด', '#c0392b')),
 ('game-account-sold-reclaimed', 'garecover', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 118, 'ไอดีถูกดึงคืน'), 124, 1.05) + sign2(226, 'ขายไอดีแล้วแอบดึงคืน', 'อาจฉ้อโกง', '#c0392b')),
 ('game-account-sold-reclaimed', 'gaproof', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 60) + bigphone2(240, 118, 'แคปแชตไว้'), 240, 1.05) + sign2(124, 'แคปทุกอย่าง', 'ก่อนโดนบล็อก', '#3d7ea6')),
 ('fake-monk-donation-scam', 'f25robe', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(124, 146, 60) + almsbowl(124, 118) + label(124, 88, 'แต่งเป็นพระหลอก', bg='#c0392b', fg='#fff', fs=5.6), 124, 1.2) + sign2(226, 'ห่มจีวรหลอกคน', 'ผิดกฎหมาย', '#c0392b')),
 ('fake-monk-donation-scam', 'f25page', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + bigphone2(240, 118, 'บริจาคด่วน!'), 240, 1.05) + sign2(124, 'เพจบริจาคปลอม', 'ฉ้อโกงประชาชน', '#c0392b')),
 ('community-forest-resource-share', 'n33culture', (-20, 380), lambda: BG('shop', 'L') + big(temple(124) + label(124, 64, 'ประเพณีท้องถิ่น', bg='#e0a020', fg='#fff', fs=6), 124, 1.05) + sign2(226, 'ประเพณีท้องถิ่น', 'รัฐต้องรักษา', '#e0a020')),
 ('community-forest-resource-share', 'n33plan', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(124, 146, 60) + doc2(110, 86, 'ยื่นหนังสือ ม.57', '#3d7ea6') + govenvelope(146, 118), 124, 1.05) + sign2(226, 'ยื่นหนังสือ', 'อ้างมาตรา 57', '#3d7ea6')),
]

# ชุด v124 (เรื่อง 58–60)
RECIPES[:0] = [
 ('choice-of-goods-quality-option', 'o25grade', (-20, 380), lambda: BG('kitchen', 'L') + big(vegcrates(124) + label(124, 80, 'ชนิดปานกลาง', bg='#3d7ea6', fg='#fff', fs=6), 124, 1.0) + sign2(226, 'ไม่ระบุเกรด', 'ส่งของชนิดปานกลาง', '#3d7ea6')),
 ('choice-of-goods-quality-option', 'o25option', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 64) + doc2(226, 86, 'แบบ A', '#3d7ea6') + doc2(256, 86, 'แบบ B', '#e07f1f') + label(240, 124, 'ลูกหนี้เลือก', bg='#2e8a6a', fg='#fff', fs=5.6), 240, 1.05) + sign2(124, 'ไม่ได้ตกลงกัน', 'ลูกหนี้เป็นคนเลือก', '#2e8a6a')),
 ('choice-of-goods-quality-option', 'o25deadline', (-20, 380), lambda: BG('home', 'L') + big(daydial(194, '7', 'วัน', 146, '#e07f1f'), 194, 0.9) + sign2(284, 'ไม่เลือกตามกำหนด', 'สิทธิตกอีกฝ่าย', '#e07f1f')),
 ('birthday-cake-late-cancel', 'bcclock', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(124, 146, 60) + digiclock(124, 98, '20:00') + label(124, 90, 'เลยเวลางาน', bg='#c0392b', fg='#fff', fs=6), 124, 1.1) + sign2(226, 'เค้กมาเลยเวลางาน', 'เลิกสัญญาได้', '#c0392b')),
 ('birthday-cake-late-cancel', 'bcrefund', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 60) + birthdaycake(232, 118, '') + label(258, 92, 'ปฏิเสธตอนส่ง', bg='#e07f1f', fg='#fff', fs=5.6), 240, 1.15) + sign2(124, 'ตอนมาส่ง', 'ปฏิเสธทันที', '#e07f1f')),
 ('state-housing-land-planning-duty', 'n32land', (-20, 380), lambda: BG('outdoor', 'L') + big(threeplots(124) + label(124, 70, 'กระจายเป็นธรรม', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.0) + sign2(226, 'รัฐพึงกระจายที่ดิน', 'อย่างเป็นธรรม', '#2e8a6a')),
 ('state-housing-land-planning-duty', 'n32water', (-20, 380), lambda: BG('gov', 'L') + big(waterjugs(124) + label(124, 92, 'น้ำพอเพียง', bg='#3d7ea6', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'รัฐพึงจัดน้ำ', 'คุณภาพดี เพียงพอ', '#3d7ea6')),
 ('scam-money-recovery-page', 'rrbank', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + bigphone2(240, 118, 'โทรธนาคาร 24 ชม.'), 240, 1.05) + sign2(124, 'โอนไปแล้ว', 'แจ้งธนาคารทันที', '#c0392b')),
 ('risk-of-loss-before-delivery', 'o24bike', (-20, 380), lambda: BG('warehouse', 'L') + big(motorbike(124) + label(124, 74, 'ของเฉพาะสิ่ง', bg='#e07f1f', fg='#fff', fs=6), 124, 1.05) + sign2(226, 'ของเฉพาะสิ่งเสียหาย', 'ผู้ซื้อรับเสี่ยง', '#e07f1f')),
 ('risk-of-loss-before-delivery', 'o24rice', (-20, 380), lambda: BG('kitchen', 'R') + big(ricesacks(240) + label(240, 84, 'ยังไม่แยกกอง', bg='#3d7ea6', fg='#fff', fs=6), 240, 1.1) + sign2(124, 'ยังไม่แยกของ', 'ผู้ซื้อยังไม่รับเสี่ยง', '#3d7ea6')),
 ('risk-of-loss-before-delivery', 'o24loan', (-20, 380), lambda: BG('court', 'L') + big(teaktable(194, 146, 64) + doc2(180, 92, 'มีเงื่อนไข', '#7a5ab0') + label(214, 104, 'ลดราคาได้', bg='#2e8a6a', fg='#fff', fs=5.6), 194, 0.9) + sign2(284, 'สัญญามีเงื่อนไข', 'ขอลดราคาได้', '#2e8a6a')),
 ('fake-passport-visa-agent', 'f24agent', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + passportdesk(114, 118) + label(140, 90, 'วีซ่าปลอม', bg='#c0392b', fg='#fff', fs=6), 124, 1.2) + sign2(226, 'ทำวีซ่าปลอม', 'มีความผิดหนัก', '#c0392b')),
 ('fake-passport-visa-agent', 'f24fake', (-20, 380), lambda: BG('court', 'R') + big(teaktable(240, 146, 60) + passportdesk(226, 118) + passportdesk(254, 118) + label(240, 86, '2 เล่ม', bg='#c0392b', fg='#fff', fs=6.5), 240, 1.2) + sign2(124, 'มีพาสปอร์ตปลอม 2 เล่ม', 'ถือว่ามีไว้ขาย', '#c0392b')),
 ('built-in-kitchen-late-defects', 'bicolor', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + doc2(230, 86, 'แจ้งแก้ใน 15 วัน', '#3d7ea6') + paintset(262, 118), 240, 1.05) + sign2(124, 'บอกให้แก้', 'กำหนดเวลาชัดเจน', '#3d7ea6')),
 ('arbitrator-appointment', 'aopick', (-20, 380), lambda: BG('office', 'L') + big(daydial(124, '30', 'วัน', 146, '#e07f1f'), 124, 1.1) + sign2(226, 'อีกฝ่ายเงียบเกิน 30 วัน', 'ให้ศาลตั้งแทน', '#e07f1f')),
 ('arbitrator-appointment', 'aoscope', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(124, 146, 64) + doc2(108, 86, 'สัญญาหลัก', '#5a5f6a') + doc2(140, 86, 'ข้ออนุญาโตฯ', '#7a5ab0') + label(124, 124, 'แยกกัน', bg='#7a5ab0', fg='#fff', fs=5.6), 124, 1.05) + sign2(226, 'ข้ออนุญาโตตุลาการ', 'แยกจากสัญญาหลัก', '#7a5ab0')),
 ('sold-car-not-transferred-fines', 'scdeal', (-20, 380), lambda: BG('outdoor', 'L') + big(usedcar(114, 146, '#2e8a6a') + label(114, 88, 'ขายแล้ว', bg='#2e8a6a', fg='#fff', fs=6.5), 114, 0.9) + sign2(226, 'ขายรถแล้ว', 'กรรมสิทธิ์โอนทันที', '#2e8a6a')),
 ('sold-car-not-transferred-fines', 'scticket', (-20, 380), lambda: BG('shop', 'R') + big(teaktable(240, 146, 60) + doc2(230, 86, 'ใบส่งมอบรถ', '#3d7ea6') + bigkey(256, 118, 'ส่งแล้ว'), 240, 1.05) + sign2(124, 'เก็บหลักฐาน', 'วันส่งมอบรถ', '#3d7ea6')),
 ('scale-fake-brand-crime', 'sfscale', (-20, 380), lambda: BG('warehouse', 'L') + big(teaktable(124, 146, 60) + balance2(124, 118) + label(124, 80, 'ตาชั่งโกง', bg='#c0392b', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'ใช้ตาชั่งโกง', 'ผิดอาญา', '#c0392b')),
 ('scale-fake-brand-crime', 'sfcounter', (-20, 380), lambda: BG('outdoor', 'R') + big(teaktable(240, 146, 64) + doc2(226, 86, 'ปลอม 3 ปี', '#c0392b') + doc2(256, 86, 'เลียน 1 ปี', '#e07f1f'), 240, 1.05) + sign2(124, 'ปลอมแบรนด์ 3 ปี', 'เลียนแบบ 1 ปี', '#c0392b')),
 ('scale-fake-brand-crime', 'sfport', (-20, 380), lambda: BG('kitchen', 'L') + big(sealedcrates(90) + label(124, 104, 'ของปลอม', bg='#c0392b', fg='#fff', fs=6.5), 124, 1.15) + sign2(226, 'ขายของปลอม', 'โทษเท่าคนทำ', '#c0392b')),
 ('offer-acceptance-late-counter', 'o23late', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + doc2(112, 86, 'คำเสนอ', '#5a5f6a') + hourglass(146, 118) + label(124, 124, 'หมดเวลา', bg='#c0392b', fg='#fff', fs=5.6), 124, 1.05) + sign2(226, 'ตอบเกินกำหนด', 'คำเสนอสิ้นผล', '#c0392b')),
 ('offer-acceptance-late-counter', 'o23post', (-20, 380), lambda: BG('condo', 'R') + big(teaktable(240, 146, 60) + govenvelope(232, 118) + label(256, 92, 'ถือว่าทัน', bg='#2e8a6a', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'ผู้เสนอไม่แจ้งว่าช้า', 'ถือว่าตอบทัน', '#2e8a6a')),
 ('offer-acceptance-late-counter', 'o23counter', (-20, 380), lambda: BG('home', 'L') + big(teaktable(194, 146, 64) + swaparrows(194, 118) + label(194, 84, 'ข้อเสนอใหม่', bg='#e07f1f', fg='#fff', fs=6), 194, 0.9) + sign2(284, 'ตอบรับแต่ขอแก้', '= ข้อเสนอใหม่', '#e07f1f')),
]

# ชุด v125 (เรื่อง 56–58)
RECIPES[:0] = [
 ('fake-technician-home-intrusion', 'f23door', (-20, 380), lambda: BG('home', 'L') + big(door204(124, 146, 'บ้าน', False) + label(124, 60, 'ช่างปลอม', bg='#c0392b', fg='#fff', fs=6.5), 124, 1.0) + sign2(226, 'เข้าบ้านคนอื่นโดยไม่มีเหตุ', 'มีความผิด', '#c0392b')),
 ('fake-technician-home-intrusion', 'f23police', (-20, 380), lambda: BG('court', 'L') + big(teaktable(194, 146, 64) + handcuffs(184, 118) + label(212, 100, 'ยอมความไม่ได้', bg='#c0392b', fg='#fff', fs=5.6), 194, 0.95) + sign2(284, 'บุกรุกตอนกลางคืน', 'ยอมความไม่ได้', '#c0392b')),
 ('deepfake-face-ad-harm', 'ffreport', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + bigphone2(240, 118, 'คัดลอกลิงก์ไว้'), 240, 1.05) + sign2(124, 'เก็บลิงก์ไว้', 'ก่อนแจ้งลบ', '#3d7ea6')),
 ('big-project-near-home-community-hearing', 'n31info', (-20, 380), lambda: BG('gov', 'R') + big(podiummic(236) + label(240, 70, 'รับฟังความเห็น', bg='#3d7ea6', fg='#fff', fs=6), 240, 1.0) + sign2(124, 'โครงการกระทบรุนแรง', 'ต้องรับฟังก่อน', '#3d7ea6')),
 ('big-project-near-home-community-hearing', 'n31move', (-20, 380), lambda: BG('outdoor', 'L') + big(suitcases(138) + label(124, 92, 'เลือกที่อยู่ได้', bg='#2e8a6a', fg='#fff', fs=6), 124, 1.0) + sign2(226, 'เลือกถิ่นที่อยู่', 'เป็นเสรีภาพ', '#2e8a6a')),
 ('tm-priority-foreign', 'tpstamp', (-20, 380), lambda: BG('warehouse', 'L') + big(teaktable(124, 146, 60) + globe2(124, 118) + label(124, 80, 'ยื่นไทยใน 6 เดือน', bg='#e07f1f', fg='#fff', fs=5.6), 124, 1.15) + sign2(226, 'ยื่นไทยตามใน', '6 เดือน', '#e07f1f')),
 ('tm-priority-foreign', 'tpfair', (-20, 380), lambda: BG('shop', 'R') + big(boothtent(242) + label(242, 70, 'งานรัฐรับรอง', bg='#3d7ea6', fg='#fff', fs=6), 242, 1.0) + sign2(124, 'จัดแสดงในงาน', 'ที่รัฐจัด/รับรอง', '#3d7ea6')),
 ('tm-priority-foreign', 'tpdocs', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(124, 146, 60) + transdoc(124, 118) + label(124, 76, 'คำแปล', bg='#c0392b', fg='#fff', fs=6.5), 124, 1.15) + sign2(226, 'ไม่ส่งคำแปลตามสั่ง', 'เสี่ยงถูกละทิ้ง', '#c0392b')),
 ('moving-company-broke-furniture', 'mmunload', (-20, 380), lambda: BG('outdoor', 'L') + big(tarptruck(128) + label(120, 90, 'ผู้ขนส่งรับผิด', bg='#e07f1f', fg='#fff', fs=6), 124, 0.95) + sign2(226, 'ของเสียหายตอนขน', 'ผู้ขนส่งรับผิด', '#e07f1f')),
 ('moving-company-broke-furniture', 'mmslip', (-20, 380), lambda: BG('kitchen', 'R') + big(teaktable(240, 146, 60) + doc2(230, 86, 'ข้อยกเว้นในใบรับ', '#5a5f6a') + label(258, 100, 'โมฆะ', bg='#c0392b', fg='#fff', fs=6.5), 240, 1.05) + sign2(124, 'ข้อยกเว้นในใบรับของ', 'เป็นโมฆะ', '#c0392b')),
 ('like-task-job-scam', 'ltlocked', (-20, 380), lambda: BG('condo', 'R') + big(teaktable(240, 146, 60) + bigphone2(240, 118, 'จ่ายค่าปลดล็อก'), 240, 1.05) + sign2(124, 'ขอค่าปลดล็อก', 'อย่าโอนเพิ่ม', '#c0392b')),
 ('illegal-object-contract-void', 'o22illegal', (-20, 380), lambda: BG('court', 'L') + big(teaktable(124, 146, 60) + torndoc(104, 84) + handcuffs(146, 118) + label(124, 124, '= โมฆะ', bg='#c0392b', fg='#fff', fs=6), 124, 1.1) + sign2(226, 'วัตถุประสงค์ผิดกฎหมาย', '= โมฆะ', '#c0392b')),
 ('illegal-object-contract-void', 'o22deviate', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + doc2(232, 86, 'ตกลงต่างจากกฎหมาย', '#2e8a6a') + stamp(258, 116, '#2e8a6a'), 240, 1.05) + sign2(124, 'ตกลงต่างจากกฎหมายทั่วไป', 'ยังใช้ได้', '#2e8a6a')),
 ('illegal-object-contract-void', 'o22form', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(194, 146, 64) + doc2(180, 92, 'ไม่ทำตามแบบ', '#c0392b') + label(214, 104, 'โมฆะ', bg='#c0392b', fg='#fff', fs=6.5), 194, 0.9) + sign2(284, 'ผิดแบบที่กฎหมายบังคับ', '= โมฆะ', '#c0392b')),
 ('home-entry-search-expropriation-rights', 'n30landlord', (-20, 380), lambda: BG('condo', 'L') + big(door204(124, 146, 'ห้องเช่า', True) + label(124, 60, 'ผู้เช่าครอบครอง', bg='#3d7ea6', fg='#fff', fs=6), 124, 1.0) + sign2(226, 'ผู้เช่า', 'คือผู้ครอบครอง', '#3d7ea6')),
 ('home-entry-search-expropriation-rights', 'n30expro', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + pinkbook(110, 118) + cashstack(144, 118, '฿') + label(124, 84, 'ค่าทดแทนเป็นธรรม', bg='#2e8a6a', fg='#fff', fs=5.6), 124, 1.15) + sign2(226, 'ถูกเวนคืน', 'ค่าทดแทนต้องเป็นธรรม', '#2e8a6a')),
 ('fake-police-official-impersonation', 'f22video', (-20, 380), lambda: BG('office', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 118, 'วิดีโอคอล ตร.ปลอม'), 124, 1.05) + sign2(226, 'แอบอ้างเป็นตำรวจ', 'มีความผิด', '#c0392b')),
 ('fake-police-official-impersonation', 'f22uniform', (-20, 380), lambda: BG('outdoor', 'R') + big(policebox(242) + label(242, 120, 'เครื่องแบบปลอม', bg='#c0392b', fg='#fff', fs=6), 242, 0.8) + sign2(124, 'สวมเครื่องแบบโดยไม่มีสิทธิ', 'มีความผิด', '#c0392b')),
 ('fake-police-official-impersonation', 'f22check', (-20, 380), lambda: BG('home', 'L') + big(teaktable(194, 146, 64) + doc2(194, 92, 'เบอร์ทางการ', '#2e8a6a'), 194, 0.9) + sign2(284, 'วางสายก่อน', 'โทรกลับเบอร์ทางการ', '#2e8a6a')),
 ('used-car-odometer-rollback', 'ocservice', (-20, 380), lambda: BG('shop', 'L') + big(usedcar(114, 146, '#5a5f6a') + label(114, 88, 'กรอไมล์', bg='#c0392b', fg='#fff', fs=6.5), 114, 0.9) + sign2(226, 'กรอไมล์รถ', 'อาจเป็นกลฉ้อฉล', '#c0392b')),
 ('used-car-odometer-rollback', 'occhoice', (-20, 380), lambda: BG('warehouse', 'R') + big(usedcar(244, 146, '#3d7ea6') + label(244, 88, 'คืนรถ / ส่วนต่าง', bg='#2e8a6a', fg='#fff', fs=6), 244, 0.9) + sign2(124, 'คืนรถ', 'หรือเรียกส่วนต่าง', '#2e8a6a')),
 ('overseas-email-order', 'oeack', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(124, 146, 60) + govenvelope(116, 118) + label(142, 92, 'มีเงื่อนไข', bg='#e07f1f', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'ตั้งเงื่อนไขไว้', 'ยังไม่ถือว่าส่ง', '#e07f1f')),
 ('overseas-email-order', 'oeplace', (-20, 380), lambda: BG('court', 'R') + big(teaktable(240, 146, 64) + doc2(226, 86, 'สเปก A', '#3d7ea6') + doc2(256, 86, 'สเปก B', '#e07f1f'), 240, 1.05) + sign2(124, 'ตอบรับแล้ว', 'ไม่ได้แปลว่าตรงกัน', '#e07f1f')),
 ('overseas-email-order', 'oecert', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + certstamp(108, 118) + globe2(146, 118), 124, 1.1) + sign2(226, 'ใบรับรองต่างประเทศ', 'ดูความน่าเชื่อถือ', '#3d7ea6')),
]

# ชุด v126 (เรื่อง 54–56)
RECIPES[:0] = [
 ('housing-dispute-court-mediation-before-suit', 'n29private', (-20, 380), lambda: BG('office', 'L') + big(closeddoor(124, 146, 'ไกล่เกลี่ยลับ'), 124, 0.95) + sign2(226, 'ขอไกล่เกลี่ยลับ', 'ได้', '#7a5ab0')),
 ('housing-dispute-court-mediation-before-suit', 'n29venue', (-20, 380), lambda: BG('court', 'L') + big(teaktable(124, 146, 60) + doc2(110, 86, 'ศาลที่ถูกต้อง', '#3d7ea6') + magnifier2(146, 118, 'เขตศาล'), 124, 1.05) + sign2(226, 'ยื่นฟ้องศาล', 'ที่มีเขตอำนาจถูกต้อง', '#3d7ea6')),
 ('fake-utility-refund-app', 'fuimpostor', (-20, 380), lambda: BG('home', 'L') + big(teaktable(124, 146, 60) + bigphone2(124, 118, 'การไฟฟ้า คืนเงิน'), 124, 1.05) + sign2(226, 'อ้างเป็นหน่วยงาน', 'ฉ้อโกงเหตุฉกรรจ์', '#c0392b')),
 ('fake-utility-refund-app', 'fuphone', (-20, 380), lambda: BG('condo', 'R') + big(teaktable(240, 146, 60) + bigphone2(240, 118, 'ปิดเน็ต โทรธนาคาร'), 240, 1.05) + sign2(124, 'ตัดเน็ตก่อน', 'แล้วโทรธนาคาร', '#e07f1f')),
 ('deposit-earnest-money-forfeit', 'o21deposit', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + cashstack(112, 118, 'มัดจำ') + doc2(142, 88, 'สัญญา', '#3d7ea6'), 124, 1.1) + sign2(226, 'เงินมัดจำ', '= หลักฐานทำสัญญา', '#3d7ea6')),
 ('deposit-earnest-money-forfeit', 'o21return', (-20, 380), lambda: BG('kitchen', 'L') + big(teaktable(194, 146, 64) + cashstack(184, 118, 'มัดจำ') + label(214, 100, 'ต้องคืน', bg='#e07f1f', fg='#fff', fs=6.5), 194, 0.95) + sign2(284, 'ผู้รับมัดจำผิดสัญญา', 'ต้องคืนมัดจำ', '#e07f1f')),
 ('card-skimmer-fake-card', 'f21atm', (-20, 380), lambda: BG('outdoor', 'L') + big(atm(124) + label(124, 70, 'เครื่องดูดข้อมูล', bg='#c0392b', fg='#fff', fs=6), 124, 1.0) + sign2(226, 'ติดเครื่องดูดข้อมูล', 'คุก 1–5 ปี', '#c0392b')),
 ('card-skimmer-fake-card', 'f21device', (-20, 380), lambda: BG('warehouse', 'R') + big(teaktable(240, 146, 60) + bigcard(240, 118, '#5a5f6a') + label(240, 80, 'บัตรปลอม', bg='#c0392b', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'ทำบัตรปลอม', 'คุก 1–5 ปี', '#c0392b')),
 ('card-skimmer-fake-card', 'f21buy', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(194, 146, 64) + bigcard(194, 118, '#5a5f6a'), 194, 0.9) + sign2(284, 'ซื้อมาใช้หรือขาย', 'ก็มีความผิด', '#c0392b')),
 ('tour-cancelled-full-refund', 'tcclaim', (-20, 380), lambda: BG('outdoor', 'R') + big(suitcases(250) + label(236, 92, 'ทัวร์ยกเลิก', bg='#e07f1f', fg='#fff', fs=6), 242, 1.05) + sign2(124, 'ค่าใช้จ่ายเพิ่ม', 'เรียกคืนได้', '#2e8a6a')),
 ('sim-swap-forged-id', 'ssshop', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(124, 146, 60) + bigcard(124, 118, '#3d7ea6') + label(124, 80, 'บัตรปลอมขอซิม', bg='#c0392b', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'ใช้บัตรปลอมขอซิม', 'ผิดปลอมเอกสาร', '#c0392b')),
 ('sim-swap-forged-id', 'sssteps', (-20, 380), lambda: BG('home', 'R') + big(teaktable(240, 146, 60) + bigphone2(240, 118, 'ไม่มีสัญญาณ!'), 240, 1.05) + sign2(124, 'ซิมหายจู่ๆ', 'โทรค่ายทันที', '#e07f1f')),
 ('rescission-right-lapse-return', 'o20ask', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(124, 146, 60) + doc2(112, 86, 'ถามจะเลิกไหม', '#5a5f6a') + hourglass(146, 118), 124, 1.1) + sign2(226, 'ไม่ตอบในเวลา', 'สิทธิเลิกสัญญาหมด', '#5a5f6a')),
 ('rescission-right-lapse-return', 'o20broken', (-20, 380), lambda: BG('kitchen', 'R') + big(teaktable(240, 146, 60) + wrench(232, 96) + label(256, 96, 'ดัดแปลงแล้ว', bg='#c0392b', fg='#fff', fs=6), 240, 1.15) + sign2(124, 'ดัดแปลงของแล้ว', 'เลิกสัญญาไม่ได้', '#c0392b')),
 ('rescission-right-lapse-return', 'o20return', (-20, 380), lambda: BG('office', 'L') + big(teaktable(194, 146, 64) + swaparrows(194, 118) + label(194, 84, 'คืนพร้อมกัน', bg='#2e8a6a', fg='#fff', fs=6), 194, 0.9) + sign2(284, 'เลิกสัญญาแล้ว', 'คืนของพร้อมกัน', '#2e8a6a')),
 ('detained-forced-scam-work', 'f20forced', (-20, 380), lambda: BG('court', 'R') + big(door204(240, 146, 'ห้องกัก', False) + padlock(250, 116) + label(240, 60, 'บังคับทำงาน', bg='#c0392b', fg='#fff', fs=6), 240, 1.0) + sign2(124, 'กักขังบังคับทำงาน', 'คุกถึง 5 ปี', '#c0392b')),
 ('detained-forced-scam-work', 'f20coerce', (-20, 380), lambda: BG('warehouse', 'L') + big(teaktable(194, 146, 64) + megaphone(190, 118), 194, 0.9) + sign2(284, 'ขู่ให้ทำตามสั่ง', '= ข่มขืนใจ', '#c0392b')),
 ('copyright-lawsuit-basics', 'yhshop', (-20, 380), lambda: BG('gov', 'L') + big(teaktable(124, 146, 60) + globe2(112, 118) + lawbooks(144, 118) + label(124, 80, 'คุ้มครองในไทย', bg='#3d7ea6', fg='#fff', fs=6), 124, 1.15) + sign2(226, 'งานต่างชาติ', 'คุ้มครองในไทยด้วย', '#3d7ea6')),
 ('copyright-lawsuit-basics', 'yhcourt', (-20, 380), lambda: BG('office', 'R') + big(teaktable(240, 146, 60) + doc2(232, 86, 'ชื่อผู้สร้างสรรค์', '#2e8a6a') + stamp(258, 116, '#2e8a6a'), 240, 1.05) + sign2(124, 'มีชื่อบนงาน', 'ได้เปรียบก่อน', '#2e8a6a')),
 ('copyright-lawsuit-basics', 'yhstudio', (-20, 380), lambda: BG('home', 'L') + big(daydial(124, '3', 'ปี', 146, '#e07f1f'), 124, 1.1) + sign2(226, 'รู้ตัวคนละเมิดแล้ว', 'ฟ้องใน 3 ปี', '#e07f1f')),
 ('apartment-fire-system-order-fine', 'n28fee', (-20, 380), lambda: BG('condo', 'L') + big(teaktable(124, 146, 60) + receiptlong(116, 118) + label(144, 90, '≤ 10%', bg='#3d7ea6', fg='#fff', fs=7), 124, 1.15) + sign2(226, 'ค่าตรวจแบบ', 'หักไม่เกิน 10%', '#3d7ea6')),
 ('penalty-clause-claim-rules', 'o19late', (-20, 380), lambda: BG('outdoor', 'L') + big(scaffold(87, 146, 74, 80) + label(124, 56, 'ทำช้า', bg='#e07f1f', fg='#fff', fs=6.5), 124, 1.0) + sign2(226, 'ผู้รับเหมาทำช้า', 'เรียกงาน + เบี้ยปรับ', '#e07f1f')),
 ('penalty-clause-claim-rules', 'o19reserve', (-20, 380), lambda: BG('shop', 'L') + big(teaktable(194, 146, 64) + doc2(180, 92, 'สงวนสิทธิ', '#7a5ab0') + stamp(214, 116, '#7a5ab0'), 194, 0.9) + sign2(284, 'รับงานพร้อม', 'สงวนสิทธิเบี้ยปรับ', '#7a5ab0')),
]

def esc(s):
    return pk._lit(s)[1:-1]

REDO = set()
FRONT = {('prepaid-membership','fnclaim'),('booking-noshow-deposit','nsnailsalon'),('shop-lease-takeover','szsold'),('trade-credit-unpaid','tcstoreroom'),('loyalty-points-change','lpsalonapp')}
def run(only=None):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from seg import split_top
    done = 0; seen_ = set()
    for slug, name, (z0, z1), fn in RECIPES:
        if only and slug not in only: continue
        if (slug, name) in seen_: continue
        seen_.add((slug, name))
        p = os.path.join(ROOT, slug + '.panels.js'); s = open(p).read()
        i = s.find('\n ' + name + ':function(k)')
        m = re.search(r'\n [A-Za-z0-9_]+:function\(k\)', s[i+5:]); j = i+5+m.start() if m else len(s)
        b = s[i:j]
        if 'data-restage' in b:
            if not REDO or (slug, name) not in REDO: continue
            k0 = b.find('<g data-restage="1">'); dpt = 0; k1 = k0
            for mm in re.finditer(r'<(/?)g\b[^>]*?(/?)>', b[k0:]):
                if mm.group(1): dpt -= 1
                elif not mm.group(2): dpt += 1
                if dpt == 0: k1 = k0 + mm.end(); break
            b = b[:k0] + b[k1:]
        r = b.find("return '<defs>"); seg_ = b[r+8:]; e_ = seg_.find("';}")
        L0 = re.sub(r"'\+\s*\n\s*'", '', seg_[:e_]); line_end = r+8+e_
        xs = [float(x) for x in re.findall(r"B\(([\d.]+),", b)]
        ch = split_top(L0); keep = []; ins = None
        for c in ch:
            prop = False
            if c.startswith('<') and not re.search(r"'\+(?:B|W|M)\(", c) and 'width="360"' not in c and 'height="180"' not in c and not c.startswith('<defs') and 'stroke-opacity="0.05"' not in c and 'stroke-opacity=".05"' not in c \
               and not re.match(r'<g (class="[^"]*blink|opacity="0?\.0|filter="url\(#wbl)', c):
                mm = re.search(r'translate\((-?[\d.]+)|(?:x|cx|x1)="(-?[\d.]+)"|d="M(-?[\d.]+)|points="(-?[\d.]+)', c)
                if mm:
                    x = float([g for g in mm.groups() if g is not None][0])
                    near_person = c.startswith('<ellipse') and any(abs(x-px) < 26 for px in xs)
                    if z0 <= x <= z1 and not near_person: prop = True
            if prop:
                if ins is None: ins = len(keep)
                continue
            keep.append(c)
        if ins is None:
            ins = next((k for k, c in enumerate(keep) if 'stroke-opacity' in c and '.05' in c), len(keep)-1) + 1
        flo = [k for k, c in enumerate(keep) if (re.match(r'<rect y="1[0-4]\d"[^>]*width="360"', c) or ('.05"' in c and c.startswith('<path d="M')))]
        if flo: ins = max(ins, flo[-1]+1)
        while ins > 0 and keep[ins-1].startswith("'+") and not keep[ins-1].endswith("+'"): ins -= 1
        if (slug, name) in FRONT:
            ins = next((k for k, c in enumerate(keep) if k >= ins and re.search(r"(?:\bB|\bW|\bM|PR|hd)\(", c) and c.startswith("'+")), len(keep))
        global CUR
        CUR = (slug, name)
        new = '<g data-restage="1">' + esc(fn()) + '</g>'
        keep.insert(ins, new)
        b2 = b[:r+8] + ''.join(keep) + b[line_end:]
        s = s[:i] + b2 + s[j:]
        open(p, 'w').write(s); done += 1
    print('restaged', done)

if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == '--redo':
        REDO = set(tuple(x.split(':')) for x in a[1:]); run([x.split(':')[0] for x in a[1:]])
    else:
        run(a or None)
