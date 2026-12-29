# -*- coding: utf-8 -*-
"""Galpao: viga de portico, tercas, correntes, maos-francesas, longarinas, contraventamentos e telhas. Python puro, usa tesoura_calc.
Eixos: X = vao, Y = comprimento, Z = altura; mm. O pilar e a tesoura sao outros objetos, com o mesmo vao, inclinacao e espacamento."""
VAOS_X = ('Sem', 'Vaos das pontas', 'Pontas e centro', 'Todos')


def vet(a, b): return tuple(b[k]-a[k] for k in range(3))
def cruz(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def unit(a):
    n = math.sqrt(sum(z*z for z in a)); return tuple(z/n for z in a)


def angulos(u, v, w):
    """(rx, ry, rz) em graus tais que Rz.Ry.Rx leva os eixos da secao a u, v, w"""
    D = math.degrees; ch = math.hypot(u[0], u[1])
    if ch < 1e-9: return (D(math.atan2(v[0], v[1])), 90., 0.) if u[2] < 0 else (D(math.atan2(-v[0], v[1])), -90., 0.)
    return D(math.atan2(v[2], w[2])), D(math.atan2(-u[2], ch)), D(math.atan2(u[1], u[0]))


def vaos_com_x(modo, n):
    if modo == VAOS_X[0]: return []
    if modo == VAOS_X[3]: return list(range(n))
    return sorted(set([0, n-1]+([n//2] if modo == VAOS_X[2] else [])))


def galpao(vao, incl, nv, esp, hp, h0, meio, meia_agua=False, viga=None, misula=0., terca=None, paineis=5, dmax=1500., apoio=60., correntes=1, corrente=None,
           mao=None, mao_cada=2, xcob=None, xcob_modo=VAOS_X[1], xcob_pain=2, xver=None, xver_modo=VAOS_X[1], longa=None, dlonga=1500., telha=False, telha_lat=False, kgm2=5., cota=0., cume=None, X=None, eixo=None, incl_inf=0., hult=None, lados=(True, True)):
    """viga, terca, corrente, mao, xcob, xver, longa = secoes (None = sem). hp = altura do pilar; h0 = altura da tesoura no apoio; meio = meia largura do pilar.
    Peca: dict(fn, a, u, v, w, L, sec ou pol, kg)"""
    if meia_agua and viga and hult and abs(hult-hp) > 1: incl = (hult-hp)/float(vao)      # portico de meia agua: a inclinacao vem das alturas dos pilares
    if not 2000 <= vao <= 60000 or not (0 if cume else .02) <= incl <= 1.: raise ValueError('Vao de 2 a 60 m e inclinacao de 2 a 100 %')
    if not 1 <= nv <= 60 or not 1000 <= esp <= 15000: raise ValueError('Comprimento: de 1 a 60 vaos de 1 a 15 m')
    if not 1000 <= hp <= 30000 or h0 < 0: raise ValueError('Altura do pilar: use de 1 a 30 m')
    V = float(vao); C = nv*float(esp); q = math.sqrt(1+incl*incl); P = []
    if abs((hult or hp)-hp) > 1 and not (meia_agua and viga): raise ValueError('Pilares com alturas diferentes: so com portico de meia agua')
    if viga: ref = hp-(viga['ymax']-viga['ymin'])/2*q; apoio = viga['ymax']; hb = lambda z: z+viga['ymin']*q      # eixo da viga no beiral
    else: ref = hp+h0
    ref += cota
    if eixo is not None and not viga: ref = eixo+h0      # eixo do banzo inferior recebido da tesoura
    pe = ref-h0; c = V if meia_agua else cume or V/2; incl2 = incl if meia_agua else incl*c/(V-c)      # segunda agua: mesma altura nos dois apoios
    aguas = [(0., 1, c, incl)]+([] if meia_agua else [(V, -1, V-c, incl2)])      # origem no beiral, sentido, projecao, inclinacao
    folgas = []; alt = lambda x: ref+(incl*x if x <= c else incl2*(V-x))
    def barra(fn, a, b, u, sec, esc=1.):
        w = vet(a, b); L = math.sqrt(sum(z*z for z in w)); w = unit(w); k = sum(u[i]*w[i] for i in range(3)); u = unit(tuple(u[i]-k*w[i] for i in range(3)))
        P.append(dict(fn=fn, a=a, u=u, v=cruz(w, u), w=w, L=L, sec=sec, kg=sec['kgm']*L/1000))
    def chapa(fn, pol, a, u, w, L, nome, kg): P.append(dict(fn=fn, a=a, u=u, v=cruz(w, u), w=w, L=L, pol=pol, nome=nome, kg=kg))
    Y = [j*float(esp) for j in range(nv+1)]
    for x0, sx, comp, incl in aguas:
        q = math.sqrt(1+incl*incl); co, se = 1/q, incl/q
        N = (-sx*se, 0., co); d = (sx*co, 0., se)      # normal e direcao de subida
        pt = lambda x, n=0., y=0.: (x0+sx*x+N[0]*n, y, ref+incl*x+N[2]*n)
        if viga:
            for y in Y:
                barra('Viga de portico', pt(meio, 0, y), pt(comp-(meio if meia_agua else 0.), 0, y), (0., 1., 0.), viga)
                if misula:
                    if not 200 <= misula <= comp-meio: raise ValueError('Misula: de 200 mm ate a meia largura')
                    hv = viga['ymax']-viga['ymin']; tw, tf, bf = viga.get('tw', 6.), viga.get('tf', 8.), viga['xmax']-viga['xmin']
                    for xi, di in ([(meio, 1)]+([(comp-meio, -1)] if meia_agua else [])):
                        e = lambda x: ref+incl*x-hv/2*q+cota*0; A = [(xi, e(xi)), (xi+di*misula, e(xi+di*misula)), (xi, e(xi)-hv)]
                        ar = abs((A[1][0]-A[0][0])*(A[2][1]-A[0][1])-(A[2][0]-A[0][0])*(A[1][1]-A[0][1]))/2
                        chapa('Misula', [(x0+sx*x, -z) for x, z in A], (0., y-tw/2, 0.), (1., 0., 0.), (0., 1., 0.), tw, 'CH %.0fx%.0fx%s (triangular)' % (misula, hv, ('%.1f' % tw).replace('.', ',')), ar*tw*ACO)
                        m1, m2 = (x0+sx*A[2][0], y, A[2][1]), (x0+sx*A[1][0], y, A[1][1]); w = unit(vet(m1, m2)); L = math.sqrt(sum(z*z for z in vet(m1, m2)))
                        chapa('Misula', ret(-bf/2, -tf/2, bf/2, tf/2), m1, (0., 1., 0.), w, L, 'CH %.0fx%s' % (bf, ('%.1f' % tf).replace('.', ',')), bf*tf*L*ACO)
        # linhas de terca, medidas na horizontal a partir do beiral
        if X and paineis: T = [x for x in X if x <= c+1] if sx > 0 else [V-x for x in reversed(X) if x >= c-1]
        elif paineis: T = [comp*k/paineis for k in range(paineis+1)]
        else: n = max(1, int(math.ceil((comp*q-200.)/dmax))); T = [comp*k/n for k in range(n+1)]
        T[-1] = comp-150.*co if not meia_agua else comp
        if not (lados[0] if sx > 0 else lados[1]): T[0] = 330.      # encontro de naves: abre espaco para a calha central
        folgas.append(max(b-a for a, b in zip(T, T[1:]))*q)
        if min(b-a for a, b in zip(T, T[1:])) < 150: raise ValueError('Tercas muito proximas; reduza os paineis')
        nt = terca['ymax']-terca['ymin'] if terca else 0.
        if terca:
            s = dict(terca); s['polis'] = [(girar(p, 180 if sx > 0 else 0), g) for p, g in terca['polis']]; y1 = -terca['ymax'] if sx > 0 else terca['ymin']
            for t in T:
                for j in range(nv): barra('Terca', pt(t, apoio-y1, Y[j]), pt(t, apoio-y1, Y[j+1]), cruz(N, (0., 1., 0.)), s)
            if corrente and correntes:
                for j in range(nv):
                    for k in range(1, correntes+1):
                        y = Y[j]+esp*k/(correntes+1.)
                        for a, b in zip(T, T[1:]): barra('Corrente', pt(a, apoio+nt/2, y), pt(b, apoio+nt/2, y), (0., 1., 0.), corrente)
            if mao:
                for i, t in enumerate(T):
                    if i % mao_cada or i == 0: continue
                    z = pt(t); zb = hb(z[2]) if viga else pe+incl_inf*min(z[0], V-z[0]); zt = pt(t, apoio+nt/3)[2]; h = zt-zb; dy = min(h, esp/3.)
                    for j, y in enumerate(Y):
                        for sy in (1, -1):
                            if 0 <= y+sy*dy <= C: barra('Mao-francesa', (z[0], y, zb), (pt(t, apoio+nt/3)[0], y+sy*dy, zt), (1., 0., 0.), mao)
        if xcob:
            lim = [comp*k/float(xcob_pain) for k in range(xcob_pain+1)]
            for j in vaos_com_x(xcob_modo, nv):
                for a, b in zip(lim, lim[1:]):
                    for ya, yb, e in ((Y[j], Y[j+1], 0.), (Y[j+1], Y[j], xcob['ymax']-xcob['ymin'])):
                        A, B = pt(a, e, ya), pt(b, e, yb); barra('Contraventamento da cobertura', A, B, cruz(unit(vet(A, B)), N), xcob)
        if telha:
            Ls = comp*q+200.; top = apoio+nt; m = pt((comp-200*co)/2, top)
            chapa('Telha da cobertura', ret(-Ls/2, 0., Ls/2, 30.), (m[0], -100., m[2]), d, (0., 1., 0.), C+200., 'Telha %s kg/m2' % ('%g' % kgm2).replace('.', ','), Ls*(C+200.)/1e6*kgm2)
            # a normal de d x Y aponta para baixo quando sx > 0: espelha a chapa
            if cruz((0., 1., 0.), d)[2] < 0: P[-1]['pol'] = ret(-Ls/2, -30., Ls/2, 0.)
    for x, n, sim in ((0., -1., lados[0]), (V, 1., lados[1])):      # paredes laterais
        if not sim: continue
        zt = alt(x); hw = (hult or hp) if x else hp
        if xver:
            for j in vaos_com_x(xver_modo, nv):
                for ya, yb, e in ((Y[j], Y[j+1], 0.), (Y[j+1], Y[j], (xver['xmax']-xver['xmin'])*1.)): barra('Contraventamento vertical', (x+e, ya, cota+200.), (x+e, yb, cota+hw-200.), (1., 0., 0.), xver)
        nl = 0.
        if longa:
            nl = longa['ymax']-longa['ymin']; m = max(1, int(math.ceil((zt-cota-300.)/dlonga))); Z = [cota+300.+(zt-cota-300.)*k/m for k in range(m+1)]
            for z in Z:
                for j in range(nv): barra('Longarina de fechamento', (x+n*(meio-longa['ymin']), Y[j], z), (x+n*(meio-longa['ymin']), Y[j+1], z), cruz((n, 0., 0.), (0., 1., 0.)), longa)
        if telha_lat:
            h = zt-cota; chapa('Telha de fechamento', ret(-h/2, 0., h/2, 30.), (x+n*(meio+nl), 0., cota+h/2), cruz((n, 0., 0.), (0., 1., 0.)), (0., 1., 0.), C, 'Telha %s kg/m2' % ('%g' % kgm2).replace('.', ','), h*C/1e6*kgm2)
    G = {}
    for p in P: a = G.setdefault(p['fn'], [0, 0., 0.]); a[0] += 1; a[1] += p['L']; a[2] += p['kg']
    return dict(pecas=P, grupos=G, peso=sum(p['kg'] for p in P), area=V*C/1e6, comprimento=C, ref=ref, folga=max(folgas), fech=dict(V=V, C=C, Y=Y, aguas=aguas, ref=ref, apoio=apoio, nt=terca['ymax']-terca['ymin'] if terca else 0., nl=longa['ymax']-longa['ymin'] if longa else 0., meio=float(meio), cota=float(cota), meia=bool(meia_agua)))
