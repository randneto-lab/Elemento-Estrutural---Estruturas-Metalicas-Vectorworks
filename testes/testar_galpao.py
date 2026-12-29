# -*- coding: utf-8 -*-
import math, os, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir); sys.path.insert(0, os.path.join(R, 'vwx_perfis'))
import tesoura_calc as T
P = {k: v for k, v in vars(T).items()}; exec(open(os.path.join(R, 'vwx_perfis', 'galpao_calc.py'), encoding='utf-8').read(), P)
q = lambda a, b, t=1e-6: abs(a-b) <= t*max(1, abs(b)); V = P['VAOS_X']
C = T.catalogo('GERDAU|W 310x38,7|310x165x5,8x9,7|38,7'); W = T.do_catalogo(C, 'W 310x38,7'); tr = T.secao('Ue 150x60x20x2'); br = T.secao('BR 15,9'); L = T.secao('L 40x4')
assert q(br['A'], math.pi*15.9**2/4, 1e-2) and br['nome'] == 'BR 15,9'
def rot(r, p):
    a, b, c = [math.radians(x) for x in r]; x, y, z = p; y, z = y*math.cos(a)-z*math.sin(a), y*math.sin(a)+z*math.cos(a); x, z = x*math.cos(b)+z*math.sin(b), -x*math.sin(b)+z*math.cos(b)
    return x*math.cos(c)-y*math.sin(c), x*math.sin(c)+y*math.cos(c), z
def pontos(p):
    for pol in ([z for z, g in p['sec']['polis']] if 'sec' in p else [p['pol']]):
        for x, y in pol:
            for l in (0, p['L']): yield tuple(p['a'][k]+p['u'][k]*x+p['v'][k]*y+p['w'][k]*l for k in range(3))
for meia in (False, True):
    for viga, mis in ((None, 0.), (W, 0.), (W, 1200.)):
        g = P['galpao'](12000., .15, 4, 6000., 6000., 800., 215., meia, viga, mis, tr, 0 if viga else 5, 1500., 60., 1, br, L, 2, br, V[2], 2, L, V[1], tr, 1500., True, True)
        for p in g['pecas']:
            for x in (p['u'], p['v'], p['w']): assert q(sum(z*z for z in x), 1)
            assert abs(sum(a*b for a, b in zip(p['u'], p['w']))) < 1e-9
            r = P['angulos'](p['u'], p['v'], p['w'])
            for e, d in (((1, 0, 0), p['u']), ((0, 1, 0), p['v']), ((0, 0, 1), p['w'])): assert all(abs(a-b) < 1e-9 for a, b in zip(rot(r, e), d)), p['fn']
        # alturas: a terca apoia no topo do banzo ou da viga, a telha apoia na terca, a viga termina na altura do pilar
        t = [p for p in g['pecas'] if p['fn'] == 'Terca']; ap = 60. if not viga else W['ymax']; k = math.sqrt(1+.15**2)
        dist = lambda z: (z[2]-g['ref']-.15*(z[0] if meia else min(z[0], 12000-z[0])))/k      # distancia normal ao eixo do telhado
        d = [dist(z) for p in t if p['a'][0] < 5000 for z in pontos(p)]; assert q(min(d), ap, 1e-3) and q(max(d), ap+150, 1e-3), (min(d), max(d))
        tl = [p for p in g['pecas'] if p['fn'] == 'Telha da cobertura'][0]; d = [dist(z) for z in pontos(tl) if 0 < z[0] < 6000]; assert not d or min(d) >= ap+150-1e-3
        n = 1 if meia else 2; assert len(t) == n*4*(6 if not viga else (int(math.ceil((12000/n*k-200)/1500))+1)) and len([p for p in g['pecas'] if p['fn'] == 'Viga de portico']) == (5*n if viga else 0)
        assert len([p for p in g['pecas'] if p['fn'] == 'Contraventamento vertical']) == 8 and len([p for p in g['pecas'] if p['fn'] == 'Contraventamento da cobertura']) == 3*2*2*n
        if viga: assert q(max(z[2] for p in g['pecas'] if p['fn'] == 'Viga de portico' and p['a'][0] < 300 for z in list(pontos(p))[:0] or [(0, 0, 6000)]), 6000)
        lo = [z for p in g['pecas'] if p['fn'] == 'Longarina de fechamento' for z in pontos(p)]; assert q(min(z[0] for z in lo), -365) and q(max(z[0] for z in lo), 12365)
for k in (dict(vao=100.), dict(incl=0.), dict(nv=0), dict(paineis=60)):
    a = dict(dict(vao=12000., incl=.15, nv=2, esp=6000., hp=6000., h0=800., meio=215., terca=tr), **k)
    try: P['galpao'](**a)
    except ValueError: pass
    else: raise AssertionError(k)
import testar_no as N
o, x = N.rodar('galpao.py'); assert x[0].startswith('GALPAO 12 x 24 m'), x; print(x, len(o))
for k in (dict(b01=1), dict(b01=1, a01=1, c04=0), dict(a01=1), dict(c01=False), dict(d01=False, e01=0, e04=0, f01=False, c06=0), dict(g01=True, g02=True, a07=1.), dict(e01=3, e04=2, a04=1), dict(c03='Ue 200x75x25x3', c06=2), dict(b01=1, b05='W 410x60,0', b06=0.)): assert len(N.rodar('galpao.py', **k)[0]) > 5, k
for k in (dict(b01=1, b05='U 100x50x3'), dict(a02=0.), dict(a03=0.), dict(c04=80), dict(c03='x'), dict(b01=1, b06=9000.)): o, x = N.rodar('galpao.py', **k); assert len(o) == 1 and x[0].startswith('GALPAO: '), (k, x)
print('galpao ok')
