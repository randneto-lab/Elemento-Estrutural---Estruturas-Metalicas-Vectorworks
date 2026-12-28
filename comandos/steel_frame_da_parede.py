# -*- coding: utf-8 -*-
"""Comando de menu (Python): gera o steel frame das paredes selecionadas e a lista de corte."""
import importlib, os, sys
import vs

PASTA = os.path.join(os.environ['APPDATA'], 'Nemetschek', 'Vectorworks', '2027', 'Plug-ins', 'Perfis-BR', 'vwx_perfis')
if PASTA not in sys.path:
    sys.path.insert(0, PASTA)
import biblioteca, lsf_vwx
importlib.reload(biblioteca)
importlib.reload(lsf_vwx)

ok = lsf_vwx.ok


def paredes():
    L = []
    h = vs.FSActLayer()
    while ok(h):
        if vs.GetTypeN(h) == 68:
            L.append(h)
        h = vs.NextSObj(h)
    return L


def ultimo_painel():
    nums = [0]
    if ok(vs.GetObject(lsf_vwx.REC)):
        def ver(h):
            t = vs.GetRField(h, lsf_vwx.REC, 'Painel')
            if t[:1] == 'P' and t[1:].isdigit():
                nums.append(int(t[1:]))
        vs.ForEachObject(ver, "(R IN ['%s'])" % lsf_vwx.REC)
    return max(nums)


def principal():
    W = paredes()
    if not W:
        vs.AlrtDialog('Selecione uma ou mais paredes na camada ativa.')
        return 0
    n = ultimo_painel()
    pecas = 0
    for i, w in enumerate(W, 1):
        pecas += len(lsf_vwx.gerar(w, painel='P%02d' % (n + i))[1])
    lsf_vwx.planilha()
    biblioteca.quantitativo()
    vs.ReDrawAll()
    return pecas


principal()
