# -*- coding: utf-8 -*-
"""Tres nos ligados: Base e pilares > Tesoura > Galpao"""
import testar_no as N
def rede(p={}, t={}, g={}):
    a = N.rodar('pilar_metalico.py', **p); d1 = N.rodar.dados; b = N.rodar('tesoura_metalica.py', [d1], **t); d2 = N.rodar.dados; c = N.rodar('galpao.py', d2, **g); rede.d3 = N.rodar.dados
    return a[1], b[1], c[1], d1, d2
a, b, c, d1, d2 = rede(); print(a, b, c, sep='\n'); assert 'x 10' in a[0] and 'x 5 ' in b[0] and c[0].startswith('GALPAO 12 x 24'), (a, b, c)
assert d2['eixo'] > 6000 and d2['paineis'] == 5 and d2['meio'] > 200
a, b, c, d1, d2 = rede(dict(d01=4, d02=15., d03=6, d04=5., a02=7., a03=.5), dict(a01=2, a04=20.)); assert 'x 18 ' in b[0] and '15 m' in b[0] and 'GALPAO 3 naves de 15 x 25 m' in c[0], (b, c)      # shed repetido
for f in (0, 1, 2, 3, 4): c = rede({}, dict(a01=f))[2]; assert c[0].startswith('GALPAO 12'), (f, c)
for f in (5, 6): c = rede({}, dict(a01=f))[2]; assert 'nao acompanham' in c[0], (f, c)
b, c = rede({}, dict(a01=7))[1:3]; assert 'sem tesoura' in b[0] and 'Porticos e' in c[0], (b, c)
c = rede(dict(d05=8.), dict(a01=7), dict(a01=1))[2]; assert 'i=16,67%' in c[0], c
for x, tx in ((rede(dict(d05=8.)), 'corrija o no Tesoura'), (rede(dict(a02=0.)), 'corrija o no Base e pilares'), (rede(dict(d01=1)), '2 ou mais filas'), (rede({}, dict(a06=0)), 'corrija o no Tesoura'), (rede(dict(d03=1)), '2 ou mais porticos')): assert tx in x[2][0], (tx, x[:3])
# no 4: telhas e calhas
import os, sys, math
sys.path.insert(0, os.path.join(N.R, 'vwx_perfis')); import tesoura_calc as T
P = {k: v for k, v in vars(T).items()}
for f in ('galpao_calc.py', 'fechamento_calc.py'): exec(open(os.path.join(N.R, 'vwx_perfis', f), encoding='utf-8').read(), P)
def quatro(p={}, t={}, g={}, f={}): rede(p, t, g); return N.rodar('telhas_e_calhas.py', rede.d3, **f)
def pts(p): return [tuple(p['a'][k]+p['u'][k]*x+p['v'][k]*y+p['w'][k]*l for k in range(3)) for x, y in p['pol'] for l in (0, p['L'])]
o, x = quatro(); print(x)
for p, t, g in (({}, {}, {}), (dict(d01=3), dict(a01=2, a04=25.), {}), (dict(d01=4), {}, {}), ({}, dict(a01=1), {}), (dict(d01=3), dict(a01=1), {}), ({}, dict(a01=7), {}), (dict(d05=8.), dict(a01=7), dict(a01=1)), ({}, dict(a01=3), {}), ({}, dict(a01=4), {}), (dict(a03=1.), {}, {})):
    rede(p, t, g); d = rede.d3['fech']; r = P['fechamento'](d); by = {}
    for z in r['pecas']: by.setdefault(z['fn'], []).append(pts(z))
    NV, V = d['naves'], d['V']; nag = len(d['aguas']); assert len(by['Telha de cobertura']) == NV*nag and len(by['Telha lateral']) == 2 and len(by['Telha de oitao']) == 2*NV, (p, t)
    assert len(by['Calha']) == (1 if d['meia'] else 2)+(NV-1), (p, t, len(by['Calha']))
    for k in by['Calha']:      # cada calha recebe a borda de baixo de uma telha, por cima e dentro da largura
        a, b, zt = min(q[0] for q in k), max(q[0] for q in k), max(q[2] for q in k); ok = False
        for c in by['Telha de cobertura']:
            m = min(c, key=lambda q: q[2]); ok |= a < m[0] < b and 0 < m[2]-zt < 120
        assert ok, (p, t, a, b, zt)
    zcal = min(q[2] for k in by['Calha'] for q in k); assert all(min(q[2] for q in c) > d['cota'] for c in by['Condutor'])
    x0, x1 = min(q[0] for c in by['Telha lateral'] for q in c), max(q[0] for c in by['Telha lateral'] for q in c); assert min(q[0] for c in by['Telha de cobertura'] for q in c) < x0 and max(q[0] for c in by['Telha de cobertura'] for q in c) > x1
    for z in r['pecas']:
        for u in (z['u'], z['v'], z['w']): assert abs(sum(k*k for k in u)-1) < 1e-9
    o, tx = N.rodar('telhas_e_calhas.py', rede.d3); assert tx[0].startswith('TELHAS E CALHAS  '), tx
for f in (dict(a04=0), dict(b14=4., b15=4.5), dict(c01=False), dict(d01=False), dict(a01=False, a02=False, a03=False, e01=False), dict(b13=1.), *[dict(a05=i, a06=30-i) for i in range(0, 30)]): assert 'm2 de telha' in quatro(f=f)[1][0], f
for f in (dict(b14=30.), dict(c02=10.), dict(b13=20.), dict(d03=0)): o, tx = quatro(f=f); assert len(o) == 1, (f, tx)
assert 'ligue a entrada' in N.rodar('telhas_e_calhas.py')[1][0] and 'corrija o no Galpao' in quatro(p=dict(a02=0.))[1][0]
assert 'acima do limite' in rede(dict(d02=20.))[2][0]
assert abs(P['vazao_calha'](300., 200., .005)-60000*.06/.011*(.06/.7)**(2/3.)*.005**.5) < 1e-6
print('rede ok')
