# -*- coding: utf-8 -*-
"""Coloca os perfis nacionais na janela Select Steel Shape (Wide Flange, serie AISC (Metric)).

Le a tabela original do Vectorworks no proprio computador, acrescenta os perfis no topo e grava
a copia na pasta do usuario. A pasta do programa nao e alterada. Reinicie o Vectorworks depois."""
import csv, os, shutil

AQUI = os.path.dirname(os.path.abspath(__file__))
NOME = 'StructShape_WFlange-Metric.txt'
num = lambda s: float(s.replace(',', '.'))


def linhas_gerdau(arquivo):
    """nome com kg/m; altura, mesa, alma, espessura da mesa, raio e mesa, em mm"""
    saida = []
    with open(arquivo, encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter=';'):
            raio = (num(r['h_mm']) - num(r['d_linha_mm'])) / 2
            m = [num(r[c]) for c in ('d_mm', 'bf_mm', 'tw_mm', 'tf_mm')] + [raio, num(r['bf_mm'])]
            saida.append('\t'.join(['GERDAU %s - %s kg/m' % (r['perfil'], r['kg_m'])] + ['%.1f' % v for v in m]))
    return saida


def instalar(ano='2027', programa=None, usuario=None, dados=None):
    programa = programa or os.path.join(os.environ.get('ProgramFiles', r'C:\Program Files'), 'Vectorworks ' + ano)
    usuario = usuario or os.path.join(os.environ['APPDATA'], 'Nemetschek', 'Vectorworks', ano)
    dados = dados or os.path.join(AQUI, os.pardir, 'dados', 'gerdau_w_hp.csv')
    with open(os.path.join(programa, 'Plug-Ins', 'Common', 'Data', NOME), encoding='latin-1', newline='') as f:
        original = f.read().replace('\r\n', '\n').split('\n')
    novas = linhas_gerdau(dados)
    pasta = os.path.join(usuario, 'Plug-ins', 'Common', 'Data')
    os.makedirs(pasta, exist_ok=True)
    destino = os.path.join(pasta, NOME)
    if os.path.exists(destino):
        shutil.copy2(destino, destino + '.bak')
    with open(destino, 'w', encoding='latin-1', newline='') as f:
        f.write('\r\n'.join(original[:1] + novas + original[1:]))
    return destino, len(novas)


if __name__ == '__main__':
    d, n = instalar()
    print('%d perfis gravados em %s. Reinicie o Vectorworks.' % (n, d))
