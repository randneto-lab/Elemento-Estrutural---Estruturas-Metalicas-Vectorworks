@Marionette.NodeDefinition
class Params(metaclass = Marionette.OrderedClass):
	this = Marionette.Node( 'Telhas e calhas' )
	this.SetDescription( 'Quarto no do galpao: telhas de cobertura, laterais e oitoes, calhas, condutores, cumeeira e rufos. Ligar a entrada Dados na saida Dados do no Galpao.' )
	this.SetListAbsorb()
	a01_cob = Marionette.OIPControl( 'Telha de cobertura', Marionette.WidgetType.Bool, True)
	a02_lat = Marionette.OIPControl( 'Telha lateral', Marionette.WidgetType.Bool, True)
	a03_oit = Marionette.OIPControl( 'Fechamento dos oitoes', Marionette.WidgetType.Bool, True)
	a04_des = Marionette.OIPControl( 'Desenho da telha', Marionette.WidgetType.Popup, 1, ['Lisa (leve)', 'Trapezoidal'])
	a05_mcob = Marionette.OIPControl( 'Telha da cobertura: fabricante', Marionette.WidgetType.Popup, 1, ['Medidas digitadas', 'Kingspan Isoeste TP-40 - 0,43 mm - 4,13 kg/m2', 'Kingspan Isoeste TP-40 - 0,50 mm - 4,81 kg/m2', 'Kingspan Isoeste TP-40 - 0,65 mm - 6,25 kg/m2', 'Isoeste Metalica TP25 - 0,43 mm - 3,97 kg/m2', 'Isoeste Metalica TP25 - 0,50 mm - 4,62 kg/m2', 'Regional Telhas RT 25/1020 - 0,43 mm - 3,53 kg/m2', 'Regional Telhas RT 25/1020 - 0,65 mm - 5,74 kg/m2', 'Regional Telhas RT 40/1020 - 0,43 mm - 3,79 kg/m2', 'Regional Telhas RT 40/1020 - 0,50 mm - 4,41 kg/m2', 'Regional Telhas RT 40/1020 - 0,65 mm - 5,73 kg/m2', 'Gravia GR-25 - 0,43 mm - 4,01 kg/m2', 'Gravia GR-25 - 0,50 mm - 4,66 kg/m2', 'Gravia GR-25 - 0,65 mm - 6,06 kg/m2', 'Gravia GR-25 - 0,80 mm - 7,46 kg/m2', 'Sandre TR 25 - 0,43 mm - 4,13 kg/m2', 'Sandre TR 25 - 0,50 mm - 4,80 kg/m2', 'Sandre TR 25 - 0,65 mm - 6,24 kg/m2', 'Sandre TR 40 - 0,43 mm - 4,21 kg/m2', 'Sandre TR 40 - 0,50 mm - 4,90 kg/m2', 'Sandre TR 40 - 0,65 mm - 6,37 kg/m2', 'Sandre TR 40 - 0,80 mm - 7,84 kg/m2', 'Sandre OND 17 - 0,43 mm - 4,18 kg/m2', 'Sandre OND 17 - 0,50 mm - 4,86 kg/m2', 'Sandre OND 17 - 0,65 mm - 6,32 kg/m2', 'Sandre A 120 - 0,50 mm - 5,27 kg/m2', 'Sandre A 120 - 0,65 mm - 6,86 kg/m2', 'Sandre A 120 - 0,80 mm - 8,44 kg/m2', 'Sandre A 120 - 0,95 mm - 10,02 kg/m2', 'Sandre A 120 - 1,25 mm - 13,19 kg/m2'])
	a06_mlat = Marionette.OIPControl( 'Telha lateral e oitao: fabricante', Marionette.WidgetType.Popup, 0, ['Igual a cobertura', 'Kingspan Isoeste TP-40 - 0,43 mm - 4,13 kg/m2', 'Kingspan Isoeste TP-40 - 0,50 mm - 4,81 kg/m2', 'Kingspan Isoeste TP-40 - 0,65 mm - 6,25 kg/m2', 'Isoeste Metalica TP25 - 0,43 mm - 3,97 kg/m2', 'Isoeste Metalica TP25 - 0,50 mm - 4,62 kg/m2', 'Regional Telhas RT 25/1020 - 0,43 mm - 3,53 kg/m2', 'Regional Telhas RT 25/1020 - 0,65 mm - 5,74 kg/m2', 'Regional Telhas RT 40/1020 - 0,43 mm - 3,79 kg/m2', 'Regional Telhas RT 40/1020 - 0,50 mm - 4,41 kg/m2', 'Regional Telhas RT 40/1020 - 0,65 mm - 5,73 kg/m2', 'Gravia GR-25 - 0,43 mm - 4,01 kg/m2', 'Gravia GR-25 - 0,50 mm - 4,66 kg/m2', 'Gravia GR-25 - 0,65 mm - 6,06 kg/m2', 'Gravia GR-25 - 0,80 mm - 7,46 kg/m2', 'Sandre TR 25 - 0,43 mm - 4,13 kg/m2', 'Sandre TR 25 - 0,50 mm - 4,80 kg/m2', 'Sandre TR 25 - 0,65 mm - 6,24 kg/m2', 'Sandre TR 40 - 0,43 mm - 4,21 kg/m2', 'Sandre TR 40 - 0,50 mm - 4,90 kg/m2', 'Sandre TR 40 - 0,65 mm - 6,37 kg/m2', 'Sandre TR 40 - 0,80 mm - 7,84 kg/m2', 'Sandre OND 17 - 0,43 mm - 4,18 kg/m2', 'Sandre OND 17 - 0,50 mm - 4,86 kg/m2', 'Sandre OND 17 - 0,65 mm - 6,32 kg/m2', 'Sandre A 120 - 0,50 mm - 5,27 kg/m2', 'Sandre A 120 - 0,65 mm - 6,86 kg/m2', 'Sandre A 120 - 0,80 mm - 8,44 kg/m2', 'Sandre A 120 - 0,95 mm - 10,02 kg/m2', 'Sandre A 120 - 1,25 mm - 13,19 kg/m2'])
	a07_ht = Marionette.OIPControl( 'Medidas digitadas: altura da telha (mm)', Marionette.WidgetType.Real, 40)
	a08_util = Marionette.OIPControl( 'Medidas digitadas: largura util (mm)', Marionette.WidgetType.Real, 980)
	b11_cmax = Marionette.OIPControl( 'Comprimento maximo da telha (m)', Marionette.WidgetType.Real, 12)
	a09_kgm2 = Marionette.OIPControl( 'Medidas digitadas: peso (kg/m2)', Marionette.WidgetType.Real, 5)
	b12_beiral = Marionette.OIPControl( 'Beiral alem da parede (mm)', Marionette.WidgetType.Real, 100)
	b13_mureta = Marionette.OIPControl( 'Altura da mureta (m)', Marionette.WidgetType.Real, 0)
	b14_portl = Marionette.OIPControl( 'Portao na frente: largura (m), 0 = sem', Marionette.WidgetType.Real, 0)
	b15_porth = Marionette.OIPControl( 'Portao: altura (m)', Marionette.WidgetType.Real, 4)
	c01_calha = Marionette.OIPControl( 'Calhas', Marionette.WidgetType.Bool, True)
	c02_cw = Marionette.OIPControl( 'Calha de beiral: largura (mm)', Marionette.WidgetType.Real, 300)
	c03_ch = Marionette.OIPControl( 'Calha de beiral: altura (mm)', Marionette.WidgetType.Real, 200)
	c04_ciw = Marionette.OIPControl( 'Calha entre naves: largura (mm)', Marionette.WidgetType.Real, 500)
	c05_cih = Marionette.OIPControl( 'Calha entre naves: altura maxima (mm)', Marionette.WidgetType.Real, 200)
	c06_ct = Marionette.OIPControl( 'Calha: espessura da chapa (mm)', Marionette.WidgetType.Real, 0.65)
	d01_cond = Marionette.OIPControl( 'Condutores', Marionette.WidgetType.Bool, True)
	d02_cd = Marionette.OIPControl( 'Condutor: diametro (mm)', Marionette.WidgetType.Real, 150)
	d03_cn = Marionette.OIPControl( 'Condutor a cada quantos porticos', Marionette.WidgetType.Int, 2)
	d04_chuva = Marionette.OIPControl( 'Chuva de projeto (mm/h)', Marionette.WidgetType.Real, 150)
	d05_decl = Marionette.OIPControl( 'Calha: declividade (%)', Marionette.WidgetType.Real, 0.5)
	e01_arr = Marionette.OIPControl( 'Cumeeira e rufos', Marionette.WidgetType.Bool, True)
	f01_legenda = Marionette.OIPControl( 'Mostrar legenda', Marionette.WidgetType.Bool, True)
	entra = Marionette.PortIn([], 'Dados')
	obj = Marionette.PortOut('hObjs')
	this.SetLinksObjects()

def RunNode(self):
	"""Tesouras: secoes, geometria, esforcos e esbeltez. Python puro, sem Vectorworks.
	Unidades: mm, kN, kg. Este arquivo e copiado para dentro da Marionete por ferramentas/montar_marionetes.py."""
	import math, re

	ACO = 7.85e-6      # kg/mm3
	G = 9.81e-3        # kN por kg


	def props(polis):
		"""area, centroide, inercias centrais e raio de giracao minimo de poligonos somados; (contorno, sinal)"""
		A = Sx = Sy = Ixx = Iyy = Ixy = 0.
		for p, s in polis:
			a = sx = sy = xx = yy = xy = 0.
			for i in range(len(p)):
				(x0, y0), (x1, y1) = p[i-1], p[i]
				c = x0*y1-x1*y0
				a += c/2; sx += (y0+y1)*c/6; sy += (x0+x1)*c/6
				xx += (y0*y0+y0*y1+y1*y1)*c/12; yy += (x0*x0+x0*x1+x1*x1)*c/12
				xy += (x0*y1+2*x0*y0+2*x1*y1+x1*y0)*c/24
			g = s if a > 0 else -s
			A += g*a; Sx += g*sx; Sy += g*sy; Ixx += g*xx; Iyy += g*yy; Ixy += g*xy
		cx, cy = Sy/A, Sx/A
		Ix, Iy, Ip = Ixx-A*cy*cy, Iyy-A*cx*cx, Ixy-A*cx*cy
		Imin = (Ix+Iy)/2-math.sqrt(((Ix-Iy)/2)**2+Ip*Ip)
		return dict(A=A, cx=cx, cy=cy, Ix=Ix, Iy=Iy, rmin=math.sqrt(Imin/A))


	def ret(x0, y0, x1, y1):
		return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


	def girar(p, giro):
		c, z = {0: (1, 0), 90: (0, 1), -90: (0, -1), 180: (-1, 0)}[giro]
		return [(x*c-y*z, x*z+y*c) for x, y in p]


	def secao(texto, folga=8., biblioteca=None, giro=0):
		"""interpreta o nome do perfil. biblioteca(nome) devolve dict(d, bf, tw, tf, kgm, nome, fab, area) ou None.
		x = lateral, y = no plano da tesoura; origem no centroide. giro: 0, 90, -90 ou 180 graus, em cada peca antes de montar a dupla
		(U a 90 = aberto para cima no banzo inferior e para baixo no superior, ou seja, para dentro da tesoura)"""
		t = ' '.join(texto.split(' - ')[0].replace('X', 'x').split())
		b = biblioteca(t) if biblioteca else None
		if b:
			d, m, w, f = b['d'], b['bf'], b['tw'], b['tf']
			P = [([(-m/2, -d/2), (m/2, -d/2), (m/2, f-d/2), (w/2, f-d/2), (w/2, d/2-f), (m/2, d/2-f), (m/2, d/2), (-m/2, d/2), (-m/2, d/2-f), (-w/2, d/2-f), (-w/2, f-d/2), (-m/2, f-d/2)], 1)]
			P = [(girar(x, giro), z) for x, z in P]
			return _fecha(P, b['nome'], b['fab'], b['kgm'], 'Catalogo do fabricante', giro)
		r = re.match(r'^(2L|L|2UL|UL|2U|U|2Ue|Ue|TQ|TR|TC|BR)\s*([\d.,x ]+)$', t, re.I)
		if not r:
			raise ValueError('Perfil nao reconhecido: ' + texto)
		k = r.group(1).upper()
		try:
			v = [float(z.replace(',', '.')) for z in r.group(2).replace(' ', '').split('x')]
		except ValueError:
			raise ValueError('Medidas invalidas: ' + texto)
		dup = k[0] == '2'; q = k[1:] if dup else k; g = 0.; livre = 0.
		if min(v) <= 0:
			raise ValueError('Medidas invalidas: ' + texto)
		if q == 'L':
			if len(v) == 2: v = [v[0], v[0], v[1]]
			a, c, e = _tres(v, 3, texto); cond = e < min(a, c)
			base = [(g, 0), (g+c, 0), (g+c, e), (g+e, e), (g+e, a), (g, a)]      # a = aba no plano da tesoura
			furo = None
		elif q == 'U':
			a, c, e = _tres(v, 3, texto); cond = 2*e < a and e < c
			base = [(g, 0), (g+c, 0), (g+c, e), (g+e, e), (g+e, a-e), (g+c, a-e), (g+c, a), (g, a)]; furo = None
		elif q == 'UL':      # U laminado: abas com espessura media
			a, c, e, f = _tres(v, 4, texto); cond = 2*f < a and e < c
			base = [(g, 0), (g+c, 0), (g+c, f), (g+e, f), (g+e, a-f), (g+c, a-f), (g+c, a), (g, a)]; furo = None
		elif q == 'UE':
			a, c, l, e = _tres(v, 4, texto); cond = 2*l < a and 2*e < c and e < l
			base = [(g, 0), (g+c, 0), (g+c, l), (g+c-e, l), (g+c-e, e), (g+e, e), (g+e, a-e), (g+c-e, a-e), (g+c-e, a-l), (g+c, a-l), (g+c, a), (g, a)]; furo = None
		elif q in ('TQ', 'TR'):
			if len(v) == 2: v = [v[0], v[0], v[1]]
			a, c, e = _tres(v, 3, texto); cond = 2*e < min(a, c)
			base = ret(0, 0, c, a); furo = ret(e, e, c-e, a-e)
		else:
			if q == 'BR': v = v+[v[0]/2]      # barra redonda macica
			D, e = _tres(v, 2, texto); cond = 2*e < D or q == 'BR'
			cir = lambda R: [(R*math.cos(math.pi*i/18), R*math.sin(math.pi*i/18)) for i in range(36)]
			base = cir(D/2); furo = cir(D/2-e) if q != 'BR' else None; v = v[:1] if q == 'BR' else v
		if not cond:
			raise ValueError('Espessura incompativel: ' + texto)
		if q in ('U', 'UL', 'UE') and giro == 90 and not dup: livre = a-2*v[-1]      # espaco entre as abas, onde entram montantes e diagonais
		base = girar(base, giro); furo = girar(furo, giro) if furo else None
		if dup:      # encosta cada peca na chapa de ligacao
			d = folga/2-min(x for x, y in base); base = [(x+d, y) for x, y in base]; furo = [(x+d, y) for x, y in furo] if furo else None
		P = [(base, 1)]+([(furo, -1)] if furo else [])
		if dup:
			P.append(([(-x, y) for x, y in base], 1))
		nome = '%s %s' % (r.group(1).replace('l', 'L').replace('u', 'U').replace('t', 'T').replace('q', 'Q').replace('r', 'R').replace('c', 'C').replace('b', 'B').replace('E', 'e'), 'x'.join(('%g' % z).replace('.', ',') for z in v))
		return _fecha(P, nome, 'GENERICO', None, 'Calculado pela secao, aco 7,85', giro, livre)


	def catalogo(linhas):
		"""fabricante|perfil|secao ou medidas do W|kg/m -> {nome sem espacos: dados}"""
		C = {}
		for l in linhas.strip().split('\n'):
			fab, nome, sec, k = l.strip().split('|'); C[nome.upper().replace(' ', '').replace('X', 'x')] = (fab, nome, sec, float(k.replace(',', '.')))
		return C


	def do_catalogo(C, texto, duplo=False, folga=8., giro=0):
		"""secao de um perfil de fabricante, simples ou duplo; None se nao esta no catalogo"""
		n = texto.upper().split(' - ')[0].strip()
		for f in ('GERDAU', 'ARCELORMITTAL', 'ARCELOR'): n = n.replace(f, '')
		n = n.replace(' ', '').replace('X', 'x')
		if n[:1] == '2' and n[1:2] in 'LU': duplo, n = True, n[1:]
		c = C.get(n) or C.get(n+',0')
		if not c: return None
		fab, nome, sec, k = c
		if nome[0] in 'WH':      # W e HP: sempre simples
			d, b, w, f = [float(z.replace(',', '.')) for z in sec.split('x')]
			s = secao(nome, folga, lambda t: dict(d=d, bf=b, tw=w, tf=f, kgm=k, nome=nome, fab=fab), giro); s.update(tw=w, tf=f); return s
		s = secao(('2' if duplo else '')+sec, folga, None, giro)
		s.update(nome=('2' if duplo else '')+nome, fab=fab, kgm=k*(2 if duplo else 1), origem='Catalogo do fabricante')
		return s


	def _tres(v, n, texto):
		if len(v) != n:
			raise ValueError('Numero de medidas errado: ' + texto)
		return v


	def _fecha(P, nome, fab, kgm, origem, giro=0, livre=0.):
		q = props(P); P = [([(x-q['cx'], y-q['cy']) for x, y in p], s) for p, s in P]
		pts = [z for p, s in P for z in p]
		q.update(polis=P, nome=nome, fab=fab, kgm=kgm or q['A']*ACO*1000, origem=origem, giro=giro, livre=livre,
				 ymin=min(z[1] for z in pts), ymax=max(z[1] for z in pts), xmin=min(z[0] for z in pts), xmax=max(z[0] for z in pts))
		return q


	def espelhar(s):
		"""vira a secao de cabeca para baixo (abas para cima no banzo superior)"""
		r = dict(s); r['polis'] = [([(x, -y) for x, y in p], g) for p, g in s['polis']]; r['ymin'], r['ymax'] = -s['ymax'], -s['ymin']
		return r


	TIPOS = ('Pratt', 'Howe', 'Warren com montantes', 'W (Fink)', 'Asnas (pendural e escoras)')
	FORMATOS = ('Duas aguas', 'Meia agua', 'Shed', 'Banzos paralelos', 'Sem linha', 'Mansarda', 'Alpendre')


	def geometria(vao, incl, h0, n, tipo, formato='Duas aguas', cume=.85, incl_inf=.05, aba=2000., incl_aba=1.5, lant=0., alt_lant=1000.):
		"""nos e barras. incl em fracao; h0 = altura entre eixos no apoio (0 = termina em ponta); n = paineis por agua.
		cume: posicao da cumeeira do shed; incl_inf: banzo inferior da tesoura sem linha; aba, incl_aba: mansarda; lant: largura do lanternim"""
		if formato not in FORMATOS or tipo not in TIPOS: raise ValueError('Formato ou trelicamento desconhecido')
		if not 1 <= n <= 12: raise ValueError('Paineis por agua: use de 1 a 12')
		if not 1000 <= vao <= 60000: raise ValueError('Vao: use de 1 a 60 m')
		if formato == 'Banzos paralelos': incl = 0.
		elif not .02 <= incl <= 1.5: raise ValueError('Inclinacao: use de 2 a 150 %')
		if h0 < 0 or 0 < h0 < 100: raise ValueError('Altura no apoio: 0 (ponta) ou pelo menos 100 mm')
		if formato == 'Banzos paralelos' and not h0: raise ValueError('Banzos paralelos: informe a altura no apoio')
		V = float(vao); mono = formato in ('Meia agua', 'Alpendre'); c = V if mono else V/2
		if formato == 'Shed':
			if not .55 <= cume <= .95: raise ValueError('Cumeeira do shed: use de 55 a 95 %')
			c = V*cume
		if tipo == TIPOS[4] and (n != 2 or h0 or mono): raise ValueError('Asnas: use 2 paineis por agua, altura no apoio 0 e duas aguas')
		X = [c*i/n for i in range(n+1)]
		if not mono:
			m = max(1, int(round(n*(V-c)/c))); X += [c+(V-c)*i/m for i in range(1, m+1)]
		if formato == 'Mansarda':
			if n < 2: raise ValueError('Mansarda: use pelo menos 2 paineis por agua')
			if not (.05*V <= aba <= .4*V and incl < incl_aba <= 5): raise ValueError('Mansarda: aba de 5 a 40 % do vao e mais inclinada que o telhado')
			X = [0.]+[aba+(c-aba)*i/(n-1) for i in range(n)]; X += [V-x for x in reversed(X[:-1])]
		S = len(X)-1; hc = h0+incl*c
		def topo(x):
			if formato == 'Mansarda':
				y = min(x, V-x); return h0+incl_aba*min(y, aba)+incl*max(0., y-aba)
			return h0+incl*x if x <= c+1e-6 else hc-(hc-h0)*(x-c)/(V-c)
		def base(x): return incl_inf*min(x, V-x) if formato == 'Sem linha' else 0.
		if formato == 'Sem linha' and not 0 < incl_inf <= incl-(0 if h0 else .02): raise ValueError('Sem linha: banzo inferior menos inclinado que o telhado')
		T = [topo(x) for x in X]; nos = []; B = []; ci = X.index(c) if c in X else min(range(S+1), key=lambda i: abs(X[i]-c))
		def no(x, z): nos.append((x, z)); return len(nos)-1
		ponta = lambda i: i in (0, S) and T[i]-base(X[i]) < 1.
		# nos do banzo inferior
		if tipo == TIPOS[3]:
			if S < 2: raise ValueError('W (Fink): use mais paineis')
			xi = [0.]+[X[k]+(X[k+1]-X[k])*k/(S-1.) for k in range(1, S-1)]+[V]
		elif tipo == TIPOS[4]: xi = [0., c, V]
		else: xi = X
		inf = [no(x, base(x)) for x in xi]
		sup = [(inf[0] if i == 0 else inf[-1]) if ponta(i) else no(X[i], T[i]) for i in range(S+1)]
		B += [('Banzo inferior', inf[k], inf[k+1]) for k in range(len(inf)-1)]+[('Banzo superior', sup[k], sup[k+1]) for k in range(S)]
		if tipo == TIPOS[3]:
			if not ponta(0): B += [('Montante de apoio', inf[0], sup[0]), ('Diagonal', inf[0], sup[1])]
			if not ponta(S): B += [('Montante de apoio', inf[-1], sup[S]), ('Diagonal', inf[-1], sup[S-1])]
			for k in range(1, S-1): B += [('Diagonal', inf[k], sup[k]), ('Diagonal', inf[k], sup[k+1])]
		elif tipo == TIPOS[4]:
			B += [('Montante', inf[1], sup[2]), ('Diagonal', inf[1], sup[1]), ('Diagonal', inf[1], sup[3])]
		else:
			B += [('Montante de apoio' if k in (0, S) else 'Montante', inf[k], sup[k]) for k in range(S+1) if not ponta(k)]
			for k in range(S):
				if (k == 0 and ponta(0)) or (k == S-1 and ponta(S)): continue      # painel de ponta ja e um triangulo
				e = (X[k]+X[k+1])/2 < V/2
				if formato == 'Alpendre': e = False      # em balanco, o cortante inverte
				desce = {'Pratt': e, 'Howe': not e}.get(tipo, k % 2 == 0)      # do banzo superior (k) ao inferior (k+1)
				B.append(('Diagonal', sup[k], inf[k+1]) if desce else ('Diagonal', inf[k], sup[k+1]))
		tel = [(sup[k], sup[k+1]) for k in range(S)]; cad = [sup]; lan = None
		if lant:
			if mono or formato in ('Shed', 'Banzos paralelos'): raise ValueError('Lanternim: use com cumeeira central')
			q = min(range(1, ci+1), key=lambda q: abs(X[ci+q]-X[ci-q]-lant)); a, b = ci-q, ci+q
			if a <= 0: raise ValueError('Lanternim: use mais paineis por agua')
			zl = T[a]+alt_lant; w = X[b]-X[a]; ic = incl
			if zl < T[ci]+100: raise ValueError('Lanternim: altura de pelo menos %.2f m' % ((T[ci]-T[a]+100)/1000))
			p1, p2 = no(X[a], zl), no(X[b], zl); ap = no(c, zl+ic*w/2)
			B += [('Montante do lanternim', sup[a], p1), ('Montante do lanternim', sup[b], p2), ('Diagonal', sup[ci], p1), ('Diagonal', sup[ci], p2), ('Banzo superior', p1, ap), ('Banzo superior', ap, p2)]
			tel = [t for k, t in enumerate(tel) if not a <= k < b]+[(p1, ap), (ap, p2)]; cad.append([p1, ap, p2]); lan = w
		if len(B)+3 != 2*len(nos): raise ValueError('Combinacao de formato e trelicamento sem solucao; mude os paineis')
		A = [(inf[0], 0), (inf[0], 1), (inf[-1], 1)]
		if formato == 'Alpendre': A = [(inf[-1], 0), (inf[-1], 1), (sup[-1], 0)]      # engastada na parede: apoio embaixo, tirante em cima
		return dict(nos=nos, barras=B, sup=sup, inf=inf, X=X, H=T, N=S, vao=V, incl=incl, cume=c, tel=tel, cadeias=cad, apoios=A, formato=formato, lant=lan)


	def resolver(g, F):
		"""trelica isostatica. F = {no: (Fx, Fz)} kN. Devolve normais (+ tracao) e as 3 reacoes, na ordem de g['apoios']"""
		nos, B = g['nos'], g['barras']; J = len(nos); m = len(B)
		if m+3 != 2*J: raise ValueError('Trelica nao isostatica')
		M = [[0.]*(m+4) for _ in range(2*J)]      # equilibrio dos nos: soma das normais + reacoes = -F
		for c, (_, i, j) in enumerate(B):
			dx, dz = nos[j][0]-nos[i][0], nos[j][1]-nos[i][1]; L = math.hypot(dx, dz)
			for a, s in ((i, 1), (j, -1)): M[2*a][c] = s*dx/L; M[2*a+1][c] = s*dz/L
		for k, (a, d) in enumerate(g['apoios']): M[2*a+d][m+k] = 1.
		for a, (fx, fz) in F.items(): M[2*a][-1] -= fx; M[2*a+1][-1] -= fz
		n = 2*J
		for c in range(n):
			p = max(range(c, n), key=lambda r: abs(M[r][c]))
			if abs(M[p][c]) < 1e-9: raise ValueError('Trelica instavel; mude os paineis ou as alturas')
			M[c], M[p] = M[p], M[c]
			for r in range(c+1, n):
				f = M[r][c]/M[c][c]
				if f:
					for k in range(c, n+1): M[r][k] -= f*M[c][k]
		x = [0.]*n
		for r in range(n-1, -1, -1): x[r] = (M[r][n]-sum(M[r][k]*x[k] for k in range(r+1, n)))/M[r][r]
		return x[:m], x[m:]


	def cargas(g, q, esp, normal=False):
		"""q em kN/m2 nos nos do telhado. normal=False: vertical para baixo, por area em planta. True: succao, normal ao telhado, para fora"""
		F = {}; e = esp/1000.
		for i, j in g['tel']:
			a, b = g['nos'][i], g['nos'][j]; dx, dz = (b[0]-a[0])/1000., (b[1]-a[1])/1000.
			f = (-q*e*dz, q*e*dx) if normal else (0., -q*e*dx)
			for k in (i, j): u = F.get(k, (0., 0.)); F[k] = (u[0]+f[0]/2, u[1]+f[1]/2)
		return F


	def somar(*L):
		F = {}
		for D in L:
			for k, (a, b) in D.items(): u = F.get(k, (0., 0.)); F[k] = (u[0]+a, u[1]+b)
		return F


	GRUPOS = ('Banzo superior', 'Banzo inferior', 'Montante', 'Diagonal', 'Montante de apoio', 'Montante do lanternim')


	def tesoura(vao, incl, h0, n, tipo, perfis, esp, cp, sc, vento, **forma):
		"""perfis = secoes (banzo superior, banzo inferior, montantes, diagonais e, se diferentes dos montantes, apoio e lanternim).
		Peca: (funcao, inicio, fim, marca, comprimento); marca 1 = banzo, 2 = secao espelhada (abertura do U para o meio do vao). Devolve geometria, pecas e resumo por grupo"""
		g = geometria(vao, incl, h0, n, tipo, **forma); S = dict(zip(GRUPOS, list(perfis)+[perfis[2]]*(6-len(perfis)))); nos = g['nos']; pecas = []
		ss = S['Banzo superior'] = espelhar(S['Banzo superior']); si = S['Banzo inferior']; corda = {}
		def cadeia(L, fn, face):
			"uma peca por trecho reto; guarda a direcao do banzo em cada no"
			U = []
			for a, b in zip(L, L[1:]):
				d = math.hypot(nos[b][0]-nos[a][0], nos[b][1]-nos[a][1]); U.append(((nos[b][0]-nos[a][0])/d, (nos[b][1]-nos[a][1])/d))
			ini = 0
			for k in range(1, len(U)+1):
				if k == len(U) or abs(U[k][0]*U[ini][1]-U[k][1]*U[ini][0]) > 1e-6: pecas.append((fn, nos[L[ini]], nos[L[k]], 1)); ini = k
			for k, v in enumerate(L):
				u = [U[z] for z in (k-1, k) if 0 <= z < len(U)]; x, y = sum(z[0] for z in u), sum(z[1] for z in u); d = math.hypot(x, y)
				corda.setdefault(v, ((x/d, y/d), face))
		cadeia(g['inf'], 'Banzo inferior', (si['livre'], max(0., si['ymax'])))
		for L in g['cadeias']: cadeia(L, 'Banzo superior', (ss['livre'], max(0., -ss['ymin'])))
		for fn, i, j in g['barras']:
			if fn[:5] == 'Banzo': continue
			if nos[i][1] > nos[j][1]: i, j = j, i      # de baixo para cima
			a, b = nos[i], nos[j]; L = math.hypot(b[0]-a[0], b[1]-a[1]); u = ((b[0]-a[0])/L, (b[1]-a[1])/L); r = []
			for v in (i, j): d, (li, f) = corda[v]; f = 0. if S[fn]['xmax']-S[fn]['xmin'] <= li else f; r.append(f/max(abs(u[0]*d[1]-u[1]*d[0]), .2))      # ate a face do banzo, ou ate o eixo se cabe dentro do U deitado
			if sum(r) > .6*L: r = [z*.6*L/sum(r) for z in r]
			pecas.append((fn, (a[0]+u[0]*r[0], a[1]+u[1]*r[0]), (b[0]-u[0]*r[1], b[1]-u[1]*r[1]), 2 if len(fn) > 8 and a[0] < g['cume']-1 else 0))
		comp = lambda p: math.hypot(p[2][0]-p[1][0], p[2][1]-p[1][1])
		peso = sum(comp(p)*S[p[0]]['kgm']/1000 for p in pecas)
		pp = peso*G/(g['vao']/1000*esp/1000)                                              # peso proprio por m2 em planta
		N1, R1 = resolver(g, cargas(g, cp+pp+sc, esp))
		N2, R2 = resolver(g, somar(cargas(g, cp+pp, esp), cargas(g, vento, esp, True))) if vento else (N1, R1)
		R = {}
		for k in GRUPOS:
			I = [i for i, b in enumerate(g['barras']) if b[0] == k]
			if not I: continue
			T = [x for i in I for x in (N1[i], N2[i])]
			lam = [(math.hypot(nos[b[2]][0]-nos[b[1]][0], nos[b[2]][1]-nos[b[1]][1])/S[k]['rmin'], min(N1[i], N2[i]) < -.01) for i, b in ((i, g['barras'][i]) for i in I)]
			lc = max([l for l, x in lam if x] or [0.]); lt = max([l for l, x in lam if not x] or [0.])
			R[k] = dict(perfil=S[k]['nome'], kgm=S[k]['kgm'], n=len([p for p in pecas if p[0] == k]), comp=sum(comp(p) for p in pecas if p[0] == k),
						peso=sum(comp(p) for p in pecas if p[0] == k)*S[k]['kgm']/1000, tracao=max(0., max(T)), compressao=max(0., -min(T)), lc=lc, lt=lt, ok=lc <= 200 and lt <= 300)
		ang = [math.degrees(math.atan2(abs(nos[j][1]-nos[i][1]), abs(nos[j][0]-nos[i][0]))) for f, i, j in g['barras'] if f == 'Diagonal']
		return dict(g=g, S=S, pecas=[p+(comp(p),) for p in pecas], peso=peso, grupos=R, altura=max(z for x, z in nos)-min(z for x, z in nos), reacao=R1, reacao_vento=R2, ang=(min(ang), max(ang)) if ang else (0., 0.), N=(N1, N2))
	"""Galpao: viga de portico, tercas, correntes, maos-francesas, longarinas, contraventamentos e telhas. Python puro, usa tesoura_calc.
	Eixos: X = vao, Y = comprimento, Z = altura; mm. O pilar e a tesoura sao outros objetos, com o mesmo vao, inclinacao e espacamento."""
	VAOS_X = ('Sem', 'Vaos das pontas', 'Pontas e centro', 'Todos')


	def vet(a, b): return tuple(b[k]-a[k] for k in range(3))
	def cruz(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
	def unit(a):
		n = math.sqrt(sum(z*z for z in a)); return tuple(z/n for z in a)


	def angulos(u, v, w):
		"""(rx, ry, rz) em graus tais que Rz.Ry.Rx leva os eixos da secao a u, v, w"""
		D = math.degrees; ch = math.hypot(u[0], u[1])
		if ch < 1e-9: return (D(math.atan2(v[0], v[1])), 90., 0.) if u[2] < 0 else (D(math.atan2(-v[0], v[1])), -90., 0.)
		return D(math.atan2(v[2], w[2])), D(math.atan2(-u[2], ch)), D(math.atan2(u[1], u[0]))


	def vaos_com_x(modo, n):
		if modo == VAOS_X[0]: return []
		if modo == VAOS_X[3]: return list(range(n))
		return sorted(set([0, n-1]+([n//2] if modo == VAOS_X[2] else [])))


	def galpao(vao, incl, nv, esp, hp, h0, meio, meia_agua=False, viga=None, misula=0., terca=None, paineis=5, dmax=1500., apoio=60., correntes=1, corrente=None,
			   mao=None, mao_cada=2, xcob=None, xcob_modo=VAOS_X[1], xcob_pain=2, xver=None, xver_modo=VAOS_X[1], longa=None, dlonga=1500., telha=False, telha_lat=False, kgm2=5., cota=0., cume=None, X=None, eixo=None, incl_inf=0., hult=None, lados=(True, True)):
		"""viga, terca, corrente, mao, xcob, xver, longa = secoes (None = sem). hp = altura do pilar; h0 = altura da tesoura no apoio; meio = meia largura do pilar.
		Peca: dict(fn, a, u, v, w, L, sec ou pol, kg)"""
		if meia_agua and viga and hult and abs(hult-hp) > 1: incl = (hult-hp)/float(vao)      # portico de meia agua: a inclinacao vem das alturas dos pilares
		if not 2000 <= vao <= 60000 or not (0 if cume else .02) <= incl <= 1.: raise ValueError('Vao de 2 a 60 m e inclinacao de 2 a 100 %')
		if not 1 <= nv <= 60 or not 1000 <= esp <= 15000: raise ValueError('Comprimento: de 1 a 60 vaos de 1 a 15 m')
		if not 1000 <= hp <= 30000 or h0 < 0: raise ValueError('Altura do pilar: use de 1 a 30 m')
		V = float(vao); C = nv*float(esp); q = math.sqrt(1+incl*incl); P = []
		if abs((hult or hp)-hp) > 1 and not (meia_agua and viga): raise ValueError('Pilares com alturas diferentes: so com portico de meia agua')
		if viga: ref = hp-(viga['ymax']-viga['ymin'])/2*q; apoio = viga['ymax']; hb = lambda z: z+viga['ymin']*q      # eixo da viga no beiral
		else: ref = hp+h0
		ref += cota
		if eixo is not None and not viga: ref = eixo+h0      # eixo do banzo inferior recebido da tesoura
		pe = ref-h0; c = V if meia_agua else cume or V/2; incl2 = incl if meia_agua else incl*c/(V-c)      # segunda agua: mesma altura nos dois apoios
		aguas = [(0., 1, c, incl)]+([] if meia_agua else [(V, -1, V-c, incl2)])      # origem no beiral, sentido, projecao, inclinacao
		folgas = []; alt = lambda x: ref+(incl*x if x <= c else incl2*(V-x))
		def barra(fn, a, b, u, sec, esc=1.):
			w = vet(a, b); L = math.sqrt(sum(z*z for z in w)); w = unit(w); k = sum(u[i]*w[i] for i in range(3)); u = unit(tuple(u[i]-k*w[i] for i in range(3)))
			P.append(dict(fn=fn, a=a, u=u, v=cruz(w, u), w=w, L=L, sec=sec, kg=sec['kgm']*L/1000))
		def chapa(fn, pol, a, u, w, L, nome, kg): P.append(dict(fn=fn, a=a, u=u, v=cruz(w, u), w=w, L=L, pol=pol, nome=nome, kg=kg))
		Y = [j*float(esp) for j in range(nv+1)]
		for x0, sx, comp, incl in aguas:
			q = math.sqrt(1+incl*incl); co, se = 1/q, incl/q
			N = (-sx*se, 0., co); d = (sx*co, 0., se)      # normal e direcao de subida
			pt = lambda x, n=0., y=0.: (x0+sx*x+N[0]*n, y, ref+incl*x+N[2]*n)
			if viga:
				for y in Y:
					barra('Viga de portico', pt(meio, 0, y), pt(comp-(meio if meia_agua else 0.), 0, y), (0., 1., 0.), viga)
					if misula:
						if not 200 <= misula <= comp-meio: raise ValueError('Misula: de 200 mm ate a meia largura')
						hv = viga['ymax']-viga['ymin']; tw, tf, bf = viga.get('tw', 6.), viga.get('tf', 8.), viga['xmax']-viga['xmin']
						for xi, di in ([(meio, 1)]+([(comp-meio, -1)] if meia_agua else [])):
							e = lambda x: ref+incl*x-hv/2*q+cota*0; A = [(xi, e(xi)), (xi+di*misula, e(xi+di*misula)), (xi, e(xi)-hv)]
							ar = abs((A[1][0]-A[0][0])*(A[2][1]-A[0][1])-(A[2][0]-A[0][0])*(A[1][1]-A[0][1]))/2
							chapa('Misula', [(x0+sx*x, -z) for x, z in A], (0., y-tw/2, 0.), (1., 0., 0.), (0., 1., 0.), tw, 'CH %.0fx%.0fx%s (triangular)' % (misula, hv, ('%.1f' % tw).replace('.', ',')), ar*tw*ACO)
							m1, m2 = (x0+sx*A[2][0], y, A[2][1]), (x0+sx*A[1][0], y, A[1][1]); w = unit(vet(m1, m2)); L = math.sqrt(sum(z*z for z in vet(m1, m2)))
							chapa('Misula', ret(-bf/2, -tf/2, bf/2, tf/2), m1, (0., 1., 0.), w, L, 'CH %.0fx%s' % (bf, ('%.1f' % tf).replace('.', ',')), bf*tf*L*ACO)
			# linhas de terca, medidas na horizontal a partir do beiral
			if X and paineis: T = [x for x in X if x <= c+1] if sx > 0 else [V-x for x in reversed(X) if x >= c-1]
			elif paineis: T = [comp*k/paineis for k in range(paineis+1)]
			else: n = max(1, int(math.ceil((comp*q-200.)/dmax))); T = [comp*k/n for k in range(n+1)]
			T[-1] = comp-150.*co if not meia_agua else comp
			if not (lados[0] if sx > 0 else lados[1]): T[0] = 330.      # encontro de naves: abre espaco para a calha central
			folgas.append(max(b-a for a, b in zip(T, T[1:]))*q)
			if min(b-a for a, b in zip(T, T[1:])) < 150: raise ValueError('Tercas muito proximas; reduza os paineis')
			nt = terca['ymax']-terca['ymin'] if terca else 0.
			if terca:
				s = dict(terca); s['polis'] = [(girar(p, 180 if sx > 0 else 0), g) for p, g in terca['polis']]; y1 = -terca['ymax'] if sx > 0 else terca['ymin']
				for t in T:
					for j in range(nv): barra('Terca', pt(t, apoio-y1, Y[j]), pt(t, apoio-y1, Y[j+1]), cruz(N, (0., 1., 0.)), s)
				if corrente and correntes:
					for j in range(nv):
						for k in range(1, correntes+1):
							y = Y[j]+esp*k/(correntes+1.)
							for a, b in zip(T, T[1:]): barra('Corrente', pt(a, apoio+nt/2, y), pt(b, apoio+nt/2, y), (0., 1., 0.), corrente)
				if mao:
					for i, t in enumerate(T):
						if i % mao_cada or i == 0: continue
						z = pt(t); zb = hb(z[2]) if viga else pe+incl_inf*min(z[0], V-z[0]); zt = pt(t, apoio+nt/3)[2]; h = zt-zb; dy = min(h, esp/3.)
						for j, y in enumerate(Y):
							for sy in (1, -1):
								if 0 <= y+sy*dy <= C: barra('Mao-francesa', (z[0], y, zb), (pt(t, apoio+nt/3)[0], y+sy*dy, zt), (1., 0., 0.), mao)
			if xcob:
				lim = [comp*k/float(xcob_pain) for k in range(xcob_pain+1)]
				for j in vaos_com_x(xcob_modo, nv):
					for a, b in zip(lim, lim[1:]):
						for ya, yb, e in ((Y[j], Y[j+1], 0.), (Y[j+1], Y[j], xcob['ymax']-xcob['ymin'])):
							A, B = pt(a, e, ya), pt(b, e, yb); barra('Contraventamento da cobertura', A, B, cruz(unit(vet(A, B)), N), xcob)
			if telha:
				Ls = comp*q+200.; top = apoio+nt; m = pt((comp-200*co)/2, top)
				chapa('Telha da cobertura', ret(-Ls/2, 0., Ls/2, 30.), (m[0], -100., m[2]), d, (0., 1., 0.), C+200., 'Telha %s kg/m2' % ('%g' % kgm2).replace('.', ','), Ls*(C+200.)/1e6*kgm2)
				# a normal de d x Y aponta para baixo quando sx > 0: espelha a chapa
				if cruz((0., 1., 0.), d)[2] < 0: P[-1]['pol'] = ret(-Ls/2, -30., Ls/2, 0.)
		for x, n, sim in ((0., -1., lados[0]), (V, 1., lados[1])):      # paredes laterais
			if not sim: continue
			zt = alt(x); hw = (hult or hp) if x else hp
			if xver:
				for j in vaos_com_x(xver_modo, nv):
					for ya, yb, e in ((Y[j], Y[j+1], 0.), (Y[j+1], Y[j], (xver['xmax']-xver['xmin'])*1.)): barra('Contraventamento vertical', (x+e, ya, cota+200.), (x+e, yb, cota+hw-200.), (1., 0., 0.), xver)
			nl = 0.
			if longa:
				nl = longa['ymax']-longa['ymin']; m = max(1, int(math.ceil((zt-cota-300.)/dlonga))); Z = [cota+300.+(zt-cota-300.)*k/m for k in range(m+1)]
				for z in Z:
					for j in range(nv): barra('Longarina de fechamento', (x+n*(meio-longa['ymin']), Y[j], z), (x+n*(meio-longa['ymin']), Y[j+1], z), cruz((n, 0., 0.), (0., 1., 0.)), longa)
			if telha_lat:
				h = zt-cota; chapa('Telha de fechamento', ret(-h/2, 0., h/2, 30.), (x+n*(meio+nl), 0., cota+h/2), cruz((n, 0., 0.), (0., 1., 0.)), (0., 1., 0.), C, 'Telha %s kg/m2' % ('%g' % kgm2).replace('.', ','), h*C/1e6*kgm2)
		G = {}
		for p in P: a = G.setdefault(p['fn'], [0, 0., 0.]); a[0] += 1; a[1] += p['L']; a[2] += p['kg']
		return dict(pecas=P, grupos=G, peso=sum(p['kg'] for p in P), area=V*C/1e6, comprimento=C, ref=ref, folga=max(folgas), fech=dict(V=V, C=C, Y=Y, aguas=aguas, ref=ref, apoio=apoio, nt=terca['ymax']-terca['ymin'] if terca else 0., nl=longa['ymax']-longa['ymin'] if longa else 0., meio=float(meio), cota=float(cota), meia=bool(meia_agua)))
	"""Telhas de cobertura, laterais e oitoes, calhas, condutores, cumeeira e rufos. Python puro; recebe do no Galpao as aguas e as alturas.
	Eixos: X = vao, Y = comprimento, Z = altura; mm."""
	ESP_T = 30.      # espessura de desenho da telha lisa


	def onda(L, h, passo=250., t=3.):
		"""contorno de telha trapezoidal ao longo de L (x) com altura h (y)"""
		n = max(1, int(round(L/passo))); p = L/n; c = []
		for k in range(n): c += [(k*p, 0.), (k*p+.46*p, 0.), (k*p+.56*p, h), (k*p+.9*p, h)]
		c.append((L, 0.)); return c+[(x, y+t) for x, y in reversed(c)]


	def vazao_calha(w, h, decl, n=.011):
		"""L/min de calha retangular cheia (Manning-Strickler)"""
		S = w*h/1e6; P = (w+2*h)/1000.; return 60000.*S/n*(S/P)**(2/3.)*math.sqrt(decl)


	def fechamento(d, cobertura=True, lateral=True, oitao=True, trapezio=True, cob=('Telha', 40., 980., 250., 5.), par=('Telha', 40., 980., 250., 5.), beiral=100., cmax=12000., mureta=0., portao=(0., 0.), calha=True, wc=300., hc=200.,
				   calha_int=(500., 200.), chapa_t=.65, condutor=True, dcond=100., ncond=2, arremates=True, chuva=150., decl=.005):
		"""cob e par = (descricao, altura, largura util, passo da onda, kg/m2) da telha de cobertura e das paredes. d = dados do no Galpao. Peca: dict(fn, pol, a, u, v, w, L); itens: (elemento, descricao, quantidade, unidade, medida, peso)"""
		V, C, NV = d['V'], d['C'], d['naves']; hT, hP = (cob[1], par[1]) if trapezio else (ESP_T, ESP_T); util, kgm2 = cob[2], cob[4]; utp, kgp = par[2], par[4]; P = []; I = []; av = []
		top = d['apoio']+d['nt']; ow = d['meio']+d['nl']+(hP if lateral else 0.)+5; oe = ow+max(60., beiral); g0 = max(ow, oe-60.); yb = 80.+ESP_T
		def peca(fn, pol, a, u, w, L): P.append(dict(fn=fn, pol=pol, a=a, u=u, v=cruz(w, u), w=w, L=L))
		def item(*x): I.append(x)
		if min(wc, hc, calha_int[0], calha_int[1]) < 80 or not .3 <= chapa_t <= 5: raise ValueError('Calha: medidas a partir de 80 mm e chapa de 0,3 a 5 mm')
		if not 300 <= util <= 2000 or not 300 <= utp <= 2000 or not 1000 <= cmax <= 20000 or mureta < 0 or beiral < 0: raise ValueError('Telha: confira largura util, comprimento, mureta e beiral')
		zsob = lambda ag, x: d['ref']+top*math.sqrt(1+ag[3]**2)+ag[3]*x      # face de baixo da telha, x medido do beiral para dentro
		ext = lambda n, lado: (n == 0) if lado < 0 else (n == NV-1)
		for n in range(NV):
			X0 = n*V
			for ag in d['aguas']:
				x0, sx, comp, inc = ag; q = math.sqrt(1+inc*inc); co, se = 1/q, inc/q; e = ext(n, -sx); xi = -oe if e else calha_int[0]/2-50.      # interna: a telha pinga dentro da calha central
				xf = comp+(oe if d['meia'] and ext(n, 1) else 0.) if d['meia'] else comp-15.
				if cobertura:
					Lt = (xf-xi)*q; w = (sx*co, 0., se); lar = C+2*150.; pol = onda(lar, hT, cob[3]) if trapezio else ret(0., 0., lar, ESP_T)
					peca('Telha de cobertura', pol, (X0+x0+sx*xi, -150. if sx > 0 else C+150., zsob(ag, xi)), (0., float(sx), 0.), w, Lt)
					k = int(math.ceil(Lt/cmax)); lp = (Lt+200.*(k-1))/k; m = int(math.ceil(lar/util-1e-6)); item('Telha de cobertura', '%s, util %.0f mm x %.0f mm' % (cob[0], util, math.ceil(lp/10)*10), m*k, 'pc', Lt*lar/1e6, Lt*lar/1e6*kgm2)
				if calha and not (d['meia'] and sx < 0):
					if e:      # calha de beiral
						zt = zsob(ag, -oe)-10.; a = X0+x0-sx*(g0+wc); W, H, nome = wc, hc, 'Calha de beiral'; area = (comp+oe)*(1+inc/2)
						x1, x2 = sorted((X0+x0-sx*g0, a)); xc = X0+x0-sx*(g0+wc/2); yo = 0.
					elif sx > 0:      # calha central, uma por encontro de naves; apoia sobre os banzos
						im = max(z[3] for z in d['aguas'] if z[1] > 0 or not d['meia']); W = calha_int[0]; zb = d['ref']+d['apoio']*math.sqrt(1+im*im)+im*W/2+5; H = min(calha_int[1], max(80., zsob(ag, xi)-zb-10.)); zt = zb+H; nome = 'Calha central'
						ant = d['aguas'][-1]; area = (comp+(ant[2] if not d['meia'] else 0.))*(1+max(inc, ant[3])/2); x1, x2 = X0+x0-W/2, X0+x0+W/2; xc = X0+x0; yo = d['meio']+dcond
					else: continue
					t = 4.; U = [(x1, zt), (x1, zt-H), (x2, zt-H), (x2, zt), (x2-t, zt), (x2-t, zt-H+t), (x1+t, zt-H+t), (x1+t, zt)]
					peca('Calha', [(x, -z) for x, z in U], (0., -150., 0.), (1., 0., 0.), (0., 1., 0.), C+300.)
					dv = W+2*H+40.; item(nome, 'Chapa %s mm, %.0f x %.0f mm, desenvolvimento %.0f mm' % (('%g' % chapa_t).replace('.', ','), W, H, dv), round((C+300.)/1000., 2), 'm', dv*(C+300.)/1e6, dv*chapa_t*(C+300.)*ACO)
					if condutor:
						Y = d['Y']; J = list(range(0, len(Y), max(1, ncond))); J = J if J[-1] == len(Y)-1 else J+[len(Y)-1]
						maior = max([b-a for a, b in zip([Y[j] for j in J], [Y[j] for j in J][1:])] or [C]); Q = chuva*area/1000.*maior/2000./60.; cap = vazao_calha(W, H, decl)
						if Q > cap: av.append('%s: vazao %.0f acima da capacidade %.0f L/min' % (nome, Q, cap))
						z0 = d['cota']+150.; cir = [(dcond/2*math.cos(math.pi*k/10), dcond/2*math.sin(math.pi*k/10)) for k in range(20)]
						for j in J: y = Y[j]+(yo if j < len(Y)-1 else -yo); peca('Condutor', cir, (xc, y, z0), (1., 0., 0.), (0., 0., 1.), zt-H-z0)
						item('Condutor', 'D %.0f mm x %.0f mm' % (dcond, zt-H-z0), len(J), 'pc', len(J)*(zt-H-z0)/1000., 0.)
			if arremates:
				if not d['meia']:
					a1, a2 = d['aguas']; xr = X0+a1[2]; b = 300.; zc = zsob(a1, a1[2])+hT*1.05+5
					pol = [(xr-b, zc-a1[3]*b), (xr, zc), (xr+b, zc-a2[3]*b), (xr+b, zc-a2[3]*b+3), (xr, zc+3), (xr-b, zc-a1[3]*b+3)]
					peca('Cumeeira', [(x, -z) for x, z in pol], (0., -150., 0.), (1., 0., 0.), (0., 1., 0.), C+300.); item('Cumeeira', 'Aba de 300 mm', round((C+300.)/1000., 2), 'm', .6*(C+300.)/1000., .6*(C+300.)/1000.*kgm2)
				for ag in d['aguas']:      # rufo das bordas nos oitoes
					x0, sx, comp, inc = ag; q = math.sqrt(1+inc*inc); xi = -oe if ext(n, -sx) else calha_int[0]/2-50.; xf = comp+(oe if d['meia'] and ext(n, 1) else 0.); L = (xf-xi)*q; w = (sx/q, 0., inc/q)
					for y in (-155., C+152.): peca('Rufo', ret(0., -120., 3., hT+8) if sx > 0 else ret(-3., -120., 0., hT+8), (X0+x0+sx*xi, y, zsob(ag, xi)), (0., float(sx), 0.), w, L)
					item('Rufo de oitao', 'Desenvolvimento 300 mm', round(2*L/1000., 2), 'm', .6*L/1000., .6*L/1000.*kgm2)
			if oitao:
				zi = d['cota']+mureta; a = [(X0+(-ow if n == 0 else 0.), zi)]
				pts = []
				for ag in d['aguas']:
					x0, sx, comp, inc = ag; k = -ow if ext(n, -sx) else 0.; z = [(X0+x0+sx*k, zsob(ag, k)-5.), (X0+x0+sx*comp, zsob(ag, comp)-5.)]; pts += z if sx > 0 else z[::-1]
				if d['meia'] and ext(n, 1): x, inc = X0+V+ow, d['aguas'][0][3]; pts.append((x, zsob(d['aguas'][0], V+ow)-5.))
				pts = [p for i, p in enumerate(pts) if not i or abs(p[0]-pts[i-1][0]) > 1]; base = [(pts[-1][0], zi), (pts[0][0], zi)]
				for y, pt in ((-yb, portao), (C+80., (0., 0.))):
					B = base
					if pt[0] and pt[1]:
						xm = X0+V/2; zp = d['cota']+pt[1]
						if pt[0] > V-1000 or zp > min(z for x, z in pts)-100 or zp <= zi: raise ValueError('Portao: menor que o vao e abaixo do beiral')
						B = [base[0], (xm+pt[0]/2, zi), (xm+pt[0]/2, zp), (xm-pt[0]/2, zp), (xm-pt[0]/2, zi), base[1]]
					pol = pts+B; peca('Telha de oitao', [(x, -z) for x, z in pol], (0., y, 0.), (1., 0., 0.), (0., 1., 0.), ESP_T)
					ar = abs(sum(pol[i-1][0]*pol[i][1]-pol[i][0]*pol[i-1][1] for i in range(len(pol))))/2e6; item('Telha de oitao', '%s, cortada na inclinacao' % par[0], int(math.ceil((pts[-1][0]-pts[0][0])/utp)), 'pc', ar, ar*kgp)
		if lateral:
			for x, n, ag in ((0., -1., d['aguas'][0]), (NV*V, 1., d['aguas'][-1])):
				zt = zsob(ag, -(ow-hP))-15. if not (d['meia'] and n > 0) else zsob(ag, V+ow-hP)-15.
				z0 = d['cota']+mureta; h = zt-z0; lar = C+2*yb
				if h < 300: raise ValueError('Mureta alta demais para a telha lateral')
				peca('Telha lateral', onda(lar, hP, par[3]) if trapezio else ret(0., 0., lar, ESP_T), (x+n*(d['meio']+d['nl']+2.), C+yb if n > 0 else -yb, z0), (0., -n, 0.), (0., 0., 1.), h)
				item('Telha lateral', '%s, util %.0f mm x %.0f mm' % (par[0], utp, math.ceil(h/10)*10), int(math.ceil(lar/utp-1e-6)), 'pc', lar*h/1e6, lar*h/1e6*kgp)
		return dict(pecas=P, itens=I, avisos=sorted(set(av)), peso=sum(i[5] for i in I))
	NIL=vs.Handle(0)
	ok=lambda h: bool(h) and h!=NIL
	K=float(vs.GetUnits()[3])/25.4
	REC='Fechamento BR'
	br=lambda v,c=2: (('%.*f'%(c,v)).rstrip('0').rstrip('.') if c else '%.0f'%v).replace('.',',') or '0'
	CL={'Telha de cobertura':('Fechamento-Telha cobertura',(150,185,215)),'Telha lateral':('Fechamento-Telha lateral',(215,220,222)),'Telha de oitao':('Fechamento-Telha oitao',(215,220,222)),'Calha':('Fechamento-Calhas',(175,70,60)),'Condutor':('Fechamento-Condutores',(175,70,60)),'Cumeeira':('Fechamento-Arremates',(175,70,60)),'Rufo':('Fechamento-Arremates',(175,70,60)),'Legenda':('Fechamento-Legenda',(0,0,0))}
	ativa=vs.ActiveClass()
	for c_,rgb in CL.values():
		if not ok(vs.GetObject(c_)):
			vs.NameClass(c_); q_=tuple(x*257 for x in rgb); vs.SetClUseGraphic(c_,True); vs.SetClPenFore(c_,(0,0,0)); vs.SetClFillFore(c_,q_); vs.SetClFillBack(c_,q_); vs.SetClFPat(c_,0 if c_=='Fechamento-Legenda' else 2)
	vs.NameClass(ativa)
	saida=[]
	def porclasse(h):
		for f in(vs.SetFillColorByClass,vs.SetPenColorByClass,vs.SetFPatByClass,vs.SetLSByClass,vs.SetLWByClass):
			try: f(h)
			except Exception: pass
	def texto(s,alvo):
		vs.TextOrigin(0,0); vs.CreateText(s); h=vs.LNewObj(); vs.SetPlanarRefIDToGround(h); vs.SetClass(h,'Fechamento-Legenda'); vs.SetTextJust(h,1); vs.SetTextSize(h,0,len(s),6.)
		w=vs.GetTextWidth(h) if hasattr(vs,'GetTextWidth') else 0
		if w>0: vs.SetTextSize(h,0,len(s),max(3.,min(18.,6.*alvo*K/w)))
		saida.append(h); return h
	def flat(t):
		o=[]
		for x in (t if isinstance(t,(tuple,list)) else [t]): o+=flat(x) if isinstance(x,(tuple,list)) else [x]
		return o
	def recebe(porta):
		"dados do no anterior; None se nada estiver ligado"
		v=porta.value
		while isinstance(v,(list,tuple)): v=v[0] if v else None
		return dict(v) if isinstance(v,dict) else None
	pa=self.Params; v_=lambda p: float(getattr(pa,p).value); b_=lambda p: bool(getattr(pa,p).value); DE=recebe(pa.entra)
	TL=[l.split('|') for l in '''
Kingspan Isoeste|TP-40|980|40|245|0,43|4,13
Kingspan Isoeste|TP-40|980|40|245|0,50|4,81
Kingspan Isoeste|TP-40|980|40|245|0,65|6,25
Isoeste Metalica|TP25|1020|25|170|0,43|3,97
Isoeste Metalica|TP25|1020|25|170|0,50|4,62
Regional Telhas|RT 25/1020|1020|25|170|0,43|3,53
Regional Telhas|RT 25/1020|1020|25|170|0,65|5,74
Regional Telhas|RT 40/1020|1020|40|255|0,43|3,79
Regional Telhas|RT 40/1020|1020|40|255|0,50|4,41
Regional Telhas|RT 40/1020|1020|40|255|0,65|5,73
Gravia|GR-25|1030|25|172|0,43|4,01
Gravia|GR-25|1030|25|172|0,50|4,66
Gravia|GR-25|1030|25|172|0,65|6,06
Gravia|GR-25|1030|25|172|0,80|7,46
Sandre|TR 25|1000|25|167|0,43|4,13
Sandre|TR 25|1000|25|167|0,50|4,80
Sandre|TR 25|1000|25|167|0,65|6,24
Sandre|TR 40|980|40|245|0,43|4,21
Sandre|TR 40|980|40|245|0,50|4,90
Sandre|TR 40|980|40|245|0,65|6,37
Sandre|TR 40|980|40|245|0,80|7,84
Sandre|OND 17|985|17|76|0,43|4,18
Sandre|OND 17|985|17|76|0,50|4,86
Sandre|OND 17|985|17|76|0,65|6,32
Sandre|A 120|910|120|303|0,50|5,27
Sandre|A 120|910|120|303|0,65|6,86
Sandre|A 120|910|120|303|0,80|8,44
Sandre|A 120|910|120|303|0,95|10,02
Sandre|A 120|910|120|303|1,25|13,19
'''.strip().split('\n')]
	n1=lambda x: float(x.replace(',','.'))
	def telha(op,base):
		"(descricao, altura, largura util, passo, kg/m2)"
		k=int(op.value)
		if k==0 or k>len(TL): return base
		t=TL[k-1]; return ('%s %s, %s mm'%(t[0],t[1],t[5]),n1(t[3]),n1(t[2]),n1(t[4]),n1(t[6]))
	try:
		if not DE: raise ValueError('ligue a entrada Dados na saida Dados do no Galpao')
		if DE.get('erro') or not DE.get('fech'): raise ValueError(DE.get('erro') or 'ligue no no Galpao, nao na Tesoura')
		if not 50<=v_('d02_cd')<=400 or int(pa.d03_cn.value)<1 or not 0<v_('d04_chuva')<=500 or not 0<v_('d05_decl')<=5 or v_('a07_ht')<10: raise ValueError('Confira condutor, chuva, declividade e altura da telha')
		TC=telha(pa.a05_mcob,('Telha',v_('a07_ht'),v_('a08_util'),250.,v_('a09_kgm2'))); TA=telha(pa.a06_mlat,TC)
		R=fechamento(DE['fech'],b_('a01_cob'),b_('a02_lat'),b_('a03_oit'),int(pa.a04_des.value)==1,TC,TA,v_('b12_beiral'),v_('b11_cmax')*1000,v_('b13_mureta')*1000,(v_('b14_portl')*1000,v_('b15_porth')*1000),b_('c01_calha'),v_('c02_cw'),v_('c03_ch'),(v_('c04_ciw'),v_('c05_cih')),v_('c06_ct'),b_('d01_cond'),v_('d02_cd'),int(pa.d03_cn.value),b_('e01_arr'),v_('d04_chuva'),v_('d05_decl')/100)
	except ValueError as e:
		texto('TELHAS E CALHAS: '+str(e),8000); pa.obj.value=saida; return
	def campos(rec,L):
		r=vs.GetObject(rec); ja=[vs.GetFldName(r,i) for i in range(1,vs.NumFields(r)+1)] if ok(r) else []
		for c,t in L:
			if c not in ja: vs.NewField(rec,c,'' if t==4 else '0',t,0)
	campos(REC,[('Elemento',4),('Descricao',4),('Quantidade',3),('Unidade',4),('Medida',3),('Peso kg',3)])
	def poli(p):
		vs.ClosePoly(); vs.BeginPoly()
		for x,y in p: vs.AddPoint((x*K,y*K))
		vs.EndPoly(); return vs.LNewObj()
	def solido(pol,z0,z1):
		vs.BeginXtrd(z0*K,z1*K); h=poli(pol[0])
		for f in pol[1:]:
			q=poli(f); vs.AddHole(h,q); vs.DelObject(q)
		vs.EndXtrd(); return vs.LNewObj()
	def posicionar(h,p):
		"leva o solido criado na origem para a posicao da peca"
		u,v,w,a=p['u'],p['v'],p['w'],p['a']; c=flat(vs.Get3DCntr(h)); al=[a[j]*K+u[j]*c[0]+v[j]*c[1]+w[j]*c[2] for j in range(3)]; r=angulos(u,v,w)
		vs.SetRot3D(h,r[0],r[1],r[2],c[0],c[1],c[2]); c=flat(vs.Get3DCntr(h)); vs.Move3DObj(h,al[0]-c[0],al[1]-c[1],al[2]-c[2])
	for p in R['pecas']:
		h=solido([p['pol']],0,p['L']); posicionar(h,p); vs.SetClass(h,CL[p['fn']][0]); porclasse(h); saida.append(h)
	# quantitativo: um ponto por item, para a planilha somar
	for el,de,q,un,md,kg in R['itens']:
		vs.Locus((0,0)); h=vs.LNewObj(); vs.SetPlanarRefIDToGround(h); vs.SetClass(h,'Fechamento-Arremates'); vs.SetRecord(h,REC)
		for c,t in(('Elemento',el),('Descricao',de.replace('.',',')),('Quantidade',br(q)),('Unidade',un),('Medida',br(md)),('Peso kg',br(kg))): vs.SetRField(h,REC,c,t)
		saida.append(h)
	d=DE['fech']
	if pa.f01_legenda.value:
		T={}
		for el,de,q,un,md,kg in R['itens']: k='telhas' if 'Telha' in el else 'calhas' if 'Calha' in el else 'x'; T[k]=T.get(k,0.)+(q if k=='calhas' else md)
		s='TELHAS E CALHAS  %s m2 de telha  %s m de calha  %s kg'%(br(T.get('telhas',0.),0),br(T.get('calhas',0.),1),br(R['peso'],0))
		if R['avisos']: s+='\r'+'; '.join(R['avisos'])
		h=texto(s,d['V']*.7); vs.HMove(h,d['V']*.1*K,-4000*K)
	pa.obj.value=saida
