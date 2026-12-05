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
