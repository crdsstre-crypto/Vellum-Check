def BUFFALO(x, y, s=1, eat=True, c='#525866', d='#3a3f4a', l='#7b8292', horn='big', spots=False):
    """ควายเทาเข้ม เขาโค้งใหญ่ หูตก จมูกสีอ่อน ก้มกินหญ้า (หันขวา) จุดอ้างอิง = พื้นใต้ลำตัว"""
    head = (f'<g transform="translate(44 {-6 if eat else -30}) rotate({28 if eat else 0})">'
            f'<path d="M-6 -14q4 -8 14 -6q12 3 14 16q1 9 -6 12q-9 3 -16 -3q-7 -7 -6 -19z" fill="{c}"/>'
            f'<path d="M8 4q8 -2 13 2q2 6 -4 8q-7 1 -10 -3z" fill="{l}"/><ellipse cx="14" cy="7" rx="1.4" ry="1" fill="{d}"/><ellipse cx="18.5" cy="6.4" rx="1.4" ry="1" fill="{d}"/>'
            + (f'<path d="M-2 -12q-14 -14 -30 -6q10 -3 20 4q4 3 6 6z" fill="#e8dcc4" stroke="#b8a888" stroke-width=".8"/>'
               f'<path d="M6 -16q16 -16 32 -4q-12 -4 -20 3q-4 3 -7 5z" fill="#e8dcc4" stroke="#b8a888" stroke-width=".8"/>' if horn == 'big' else
               f'<path d="M-1 -13q-4 -8 -9 -8q4 3 5 9z" fill="#f2e6cc" stroke="#b8a888" stroke-width=".7"/><path d="M6 -16q4 -8 10 -7q-4 3 -6 9z" fill="#f2e6cc" stroke="#b8a888" stroke-width=".7"/>') +
            f'<path d="M-6 -6q-10 1 -12 6q6 2 12 -2z" fill="{d}"/>'
            f'<circle cx="6" cy="-5" r="2.3" fill="#1c1917"/><circle cx="6.8" cy="-5.8" r=".8" fill="#fff"/>'
            f'<path d="M3 -9q3 -2 6 0" stroke="{d}" stroke-width="1" fill="none"/></g>')
    legs = ''.join(f'<path d="M{a} -14v{16 if i % 2 else 17}" stroke="{d if i < 2 else c}" stroke-width="7" stroke-linecap="round"/><rect x="{a-4}" y="1" width="8" height="3.6" rx="1.4" fill="#1c1917"/>'
                   for i, a in enumerate((-30, 20, -20, 30)))
    grass = ''.join(f'<path d="M{58+i*5} 4q{-2+i} -8 {1+i%2} -12" stroke="#4e8a32" stroke-width="1.8" fill="none" stroke-linecap="round"/>' for i in range(5)) if eat else ''
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="4" cy="4" rx="46" ry="5" fill="#000" opacity=".16"/>'
            f'<path d="M-40 -26q-8 6 -6 22q1 4 4 2q-2 -12 4 -20z" fill="{d}"/><path d="M-46 -2q-2 6 2 9q3 -4 2 -9z" fill="#1c1917"/>'
            + legs +
            f'<path d="M-42 -22q-2 -18 18 -24q22 -6 42 -2q14 3 20 12q6 10 0 22q-4 6 -14 6h-50q-14 0 -16 -14z" fill="{c}"/>'
            + (f'<path d="M-20 -40q10 6 4 18q-8 6 -16 -2q-4 -10 12 -16z" fill="#fff8ec"/><path d="M6 -26q10 -2 12 8q-4 8 -14 4q-4 -6 2 -12z" fill="#fff8ec"/>' if spots else '') +
            f'<path d="M-30 -36q22 -8 46 -2" stroke="#fff" stroke-opacity=".14" stroke-width="5" fill="none" stroke-linecap="round"/>'
            f'<path d="M-34 -10q24 6 52 0" stroke="{d}" stroke-opacity=".5" stroke-width="2" fill="none"/>'
            f'<path d="M26 -34q14 6 18 22l4 10" stroke="{c}" stroke-width="16" fill="none" stroke-linecap="round"/>'
            + head + grass + '</g>')

def FIELDBG(y0=146):
    """พื้นหลังทุ่งนา: เนินเขาไกล เมฆ ต้นตาล แปลงนา"""
    hills = (f'<path d="M0 {y0-26}q50 -26 110 -6q50 -24 120 -2q60 -26 130 0v{26}h-360z" fill="#9cc98a" opacity=".75"/>'
             f'<path d="M0 {y0-12}q70 -16 150 -2q80 -14 210 0v12h-360z" fill="#7fb86a"/>')
    clouds = ''.join(f'<g fill="#fff" opacity=".85"><ellipse cx="{cx}" cy="{cy}" rx="16" ry="6"/><ellipse cx="{cx+10}" cy="{cy-4}" rx="10" ry="6"/><ellipse cx="{cx-8}" cy="{cy-2}" rx="8" ry="5"/></g>' for cx, cy in ((70, 40), (300, 30)))
    palm = lambda px, h: (f'<path d="M{px} {y0-10}q2 -{h/2} -1 -{h}" stroke="#8a6a44" stroke-width="2.6" fill="none"/>'
                          + ''.join(f'<path d="M{px-1} {y0-10-h}q{dx} {dy} {dx*2} {dy*2+6}" stroke="#4e8a3a" stroke-width="3" fill="none" stroke-linecap="round"/>' for dx, dy in ((-7, -3), (7, -3), (-5, -6), (5, -6), (0, -7))))
    paddy = ''.join(f'<path d="M0 {y0+6+i*8}q180 {3+i} 360 0" stroke="#6a9a3c" stroke-width="1" opacity=".55" fill="none"/>' for i in range(3))
    return clouds + hills + palm(28, 34) + palm(338, 40), paddy

def INDOORBG(fy=146):
    """ผนังห้องสวยขึ้น: แสงนุ่มจากมุมซ้าย บัวผนัง แผ่นผนังล่าง บัวเชิงผนัง ลายไม้พื้นแบบมีระยะ (ไม่เพิ่มของ)"""
    vp = 180
    boards = ''.join(f'<path d="M{vp + (x - vp) * .55:.0f} {fy}L{x} 180" stroke="#000" stroke-opacity=".06" stroke-width="1"/>' for x in range(-60, 430, 40))
    return (f'<rect width="360" height="{fy}" fill="url(#bfylite\'+k+\')"/>'
            f'<rect y="{fy-36}" width="360" height="36" fill="#000" opacity=".045"/>'
            + ''.join(f'<rect x="{x}" y="{fy-31}" width="34" height="24" rx="2" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="1"/>' for x in range(6, 360, 40))
            + f'<rect y="{fy-38}" width="360" height="3" fill="#fff" opacity=".55"/><rect y="{fy-35}" width="360" height="1" fill="#000" opacity=".06"/>'
            f'<rect y="{fy-5}" width="360" height="5" fill="#000" opacity=".1"/><rect y="{fy-5}" width="360" height="1.2" fill="#fff" opacity=".4"/>'
            + boards + f'<rect y="{fy}" width="360" height="{180-fy}" fill="url(#bfyfl\'+k+\')"/>')
INDEFS = ('<radialGradient id="bfylite\'+k+\'" cx=".18" cy=".1" r=".9"><stop offset="0" stop-color="#fff" stop-opacity=".38"/><stop offset=".6" stop-color="#fff" stop-opacity="0"/></radialGradient>'
          '<linearGradient id="bfyfl\'+k+\'" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".08"/><stop offset=".3" stop-color="#fff" stop-opacity=".08"/><stop offset="1" stop-color="#000" stop-opacity=".1"/></linearGradient>')

def HOUSE(x, y, s=1, wall='#fff6e6', roof='#c75b4a', trim='#8a4a32'):
    """บ้านไทยยกพื้นเล็ก: หลังคาจั่วมีเงา ชายคา หน้าต่างบานเปิด ประตูไม้ บันได กระถางต้นไม้ (จุดอ้างอิง = กลางฐาน)"""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            '<ellipse cx="0" cy="1" rx="58" ry="4" fill="#000" opacity=".12"/>'
            '<rect x="-44" y="-12" width="88" height="12" fill="#a07656"/><path d="M-40 -12v12M-14 -12v12M14 -12v12M40 -12v12" stroke="#7a5438" stroke-width="3"/>'
            '<rect x="-46" y="-56" width="92" height="44" fill="' + wall + '"/>'
            '<rect x="-46" y="-56" width="92" height="44" fill="url(#hsw\'+k+\')"/>'
            + ''.join(f'<path d="M-46 {yy}h92" stroke="#000" stroke-opacity=".05"/>' for yy in range(-50, -12, 6)) +
            '<path d="M-58 -54L0 -92L58 -54z" fill="' + roof + '"/><path d="M0 -92L58 -54H20z" fill="#000" opacity=".14"/>'
            '<path d="M-62 -52L0 -94L62 -52" stroke="' + trim + '" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            '<path d="M-6 -82h12v10h-12z" fill="#fff" opacity=".6"/><path d="M-46 -56h92v4h-92z" fill="#000" opacity=".1"/>'
            '<rect x="-36" y="-46" width="22" height="18" rx="1.5" fill="#bfe3f2" stroke="' + trim + '" stroke-width="2.2"/><path d="M-25 -46v18M-36 -37h22" stroke="' + trim + '" stroke-width="1.4"/><path d="M-34 -44l6 0-8 8z" fill="#fff" opacity=".7"/>'
            '<rect x="14" y="-46" width="22" height="18" rx="1.5" fill="#bfe3f2" stroke="' + trim + '" stroke-width="2.2"/><path d="M25 -46v18M14 -37h22" stroke="' + trim + '" stroke-width="1.4"/><path d="M16 -44l6 0-8 8z" fill="#fff" opacity=".7"/>'
            '<rect x="-8" y="-44" width="16" height="32" rx="1.5" fill="#9a6440"/><path d="M-4 -40v24M4 -40v24" stroke="#000" stroke-opacity=".15"/><circle cx="5" cy="-27" r="1.3" fill="#f2c94c"/>'
            '<path d="M-10 -12h20l4 12h-28z" fill="#b08664"/><path d="M-11 -8h22M-12 -4h24" stroke="#7a5438" stroke-width="1"/>'
            '<path d="M-52 -2q-2-10 4-14q6 4 4 14z" fill="#c9774f"/><circle cx="-50" cy="-18" r="7" fill="#5fa04a"/><circle cx="-46" cy="-22" r="5" fill="#7cbf5e"/>'
            '<path d="M48 -2q-2-10 4-14q6 4 4 14z" fill="#c9774f"/><circle cx="50" cy="-18" r="7" fill="#5fa04a"/><circle cx="54" cy="-22" r="5" fill="#7cbf5e"/>'
            '</g>')
HOUSEDEFS = '<linearGradient id="hsw\'+k+\'" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".25"/><stop offset="1" stop-color="#000" stop-opacity=".1"/></linearGradient>'

def TREE(x, y, s=1):
    """ต้นไม้ใหญ่พุ่มกลมซ้อนชั้น ลำต้นมีกิ่ง (จุดอ้างอิง = โคนต้น)"""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            '<ellipse cx="0" cy="1" rx="30" ry="4" fill="#000" opacity=".12"/>'
            '<path d="M-6 0q2-30 -2-52M6 0q-2-30 4-52" stroke="none"/><path d="M-7 0q3-28 -1-56h12q-3 28 3 56z" fill="#7a5236"/>'
            '<path d="M-1 -30q-10-6 -16-16M2 -38q10-4 14-14" stroke="#7a5236" stroke-width="4" fill="none" stroke-linecap="round"/>'
            '<path d="M-3 -8q2-20 0-40" stroke="#5a3a24" stroke-width="1" opacity=".5" fill="none"/>'
            '<circle cx="-18" cy="-60" r="20" fill="#3f8a3e"/><circle cx="16" cy="-62" r="22" fill="#3f8a3e"/><circle cx="0" cy="-80" r="22" fill="#4c9a48"/>'
            '<circle cx="-10" cy="-86" r="12" fill="#6cb55a"/><circle cx="12" cy="-72" r="10" fill="#6cb55a" opacity=".8"/><circle cx="-24" cy="-66" r="8" fill="#6cb55a" opacity=".7"/>'
            '<circle cx="20" cy="-50" r="10" fill="#2f6e30" opacity=".6"/></g>')

def CONDO(acc='#be185d', label='โซนการค้า'):
    """อาคารชุดสูง (พิกัดเดิม -26..26, -56..24): ดาดฟ้า ระเบียง กระจกสะท้อนฟ้า เงาด้านข้าง ชั้นล่างเป็นร้านค้ามีกันสาด"""
    win = ''.join(f'<rect x="{x}" y="{y}" width="9" height="8" rx="1" fill="url(#cdg\'+k+\')"/><path d="M{x+1} {y+6}l5-5" stroke="#fff" stroke-opacity=".7" stroke-width="1"/>'
                  for y in range(-50, 2, 11) for x in (-21, -9, 3, 14))
    rails = ''.join(f'<path d="M-24 {y+9}h48" stroke="#94a3b8" stroke-width="1.4"/><path d="M-24 {y+9}v-2M-12 {y+9}v-2M0 {y+9}v-2M12 {y+9}v-2M24 {y+9}v-2" stroke="#94a3b8" stroke-width=".8"/>' for y in range(-50, 2, 11))
    aw = ''.join(f'<path d="M{x} 8h6.5v4q-3.25 3 -6.5 0z" fill="{acc if i%2==0 else "#fff"}"/>' for i, x in enumerate(range(-26, 26, 6.5.__int__() if False else 6)))
    return ('<ellipse cx="0" cy="25" rx="34" ry="3.5" fill="#000" opacity=".14"/>'
            '<rect x="-26" y="-58" width="52" height="82" fill="#f1f5f9"/><rect x="14" y="-58" width="12" height="82" fill="#000" opacity=".07"/>'
            '<rect x="-28" y="-62" width="56" height="5" rx="1" fill="#94a3b8"/><rect x="8" y="-70" width="12" height="8" rx="1" fill="#cbd5e1"/><path d="M-16 -62v-6M-16 -68h6" stroke="#94a3b8" stroke-width="1.2"/>'
            + win + rails + aw +
            '<rect x="-24" y="12" width="48" height="12" fill="#dbeafe"/><path d="M-24 12h48" stroke="#64748b" stroke-width=".8"/><path d="M-12 12v12M12 12v12" stroke="#64748b" stroke-width="1"/><rect x="-5" y="14" width="10" height="10" fill="#94a3b8"/>'
            f'<rect x="-21" y="-2" width="42" height="9" rx="2" fill="{acc}"/><text y="4.6" font-size="6" font-weight="900" text-anchor="middle" fill="#fff">{label}</text>')
CONDODEFS = '<linearGradient id="cdg\'+k+\'" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#93c5fd"/><stop offset="1" stop-color="#e0f2fe"/></linearGradient>'

def _mix(h, f, to=(0, 0, 0)):
    c = [int(h[i:i+2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f'{round(a + (b - a) * f):02x}' for a, b in zip(c, to))

def ROOM2(wall='#f3e7d3', fy=146):
    """ห้องทึบทับวอลเปเปอร์ลายจืด: ผนังสีเดิมนวลขึ้น แผ่นผนังล่างทึบ บัวผนัง บัวเชิง พื้นไม้มีลาย"""
    w = _mix(wall, .25, (255, 255, 255)); low = _mix(wall, .1); line = _mix(wall, .25)
    vp = 180
    boards = ''.join(f'<path d="M{vp + (x - vp) * .55:.0f} {fy}L{x} 180" stroke="#6b4a2e" stroke-opacity=".18" stroke-width="1"/>' for x in range(-60, 430, 40))
    return (f'<rect width="360" height="{fy}" fill="{w}"/><rect width="360" height="{fy}" fill="url(#bfylite\'+k+\')"/>'
            f'<rect y="{fy-40}" width="360" height="40" fill="{low}"/>'
            + ''.join(f'<rect x="{x}" y="{fy-33}" width="34" height="24" rx="2" fill="none" stroke="{line}" stroke-width="1.2"/><path d="M{x+1} {fy-32}h32" stroke="#fff" stroke-opacity=".4"/>' for x in range(6, 360, 40))
            + f'<rect y="{fy-42}" width="360" height="4" fill="#fff" opacity=".7"/><rect y="{fy-38}" width="360" height="1.2" fill="{line}"/>'
            f'<rect y="{fy-6}" width="360" height="6" fill="#fff" opacity=".8"/><rect y="{fy-1}" width="360" height="1" fill="{line}"/>'
            f'<rect y="{fy}" width="360" height="{180-fy}" fill="#d4ae86"/>' + boards + f'<rect y="{fy}" width="360" height="{180-fy}" fill="url(#bfyfl\'+k+\')"/>')
