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

with open(os.path.join(RAIZ, 'dados', 'gerdau_w_hp.csv'), encoding='utf-8') as f:
    n = biblioteca.gerdau(f.read())
vs.AlrtDialog('%d perfis Gerdau na biblioteca.' % n)
