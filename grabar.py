# -*- coding: utf-8 -*-
# Guía ilustrada: cómo grabar y cómo tomar las fotos, con el equipo real de Iker.
import math

FG = '#F2F0EB'; MUTED = '#9b988f'; RED = '#D7262E'; WARM = '#FFD9A8'; LINE = '#3a3a40'; FILL = '#1b1b1f'

def _dir(a):
    r = math.radians(a)
    return math.sin(r), -math.cos(r)

def svg(w, h, body, title):
    return (f'<svg class="dg" viewBox="0 0 {w} {h}" role="img" aria-label="{title}" xmlns="http://www.w3.org/2000/svg">'
            f'<defs><pattern id="gr" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="#202024" stroke-width="1"/></pattern></defs>'
            f'<rect width="{w}" height="{h}" rx="14" fill="#0e0e10"/><rect width="{w}" height="{h}" rx="14" fill="url(#gr)"/>{body}</svg>')

def txt(x, y, s, anchor='start', size=10.5, color=MUTED, weight=500):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{color}" font-family="Inter, system-ui, sans-serif">{s}</text>'

def wall(x1, y1, x2, y2, label='Pared'):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>' + txt((x1 + x2) / 2, y1 - 7 if y1 > 12 else y1 + 16, label, 'middle', 9.5)

def rect(x, y, w, h, label='', rx=4, fill=FILL, stroke=LINE, dash=''):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s = f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"{d}/>'
    return s + (txt(x, y + 3.5, label, 'middle', 9.5, FG) if label else '')

def person(x, y, a, label='Tú', lx=None, ly=None, anchor='middle'):
    dx, dy = _dir(a)
    nx, ny = x + dx * 17, y + dy * 17
    px, py = -dy, dx
    tri = f'{nx + dx * 6},{ny + dy * 6} {nx + px * 5},{ny + py * 5} {nx - px * 5},{ny - py * 5}'
    return (f'<ellipse cx="{x}" cy="{y}" rx="22" ry="22" fill="#232328" stroke="{FG}" stroke-width="1.5" transform="rotate({a} {x} {y})"/>'
            f'<circle cx="{x}" cy="{y}" r="9" fill="{FG}"/><polygon points="{tri}" fill="{FG}"/>' + txt(x if lx is None else lx, y + 38 if ly is None else ly, label, anchor, 10, FG, 700))

def cone(x, y, a, length, spread, color, op=.18):
    a1, a2 = a - spread / 2, a + spread / 2
    d1, d2 = _dir(a1), _dir(a2)
    return f'<polygon points="{x},{y} {x + d1[0] * length},{y + d1[1] * length} {x + d2[0] * length},{y + d2[1] * length}" fill="{color}" opacity="{op}"/>'

def cam(x, y, a, label, sub='', fov=46, length=70):
    dx, dy = _dir(a)
    lines = ''.join(f'<line x1="{x}" y1="{y}" x2="{x + _dir(a + s)[0] * length}" y2="{y + _dir(a + s)[1] * length}" stroke="{FG}" stroke-width="1" stroke-dasharray="3 4" opacity=".55"/>' for s in (-fov / 2, fov / 2))
    body = f'<g transform="rotate({a} {x} {y})"><rect x="{x - 11}" y="{y - 7}" width="22" height="15" rx="3" fill="{FG}"/><rect x="{x - 5}" y="{y - 12}" width="10" height="6" rx="2" fill="{FG}"/><circle cx="{x}" cy="{y + 1}" r="3.5" fill="#0e0e10"/></g>'
    out = lines + body + txt(x, y + 26, label, 'middle', 10, FG, 700)
    if sub:
        out += txt(x, y + 39, sub, 'middle', 9)
    return out

def led(x, y, tx, ty, color, label, sub='', length=None, spread=54, lx=None, ly=None, anchor='middle'):
    a = math.degrees(math.atan2(tx - x, -(ty - y)))
    L = length or math.hypot(tx - x, ty - y) + 20
    out = cone(x, y, a, L, spread, color, .2)
    out += f'<g transform="rotate({a} {x} {y})"><rect x="{x - 12}" y="{y - 6}" width="24" height="12" rx="2.5" fill="{color}" stroke="#0e0e10" stroke-width="1"/><rect x="{x - 2}" y="{y + 6}" width="4" height="7" fill="{MUTED}"/></g>'
    lx = x if lx is None else lx
    ly = y + 26 if ly is None else ly
    out += txt(lx, ly, label, anchor, 10, FG, 700)
    if sub:
        out += txt(lx, ly + 13, sub, anchor, 9)
    return out

def arrow(x1, y1, x2, y2, color=MUTED):
    a = math.atan2(y2 - y1, x2 - x1)
    h1 = (x2 - 7 * math.cos(a - .45), y2 - 7 * math.sin(a - .45)); h2 = (x2 - 7 * math.cos(a + .45), y2 - 7 * math.sin(a + .45))
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="1.4"/><polygon points="{x2},{y2} {h1[0]},{h1[1]} {h2[0]},{h2[1]}" fill="{color}"/>'

def dist(x1, y1, x2, y2, label):
    return arrow((x1 + x2) / 2, (y1 + y2) / 2, x1, y1) + arrow((x1 + x2) / 2, (y1 + y2) / 2, x2, y2) + txt((x1 + x2) / 2 + 6, (y1 + y2) / 2 + 4, label, 'start', 9.5, FG)

# ---------- diagramas de cada set (vista desde arriba) ----------
def d_cine():
    b = wall(30, 18, 390, 18, 'Pared oscura')
    b += rect(320, 30, 70, 14, 'Pizarra', 3)
    b += led(70, 52, 120, 18, RED, 'LED 2 · filtro rojo', 'a la pared, nunca a la cara', length=60, spread=70, lx=70, ly=86)
    b += person(210, 82, 180, 'Tú', 240, 72, 'start')
    b += rect(210, 140, 190, 34, 'Escritorio · Mac, iPad y marcador', 6)
    b += led(345, 165, 210, 92, WARM, 'LED 1 · blanco', '45° de lado, arriba de tus ojos', lx=345, ly=196)
    b += cam(210, 258, 0, 'Sony ZV-1M2 en tripié', '4K a 24 cuadros · 1.5–2 m', fov=50, length=95)
    b += dist(120, 115, 120, 250, '1.5–2 m')
    return svg(420, 310, b, 'Escritorio de cine visto desde arriba')

def d_camara():
    b = wall(30, 18, 390, 18, 'Pared · a 1–1.5 m detrás de ti')
    b += led(300, 44, 260, 18, RED, 'LED 2 · rojo', 'brillo en la pared', length=50, spread=80, lx=330, ly=78)
    b += person(210, 100, 180)
    b += led(80, 190, 210, 100, WARM, 'LED 1 · blanco', '45° y arriba de los ojos', lx=80, ly=222)
    b += cam(210, 245, 0, 'iPhone 2x o ZV-1M2', 'a la altura de los ojos', fov=40, length=100)
    b += txt(330, 180, 'Ventana o pared clara', 'middle', 9.5, FG) + txt(330, 193, 'de este lado (relleno)', 'middle', 9)
    b += dist(150, 26, 150, 76, '1–1.5 m')
    return svg(420, 300, b, 'Set para hablar a cámara visto desde arriba')

def d_pantalla():
    b = rect(210, 140, 330, 200, '', 10)
    b += txt(60, 58, 'Escritorio visto desde arriba', 'start', 9.5, FG)
    b += rect(210, 105, 150, 60, 'Mac · graba la pantalla', 4, '#151519')
    b += rect(210, 164, 150, 26, 'Teclado y tus manos', 4, '#151519')
    b += rect(320, 150, 46, 64, 'iPad', 6, '#151519')
    b += txt(320, 196, 'cronómetro', 'middle', 9)
    b += rect(210, 164, 176, 48, '', 6, 'none', FG, '4 3')
    b += txt(210, 206, 'Lo que ve el iPhone desde arriba', 'middle', 9, FG)
    b += txt(210, 228, 'iPhone arriba, viendo hacia abajo (tripié con brazo o repisa)', 'middle', 9.5, FG)
    b += led(40, 262, 150, 175, WARM, 'LED 1', 'de lado, sin reflejo', length=140, spread=40, lx=62, ly=266, anchor='start')
    b += led(372, 56, 300, 90, RED, 'LED 2 rojo', 'detrás, al fondo', length=50, spread=60, lx=360, ly=34, anchor='end')
    return svg(420, 300, b, 'Set de pantalla y manos visto desde arriba')

def d_calle():
    b = txt(20, 26, 'Punto de vista caminando', 'start', 10.5, FG, 700)
    b += txt(20, 42, 'iPhone a la altura del pecho', 'start', 9.5, FG) + txt(20, 55, 'Modo Acción · 1x · 4K a 30', 'start', 9)
    o = 22
    b += f'<circle cx="80" cy="{78 + o}" r="13" fill="#232328" stroke="{FG}" stroke-width="1.5"/>'
    b += f'<path d="M80 {92 + o} L80 {158 + o} M80 {158 + o} L66 {208 + o} M80 {158 + o} L94 {208 + o} M80 {108 + o} L108 {120 + o}" stroke="{FG}" stroke-width="3" stroke-linecap="round" fill="none"/>'
    b += f'<rect x="106" y="{110 + o}" width="7" height="16" rx="2" fill="{FG}"/>'
    b += cone(114, 118 + o, 90, 80, 40, FG, .1)
    b += arrow(40, 248, 150, 248, FG) + txt(95, 264, 'caminas despacio', 'middle', 9.5)
    b += f'<line x1="212" y1="30" x2="212" y2="270" stroke="{LINE}" stroke-dasharray="3 5"/>'
    b += txt(232, 26, 'A cámara, afuera', 'start', 10.5, FG, 700)
    b += f'<circle cx="290" cy="{96 + o}" r="24" fill="#232328" stroke="{FG}" stroke-width="1.5"/><circle cx="290" cy="{96 + o}" r="10" fill="{FG}"/>'
    b += f'<path d="M290 {120 + o} L290 {176 + o} M290 {132 + o} L338 {104 + o}" stroke="{FG}" stroke-width="3" stroke-linecap="round"/><rect x="336" y="{92 + o}" width="9" height="18" rx="2" fill="{FG}"/>'
    b += f'<circle cx="392" cy="{70 + o}" r="11" fill="{WARM}" opacity=".9"/>' + arrow(380, 76 + o, 316, 92 + o, WARM) + txt(392, 52 + o, 'sol de lado', 'middle', 9)
    b += txt(310, 230, 'Brazo estirado, cámara frontal 4K', 'middle', 9.5, FG) + txt(310, 244, 'el sol de lado, nunca detrás de ti', 'middle', 9)
    b += txt(310, 258, 'voz fuerte y cerca: el ruido de la calle gana', 'middle', 9)
    return svg(420, 280, b, 'Cómo grabar en la calle')

def d_bascula():
    b = wall(30, 18, 390, 18, 'Pared lisa, siempre la misma')
    b += f'<path d="M190 62 L230 102 M230 62 L190 102" stroke="{RED}" stroke-width="3"/>' + txt(250, 86, 'Cinta en el piso: aquí te paras', 'start', 9.5, FG)
    b += rect(210, 120, 44, 18, 'báscula', 3)
    b += cam(210, 238, 0, 'iPhone en tripié', 'a la altura del pecho · 2 m · temporizador', fov=40, length=110)
    b += led(70, 120, 200, 82, WARM, 'LED 1 o ventana', 'misma posición siempre', length=150, spread=50, lx=70, ly=152)
    b += txt(330, 140, 'Frente · lado · espalda', 'middle', 10, FG, 700) + txt(330, 154, 'en la mañana, antes de comer', 'middle', 9)
    return svg(420, 290, b, 'Báscula y fotos de progreso')

def d_encuadre():
    W, H, x0, y0 = 162, 288, 40, 16
    b = f'<rect x="{x0}" y="{y0}" width="{W}" height="{H}" rx="10" fill="#151519" stroke="{FG}" stroke-width="1.5"/>'
    for i in (1, 2):
        b += f'<line x1="{x0}" y1="{y0 + H * i / 3}" x2="{x0 + W}" y2="{y0 + H * i / 3}" stroke="{LINE}" stroke-dasharray="3 4"/><line x1="{x0 + W * i / 3}" y1="{y0}" x2="{x0 + W * i / 3}" y2="{y0 + H}" stroke="{LINE}" stroke-dasharray="3 4"/>'
    b += f'<rect x="{x0}" y="{y0 + H * .8}" width="{W}" height="{H * .2}" fill="{RED}" opacity=".22"/><rect x="{x0 + W * .84}" y="{y0 + H * .35}" width="{W * .16}" height="{H * .45}" fill="{RED}" opacity=".22"/><rect x="{x0}" y="{y0}" width="{W}" height="{H * .09}" fill="{RED}" opacity=".16"/>'
    b += f'<ellipse cx="{x0 + W / 2}" cy="{y0 + H * .34}" rx="30" ry="38" fill="#2a2a30" stroke="{FG}" stroke-width="1.2"/><path d="M{x0 + 22} {y0 + H * .62} Q{x0 + W / 2} {y0 + H * .46} {x0 + W - 22} {y0 + H * .62} L{x0 + W - 22} {y0 + H * .8} L{x0 + 22} {y0 + H * .8}Z" fill="#2a2a30" stroke="{FG}" stroke-width="1.2"/>'
    b += f'<line x1="{x0 - 8}" y1="{y0 + H / 3}" x2="{x0 + W + 8}" y2="{y0 + H / 3}" stroke="{FG}" stroke-width="1.5"/>'
    b += txt(x0 + W + 16, y0 + H / 3 + 4, 'Tus ojos aquí (tercio de arriba)', 'start', 10, FG, 700)
    b += txt(x0 + W + 16, y0 + 14, 'Arriba: tu usuario y la hora', 'start', 9.5)
    b += txt(x0 + W + 16, y0 + H * .58, 'Derecha: botones de like y comentar', 'start', 9.5)
    b += txt(x0 + W + 16, y0 + H * .9, 'Abajo 20%: descripción y sonido', 'start', 9.5)
    b += txt(x0 + W + 16, y0 + H * .9 + 13, 'Ahí no va texto ni tu cara', 'start', 9, RED, 700)
    b += txt(x0 + W / 2, y0 + H * .72, 'SUBTÍTULO', 'middle', 13, FG, 800)
    return svg(440, 322, b, 'Encuadre vertical con zonas seguras')

def d_perfil():
    b = f'<circle cx="120" cy="130" r="96" fill="#141417" stroke="{FG}" stroke-width="1.5"/>'
    b += f'<clipPath id="cp"><circle cx="120" cy="130" r="96"/></clipPath><g clip-path="url(#cp)"><ellipse cx="120" cy="112" rx="38" ry="47" fill="#3a332e"/><path d="M40 240 Q120 150 200 240Z" fill="#202024"/><path d="M82 100 Q80 60 120 58 Q160 60 158 100 Q150 76 120 74 Q90 76 82 100Z" fill="#0b0b0c"/><path d="M196 120 Q184 170 160 200" stroke="{RED}" stroke-width="4" opacity=".7" fill="none"/></g>'
    b += arrow(30, 30, 76, 76, WARM) + txt(18, 22, 'LED 1 a 45°, arriba', 'start', 9.5, FG)
    b += f'<line x1="66" y1="108" x2="174" y2="108" stroke="{FG}" stroke-dasharray="3 3" opacity=".6"/>' + txt(178, 111, 'ojos', 'start', 8.5)
    b += txt(236, 70, 'La cara ocupa 2/3 del círculo', 'start', 10, FG, 700)
    b += txt(236, 86, 'Ojos un poco arriba del centro', 'start', 9.5)
    b += txt(236, 112, 'Hoodie negra, fondo oscuro liso', 'start', 9.5)
    b += txt(236, 128, 'Rojo solo como borde, muy suave', 'start', 9.5, RED, 700)
    b += txt(236, 154, 'iPhone en Retrato, lente 2x', 'start', 9.5)
    b += txt(236, 170, 'A 1–1.5 m, a la altura de tus ojos', 'start', 9.5)
    b += txt(236, 196, 'Toma 20 y elige 1.', 'start', 9.5, FG, 700)
    b += txt(236, 212, 'La misma en las tres redes.', 'start', 9.5)
    return svg(440, 260, b, 'Cómo tomar tu foto de perfil')

def d_mini():
    x0, y0, W, H = 20, 20, 320, 180
    b = f'<rect x="{x0}" y="{y0}" width="{W}" height="{H}" rx="8" fill="#0b0b0c" stroke="{FG}" stroke-width="1.5"/>'
    b += f'<ellipse cx="{x0 + 238}" cy="{y0 + 82}" rx="40" ry="50" fill="#3a332e"/><path d="M{x0 + 170} {y0 + H} Q{x0 + 238} {y0 + 110} {x0 + 306} {y0 + H}Z" fill="#202024"/>'
    b += txt(x0 + 18, y0 + 70, 'MES 1', 'start', 40, FG, 900) + txt(x0 + 18, y0 + 116, '$[x]', 'start', 34, RED, 900)
    b += f'<rect x="{x0 + W - 52}" y="{y0 + H - 22}" width="44" height="14" rx="3" fill="#000" opacity=".8"/>' + txt(x0 + W - 30, y0 + H - 12, '14:32', 'middle', 9, FG)
    b += txt(352, 40, '1280 × 720', 'start', 10, FG, 700)
    b += txt(352, 62, 'Máximo 3 palabras', 'start', 9.5) + txt(352, 78, 'Un número en rojo', 'start', 9.5)
    b += txt(352, 94, 'Tu cara con emoción real,', 'start', 9.5) + txt(352, 108, 'en foto aparte, no un cuadro', 'start', 9.5)
    b += txt(352, 130, 'Nada abajo a la derecha:', 'start', 9.5) + txt(352, 144, 'ahí va la duración', 'start', 9.5)
    b += txt(352, 166, 'Pruébala en chiquito', 'start', 9.5, FG, 700)
    return svg(530, 220, b, 'Cómo armar la miniatura de YouTube')

ICONS = {
 'Quién soy': '<circle cx="0" cy="-6" r="7" fill="none" stroke="#F2F0EB" stroke-width="2"/><path d="M-12 14 Q0 -2 12 14" fill="none" stroke="#F2F0EB" stroke-width="2"/>',
 'Año 18': '<text x="0" y="7" text-anchor="middle" font-size="18" font-weight="800" fill="#F2F0EB" font-family="Inter, sans-serif">18</text>',
 'Demos': '<path d="M-6 -8 L-14 0 L-6 8 M6 -8 L14 0 L6 8" fill="none" stroke="#F2F0EB" stroke-width="2.2" stroke-linecap="round"/>',
 'Precios': '<text x="0" y="8" text-anchor="middle" font-size="22" font-weight="700" fill="#F2F0EB" font-family="Inter, sans-serif">$</text>',
 'Tienda': '<path d="M-11 -4 H11 L9 13 H-9Z M-5 -4 Q-5 -13 0 -13 Q5 -13 5 -4" fill="none" stroke="#F2F0EB" stroke-width="2"/>',
 '91 → 80': '<rect x="-13" y="-11" width="26" height="22" rx="4" fill="none" stroke="#F2F0EB" stroke-width="2"/><path d="M-5 -3 Q0 -8 5 -3" fill="none" stroke="#F2F0EB" stroke-width="2"/>',
}
def d_destacadas(names):
    b = ''
    for i, n in enumerate(names):
        x = 42 + i * 70
        b += f'<circle cx="{x}" cy="48" r="28" fill="#0b0b0c" stroke="{LINE}" stroke-width="2"/><g transform="translate({x} 48)">{ICONS.get(n, "")}</g><circle cx="{x + 15}" cy="31" r="3.5" fill="{RED}"/>'
        b += txt(x, 96, n, 'middle', 9.5, FG)
    return svg(440, 112, b, 'Portadas de destacadas')

def d_progreso():
    b = ''
    for i, (lab, side) in enumerate([('Frente', 0), ('Lado', 1), ('Espalda', 2)]):
        x = 80 + i * 130
        b += f'<circle cx="{x}" cy="54" r="14" fill="#232328" stroke="{FG}" stroke-width="1.5"/>'
        if side == 1:
            b += f'<path d="M{x} 68 L{x} 140 M{x} 140 L{x - 6} 196 M{x} 140 L{x + 6} 196 M{x} 82 L{x + 4} 132" stroke="{FG}" stroke-width="3" stroke-linecap="round" fill="none"/>'
        else:
            b += f'<path d="M{x} 68 L{x} 140 M{x} 140 L{x - 14} 196 M{x} 140 L{x + 14} 196 M{x} 82 L{x - 20} 132 M{x} 82 L{x + 20} 132" stroke="{FG}" stroke-width="3" stroke-linecap="round" fill="none"/>'
        b += f'<path d="M{x - 16} 206 L{x + 16} 206" stroke="{RED}" stroke-width="3"/>'
        b += txt(x, 226, lab, 'middle', 10, FG, 700)
    b += txt(220, 22, 'Mismo lugar, misma luz, misma hora, mismo short. Sin filtro.', 'middle', 10, FG, 700)
    return svg(440, 240, b, 'Fotos de progreso')

SETS = {'cine': 'Escritorio de cine', 'camara': 'Hablar a cámara', 'pantalla': 'Pantalla y manos', 'calle': 'Calle y negocios', 'bascula': 'Báscula y progreso'}

SET_INFO = [
 ('cine', d_cine, 'Domingos: Semana XX, cierres de mes y YouTube', [
   'Sony ZV-1M2 en tripié a la altura de tus ojos, de 1.5 a 2 m. 4K a 24 cuadros, obturador 1/50, tu Creative Look de siempre.',
   'Apaga el foco del techo. LED 1 blanco a 45° de un lado y un poco arriba de tus ojos; LED 2 con filtro rojo apuntando a la pared, como un brillo detrás de ti.',
   'En cuadro: tú, el escritorio, la pizarra con el marcador y la Mac. Nada más. Ordena antes de grabar.',
   'Graba primero el plano abierto completo y después los detalles: tu mano escribiendo cada número, la pantalla, la taza.',
   'Cierra con los 2 segundos de “Hecho por mí”: la Mac con el video que estás editando.']),
 ('camara', d_camara, 'Pregúntale al de 18, El no de la semana, opiniones', [
   'Siéntate o párate a 1–1.5 m de la pared: así el fondo se separa y se ve el brillo rojo.',
   'iPhone con la lente 2x (o la ZV-1M2 con Fondo desenfocado) a la altura de tus ojos. Bloquea exposición y enfoque.',
   'LED 1 a 45°; del otro lado, la ventana o una pared clara rellena la sombra.',
   'Mira a la lente, no a la pantalla. Si lees, pon el guion en grande en el iPad junto a la cámara.',
   'Graba cada frase dos veces: una normal y otra con más energía. En la edición eliges.']),
 ('pantalla', d_pantalla, 'IA para negocios, Construyo en 1 hora, Producto en prueba', [
   'Graba la pantalla de la Mac con Cmd + Shift + 5 (o la del iPhone desde el Centro de control). Sube el tamaño del texto para que se lea en el celular.',
   'Tus manos desde arriba: iPhone en tripié con brazo, o apoyado en una repisa, viendo hacia abajo. Así tienes el punto de vista sin otra cámara.',
   'LED 1 de lado para que no rebote en la pantalla; LED 2 rojo al fondo.',
   'El iPad con el cronómetro en cuadro cuando el reto es contra reloj.',
   'Productos de la tienda: ZV-1M2 con Product Showcase, así enfoca el producto y no tu cara.']),
 ('calle', d_calle, 'Demo gratis, prospectar, un día de escuela y gym', [
   'iPhone 15 Pro Max a la altura del pecho, Modo Acción para caminar (necesita buena luz), 4K a 30.',
   'Para hablar afuera: cámara frontal en 4K, brazo estirado, el sol de lado. Nunca a contraluz.',
   'Antes de grabar a alguien, pregunta. Sin permiso: ni su cara ni el nombre del negocio.',
   'Gym: iPhone en el piso en ángulo bajo, cámara lenta a 120 cuadros, una sola repetición.',
   'Graba 10 segundos de recurso en cada lugar: el letrero, la puerta, tus pasos.']),
 ('bascula', d_bascula, 'De 91 a 80 y fotos de progreso', [
   'El mismo lugar siempre: marca el piso con cinta.',
   'La misma hora: en la mañana, antes de comer.',
   'La misma luz: LED 1 en la misma posición, o la misma ventana a la misma hora.',
   'iPhone en tripié a la altura del pecho, a 2 m, temporizador de 10 segundos. Frente, lado y espalda.',
   'La báscula se graba desde arriba, con tus pies y el número en el mismo cuadro, sin cortes.']),
]

EQUIPO_MD = '''Con lo que tienes alcanza para verte profesional. **No necesitas comprar nada** para arrancar: el salto viene de la luz, el sonido y de hacerlo igual cada vez.

| Equipo | Para qué | Cuándo |
| --- | --- | --- |
| Sony ZV-1M2 | Hablar a cámara, el escritorio de cine, productos y cámara lenta | Domingos y todo lo que se ve “de cine” |
| iPhone 15 Pro Max | Calle, punto de vista, gym, historias, grabar pantalla del celular y tomas desde arriba | Lunes y miércoles, y las historias de todos los días |
| 2 LEDs con filtros | LED 1 blanco: tu luz principal. LED 2 con filtro rojo: el brillo de marca en la pared | Siempre que grabes adentro |
| Tripiés | Uno para la cámara principal; otro para el iPhone desde arriba o como segunda cámara | Sábado de grabación y domingos |
| Mac | Edición, grabación de pantalla y subtítulos | Tu bloque de las 5 AM |
| iPad | Guion en grande junto a la cámara, cronómetro de los retos y portadas | Mientras grabas |
| PC | Respaldo de todo lo que grabas, organizado por semana | Una vez a la semana |'''

AJUSTES_MD = '''### Sony ZV-1M2

| Ajuste | Para hablar y la calle | Para los domingos de cine |
| --- | --- | --- |
| Formato | 4K a 30 cuadros | 4K a 24 cuadros |
| Obturador | 1/60 | 1/50 |
| Color | Tu Creative Look, siempre el mismo (FL o NT). Sin S-Log | Igual |
| Balance de blancos | Fijo, igual al color de tu LED 1. Nunca en automático | Igual |
| Enfoque | Cara y ojos; botón de Fondo desenfocado activado | Igual |
| Filtro ND | Activado en exteriores para no cerrar el diafragma | Apagado adentro |
| Estabilización | Activa al caminar | Apagada en tripié |
| Audio | Micrófono frontal, con el antiviento afuera | Igual |

Gira la cámara en el tripié para grabar en vertical y revisa la primera vez en tu celular que el video quedó parado.

### iPhone 15 Pro Max

| Ajuste | Cómo |
| --- | --- |
| Video | 4K a 30 cuadros; 24 para tomas de cine |
| Video HDR | Apágalo en Ajustes → Cámara → Grabar video: en Instagram y TikTok el HDR se ve lavado |
| Lente | 2x para tu cara, 1x para la calle, 0.5x solo en lugares chicos |
| Exposición | Mantén el dedo en la pantalla hasta que diga bloqueo de exposición y enfoque; baja un poco el brillo |
| Caminar | Modo Acción |
| Gym | Cámara lenta a 120 cuadros |
| Antes de grabar | Limpia la lente con la playera y pon No molestar |'''

LUZ_MD = '''- **LED 1, tu luz principal:** blanca, sin filtro, a 45° de un lado y un poco arriba de tus ojos, a un metro. Si no tiene difusor, rebótala en una pared blanca o ponle enfrente una hoja de papel encerado o una tela blanca: la luz suave se ve cara.
- **LED 2, el acento de marca:** con el filtro rojo, apuntando a la pared detrás de ti o desde atrás como contraluz. Que se vea como un brillo, no como antro. **Nunca rojo en la cara.**
- **El foco del techo, apagado:** mezcla colores y aplana la cara.
- **La ventana** es tu relleno gratis en la mañana: del lado contrario al LED 1.
- **Marca con cinta** dónde va cada tripié y cada luz. Así cada domingo se ve igual sin pensarlo.'''

AUDIO_MD = '''- El sonido importa más que la imagen: un video que se ve regular se aguanta; uno que se oye mal, no.
- Graba en el cuarto con más cosas suaves (cama, ropa, cortinas). Cierra la ventana.
- Habla cerca de la cámara y un poco más fuerte de lo normal.
- Deja 3 segundos de silencio al empezar: sirve para limpiar ruido en la edición.
- Voz en off: iPhone a 15 cm de tu boca, dentro del clóset o con una cobija encima.'''

EDICION_MD = '''1. **Pasa todo a la Mac** y guárdalo en una carpeta por semana (respaldo en la PC).
2. **Corta los silencios** y quédate con la mejor toma de cada frase.
3. **Subtítulos** automáticos en CapCut o DaVinci Resolve (los dos son gratis), revisados a mano: Inter en negritas, blanco, una a tres palabras por pantalla, la palabra clave en rojo. Como en el video de los 6 pasos del perfil.
4. **Color:** el mismo ajuste guardado en todos los videos. Negros profundos sin aplastar la textura de la hoodie.
5. **Sonido:** normaliza la voz; la música, muy abajo o tu sonido de siempre.
6. **Exporta** en 1080 × 1920, 30 cuadros (24 los domingos), con la tasa de bits alta.
7. **Pásalo al iPhone por AirDrop** y súbelo desde la app de TikTok e Instagram, no desde la computadora. Programa los dos a las 8 PM.
8. **Sube el mismo video a YouTube Shorts** ese día.'''

FOTOS_MD = '''**Portada del reel:** de 1080 × 1920, con el texto en el centro (Instagram recorta la cuadrícula). Tres o cuatro palabras en Anton, blanco, una en rojo. Las sacas del campo “Portada” de cada guion.

**Fotos para carruseles y el marcador:** la pizarra de frente, iluminada con el LED 1 de lado para que no brille, y el número que importa en rojo.'''

ANTES_REC = ['Lente limpia y celular en No molestar', 'Foco del techo apagado', 'LED 1 a 45° y LED 2 rojo a la pared', 'Cámara a la altura de tus ojos, exposición bloqueada',
             'Batería y memoria llenas', 'El guion en grande en el iPad', 'Hoodie sin pelusa y fondo ordenado', 'Nada de tu calle, tu casa ni datos privados en cuadro',
             '3 segundos de silencio antes de hablar', 'Cada frase, dos veces']
