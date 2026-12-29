# -*- coding: utf-8 -*-
"""Pilar metalico: perfil simples ou duplo, trelicado de dois banzos ou caixa de quatro cantoneiras. Python puro.
Usa as secoes de tesoura_calc (props, girar, espelhar, ACO). Eixos: X = plano da tesoura, Y = longitudinal, Z = altura; mm."""
TIPOS_P = ('Perfil simples ou duplo', 'Trelicado (dois banzos)', 'Trelicado em caixa (quatro cantoneiras)')
TRELICA_P = ('Travessas e diagonais alternadas', 'Travessas e diagonais paralelas', 'Zigue-zague')


def em_planta(s):
    """poligonos da secao em (X, Y) do desenho: a altura do perfil fica no plano da tesoura"""
    return [([(-y, x) for x, y in p], g) for p, g in s['polis']]


def caixa(P):
    z = [q for p, g in P for q in p]; return min(x for x, y in z), min(y for x, y in z), max(x for x, y in z), max(y for x, y in z)


def pilar(tipo, H, s, t=None, b=400., b2=400., passo=400., trelica='Zigue-zague', base=0., topo=0., sobra=80., K=2., Lf=0.):
    """s = secao do pilar, dos banzos ou da cantoneira; t = secao da trelica. base e topo = espessura das placas (0 = sem).
    Peca: dict(fn, pol [(x, y)...] com sinal, ini, fim, u) ; u = eixo x da secao no espaco"""
    if not 1000 <= H <= 30000: raise ValueError('Altura: use de 1 a 30 m')
    z0, z1 = float(base), float(H-topo); L = z1-z0; pecas = []; bars = []
    if tipo == TIPOS_P[0]: P = [(em_planta(s), 0., 0.)]
    else:
        if not 100 <= b <= 3000 or not 100 <= b2 <= 3000: raise ValueError('Largura do trelicado: use de 100 a 3000 mm')
        if not 100 <= passo <= L: raise ValueError('Passo da trelica: de 100 mm ate a altura do pilar')
        if tipo == TIPOS_P[1]:
            e = em_planta(espelhar(s)); d = em_planta(s)      # giro 90: U aberto para dentro nos dois lados
            P = [(e, -b/2, 0.), (d, b/2, 0.)]; faces = [((-b/2, 0.), (b/2, 0.))]
        else:
            if s['nome'][:1] != 'L': raise ValueError('Pilar em caixa: use cantoneira simples (L)')
            c = [(x+0., y+0.) for x, y in s['polis'][0][0]]
            P = [([([(sx*y, sy*x) for x, y in c], 1)], -sx*b/2, -sy*b2/2) for sx in (1, -1) for sy in (1, -1)]
            q = [(-b/2, -b2/2), (b/2, -b2/2), (b/2, b2/2), (-b/2, b2/2)]; faces = [(q[k], q[(k+1) % 4]) for k in range(4)]
        n = max(2, int(round(L/passo))); h = L/n; lim = max(t['ymax']-t['ymin'], 20.)/2+5
        for (ax, ay), (cx, cy) in faces:
            la = math.hypot(cx-ax, cy-ay); dx, dy = (cx-ax)/la, (cy-ay)/la; N = (-dy, dx, 0.)
            # recuo ate a face do banzo, medido na direcao da face
            def face(px, py, s_):
                pol = [m for m in P if abs(m[1]-px) < 1e-6 and abs(m[2]-py) < 1e-6][0][0]
                r = max(s_*(x*dx+y*dy) for p_, g_ in pol for x, y in p_); return max(0., r)
            ra, rc = face(ax, ay, 1.), face(cx, cy, -1.)
            if s['livre'] and t['xmax']-t['xmin'] <= s['livre'] and tipo == TIPOS_P[1]: ra = rc = 0.
            if ra+rc > .7*la: raise ValueError('Trelicado: banzos encostados; aumente a largura')
            def barra(za, zc):
                pecas_b.append(((ax+dx*ra, ay+dy*ra, za+(zc-za)*ra/la), (cx-dx*rc, cy-dy*rc, zc-(zc-za)*rc/la), N))
            pecas_b = []
            barra(z0+lim, z0+lim); barra(z1-lim, z1-lim)
            for k in range(n):
                a, d = z0+k*h, z0+(k+1)*h
                if k == 0: a += lim
                if k == n-1: d -= lim
                if k and trelica != TRELICA_P[2]: barra(z0+k*h, z0+k*h)
                barra(*((a, d) if k % 2 == 0 or trelica == TRELICA_P[1] else (d, a)))
            bars += pecas_b
    for pol, x, y in P: pecas.append(dict(fn='Pilar' if tipo == TIPOS_P[0] else 'Banzo do pilar', tipo='v', pol=pol, x=x, y=y, z0=z0, z1=z1, comp=L, sec=s))
    for a, c, N in bars: pecas.append(dict(fn='Trelica do pilar', tipo='b', a=a, c=c, N=N, comp=math.sqrt(sum((c[i]-a[i])**2 for i in range(3))), sec=t))
    # secao composta: inercia em torno dos dois eixos (sem a deformacao por cortante da trelica)
    T = [([(x+px, y+py) for x, y in p], g) for pol, px, py in P for p, g in pol]; q = props(T); cx = caixa(T)
    rx, ry = math.sqrt(q['Iy']/q['A']), math.sqrt(q['Ix']/q['A'])      # rx: flexao no plano da tesoura
    lam = [K*H/rx, (Lf or H)/ry]
    if t: lam.append(passo/s['rmin'])
    placas = []
    if base: placas.append(('Placa de base', cx[0]-sobra, cx[1]-sobra, cx[2]+sobra, cx[3]+sobra, 0., base))
    if topo: placas.append(('Placa de topo', cx[0]-15, cx[1]-15, cx[2]+15, cx[3]+15, H-topo, H))
    kp = lambda p: (p[3]-p[1])*(p[4]-p[2])*(p[6]-p[5])*ACO
    peso = sum(p['sec']['kgm']*p['comp']/1000 for p in pecas)+sum(kp(p) for p in placas)
    return dict(pecas=pecas, placas=[p+(kp(p),) for p in placas], peso=peso, caixa=cx, secao=T, A=q['A'], rx=rx, ry=ry, lam=lam, kgm=sum(p['sec']['kgm'] for p in pecas if p['tipo'] == 'v'))


def chumbadores(cx, sobra, n):
    """posicoes (x, y) de 4, 6 ou 8 chumbadores, no meio da sobra da placa"""
    x0, x1, y0, y1 = cx[0]-sobra/2, cx[2]+sobra/2, cx[1]-sobra/2, cx[3]+sobra/2; m = n//2
    if x1-x0 >= y1-y0: return [(x0+(x1-x0)*k/(m-1), y) for k in range(m) for y in (y0, y1)]
    return [(x, y0+(y1-y0)*k/(m-1)) for k in range(m) for x in (x0, x1)]


FUND = ('Sem', 'Bloco ou sapata', 'Bloco sobre estacas')


def fundacao(tipo, cx, sobra, bx, by, hb, hp, graute, magro, ne, de, le):
    """volumes de concreto de um pilar, com z = 0 na face de baixo da placa: [(nome, x0, y0, x1, y1, z0, z1)] e estacas [(x, y, z0, z1)]"""
    if tipo == FUND[0]: return [], []
    f = 50.; a = (cx[0]-sobra-f, cx[1]-sobra-f, cx[2]+sobra+f, cx[3]+sobra+f); xc, yc = (cx[0]+cx[2])/2, (cx[1]+cx[3])/2
    if min(hb, graute+1, magro+1) <= 0 or hp < 0: raise ValueError('Fundacao: confira as alturas')
    E = []
    if tipo == FUND[2]:
        if not 150 <= de <= 1500 or not 1 <= le/1000. <= 60: raise ValueError('Estaca: diametro de 150 a 1500 mm e comprimento de 1 a 60 m')
        d = 3*de; P = {1: [(0, 0)], 2: [(-d/2, 0), (d/2, 0)], 4: [(-d/2, -d/2), (d/2, -d/2), (d/2, d/2), (-d/2, d/2)]}[ne]
        m = de/2+150; bx = max(bx, max(p[0] for p in P)*2+2*m); by = max(by, max(p[1] for p in P)*2+2*m)
    bx, by = max(bx, a[2]-a[0]), max(by, a[3]-a[1]); z = -graute; V = []
    if hp: V.append(('Arranque', a[0], a[1], a[2], a[3], z-hp, z))
    b = (xc-bx/2, yc-by/2, xc+bx/2, yc+by/2); V.append(('Bloco sobre estacas' if E or tipo == FUND[2] else 'Bloco ou sapata', b[0], b[1], b[2], b[3], z-hp-hb, z-hp))
    if magro: V.append(('Concreto magro', b[0]-50, b[1]-50, b[2]+50, b[3]+50, z-hp-hb-magro, z-hp-hb))
    if tipo == FUND[2]: E = [(xc+x, yc+y, z-hp-hb+50-le, z-hp-hb+50) for x, y in P]
    return V, E
