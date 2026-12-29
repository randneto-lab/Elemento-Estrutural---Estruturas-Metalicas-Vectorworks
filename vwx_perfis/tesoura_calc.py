# -*- coding: utf-8 -*-
"""Tesoura de duas aguas: secoes, geometria, esforcos e esbeltez. Python puro, sem Vectorworks.
Unidades: mm, kN, kg. Este arquivo e copiado para dentro da Marionete por ferramentas/montar_marionetes.py."""
import math, re

ACO = 7.85e-6      # kg/mm3
G = 9.81e-3        # kN por kg


def props(polis):
    """area, centroide, inercias centrais e raio de giracao minimo de poligonos somados; (contorno, sinal)"""
    A = Sx = Sy = Ixx = Iyy = Ixy = 0.
    for p, s in polis:
        a = sx = sy = xx = yy = xy = 0.
        for i in range(len(p)):
            (x0, y0), (x1, y1) = p[i-1], p[i]
            c = x0*y1-x1*y0
            a += c/2; sx += (y0+y1)*c/6; sy += (x0+x1)*c/6
            xx += (y0*y0+y0*y1+y1*y1)*c/12; yy += (x0*x0+x0*x1+x1*x1)*c/12
            xy += (x0*y1+2*x0*y0+2*x1*y1+x1*y0)*c/24
        g = s if a > 0 else -s
        A += g*a; Sx += g*sx; Sy += g*sy; Ixx += g*xx; Iyy += g*yy; Ixy += g*xy
    cx, cy = Sy/A, Sx/A
    Ix, Iy, Ip = Ixx-A*cy*cy, Iyy-A*cx*cx, Ixy-A*cx*cy
    Imin = (Ix+Iy)/2-math.sqrt(((Ix-Iy)/2)**2+Ip*Ip)
    return dict(A=A, cx=cx, cy=cy, Ix=Ix, Iy=Iy, rmin=math.sqrt(Imin/A))


def ret(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def secao(texto, folga=8., biblioteca=None):
    """interpreta o nome do perfil. biblioteca(nome) devolve dict(d, bf, tw, tf, kgm, nome, fab, area) ou None.
    x = lateral, y = no plano da tesoura; origem no centroide"""
    t = ' '.join(texto.replace('X', 'x').split())
    b = biblioteca(t) if biblioteca else None
    if b:
        d, m, w, f = b['d'], b['bf'], b['tw'], b['tf']
        P = [([(-m/2, -d/2), (m/2, -d/2), (m/2, f-d/2), (w/2, f-d/2), (w/2, d/2-f), (m/2, d/2-f), (m/2, d/2), (-m/2, d/2), (-m/2, d/2-f), (-w/2, d/2-f), (-w/2, f-d/2), (-m/2, f-d/2)], 1)]
        return _fecha(P, b['nome'], b['fab'], b['kgm'], 'Catalogo do fabricante')
    r = re.match(r'^(2L|L|2UL|UL|2U|U|2Ue|Ue|TQ|TR|TC)\s*([\d.,x ]+)$', t, re.I)
    if not r:
        raise ValueError('Perfil nao reconhecido: ' + texto)
    k = r.group(1).upper()
    try:
        v = [float(z.replace(',', '.')) for z in r.group(2).replace(' ', '').split('x')]
    except ValueError:
        raise ValueError('Medidas invalidas: ' + texto)
    dup = k[0] == '2'; q = k[1:] if dup else k; g = folga/2 if dup else 0.
    if min(v) <= 0:
        raise ValueError('Medidas invalidas: ' + texto)
    if q == 'L':
        if len(v) == 2: v = [v[0], v[0], v[1]]
        a, c, e = _tres(v, 3, texto); cond = e < min(a, c)
        base = [(g, 0), (g+c, 0), (g+c, e), (g+e, e), (g+e, a), (g, a)]      # a = aba no plano da tesoura
        furo = None
    elif q == 'U':
        a, c, e = _tres(v, 3, texto); cond = 2*e < a and e < c
        base = [(g, 0), (g+c, 0), (g+c, e), (g+e, e), (g+e, a-e), (g+c, a-e), (g+c, a), (g, a)]; furo = None
    elif q == 'UL':      # U laminado: abas com espessura media
        a, c, e, f = _tres(v, 4, texto); cond = 2*f < a and e < c
        base = [(g, 0), (g+c, 0), (g+c, f), (g+e, f), (g+e, a-f), (g+c, a-f), (g+c, a), (g, a)]; furo = None
    elif q == 'UE':
        a, c, l, e = _tres(v, 4, texto); cond = 2*l < a and 2*e < c and e < l
        base = [(g, 0), (g+c, 0), (g+c, l), (g+c-e, l), (g+c-e, e), (g+e, e), (g+e, a-e), (g+c-e, a-e), (g+c-e, a-l), (g+c, a-l), (g+c, a), (g, a)]; furo = None
    elif q in ('TQ', 'TR'):
        if len(v) == 2: v = [v[0], v[0], v[1]]
        a, c, e = _tres(v, 3, texto); cond = 2*e < min(a, c)
        base = ret(0, 0, c, a); furo = ret(e, e, c-e, a-e)
    else:
        D, e = _tres(v, 2, texto); cond = 2*e < D
        cir = lambda R: [(R*math.cos(math.pi*i/18), R*math.sin(math.pi*i/18)) for i in range(36)]
        base = cir(D/2); furo = cir(D/2-e)
    if not cond:
        raise ValueError('Espessura incompativel: ' + texto)
    P = [(base, 1)]+([(furo, -1)] if furo else [])
    if dup:
        P.append(([(-x, y) for x, y in base], 1))
    nome = '%s %s' % (r.group(1).replace('l', 'L').replace('u', 'U').replace('t', 'T').replace('q', 'Q').replace('r', 'R').replace('c', 'C').replace('E', 'e'), 'x'.join(('%g' % z).replace('.', ',') for z in v))
    return _fecha(P, nome, 'GENERICO', None, 'Calculado pela secao, aco 7,85')


def catalogo(linhas):
    """fabricante|perfil|secao ou medidas do W|kg/m -> {nome sem espacos: dados}"""
    C = {}
    for l in linhas.strip().split('\n'):
        fab, nome, sec, k = l.strip().split('|'); C[nome.upper().replace(' ', '').replace('X', 'x')] = (fab, nome, sec, float(k.replace(',', '.')))
    return C


def do_catalogo(C, texto, duplo=False, folga=8.):
    """secao de um perfil de fabricante, simples ou duplo; None se nao esta no catalogo"""
    n = texto.upper().split(' - ')[0].strip()
    for f in ('GERDAU', 'ARCELORMITTAL', 'ARCELOR'): n = n.replace(f, '')
    n = n.replace(' ', '').replace('X', 'x')
    if n[:1] == '2' and n[1:2] in 'LU': duplo, n = True, n[1:]
    c = C.get(n) or C.get(n+',0')
    if not c: return None
    fab, nome, sec, k = c
    if nome[0] in 'WH':      # W e HP: sempre simples
        d, b, w, f = [float(z.replace(',', '.')) for z in sec.split('x')]
        return secao(nome, folga, lambda t: dict(d=d, bf=b, tw=w, tf=f, kgm=k, nome=nome, fab=fab))
    s = secao(('2' if duplo else '')+sec, folga)
    s.update(nome=('2' if duplo else '')+nome, fab=fab, kgm=k*(2 if duplo else 1), origem='Catalogo do fabricante')
    return s


def _tres(v, n, texto):
    if len(v) != n:
        raise ValueError('Numero de medidas errado: ' + texto)
    return v


def _fecha(P, nome, fab, kgm, origem):
    q = props(P); P = [([(x-q['cx'], y-q['cy']) for x, y in p], s) for p, s in P]
    pts = [z for p, s in P for z in p]
    q.update(polis=P, nome=nome, fab=fab, kgm=kgm or q['A']*ACO*1000, origem=origem,
             ymin=min(z[1] for z in pts), ymax=max(z[1] for z in pts), xmin=min(z[0] for z in pts), xmax=max(z[0] for z in pts))
    return q


def espelhar(s):
    """vira a secao de cabeca para baixo (abas para cima no banzo superior)"""
    r = dict(s); r['polis'] = [([(x, -y) for x, y in p], g) for p, g in s['polis']]; r['ymin'], r['ymax'] = -s['ymax'], -s['ymin']
    return r


TIPOS = ('Pratt', 'Howe', 'Warren com montantes')


def geometria(vao, incl, h0, n, tipo):
    """nos e barras; incl em fracao; h0 = altura entre eixos no apoio (0 = triangular); n = paineis por agua"""
    if not 2 <= n <= 12: raise ValueError('Paineis por agua: use de 2 a 12')
    if not 2000 <= vao <= 60000: raise ValueError('Vao: use de 2 a 60 m')
    if not .02 <= incl <= 1.5: raise ValueError('Inclinacao: use de 2 a 150 %')
    if h0 < 0 or 0 < h0 < 100: raise ValueError('Altura no apoio: 0 (triangular) ou pelo menos 100 mm')
    N = 2*n; dx = float(vao)/N; tri = h0 == 0
    X = [i*dx for i in range(N+1)]; H = [h0+incl*min(x, vao-x) for x in X]
    nos = [(x, 0.) for x in X]; sup = {}
    for i in range(N+1):
        if tri and i in (0, N): sup[i] = i
        else: sup[i] = len(nos); nos.append((X[i], H[i]))
    B = [('Banzo inferior', i, i+1) for i in range(N)]+[('Banzo superior', sup[i], sup[i+1]) for i in range(N)]
    B += [('Montante', i, sup[i]) for i in range(N+1) if sup[i] != i]
    for i in range(N):
        e = i < n      # agua esquerda
        desce = {'Pratt': e, 'Howe': not e}.get(tipo, i % 2 == 0)      # desce = do banzo superior (i) ao inferior (i+1)
        a, b = (sup[i], i+1) if desce else (i, sup[i+1])
        if tri and i in (0, N-1): continue      # painel de ponta ja e um triangulo
        B.append(('Diagonal', a, b))
    return dict(nos=nos, barras=B, sup=[sup[i] for i in range(N+1)], X=X, H=H, dx=dx, N=N, vao=float(vao), incl=incl, tri=tri)


def resolver(g, F):
    """trelica isostatica: apoio fixo a esquerda e movel a direita. F = {no: (Fx, Fz)} kN. Devolve normais (+ tracao) e reacoes"""
    nos, B = g['nos'], g['barras']; J = len(nos); m = len(B)
    if m+3 != 2*J: raise ValueError('Trelica nao isostatica')
    M = [[0.]*(m+4) for _ in range(2*J)]      # equilibrio dos nos: soma das normais + reacoes = -F
    for c, (_, i, j) in enumerate(B):
        dx, dz = nos[j][0]-nos[i][0], nos[j][1]-nos[i][1]; L = math.hypot(dx, dz)
        for a, s in ((i, 1), (j, -1)): M[2*a][c] = s*dx/L; M[2*a+1][c] = s*dz/L
    M[0][m] = 1.; M[1][m+1] = 1.; M[2*g['N']+1][m+2] = 1.
    for a, (fx, fz) in F.items(): M[2*a][-1] -= fx; M[2*a+1][-1] -= fz
    n = 2*J
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        if abs(M[p][c]) < 1e-9: raise ValueError('Trelica instavel')
        M[c], M[p] = M[p], M[c]
        for r in range(c+1, n):
            f = M[r][c]/M[c][c]
            if f:
                for k in range(c, n+1): M[r][k] -= f*M[c][k]
    x = [0.]*n
    for r in range(n-1, -1, -1): x[r] = (M[r][n]-sum(M[r][k]*x[k] for k in range(r+1, n)))/M[r][r]
    return x[:m], x[m:]


def cargas(g, q, esp, normal=False):
    """q em kN/m2 nos nos do banzo superior. normal=False: vertical para baixo, por area em planta. True: succao, normal ao telhado, para fora"""
    F = {}; s = g['sup']; e = esp/1000.
    for i in range(g['N']):
        a, b = g['nos'][s[i]], g['nos'][s[i+1]]; dx, dz = (b[0]-a[0])/1000., (b[1]-a[1])/1000.
        f = (-q*e*dz, q*e*dx) if normal else (0., -q*e*dx)
        for k in (s[i], s[i+1]): u = F.get(k, (0., 0.)); F[k] = (u[0]+f[0]/2, u[1]+f[1]/2)
    return F


def somar(*L):
    F = {}
    for D in L:
        for k, (a, b) in D.items(): u = F.get(k, (0., 0.)); F[k] = (u[0]+a, u[1]+b)
    return F


GRUPOS = ('Banzo superior', 'Banzo inferior', 'Montante', 'Diagonal')


def tesoura(vao, incl, h0, n, tipo, perfis, esp, cp, sc, vento):
    """perfis = secoes (banzo superior, banzo inferior, montantes, diagonais). Devolve geometria, pecas e resumo por grupo"""
    g = geometria(vao, incl, h0, n, tipo); S = dict(zip(GRUPOS, perfis)); nos = g['nos']; pecas = []
    ss = S['Banzo superior'] = espelhar(S['Banzo superior']); si = S['Banzo inferior']
    c = math.sqrt(1+incl*incl); half = g['vao']/2
    pecas.append(('Banzo inferior', (0., 0.), (g['vao'], 0.), 1))
    ap = nos[g['sup'][0]]; cu = nos[g['sup'][n]]; fi = nos[g['sup'][-1]]
    pecas += [('Banzo superior', ap, cu, 1), ('Banzo superior', cu, fi, 1)]
    for fn, i, j in g['barras']:
        if fn[:5] == 'Banzo': continue
        a, b = nos[i], nos[j]
        if a[1] > b[1]: a, b = b, a      # de baixo para cima
        L = math.hypot(b[0]-a[0], b[1]-a[1]); u = ((b[0]-a[0])/L, (b[1]-a[1])/L)
        ra = max(0., si['ymax'])/max(u[1], .2)                                       # ate a face do banzo inferior
        sg = 1. if b[0] < half-1e-6 else -1. if b[0] > half+1e-6 else 0.
        nv = (-incl*sg/c, 1/c)                                                        # normal do banzo superior
        rb = max(0., -ss['ymin'])/max(abs(u[0]*nv[0]+u[1]*nv[1]), .2)
        if ra+rb > .6*L: ra, rb = ra*.6*L/(ra+rb), rb*.6*L/(ra+rb)
        pecas.append((fn, (a[0]+u[0]*ra, a[1]+u[1]*ra), (b[0]-u[0]*rb, b[1]-u[1]*rb), 0))
    comp = lambda p: math.hypot(p[2][0]-p[1][0], p[2][1]-p[1][1])
    peso = sum(comp(p)*S[p[0]]['kgm']/1000 for p in pecas)
    pp = peso*G/(g['vao']/1000*esp/1000)                                              # peso proprio por m2 em planta
    N1, R1 = resolver(g, cargas(g, cp+pp+sc, esp))
    N2, R2 = resolver(g, somar(cargas(g, cp+pp, esp), cargas(g, vento, esp, True))) if vento else (N1, R1)
    R = {}
    for k in GRUPOS:
        I = [i for i, b in enumerate(g['barras']) if b[0] == k]
        if not I: continue
        T = [x for i in I for x in (N1[i], N2[i])]
        lam = [(math.hypot(nos[b[2]][0]-nos[b[1]][0], nos[b[2]][1]-nos[b[1]][1])/S[k]['rmin'], min(N1[i], N2[i]) < -.01) for i, b in ((i, g['barras'][i]) for i in I)]
        lc = max([l for l, x in lam if x] or [0.]); lt = max([l for l, x in lam if not x] or [0.])
        R[k] = dict(perfil=S[k]['nome'], kgm=S[k]['kgm'], n=len([p for p in pecas if p[0] == k]), comp=sum(comp(p) for p in pecas if p[0] == k),
                    peso=sum(comp(p) for p in pecas if p[0] == k)*S[k]['kgm']/1000, tracao=max(0., max(T)), compressao=max(0., -min(T)), lc=lc, lt=lt, ok=lc <= 200 and lt <= 300)
    ang = [math.degrees(math.atan2(abs(nos[j][1]-nos[i][1]), abs(nos[j][0]-nos[i][0]))) for f, i, j in g['barras'] if f == 'Diagonal']
    return dict(g=g, S=S, pecas=[p+(comp(p),) for p in pecas], peso=peso, grupos=R, altura=max(g['H']), reacao=R1, reacao_vento=R2, ang=(min(ang), max(ang)) if ang else (0., 0.), N=(N1, N2))
