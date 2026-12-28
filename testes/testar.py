# -*- coding: utf-8 -*-
"""Testes fora do Vectorworks: python testes/testar.py"""
import csv, os, sys, tempfile, types
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir)
sys.path.insert(0, os.path.join(R, 'vwx_perfis'))
sys.modules['vs'] = types.SimpleNamespace(Handle=lambda n: n)
import instalar_perfis as I, lsf_vwx as M

# catalogo: area pela secao confere com a publicada
with open(os.path.join(R, 'dados', 'gerdau_w_hp.csv'), encoding='utf-8') as f:
    G = list(csv.DictReader(f, delimiter=';'))
assert len(G) == 88
n = I.num
for g in G:
    r = (n(g['h_mm']) - n(g['d_linha_mm'])) / 2
    a = (2*n(g['bf_mm'])*n(g['tf_mm']) + n(g['h_mm'])*n(g['tw_mm']) + .8584*r*r) / 100
    assert abs(a/n(g['area_cm2']) - 1) < .03, (g['perfil'], a)

# instalador em pastas temporarias
with tempfile.TemporaryDirectory() as t:
    p = os.path.join(t, 'prog', 'Plug-Ins', 'Common', 'Data'); os.makedirs(p)
    with open(os.path.join(p, I.NOME), 'w', newline='') as f: f.write('25.4\r\nORIGINAL\t1\t2')
    for _ in range(2):      # repetir nao duplica
        d, q = I.instalar(programa=os.path.join(t, 'prog'), usuario=os.path.join(t, 'usu'))
    with open(d, encoding='latin-1', newline='') as f: L = f.read().split('\r\n')
    assert q == 88 and len(L) == 90 and L[0] == '25.4' and L[-1].startswith('ORIGINAL')
    assert any(x.startswith('GERDAU W 310x38,7 - 38,7 kg/m\t') for x in L)

# painel de referencia: parede 3000 x 3048 com porta de 800 x 2100
P = M.PERFIS['SULMODULOS 90']
kg = {g: M.secao(P, .95, g)[1]*7.85e-3 for g in (True, False)}
o = M.plano(3000., 3048., [(600., 1400., 0., 2100.)], P)
c = [(q[0], (q[3]-q[2]) if q[1] == 'h' else (q[4]-q[3])) for q in o]
assert len(o) == 18
assert abs(sum(x/1000*kg[f == 'Guia'] for f, x in c) - 56.89) < .02
print('ok')
