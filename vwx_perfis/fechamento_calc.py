# -*- coding: utf-8 -*-
"""Telhas de cobertura, laterais e oitoes, calhas, condutores, cumeeira e rufos. Python puro; recebe do no Galpao as aguas e as alturas.
Eixos: X = vao, Y = comprimento, Z = altura; mm."""
ESP_T = 30.      # espessura de desenho da telha lisa


def onda(L, h, passo=250., t=3.):
    """contorno de telha trapezoidal ao longo de L (x) com altura h (y)"""
    n = max(1, int(round(L/passo))); p = L/n; c = []
    for k in range(n): c += [(k*p, 0.), (k*p+.46*p, 0.), (k*p+.56*p, h), (k*p+.9*p, h)]
    c.append((L, 0.)); return c+[(x, y+t) for x, y in reversed(c)]


def vazao_calha(w, h, decl, n=.011):
    """L/min de calha retangular cheia (Manning-Strickler)"""
    S = w*h/1e6; P = (w+2*h)/1000.; return 60000.*S/n*(S/P)**(2/3.)*math.sqrt(decl)


def fechamento(d, cobertura=True, lateral=True, oitao=True, trapezio=True, cob=('Telha', 40., 980., 250., 5.), par=('Telha', 40., 980., 250., 5.), beiral=100., cmax=12000., mureta=0., portao=(0., 0.), calha=True, wc=300., hc=200.,
               calha_int=(500., 200.), chapa_t=.65, condutor=True, dcond=100., ncond=2, arremates=True, chuva=150., decl=.005):
    """cob e par = (descricao, altura, largura util, passo da onda, kg/m2) da telha de cobertura e das paredes. d = dados do no Galpao. Peca: dict(fn, pol, a, u, v, w, L); itens: (elemento, descricao, quantidade, unidade, medida, peso)"""
    V, C, NV = d['V'], d['C'], d['naves']; hT, hP = (cob[1], par[1]) if trapezio else (ESP_T, ESP_T); util, kgm2 = cob[2], cob[4]; utp, kgp = par[2], par[4]; P = []; I = []; av = []
    top = d['apoio']+d['nt']; ow = d['meio']+d['nl']+(hP if lateral else 0.)+5; oe = ow+max(60., beiral); g0 = max(ow, oe-60.); yb = 80.+ESP_T
    def peca(fn, pol, a, u, w, L): P.append(dict(fn=fn, pol=pol, a=a, u=u, v=cruz(w, u), w=w, L=L))
    def item(*x): I.append(x)
    if min(wc, hc, calha_int[0], calha_int[1]) < 80 or not .3 <= chapa_t <= 5: raise ValueError('Calha: medidas a partir de 80 mm e chapa de 0,3 a 5 mm')
    if not 300 <= util <= 2000 or not 300 <= utp <= 2000 or not 1000 <= cmax <= 20000 or mureta < 0 or beiral < 0: raise ValueError('Telha: confira largura util, comprimento, mureta e beiral')
    zsob = lambda ag, x: d['ref']+top*math.sqrt(1+ag[3]**2)+ag[3]*x      # face de baixo da telha, x medido do beiral para dentro
    ext = lambda n, lado: (n == 0) if lado < 0 else (n == NV-1)
    for n in range(NV):
        X0 = n*V
        for ag in d['aguas']:
            x0, sx, comp, inc = ag; q = math.sqrt(1+inc*inc); co, se = 1/q, inc/q; e = ext(n, -sx); xi = -oe if e else calha_int[0]/2-50.      # interna: a telha pinga dentro da calha central
            xf = comp+(oe if d['meia'] and ext(n, 1) else 0.) if d['meia'] else comp-15.
            if cobertura:
                Lt = (xf-xi)*q; w = (sx*co, 0., se); lar = C+2*150.; pol = onda(lar, hT, cob[3]) if trapezio else ret(0., 0., lar, ESP_T)
                peca('Telha de cobertura', pol, (X0+x0+sx*xi, -150. if sx > 0 else C+150., zsob(ag, xi)), (0., float(sx), 0.), w, Lt)
                k = int(math.ceil(Lt/cmax)); lp = (Lt+200.*(k-1))/k; m = int(math.ceil(lar/util-1e-6)); item('Telha de cobertura', '%s, util %.0f mm x %.0f mm' % (cob[0], util, math.ceil(lp/10)*10), m*k, 'pc', Lt*lar/1e6, Lt*lar/1e6*kgm2)
            if calha and not (d['meia'] and sx < 0):
                if e:      # calha de beiral
                    zt = zsob(ag, -oe)-10.; a = X0+x0-sx*(g0+wc); W, H, nome = wc, hc, 'Calha de beiral'; area = (comp+oe)*(1+inc/2)
                    x1, x2 = sorted((X0+x0-sx*g0, a)); xc = X0+x0-sx*(g0+wc/2); yo = 0.
                elif sx > 0:      # calha central, uma por encontro de naves; apoia sobre os banzos
                    im = max(z[3] for z in d['aguas'] if z[1] > 0 or not d['meia']); W = calha_int[0]; zb = d['ref']+d['apoio']*math.sqrt(1+im*im)+im*W/2+5; H = min(calha_int[1], max(80., zsob(ag, xi)-zb-10.)); zt = zb+H; nome = 'Calha central'
                    ant = d['aguas'][-1]; area = (comp+(ant[2] if not d['meia'] else 0.))*(1+max(inc, ant[3])/2); x1, x2 = X0+x0-W/2, X0+x0+W/2; xc = X0+x0; yo = d['meio']+dcond
                else: continue
                t = 4.; U = [(x1, zt), (x1, zt-H), (x2, zt-H), (x2, zt), (x2-t, zt), (x2-t, zt-H+t), (x1+t, zt-H+t), (x1+t, zt)]
                peca('Calha', [(x, -z) for x, z in U], (0., -150., 0.), (1., 0., 0.), (0., 1., 0.), C+300.)
                dv = W+2*H+40.; item(nome, 'Chapa %s mm, %.0f x %.0f mm, desenvolvimento %.0f mm' % (('%g' % chapa_t).replace('.', ','), W, H, dv), round((C+300.)/1000., 2), 'm', dv*(C+300.)/1e6, dv*chapa_t*(C+300.)*ACO)
                if condutor:
                    Y = d['Y']; J = list(range(0, len(Y), max(1, ncond))); J = J if J[-1] == len(Y)-1 else J+[len(Y)-1]
                    maior = max([b-a for a, b in zip([Y[j] for j in J], [Y[j] for j in J][1:])] or [C]); Q = chuva*area/1000.*maior/2000./60.; cap = vazao_calha(W, H, decl)
                    if Q > cap: av.append('%s: vazao %.0f acima da capacidade %.0f L/min' % (nome, Q, cap))
                    z0 = d['cota']+150.; cir = [(dcond/2*math.cos(math.pi*k/10), dcond/2*math.sin(math.pi*k/10)) for k in range(20)]
                    for j in J: y = Y[j]+(yo if j < len(Y)-1 else -yo); peca('Condutor', cir, (xc, y, z0), (1., 0., 0.), (0., 0., 1.), zt-H-z0)
                    item('Condutor', 'D %.0f mm x %.0f mm' % (dcond, zt-H-z0), len(J), 'pc', len(J)*(zt-H-z0)/1000., 0.)
        if arremates:
            if not d['meia']:
                a1, a2 = d['aguas']; xr = X0+a1[2]; b = 300.; zc = zsob(a1, a1[2])+hT*1.05+5
                pol = [(xr-b, zc-a1[3]*b), (xr, zc), (xr+b, zc-a2[3]*b), (xr+b, zc-a2[3]*b+3), (xr, zc+3), (xr-b, zc-a1[3]*b+3)]
                peca('Cumeeira', [(x, -z) for x, z in pol], (0., -150., 0.), (1., 0., 0.), (0., 1., 0.), C+300.); item('Cumeeira', 'Aba de 300 mm', round((C+300.)/1000., 2), 'm', .6*(C+300.)/1000., .6*(C+300.)/1000.*kgm2)
            for ag in d['aguas']:      # rufo das bordas nos oitoes
                x0, sx, comp, inc = ag; q = math.sqrt(1+inc*inc); xi = -oe if ext(n, -sx) else calha_int[0]/2-50.; xf = comp+(oe if d['meia'] and ext(n, 1) else 0.); L = (xf-xi)*q; w = (sx/q, 0., inc/q)
                for y in (-155., C+152.): peca('Rufo', ret(0., -120., 3., hT+8) if sx > 0 else ret(-3., -120., 0., hT+8), (X0+x0+sx*xi, y, zsob(ag, xi)), (0., float(sx), 0.), w, L)
                item('Rufo de oitao', 'Desenvolvimento 300 mm', round(2*L/1000., 2), 'm', .6*L/1000., .6*L/1000.*kgm2)
        if oitao:
            zi = d['cota']+mureta; a = [(X0+(-ow if n == 0 else 0.), zi)]
            pts = []
            for ag in d['aguas']:
                x0, sx, comp, inc = ag; k = -ow if ext(n, -sx) else 0.; z = [(X0+x0+sx*k, zsob(ag, k)-5.), (X0+x0+sx*comp, zsob(ag, comp)-5.)]; pts += z if sx > 0 else z[::-1]
            if d['meia'] and ext(n, 1): x, inc = X0+V+ow, d['aguas'][0][3]; pts.append((x, zsob(d['aguas'][0], V+ow)-5.))
            pts = [p for i, p in enumerate(pts) if not i or abs(p[0]-pts[i-1][0]) > 1]; base = [(pts[-1][0], zi), (pts[0][0], zi)]
            for y, pt in ((-yb, portao), (C+80., (0., 0.))):
                B = base
                if pt[0] and pt[1]:
                    xm = X0+V/2; zp = d['cota']+pt[1]
                    if pt[0] > V-1000 or zp > min(z for x, z in pts)-100 or zp <= zi: raise ValueError('Portao: menor que o vao e abaixo do beiral')
                    B = [base[0], (xm+pt[0]/2, zi), (xm+pt[0]/2, zp), (xm-pt[0]/2, zp), (xm-pt[0]/2, zi), base[1]]
                pol = pts+B; peca('Telha de oitao', [(x, -z) for x, z in pol], (0., y, 0.), (1., 0., 0.), (0., 1., 0.), ESP_T)
                ar = abs(sum(pol[i-1][0]*pol[i][1]-pol[i][0]*pol[i-1][1] for i in range(len(pol))))/2e6; item('Telha de oitao', '%s, cortada na inclinacao' % par[0], int(math.ceil((pts[-1][0]-pts[0][0])/utp)), 'pc', ar, ar*kgp)
    if lateral:
        for x, n, ag in ((0., -1., d['aguas'][0]), (NV*V, 1., d['aguas'][-1])):
            zt = zsob(ag, -(ow-hP))-15. if not (d['meia'] and n > 0) else zsob(ag, V+ow-hP)-15.
            z0 = d['cota']+mureta; h = zt-z0; lar = C+2*yb
            if h < 300: raise ValueError('Mureta alta demais para a telha lateral')
            peca('Telha lateral', onda(lar, hP, par[3]) if trapezio else ret(0., 0., lar, ESP_T), (x+n*(d['meio']+d['nl']+2.), C+yb if n > 0 else -yb, z0), (0., -n, 0.), (0., 0., 1.), h)
            item('Telha lateral', '%s, util %.0f mm x %.0f mm' % (par[0], utp, math.ceil(h/10)*10), int(math.ceil(lar/utp-1e-6)), 'pc', lar*h/1e6, lar*h/1e6*kgp)
    return dict(pecas=P, itens=I, avisos=sorted(set(av)), peso=sum(i[5] for i in I))
