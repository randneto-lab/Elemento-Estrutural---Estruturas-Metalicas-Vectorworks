# -*- coding: utf-8 -*-
"""Roda o arquivo inteiro como a Marionete roda: Params e uma CLASSE. vs e Marionette simulados."""
import os, sys, types
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir)
class VS(types.ModuleType):
    FIXOS = dict(Handle=lambda n: None, GetUnits=lambda: (1, 0, 0, 25.4, 'mm', ''), GetObject=lambda n: None, ActiveClass=lambda: 'None', GetTypeN=lambda h: 0, GetParent=lambda h: None,
                 Get3DCntr=lambda h: ((0., 0.), 0.), GetTextWidth=lambda h: 100., LNewObj=lambda: object(), FSymDef=lambda: None, NumRecords=lambda h: 0)
    def __getattr__(s, n):
        if n in s.FIXOS: return s.FIXOS[n]
        return lambda *a: s.log.append((n, a))
class Ctl:
    def __init__(s, nome, tipo=None, valor=None, *a): s.value = valor
class Node:
    def __init__(s, n): pass
    def __getattr__(s, n): return lambda *a: None
class Meta(type): pass
M = types.SimpleNamespace(NodeDefinition=lambda c: c, OrderedClass=Meta, Node=Node, OIPControl=Ctl, PortOut=Ctl, PortIn=Ctl, WidgetType=types.SimpleNamespace(Popup=1, Real=2, Int=3, Bool=4, Text=5))
def rodar(arq='tesoura_metalica.py', entra=None, **k):
    v = VS('vs'); v.log = []; G = {'vs': v, 'Marionette': M}
    exec(open(os.path.join(R, 'marionetes', arq), encoding='utf-8').read(), G)
    for a, b in k.items(): getattr(G['Params'], [n for n in dir(G['Params']) if n.startswith(a+'_')][0]).value = b
    if entra is not None: G['Params'].entra.value = entra
    G['RunNode'](types.SimpleNamespace(Params=G['Params'])); rodar.dados = G['Params'].dados.value if hasattr(G['Params'], 'dados') else None; return G['Params'].obj.value, [a[0] for n, a in v.log if n == 'CreateText']
o, t = rodar(); assert len(o) == 49 and ' kg' in t[0], (len(o), t); print(t)
for k in (dict(a02=1, a05=0.), dict(a02=2, g03=.5, a13=3), dict(a11=3., a12=1.5), *[dict(d05=k, d07=k, d06='TQ 80x80x3', d08='2U 100x50x3', a11=3., a12=1.5, a01=f, a02=w) for k in range(4) for f in (0, 5) for w in (0, 3)], *[dict(b03=g, c03=g, d03=g, e03=g, b02=d, c02=d, b04='U 100x50x3', c04='U 76,2 x 6,1') for g in range(4) for d in (False, True)], dict(a02=4, a05=0., a06=2), *[dict(a01=f, a02=w, g03=.4) for f in range(7) for w in range(4)], dict(b04='TQ 50x50x3', e04='TC 48,3x3', h01=False), dict(b04='W 150x13,0', c04='gerdau w 150x13'), dict(b02=False, d04='L 25,4x3,17')): assert len(rodar(**k)[0]) > 10, k
for k in (dict(b04='abc'), dict(a06=0), dict(b04='W 999x1'), dict(a14=0.), dict(a03=0.), dict(a01=1, a11=2.), dict(d05=3), dict(d07=3, d08='zzz')): o, t = rodar(**k); assert len(o) == 1 and t[0].startswith('TESOURA: '), t
# todos os itens das listas funcionam, com o peso do rotulo
G = {'vs': VS('vs'), 'Marionette': M}; G['vs'].log = []; src = open(os.path.join(R, 'marionetes', 'tesoura_metalica.py'), encoding='utf-8').read()
import re
LB, LA = [eval(re.search(r'^\t%s=(\[.*\])$' % n, src, re.M).group(1)) for n in ('L_BANZO', 'L_ALMA')]
sys.path.insert(0, os.path.join(R, 'vwx_perfis')); import tesoura_calc as T
C = T.catalogo(src.split("catalogo('''")[1].split("'''")[0])
for x in LB+LA:
    s = T.do_catalogo(C, x); k = float(x.split(' - ')[1].split(' ')[0].replace(',', '.')); assert abs(s['kgm']-k) < 1e-6 and s['fab'][:4] in x.upper(), x
    assert abs(s['A']*T.ACO*1000/k-1) < .11, (x, s['A']*T.ACO*1000)
    if x[0] in 'LU': d = T.do_catalogo(C, x, True); assert abs(d['kgm']-2*k) < 1e-6 and abs(d['A']-2*s['A']) < 1e-6
for i in range(len(LB)): assert len(rodar(b01=i)[0]) >= 45, LB[i]
for i in range(len(LA)): assert len(rodar(e01=i, d01=i)[0]) >= 45, LA[i]
print('no ok', len(LB), len(LA))
