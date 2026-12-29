# -*- coding: utf-8 -*-
"""Comando de menu (Python): cria no desenho as pastas e simbolos por fabricante, com registro."""
import importlib, os, sys
import vs

RAIZ = os.path.join(os.environ['APPDATA'], 'Nemetschek', 'Vectorworks', '2027', 'Plug-ins', 'Perfis-BR')
PASTA = os.path.join(RAIZ, 'vwx_perfis')
if PASTA not in sys.path:
    sys.path.insert(0, PASTA)
import biblioteca
importlib.reload(biblioteca)

def ler(nome):
    with open(os.path.join(RAIZ, 'dados', nome), encoding='utf-8') as f:
        return f.read()


n = biblioteca.gerdau(ler('gerdau_w_hp.csv'))
m = biblioteca.arcelormittal(ler('arcelormittal.csv'))
vs.AlrtDialog('Biblioteca: %d perfis Gerdau e %d ArcelorMittal.' % (n, m))
