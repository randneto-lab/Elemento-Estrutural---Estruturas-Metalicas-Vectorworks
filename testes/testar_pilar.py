# -*- coding: utf-8 -*-
import os, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir); sys.path.insert(0, os.path.join(R, 'vwx_perfis'))
import tesoura_calc as T
P = {k: v for k, v in vars(T).items()}; exec(open(os.path.join(R, 'vwx_perfis', 'pilar_calc.py'), encoding='utf-8').read(), P)
q = lambda a, b, t=1e-6: abs(a-b) <= t*max(1, abs(b))
W = T.do_catalogo(T.catalogo('GERDAU|W 200x26,6|207x133x5,8x8,4|26,6'), 'W 200x26,6')
r = P['pilar'](P['TIPOS_P'][0], 6000., W, base=19., topo=12.5)
assert q(r['caixa'][2]-r['caixa'][0], 207) and r['rx'] > r['ry'] and 85 < r['rx'] < 90 and 30 < r['ry'] < 32      # catalogo: 8,73 e 3,10 cm
assert q(r['peso'], 26.6*(6-.0315)+(207+160)*(133+160)*19*7.85e-6+237*163*12.5*7.85e-6)
U, L, t = T.secao('U 150x50x3', 8, None, 90), T.secao('L 60x6'), T.secao('L 40x4')
for tr in P['TRELICA_P']:
    r = P['pilar'](P['TIPOS_P'][1], 6000., U, t, 500., 400., 500., tr, 19., 12.5); b = [p for p in r['pecas'] if p['tipo'] == 'v']; A = U['A']
    assert len(b) == 2 and q(r['rx'], ((U['Ix']*2+2*A*250**2)/(2*A))**.5, 1e-3)
    e, d = [[x for z in p['pol'] for x, y in z[0]] for p in b]; assert max(e) > -min(e) and -min(d) > max(d)      # abertos para dentro
    c = P['pilar'](P['TIPOS_P'][2], 6000., L, t, 500., 300., 500., tr); assert len([p for p in c['pecas'] if p['tipo'] == 'v']) == 4 and q(c['A'], 4*L['A'])
    x = c['caixa']; assert q(x[0], -x[2]) and q(x[1], -x[3]) and x[2] < 250+20
    for p in r['pecas']+c['pecas']: assert p['comp'] > 50
for n in (4, 6, 8): assert len(set(P['chumbadores']((-100, -60, 100, 60), 80., n))) == n
import testar_no as N
o, tx = N.rodar('pilar_metalico.py'); assert 'trelicado' in tx[0], tx; print(tx, len(o))
for k in (dict(a01=1, a07='U 150x50x3', a06=1, b04=2), dict(a01=2, a07='L 60x6'), dict(a01=0, a05=True, a07='U 150x50x3', a06=3), dict(c01=0., c03=0.), dict(d01=3, d03=4, c04=3), dict(a01=0, a07='TC 114,3x6'), dict(a07='TQ 100x100x4', a01=1, b04=0)): assert len(N.rodar('pilar_metalico.py', **k)[0]) > 3, k
for k in (dict(a07='zz'), dict(a02=0.), dict(a01=2, a07='W 200x26,6'), dict(d01=0), dict(a01=1, b01=120., a07='W 200x26,6')): o, tx = N.rodar('pilar_metalico.py', **k); assert len(o) == 1 and tx[0].startswith('PILAR: '), (k, tx)
print('pilar ok')
