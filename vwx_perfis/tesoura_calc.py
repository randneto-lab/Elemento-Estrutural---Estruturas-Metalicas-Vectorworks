# -*- coding: utf-8 -*-
"""Tesouras: secoes, geometria, esforcos e esbeltez. Python puro, sem Vectorworks.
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


def girar(p, giro):
    c, z = {0: (1, 0), 90: (0, 1), -90: (0, -1), 180: (-1, 0)}[giro]
    return [(x*c-y*z, x*z+y*c) for x, y in p]


def secao(texto, folga=8., biblioteca=None, giro=0):
    """interpreta o nome do perfil. biblioteca(nome) devolve dict(d, bf, tw, tf, kgm, nome, fab, area) ou None.
    x = lateral, y = no plano da tesoura; origem no centroide. giro: 0, 90, -90 ou 180 graus, em cada peca antes de montar a dupla
    (U a 90 = aberto para cima no banzo inferior e para baixo no superior, ou seja, para dentro da tesoura)"""
    t = ' '.join(texto.split(' - ')[0].replace('X', 'x').split())
    b = biblioteca(t) if biblioteca else None
    if b:
        d, m, w, f = b['d'], b['bf'], b['tw'], b['tf']
        P = [([(-m/2, -d/2), (m/2, -d/2), (m/2, f-d/2), (w/2, f-d/2), (w/2, d/2-f), (m/2, d/2-f), (m/2, d/2), (-m/2, d/2), (-m/2, d/2-f), (-w/2, d/2-f), (-w/2, f-d/2), (-m/2, f-d/2)], 1)]
        P = [(girar(x, giro), z) for x, z in P]
        return _fecha(P, b['nome'], b['fab'], b['kgm'], 'Catalogo do fabricante', giro)
    r = re.match(r'^(2L|L|2UL|UL|2U|U|2Ue|Ue|TQ|TR|TC|BR)\s*([\d.,x ]+)$', t, re.I)
    if not r:
        raise ValueError('Perfil nao reconhecido: ' + texto)
    k = r.group(1).upper()
    try:
        v = [float(z.replace(',', '.')) for z in r.group(2).replace(' ', '').split('x')]
    except ValueError:
        raise ValueError('Medidas invalidas: ' + texto)
    dup = k[0] == '2'; q = k[1:] if dup else k; g = 0.; livre = 0.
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
        if q == 'BR': v = v+[v[0]/2]      # barra redonda macica
        D, e = _tres(v, 2, texto); cond = 2*e < D or q == 'BR'
        cir = lambda R: [(R*math.cos(math.pi*i/18), R*math.sin(math.pi*i/18)) for i in range(36)]
        base = cir(D/2); furo = cir(D/2-e) if q != 'BR' else None; v = v[:1] if q == 'BR' else v
    if not cond:
        raise ValueError('Espessura incompativel: ' + texto)
    if q in ('U', 'UL', 'UE') and giro == 90 and not dup: livre = a-2*v[-1]      # espaco entre as abas, onde entram montantes e diagonais
    base = girar(base, giro); furo = girar(furo, giro) if furo else None
    if dup:      # encosta cada peca na chapa de ligacao
        d = folga/2-min(x for x, y in base); base = [(x+d, y) for x, y in base]; furo = [(x+d, y) for x, y in furo] if furo else None
    P = [(base, 1)]+([(furo, -1)] if furo else [])
    if dup:
        P.append(([(-x, y) for x, y in base], 1))
    nome = '%s %s' % (r.group(1).replace('l', 'L').replace('u', 'U').replace('t', 'T').replace('q', 'Q').replace('r', 'R').replace('c', 'C').replace('b', 'B').replace('E', 'e'), 'x'.join(('%g' % z).replace('.', ',') for z in v))
    return _fecha(P, nome, 'GENERICO', None, 'Calculado pela secao, aco 7,85', giro, livre)


def catalogo(linhas):
    """fabricante|perfil|secao ou medidas do W|kg/m -> {nome sem espacos: dados}"""
    C = {}
    for l in linhas.strip().split('\n'):
        fab, nome, sec, k = l.strip().split('|'); C[nome.upper().replace(' ', '').replace('X', 'x')] = (fab, nome, sec, float(k.replace(',', '.')))
    return C


def do_catalogo(C, texto, duplo=False, folga=8., giro=0):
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
        s = secao(nome, folga, lambda t: dict(d=d, bf=b, tw=w, tf=f, kgm=k, nome=nome, fab=fab), giro); s.update(tw=w, tf=f); return s
    s = secao(('2' if duplo else '')+sec, folga, None, giro)
    s.update(nome=('2' if duplo else '')+nome, fab=fab, kgm=k*(2 if duplo else 1), origem='Catalogo do fabricante')
    return s


def _tres(v, n, texto):
    if len(v) != n:
        raise ValueError('Numero de medidas errado: ' + texto)
    return v


def _fecha(P, nome, fab, kgm, origem, giro=0, livre=0.):
    q = props(P); P = [([(x-q['cx'], y-q['cy']) for x, y in p], s) for p, s in P]
    pts = [z for p, s in P for z in p]
    q.update(polis=P, nome=nome, fab=fab, kgm=kgm or q['A']*ACO*1000, origem=origem, giro=giro, livre=livre,
             ymin=min(z[1] for z in pts), ymax=max(z[1] for z in pts), xmin=min(z[0] for z in pts), xmax=max(z[0] for z in pts))
    return q


def espelhar(s):
    """vira a secao de cabeca para baixo (abas para cima no banzo superior)"""
    r = dict(s); r['polis'] = [([(x, -y) for x, y in p], g) for p, g in s['polis']]; r['ymin'], r['ymax'] = -s['ymax'], -s['ymin']
    return r


TIPOS = ('Pratt', 'Howe', 'Warren com montantes', 'W (Fink)', 'Asnas (pendural e escoras)')
FORMATOS = ('Duas aguas', 'Meia agua', 'Shed', 'Banzos paralelos', 'Sem linha', 'Mansarda', 'Alpendre')


def geometria(vao, incl, h0, n, tipo, formato='Duas aguas', cume=.85, incl_inf=.05, aba=2000., incl_aba=1.5, lant=0., alt_lant=1000.):
    """nos e barras. incl em fracao; h0 = altura entre eixos no apoio (0 = termina em ponta); n = paineis por agua.
    cume: posicao da cumeeira do shed; incl_inf: banzo inferior da tesoura sem linha; aba, incl_aba: mansarda; lant: largura do lanternim"""
    if formato not in FORMATOS or tipo not in TIPOS: raise ValueError('Formato ou trelicamento desconhecido')
    if not 1 <= n <= 12: raise ValueError('Paineis por agua: use de 1 a 12')
    if not 1000 <= vao <= 60000: raise ValueError('Vao: use de 1 a 60 m')
    if formato == 'Banzos paralelos': incl = 0.
    elif not .02 <= incl <= 1.5: raise ValueError('Inclinacao: use de 2 a 150 %')
    if h0 < 0 or 0 < h0 < 100: raise ValueError('Altura no apoio: 0 (ponta) ou pelo menos 100 mm')
    if formato == 'Banzos paralelos' and not h0: raise ValueError('Banzos paralelos: informe a altura no apoio')
    V = float(vao); mono = formato in ('Meia agua', 'Alpendre'); c = V if mono else V/2
    if formato == 'Shed':
        if not .55 <= cume <= .95: raise ValueError('Cumeeira do shed: use de 55 a 95 %')
        c = V*cume
    if tipo == TIPOS[4] and (n != 2 or h0 or mono): raise ValueError('Asnas: use 2 paineis por agua, altura no apoio 0 e duas aguas')
    X = [c*i/n for i in range(n+1)]
    if not mono:
        m = max(1, int(round(n*(V-c)/c))); X += [c+(V-c)*i/m for i in range(1, m+1)]
    if formato == 'Mansarda':
        if n < 2: raise ValueError('Mansarda: use pelo menos 2 paineis por agua')
        if not (.05*V <= aba <= .4*V and incl < incl_aba <= 5): raise ValueError('Mansarda: aba de 5 a 40 % do vao e mais inclinada que o telhado')
        X = [0.]+[aba+(c-aba)*i/(n-1) for i in range(n)]; X += [V-x for x in reversed(X[:-1])]
    S = len(X)-1; hc = h0+incl*c
    def topo(x):
        if formato == 'Mansarda':
            y = min(x, V-x); return h0+incl_aba*min(y, aba)+incl*max(0., y-aba)
        return h0+incl*x if x <= c+1e-6 else hc-(hc-h0)*(x-c)/(V-c)
    def base(x): return incl_inf*min(x, V-x) if formato == 'Sem linha' else 0.
    if formato == 'Sem linha' and not 0 < incl_inf <= incl-(0 if h0 else .02): raise ValueError('Sem linha: banzo inferior menos inclinado que o telhado')
    T = [topo(x) for x in X]; nos = []; B = []; ci = X.index(c) if c in X else min(range(S+1), key=lambda i: abs(X[i]-c))
    def no(x, z): nos.append((x, z)); return len(nos)-1
    ponta = lambda i: i in (0, S) and T[i]-base(X[i]) < 1.
    # nos do banzo inferior
    if tipo == TIPOS[3]:
        if S < 2: raise ValueError('W (Fink): use mais paineis')
        xi = [0.]+[X[k]+(X[k+1]-X[k])*k/(S-1.) for k in range(1, S-1)]+[V]
    elif tipo == TIPOS[4]: xi = [0., c, V]
    else: xi = X
    inf = [no(x, base(x)) for x in xi]
    sup = [(inf[0] if i == 0 else inf[-1]) if ponta(i) else no(X[i], T[i]) for i in range(S+1)]
    B += [('Banzo inferior', inf[k], inf[k+1]) for k in range(len(inf)-1)]+[('Banzo superior', sup[k], sup[k+1]) for k in range(S)]
    if tipo == TIPOS[3]:
        if not ponta(0): B += [('Montante de apoio', inf[0], sup[0]), ('Diagonal', inf[0], sup[1])]
        if not ponta(S): B += [('Montante de apoio', inf[-1], sup[S]), ('Diagonal', inf[-1], sup[S-1])]
        for k in range(1, S-1): B += [('Diagonal', inf[k], sup[k]), ('Diagonal', inf[k], sup[k+1])]
    elif tipo == TIPOS[4]:
        B += [('Montante', inf[1], sup[2]), ('Diagonal', inf[1], sup[1]), ('Diagonal', inf[1], sup[3])]
    else:
        B += [('Montante de apoio' if k in (0, S) else 'Montante', inf[k], sup[k]) for k in range(S+1) if not ponta(k)]
        for k in range(S):
            if (k == 0 and ponta(0)) or (k == S-1 and ponta(S)): continue      # painel de ponta ja e um triangulo
            e = (X[k]+X[k+1])/2 < V/2
            if formato == 'Alpendre': e = False      # em balanco, o cortante inverte
            desce = {'Pratt': e, 'Howe': not e}.get(tipo, k % 2 == 0)      # do banzo superior (k) ao inferior (k+1)
            B.append(('Diagonal', sup[k], inf[k+1]) if desce else ('Diagonal', inf[k], sup[k+1]))
    tel = [(sup[k], sup[k+1]) for k in range(S)]; cad = [sup]; lan = None
    if lant:
        if mono or formato in ('Shed', 'Banzos paralelos'): raise ValueError('Lanternim: use com cumeeira central')
        q = min(range(1, ci+1), key=lambda q: abs(X[ci+q]-X[ci-q]-lant)); a, b = ci-q, ci+q
        if a <= 0: raise ValueError('Lanternim: use mais paineis por agua')
        zl = T[a]+alt_lant; w = X[b]-X[a]; ic = incl
        if zl < T[ci]+100: raise ValueError('Lanternim: altura de pelo menos %.2f m' % ((T[ci]-T[a]+100)/1000))
        p1, p2 = no(X[a], zl), no(X[b], zl); ap = no(c, zl+ic*w/2)
        B += [('Montante do lanternim', sup[a], p1), ('Montante do lanternim', sup[b], p2), ('Diagonal', sup[ci], p1), ('Diagonal', sup[ci], p2), ('Banzo superior', p1, ap), ('Banzo superior', ap, p2)]
        tel = [t for k, t in enumerate(tel) if not a <= k < b]+[(p1, ap), (ap, p2)]; cad.append([p1, ap, p2]); lan = w
    if len(B)+3 != 2*len(nos): raise ValueError('Combinacao de formato e trelicamento sem solucao; mude os paineis')
    A = [(inf[0], 0), (inf[0], 1), (inf[-1], 1)]
    if formato == 'Alpendre': A = [(inf[-1], 0), (inf[-1], 1), (sup[-1], 0)]      # engastada na parede: apoio embaixo, tirante em cima
    return dict(nos=nos, barras=B, sup=sup, inf=inf, X=X, H=T, N=S, vao=V, incl=incl, cume=c, tel=tel, cadeias=cad, apoios=A, formato=formato, lant=lan)


def resolver(g, F):
    """trelica isostatica. F = {no: (Fx, Fz)} kN. Devolve normais (+ tracao) e as 3 reacoes, na ordem de g['apoios']"""
    nos, B = g['nos'], g['barras']; J = len(nos); m = len(B)
    if m+3 != 2*J: raise ValueError('Trelica nao isostatica')
    M = [[0.]*(m+4) for _ in range(2*J)]      # equilibrio dos nos: soma das normais + reacoes = -F
    for c, (_, i, j) in enumerate(B):
        dx, dz = nos[j][0]-nos[i][0], nos[j][1]-nos[i][1]; L = math.hypot(dx, dz)
        for a, s in ((i, 1), (j, -1)): M[2*a][c] = s*dx/L; M[2*a+1][c] = s*dz/L
    for k, (a, d) in enumerate(g['apoios']): M[2*a+d][m+k] = 1.
    for a, (fx, fz) in F.items(): M[2*a][-1] -= fx; M[2*a+1][-1] -= fz
    n = 2*J
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        if abs(M[p][c]) < 1e-9: raise ValueError('Trelica instavel; mude os paineis ou as alturas')
        M[c], M[p] = M[p], M[c]
        for r in range(c+1, n):
            f = M[r][c]/M[c][c]
            if f:
                for k in range(c, n+1): M[r][k] -= f*M[c][k]
    x = [0.]*n
    for r in range(n-1, -1, -1): x[r] = (M[r][n]-sum(M[r][k]*x[k] for k in range(r+1, n)))/M[r][r]
    return x[:m], x[m:]


def cargas(g, q, esp, normal=False):
    """q em kN/m2 nos nos do telhado. normal=False: vertical para baixo, por area em planta. True: succao, normal ao telhado, para fora"""
    F = {}; e = esp/1000.
    for i, j in g['tel']:
        a, b = g['nos'][i], g['nos'][j]; dx, dz = (b[0]-a[0])/1000., (b[1]-a[1])/1000.
        f = (-q*e*dz, q*e*dx) if normal else (0., -q*e*dx)
        for k in (i, j): u = F.get(k, (0., 0.)); F[k] = (u[0]+f[0]/2, u[1]+f[1]/2)
    return F


def somar(*L):
    F = {}
    for D in L:
        for k, (a, b) in D.items(): u = F.get(k, (0., 0.)); F[k] = (u[0]+a, u[1]+b)
    return F


GRUPOS = ('Banzo superior', 'Banzo inferior', 'Montante', 'Diagonal', 'Montante de apoio', 'Montante do lanternim')


def tesoura(vao, incl, h0, n, tipo, perfis, esp, cp, sc, vento, **forma):
    """perfis = secoes (banzo superior, banzo inferior, montantes, diagonais e, se diferentes dos montantes, apoio e lanternim).
    Peca: (funcao, inicio, fim, marca, comprimento); marca 1 = banzo, 2 = secao espelhada (abertura do U para o meio do vao). Devolve geometria, pecas e resumo por grupo"""
    g = geometria(vao, incl, h0, n, tipo, **forma); S = dict(zip(GRUPOS, list(perfis)+[perfis[2]]*(6-len(perfis)))); nos = g['nos']; pecas = []
    ss = S['Banzo superior'] = espelhar(S['Banzo superior']); si = S['Banzo inferior']; corda = {}
    def cadeia(L, fn, face):
        "uma peca por trecho reto; guarda a direcao do banzo em cada no"
        U = []
        for a, b in zip(L, L[1:]):
            d = math.hypot(nos[b][0]-nos[a][0], nos[b][1]-nos[a][1]); U.append(((nos[b][0]-nos[a][0])/d, (nos[b][1]-nos[a][1])/d))
        ini = 0
        for k in range(1, len(U)+1):
            if k == len(U) or abs(U[k][0]*U[ini][1]-U[k][1]*U[ini][0]) > 1e-6: pecas.append((fn, nos[L[ini]], nos[L[k]], 1)); ini = k
        for k, v in enumerate(L):
            u = [U[z] for z in (k-1, k) if 0 <= z < len(U)]; x, y = sum(z[0] for z in u), sum(z[1] for z in u); d = math.hypot(x, y)
            corda.setdefault(v, ((x/d, y/d), face))
    cadeia(g['inf'], 'Banzo inferior', (si['livre'], max(0., si['ymax'])))
    for L in g['cadeias']: cadeia(L, 'Banzo superior', (ss['livre'], max(0., -ss['ymin'])))
    for fn, i, j in g['barras']:
        if fn[:5] == 'Banzo': continue
        if nos[i][1] > nos[j][1]: i, j = j, i      # de baixo para cima
        a, b = nos[i], nos[j]; L = math.hypot(b[0]-a[0], b[1]-a[1]); u = ((b[0]-a[0])/L, (b[1]-a[1])/L); r = []
        for v in (i, j): d, (li, f) = corda[v]; f = 0. if S[fn]['xmax']-S[fn]['xmin'] <= li else f; r.append(f/max(abs(u[0]*d[1]-u[1]*d[0]), .2))      # ate a face do banzo, ou ate o eixo se cabe dentro do U deitado
        if sum(r) > .6*L: r = [z*.6*L/sum(r) for z in r]
        pecas.append((fn, (a[0]+u[0]*r[0], a[1]+u[1]*r[0]), (b[0]-u[0]*r[1], b[1]-u[1]*r[1]), 2 if len(fn) > 8 and a[0] < g['cume']-1 else 0))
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
    return dict(g=g, S=S, pecas=[p+(comp(p),) for p in pecas], peso=peso, grupos=R, altura=max(z for x, z in nos)-min(z for x, z in nos), reacao=R1, reacao_vento=R2, ang=(min(ang), max(ang)) if ang else (0., 0.), N=(N1, N2))
