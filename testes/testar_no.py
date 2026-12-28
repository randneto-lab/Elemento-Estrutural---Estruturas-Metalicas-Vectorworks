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
def rodar(**k):
    v = VS('vs'); v.log = []; G = {'vs': v, 'Marionette': M}
    exec(open(os.path.join(R, 'marionetes', 'tesoura_metalica.py'), encoding='utf-8').read(), G)
    for a, b in k.items(): getattr(G['Params'], a).value = b
    G['RunNode'](types.SimpleNamespace(Params=G['Params'])); return G['Params'].obj.value, [a[0] for n, a in v.log if n == 'CreateText']
o, t = rodar(); assert len(o) == 49 and '315 kg' in t[0], (len(o), t)
for k in (dict(tipo=1, h0=0.), dict(tipo=2, vento=.5, qtd=3), dict(pbs='TQ 50x50x3', pdi='TC 48,3x3', legenda=False)): assert len(rodar(**k)[0]) > 10
for k in (dict(pbs='abc'), dict(n=1), dict(pbs='W 999x1'), dict(esp=0.), dict(vao=0.)): o, t = rodar(**k); assert len(o) == 1 and t[0].startswith('TESOURA: '), t
print('no ok')
