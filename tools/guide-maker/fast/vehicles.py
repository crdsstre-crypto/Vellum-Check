# รถแบบใหม่ (สวยขึ้น: ซุ้มล้อ ล้อแม็ก ไฟหน้า-ท้าย เส้นประตู กระจกสะท้อน เงาใต้รถ) หันขวาเสมอ
# ผลลัพธ์ใช้ข้างในสตริง JS ของไฟล์ panels (filter ใช้ '+k+' ตรง ๆ)
SH = "url(#wsh'+k+')"

def _f(v):
    return ('%.1f' % v).rstrip('0').rstrip('.')

def wheel(x, y, r=7.5):
    f = _f
    return (f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r+1.6)}" fill="#000" opacity=".22"/><circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="#24242c"/>'
            f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r*.56)}" fill="#cdd2da"/><circle cx="{f(x)}" cy="{f(y)}" r="{f(r*.56)}" fill="none" stroke="#8a909a" stroke-width=".8"/>'
            f'<path d="M{f(x-r*.5)} {f(y)}h{f(r)}M{f(x)} {f(y-r*.5)}v{f(r)}" stroke="#9aa0aa" stroke-width=".9"/><circle cx="{f(x)}" cy="{f(y)}" r="{f(r*.2)}" fill="#6a707a"/>')

def _shade(c, k):
    c = c.lstrip('#')
    if len(c) == 3: c = ''.join(ch*2 for ch in c)
    r, g, b = (int(c[i:i+2], 16) for i in (0, 2, 4))
    r, g, b = (max(0, min(255, int(v*k))) for v in (r, g, b))
    return '#%02x%02x%02x' % (r, g, b)

def sedan(x, y=146, c='#4a8ac8'):
    f = _f; d = _shade(c, .78); l = _shade(c, 1.18)
    s = f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="38" ry="4.4" fill="#000" opacity=".2"/>'
    s += (f'<g filter="{SH}"><path d="M{f(x-37)} {f(y-9)}v-10q0-5 5-6l13-2 9-11q3-3 8-3h21q6 0 9 4l8 10 12 2q4 1 4 6v10q0 3-3 3h-83q-3 0-3-3z" fill="{c}"/></g>'
          f'<path d="M{f(x-37)} {f(y-12)}h82v3q0 3-3 3h-76q-3 0-3-3z" fill="{d}"/>'
          f'<path d="M{f(x-31)} {f(y-24)}h64" stroke="{l}" stroke-width="1.6" stroke-linecap="round"/>'
          f'<path d="M{f(x-13)} {f(y-25)}l7-9q2-2 5-2h7v11z" fill="#cfe6f6"/><path d="M{f(x+9)} {f(y-36)}h8q4 0 6 3l6 8h-20z" fill="#bcdaf0"/>'
          f'<path d="M{f(x-9)} {f(y-28)}l5-6M{f(x+13)} {f(y-30)}l4-5" stroke="#fff" stroke-width="1.4" opacity=".8"/>'
          f'<path d="M{f(x+6)} {f(y-25)}v14M{f(x-15)} {f(y-24)}v13" stroke="#000" stroke-opacity=".16"/>'
          f'<rect x="{f(x-6)}" y="{f(y-21)}" width="5" height="1.6" rx=".8" fill="#000" opacity=".25"/><rect x="{f(x+14)}" y="{f(y-21)}" width="5" height="1.6" rx=".8" fill="#000" opacity=".25"/>'
          f'<path d="M{f(x+42)} {f(y-20)}q4 1 4 5" stroke="#fff6c8" stroke-width="3.4" stroke-linecap="round"/><rect x="{f(x-37)}" y="{f(y-20)}" width="3" height="5" rx="1" fill="#e84a3a"/>'
          f'<rect x="{f(x+38)}" y="{f(y-10)}" width="9" height="3" rx="1.4" fill="#6a707a"/><rect x="{f(x-39)}" y="{f(y-10)}" width="8" height="3" rx="1.4" fill="#6a707a"/>'
          f'<path d="M{f(x+27)} {f(y-25)}l3-2" stroke="{d}" stroke-width="2.4" stroke-linecap="round"/>')
    return s + wheel(x-21, y-7) + wheel(x+23, y-7)

def pickup(x, y=146, c='#e8b830'):
    f = _f; d = _shade(c, .78); l = _shade(c, 1.15)
    s = f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="44" ry="4.6" fill="#000" opacity=".2"/>'
    s += (f'<g filter="{SH}"><path d="M{f(x-43)} {f(y-9)}v-19h44v-2l7-14q2-3 6-3h12q4 0 6 3l9 14 7 2q4 1 4 5v14q0 3-3 3h-89q-3 0-3-3z" fill="{c}"/></g>'
          f'<path d="M{f(x-43)} {f(y-12)}h92v3q0 3-3 3h-86q-3 0-3-3z" fill="{d}"/><path d="M{f(x-41)} {f(y-28)}h40" stroke="{l}" stroke-width="2"/>'
          f'<path d="M{f(x-39)} {f(y-27)}h36v4h-36z" fill="#000" opacity=".1"/>'
          f'<path d="M{f(x+10)} {f(y-29)}l6-12q1-2 3-2h8q2 0 3 2l7 12z" fill="#bcdaf0"/><path d="M{f(x+15)} {f(y-32)}l4-6" stroke="#fff" stroke-width="1.4" opacity=".8"/>'
          f'<path d="M{f(x+8)} {f(y-28)}v17" stroke="#000" stroke-opacity=".16"/><rect x="{f(x+12)}" y="{f(y-24)}" width="5" height="1.6" rx=".8" fill="#000" opacity=".25"/>'
          f'<path d="M{f(x+48)} {f(y-22)}q3 1 3 5" stroke="#fff6c8" stroke-width="3.4" stroke-linecap="round"/><rect x="{f(x-43)}" y="{f(y-25)}" width="3" height="6" rx="1" fill="#e84a3a"/>'
          f'<rect x="{f(x+42)}" y="{f(y-10)}" width="10" height="3" rx="1.4" fill="#6a707a"/>')
    return s + wheel(x-26, y-7.5, 8) + wheel(x+26, y-7.5, 8)

def van(x, y=146, c='#f2f0ea'):
    f = _f; d = _shade(c, .8)
    s = f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="46" ry="4.6" fill="#000" opacity=".2"/>'
    s += (f'<g filter="{SH}"><path d="M{f(x-45)} {f(y-9)}v-40q0-5 5-5h52q4 0 7 3l19 18q3 3 3 7v17q0 3-3 3h-80q-3 0-3-3z" fill="{c}"/></g>'
          f'<path d="M{f(x-45)} {f(y-13)}h86v4q0 3-3 3h-80q-3 0-3-3z" fill="{d}"/><path d="M{f(x-45)} {f(y-30)}h86" stroke="#3d7ea6" stroke-width="3"/>'
          f'<rect x="{f(x-38)}" y="{f(y-48)}" width="16" height="12" rx="1.5" fill="#bcdaf0"/><rect x="{f(x-18)}" y="{f(y-48)}" width="16" height="12" rx="1.5" fill="#bcdaf0"/><rect x="{f(x+2)}" y="{f(y-48)}" width="12" height="12" rx="1.5" fill="#bcdaf0"/>'
          f'<path d="M{f(x+18)} {f(y-49)}h6l16 15h-22z" fill="#cfe6f6"/><path d="M{f(x+22)} {f(y-46)}l6 7" stroke="#fff" stroke-width="1.4" opacity=".8"/>'
          f'<path d="M{f(x+16)} {f(y-50)}v38M{f(x-2)} {f(y-34)}v22" stroke="#000" stroke-opacity=".14"/>'
          f'<path d="M{f(x+40)} {f(y-24)}q3 1 3 5" stroke="#fff6c8" stroke-width="3.4" stroke-linecap="round"/><rect x="{f(x-45)}" y="{f(y-26)}" width="3" height="7" rx="1" fill="#e84a3a"/>')
    return s + wheel(x-26, y-7.5, 8) + wheel(x+24, y-7.5, 8)

def scooter(x, y=146, c='#e8833a'):
    f = _f; d = _shade(c, .8)
    s = f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="26" ry="3.6" fill="#000" opacity=".2"/>'
    s += (f'<path d="M{f(x+16)} {f(y-14)}l-6-24" stroke="#5a5f6a" stroke-width="2.6" stroke-linecap="round"/><path d="M{f(x+6)} {f(y-40)}h10" stroke="#2a2a32" stroke-width="3" stroke-linecap="round"/>'
          f'<g filter="{SH}"><path d="M{f(x-20)} {f(y-12)}q0-14 14-16h12q4 0 6 4l6 12z" fill="{c}"/></g><path d="M{f(x-20)} {f(y-12)}h38l-2-5h-34z" fill="{d}"/>'
          f'<path d="M{f(x-18)} {f(y-28)}q8-5 20-1" stroke="#2a2a32" stroke-width="5" stroke-linecap="round" fill="none"/><path d="M{f(x+10)} {f(y-34)}l8-2" stroke="#fff6c8" stroke-width="3" stroke-linecap="round"/>'
          f'<path d="M{f(x-20)} {f(y-22)}h-4" stroke="#e84a3a" stroke-width="3" stroke-linecap="round"/>')
    return s + wheel(x-14, y-7, 7) + wheel(x+17, y-7, 7)

def tractor(x, y=146, c='#d9363e'):
    f = _f; d = _shade(c, .78)
    s = f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="26" ry="3.8" fill="#000" opacity=".2"/>'
    s += (f'<g filter="{SH}"><path d="M{f(x-8)} {f(y-14)}v-14h18l8 8v6z" fill="{c}"/></g><path d="M{f(x-8)} {f(y-18)}h26v4h-26z" fill="{d}"/>'
          f'<path d="M{f(x-20)} {f(y-22)}v-20h16v20" stroke="#3a3a42" stroke-width="2" fill="#cfe6f5" fill-opacity=".45"/><path d="M{f(x-22)} {f(y-43)}h20" stroke="{c}" stroke-width="3" stroke-linecap="round"/>'
          f'<path d="M{f(x+12)} {f(y-28)}v-9" stroke="#3a3a42" stroke-width="2.6" stroke-linecap="round"/>')
    return s + wheel(x-13, y-12, 12) + wheel(x+16, y-7, 7)
