# -*- coding: utf-8 -*-
"""Comando de menu (Python): grava kg/m, peso, registro e IFC em todos os Elementos Estruturais e refaz o quantitativo."""
import importlib, os, sys
import vs

PASTA = os.path.join(os.environ['APPDATA'], 'Nemetschek', 'Vectorworks', '2027', 'Plug-ins', 'Perfis-BR', 'vwx_perfis')
if PASTA not in sys.path:
    sys.path.insert(0, PASTA)
import biblioteca
importlib.reload(biblioteca)

biblioteca.registro()
feitas, fora = biblioteca.atualizar_tudo()
biblioteca.quantitativo()
vs.AlrtDialog('%d pecas atualizadas. %d com perfil fora da biblioteca, sem alteracao.' % (feitas, fora))
