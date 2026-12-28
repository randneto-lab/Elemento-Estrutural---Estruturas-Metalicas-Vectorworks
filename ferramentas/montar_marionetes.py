# -*- coding: utf-8 -*-
"""Junta o calculo (Python puro) e o no, num arquivo unico para colar na Marionete: python ferramentas/montar_marionetes.py"""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir)
for calc, no, saida in (('tesoura_calc.py', 'tesoura_no.py', 'tesoura_metalica.py'),):
    c = open(os.path.join(R, 'vwx_perfis', calc), encoding='utf-8').read().split('\n')
    c = [l for l in c if not l.startswith('# -*-')]
    out = []
    for l in c:
        n = len(l)-len(l.lstrip(' '))
        out.append('\t'+'\t'*(n//4)+' '*(n % 4)+l.lstrip(' ') if l.strip() else '')
    t = open(os.path.join(R, 'marionetes', no), encoding='utf-8').read()
    assert t.count('\t#CALCULO#') == 1
    t = t.replace('\t#CALCULO#', '\n'.join(out).rstrip())
    compile(t, saida, 'exec')
    with open(os.path.join(R, 'marionetes', saida), 'w', encoding='utf-8', newline='\n') as f: f.write(t)
    print(saida, len(t))
