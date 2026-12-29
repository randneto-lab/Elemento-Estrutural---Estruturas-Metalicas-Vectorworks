# -*- coding: utf-8 -*-
"""Tres nos ligados: Base e pilares > Tesoura > Galpao"""
import testar_no as N
def rede(p={}, t={}, g={}):
    a = N.rodar('pilar_metalico.py', **p); d1 = N.rodar.dados; b = N.rodar('tesoura_metalica.py', [d1], **t); d2 = N.rodar.dados; c = N.rodar('galpao.py', d2, **g)
    return a[1], b[1], c[1], d1, d2
a, b, c, d1, d2 = rede(); print(a, b, c, sep='\n'); assert 'x 10' in a[0] and 'x 5 ' in b[0] and c[0].startswith('GALPAO 12 x 24'), (a, b, c)
assert d2['eixo'] > 6000 and d2['paineis'] == 5 and d2['meio'] > 200
a, b, c, d1, d2 = rede(dict(d01=4, d02=15., d03=6, d04=5., a02=7., a03=.5), dict(a01=2, a04=20.)); assert 'x 18 ' in b[0] and '15 m' in b[0] and 'GALPAO 3 naves de 15 x 25 m' in c[0], (b, c)      # shed repetido
for f in (0, 1, 2, 3, 4): c = rede({}, dict(a01=f))[2]; assert c[0].startswith('GALPAO 12'), (f, c)
for f in (5, 6): c = rede({}, dict(a01=f))[2]; assert 'nao acompanham' in c[0], (f, c)
b, c = rede({}, dict(a01=7))[1:3]; assert 'sem tesoura' in b[0] and 'Porticos e' in c[0], (b, c)
c = rede(dict(d05=8.), dict(a01=7), dict(a01=1))[2]; assert 'i=16,67%' in c[0], c
for x, tx in ((rede(dict(d05=8.)), 'corrija o no Tesoura'), (rede(dict(a02=0.)), 'corrija o no Base e pilares'), (rede(dict(d01=1)), '2 ou mais filas'), (rede({}, dict(a06=0)), 'corrija o no Tesoura'), (rede(dict(d03=1)), '2 ou mais porticos')): assert tx in x[2][0], (tx, x[:3])
print('rede ok')
