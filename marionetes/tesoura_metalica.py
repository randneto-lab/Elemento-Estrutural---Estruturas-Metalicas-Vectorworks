@Marionette.NodeDefinition
class Params(metaclass = Marionette.OrderedClass):
	this = Marionette.Node( 'Tesoura metalica' )
	this.SetDescription( 'Tesoura de duas aguas. Perfil: nome da biblioteca (W 150x13,0) ou medidas em mm: L 50x5, 2L 50x5, U 100x50x3, Ue 100x50x17x3, 2U, TQ 50x50x3, TC 48,3x3. Esforcos de trelica com cargas caracteristicas; nao substitui o dimensionamento.' )
	this.SetListAbsorb()
	tipo = Marionette.OIPControl( 'Tipo', Marionette.WidgetType.Popup, 0, ['Pratt', 'Howe', 'Warren com montantes'])
	vao = Marionette.OIPControl( 'Vao (m)', Marionette.WidgetType.Real, 12)
	incl = Marionette.OIPControl( 'Inclinacao (%)', Marionette.WidgetType.Real, 15)
	h0 = Marionette.OIPControl( 'Altura no apoio (mm), 0 = triangular', Marionette.WidgetType.Real, 800)
	n = Marionette.OIPControl( 'Paineis por agua', Marionette.WidgetType.Int, 5)
	pbs = Marionette.OIPControl( 'Perfil banzo superior', Marionette.WidgetType.Text, '2L 50x5')
	pbi = Marionette.OIPControl( 'Perfil banzo inferior', Marionette.WidgetType.Text, '2L 50x5')
	pmo = Marionette.OIPControl( 'Perfil montantes', Marionette.WidgetType.Text, '2L 40x4')
	pdi = Marionette.OIPControl( 'Perfil diagonais', Marionette.WidgetType.Text, '2L 40x4')
	folga = Marionette.OIPControl( 'Chapa de ligacao, perfil duplo (mm)', Marionette.WidgetType.Real, 8)
	qtd = Marionette.OIPControl( 'Quantidade de tesouras', Marionette.WidgetType.Int, 1)
	esp = Marionette.OIPControl( 'Espacamento entre tesouras (m)', Marionette.WidgetType.Real, 6)
	cota = Marionette.OIPControl( 'Altura do banzo inferior (m)', Marionette.WidgetType.Real, 0)
	cp = Marionette.OIPControl( 'Carga permanente, sem a tesoura (kN/m2)', Marionette.WidgetType.Real, 0.2)
	sc = Marionette.OIPControl( 'Sobrecarga (kN/m2)', Marionette.WidgetType.Real, 0.25)
	vento = Marionette.OIPControl( 'Succao do vento (kN/m2)', Marionette.WidgetType.Real, 0)
	legenda = Marionette.OIPControl( 'Mostrar legenda', Marionette.WidgetType.Bool, True)
	obj = Marionette.PortOut('hObjs')
	this.SetLinksObjects()

def RunNode(self):
	"""Tesoura de duas aguas: secoes, geometria, esforcos e esbeltez. Python puro, sem Vectorworks.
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


	def secao(texto, folga=8., biblioteca=None):
		"""interpreta o nome do perfil. biblioteca(nome) devolve dict(d, bf, tw, tf, kgm, nome, fab, area) ou None.
		x = lateral, y = no plano da tesoura; origem no centroide"""
		t = ' '.join(texto.replace('X', 'x').split())
		b = biblioteca(t) if biblioteca else None
		if b:
			d, m, w, f = b['d'], b['bf'], b['tw'], b['tf']
			P = [([(-m/2, -d/2), (m/2, -d/2), (m/2, f-d/2), (w/2, f-d/2), (w/2, d/2-f), (m/2, d/2-f), (m/2, d/2), (-m/2, d/2), (-m/2, d/2-f), (-w/2, d/2-f), (-w/2, f-d/2), (-m/2, f-d/2)], 1)]
			return _fecha(P, b['nome'], b['fab'], b['kgm'], 'Catalogo do fabricante')
		r = re.match(r'^(2L|L|2U|U|2Ue|Ue|TQ|TR|TC)\s*([\d.,x ]+)$', t, re.I)
		if not r:
			raise ValueError('Perfil nao reconhecido: ' + texto)
		k = r.group(1).upper()
		try:
			v = [float(z.replace(',', '.')) for z in r.group(2).replace(' ', '').split('x')]
		except ValueError:
			raise ValueError('Medidas invalidas: ' + texto)
		dup = k[0] == '2'; q = k[1:] if dup else k; g = folga/2 if dup else 0.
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
		elif q == 'UE':
			a, c, l, e = _tres(v, 4, texto); cond = 2*l < a and 2*e < c and e < l
			base = [(g, 0), (g+c, 0), (g+c, l), (g+c-e, l), (g+c-e, e), (g+e, e), (g+e, a-e), (g+c-e, a-e), (g+c-e, a-l), (g+c, a-l), (g+c, a), (g, a)]; furo = None
		elif q in ('TQ', 'TR'):
			if len(v) == 2: v = [v[0], v[0], v[1]]
			a, c, e = _tres(v, 3, texto); cond = 2*e < min(a, c)
			base = ret(0, 0, c, a); furo = ret(e, e, c-e, a-e)
		else:
			D, e = _tres(v, 2, texto); cond = 2*e < D
			cir = lambda R: [(R*math.cos(math.pi*i/18), R*math.sin(math.pi*i/18)) for i in range(36)]
			base = cir(D/2); furo = cir(D/2-e)
		if not cond:
			raise ValueError('Espessura incompativel: ' + texto)
		P = [(base, 1)]+([(furo, -1)] if furo else [])
		if dup:
			P.append(([(-x, y) for x, y in base], 1))
		nome = '%s %s' % (r.group(1).replace('l', 'L').replace('u', 'U').replace('t', 'T').replace('q', 'Q').replace('r', 'R').replace('c', 'C').replace('E', 'e'), 'x'.join(('%g' % z).replace('.', ',') for z in v))
		return _fecha(P, nome, 'GENERICO', None, 'Calculado pela secao, aco 7,85')


	def _tres(v, n, texto):
		if len(v) != n:
			raise ValueError('Numero de medidas errado: ' + texto)
		return v


	def _fecha(P, nome, fab, kgm, origem):
		q = props(P); P = [([(x-q['cx'], y-q['cy']) for x, y in p], s) for p, s in P]
		pts = [z for p, s in P for z in p]
		q.update(polis=P, nome=nome, fab=fab, kgm=kgm or q['A']*ACO*1000, origem=origem,
				 ymin=min(z[1] for z in pts), ymax=max(z[1] for z in pts), xmin=min(z[0] for z in pts), xmax=max(z[0] for z in pts))
		return q


	def espelhar(s):
		"""vira a secao de cabeca para baixo (abas para cima no banzo superior)"""
		r = dict(s); r['polis'] = [([(x, -y) for x, y in p], g) for p, g in s['polis']]; r['ymin'], r['ymax'] = -s['ymax'], -s['ymin']
		return r


	TIPOS = ('Pratt', 'Howe', 'Warren com montantes')


	def geometria(vao, incl, h0, n, tipo):
		"""nos e barras; incl em fracao; h0 = altura entre eixos no apoio (0 = triangular); n = paineis por agua"""
		if not 2 <= n <= 12: raise ValueError('Paineis por agua: use de 2 a 12')
		if not 2000 <= vao <= 60000: raise ValueError('Vao: use de 2 a 60 m')
		if not .02 <= incl <= 1.5: raise ValueError('Inclinacao: use de 2 a 150 %')
		if h0 < 0 or 0 < h0 < 100: raise ValueError('Altura no apoio: 0 (triangular) ou pelo menos 100 mm')
		N = 2*n; dx = float(vao)/N; tri = h0 == 0
		X = [i*dx for i in range(N+1)]; H = [h0+incl*min(x, vao-x) for x in X]
		nos = [(x, 0.) for x in X]; sup = {}
		for i in range(N+1):
			if tri and i in (0, N): sup[i] = i
			else: sup[i] = len(nos); nos.append((X[i], H[i]))
		B = [('Banzo inferior', i, i+1) for i in range(N)]+[('Banzo superior', sup[i], sup[i+1]) for i in range(N)]
		B += [('Montante', i, sup[i]) for i in range(N+1) if sup[i] != i]
		for i in range(N):
			e = i < n      # agua esquerda
			desce = {'Pratt': e, 'Howe': not e}.get(tipo, i % 2 == 0)      # desce = do banzo superior (i) ao inferior (i+1)
			a, b = (sup[i], i+1) if desce else (i, sup[i+1])
			if tri and i in (0, N-1): continue      # painel de ponta ja e um triangulo
			B.append(('Diagonal', a, b))
		return dict(nos=nos, barras=B, sup=[sup[i] for i in range(N+1)], X=X, H=H, dx=dx, N=N, vao=float(vao), incl=incl, tri=tri)


	def resolver(g, F):
		"""trelica isostatica: apoio fixo a esquerda e movel a direita. F = {no: (Fx, Fz)} kN. Devolve normais (+ tracao) e reacoes"""
		nos, B = g['nos'], g['barras']; J = len(nos); m = len(B)
		if m+3 != 2*J: raise ValueError('Trelica nao isostatica')
		M = [[0.]*(m+4) for _ in range(2*J)]      # equilibrio dos nos: soma das normais + reacoes = -F
		for c, (_, i, j) in enumerate(B):
			dx, dz = nos[j][0]-nos[i][0], nos[j][1]-nos[i][1]; L = math.hypot(dx, dz)
			for a, s in ((i, 1), (j, -1)): M[2*a][c] = s*dx/L; M[2*a+1][c] = s*dz/L
		M[0][m] = 1.; M[1][m+1] = 1.; M[2*g['N']+1][m+2] = 1.
		for a, (fx, fz) in F.items(): M[2*a][-1] -= fx; M[2*a+1][-1] -= fz
		n = 2*J
		for c in range(n):
			p = max(range(c, n), key=lambda r: abs(M[r][c]))
			if abs(M[p][c]) < 1e-9: raise ValueError('Trelica instavel')
			M[c], M[p] = M[p], M[c]
			for r in range(c+1, n):
				f = M[r][c]/M[c][c]
				if f:
					for k in range(c, n+1): M[r][k] -= f*M[c][k]
		x = [0.]*n
		for r in range(n-1, -1, -1): x[r] = (M[r][n]-sum(M[r][k]*x[k] for k in range(r+1, n)))/M[r][r]
		return x[:m], x[m:]


	def cargas(g, q, esp, normal=False):
		"""q em kN/m2 nos nos do banzo superior. normal=False: vertical para baixo, por area em planta. True: succao, normal ao telhado, para fora"""
		F = {}; s = g['sup']; e = esp/1000.
		for i in range(g['N']):
			a, b = g['nos'][s[i]], g['nos'][s[i+1]]; dx, dz = (b[0]-a[0])/1000., (b[1]-a[1])/1000.
			f = (-q*e*dz, q*e*dx) if normal else (0., -q*e*dx)
			for k in (s[i], s[i+1]): u = F.get(k, (0., 0.)); F[k] = (u[0]+f[0]/2, u[1]+f[1]/2)
		return F


	def somar(*L):
		F = {}
		for D in L:
			for k, (a, b) in D.items(): u = F.get(k, (0., 0.)); F[k] = (u[0]+a, u[1]+b)
		return F


	GRUPOS = ('Banzo superior', 'Banzo inferior', 'Montante', 'Diagonal')


	def tesoura(vao, incl, h0, n, tipo, perfis, esp, cp, sc, vento):
		"""perfis = secoes (banzo superior, banzo inferior, montantes, diagonais). Devolve geometria, pecas e resumo por grupo"""
		g = geometria(vao, incl, h0, n, tipo); S = dict(zip(GRUPOS, perfis)); nos = g['nos']; pecas = []
		ss = S['Banzo superior'] = espelhar(S['Banzo superior']); si = S['Banzo inferior']
		c = math.sqrt(1+incl*incl); half = g['vao']/2
		pecas.append(('Banzo inferior', (0., 0.), (g['vao'], 0.), 1))
		ap = nos[g['sup'][0]]; cu = nos[g['sup'][n]]; fi = nos[g['sup'][-1]]
		pecas += [('Banzo superior', ap, cu, 1), ('Banzo superior', cu, fi, 1)]
		for fn, i, j in g['barras']:
			if fn[:5] == 'Banzo': continue
			a, b = nos[i], nos[j]
			if a[1] > b[1]: a, b = b, a      # de baixo para cima
			L = math.hypot(b[0]-a[0], b[1]-a[1]); u = ((b[0]-a[0])/L, (b[1]-a[1])/L)
			ra = max(0., si['ymax'])/max(u[1], .2)                                       # ate a face do banzo inferior
			sg = 1. if b[0] < half-1e-6 else -1. if b[0] > half+1e-6 else 0.
			nv = (-incl*sg/c, 1/c)                                                        # normal do banzo superior
			rb = max(0., -ss['ymin'])/max(abs(u[0]*nv[0]+u[1]*nv[1]), .2)
			if ra+rb > .6*L: ra, rb = ra*.6*L/(ra+rb), rb*.6*L/(ra+rb)
			pecas.append((fn, (a[0]+u[0]*ra, a[1]+u[1]*ra), (b[0]-u[0]*rb, b[1]-u[1]*rb), 0))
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
		return dict(g=g, S=S, pecas=[p+(comp(p),) for p in pecas], peso=peso, grupos=R, altura=max(g['H']), reacao=R1, reacao_vento=R2, ang=(min(ang), max(ang)) if ang else (0., 0.), N=(N1, N2))
	NIL=vs.Handle(0)
	ok=lambda h: bool(h) and h!=NIL
	K=float(vs.GetUnits()[3])/25.4
	REC,RT='Perfil estrutural BR','Tesoura metalica BR'
	br=lambda v,c=2: (('%.*f'%(c,v)).rstrip('0').rstrip('.') if c else '%.0f'%v).replace('.',',') or '0'
	num=lambda s: float(str(s).replace('.','').replace(',','.') if ',' in str(s) else str(s) or 0)
	CL={'Banzo superior':('Tesoura-Banzos',(120,135,150)),'Banzo inferior':('Tesoura-Banzos',(120,135,150)),'Montante':('Tesoura-Montantes',(165,175,185)),'Diagonal':('Tesoura-Diagonais',(200,150,85)),'Legenda':('Tesoura-Legenda',(0,0,0))}
	ativa=vs.ActiveClass()
	for c_,rgb in CL.values():
		if not ok(vs.GetObject(c_)):
			vs.NameClass(c_); q_=tuple(x*257 for x in rgb); vs.SetClUseGraphic(c_,True); vs.SetClPenFore(c_,(0,0,0)); vs.SetClFillFore(c_,q_); vs.SetClFillBack(c_,q_); vs.SetClFPat(c_,0 if c_=='Tesoura-Legenda' else 2)
	vs.NameClass(ativa)
	saida=[]
	def porclasse(h):
		for f in(vs.SetFillColorByClass,vs.SetPenColorByClass,vs.SetFPatByClass,vs.SetLSByClass,vs.SetLWByClass):
			try: f(h)
			except Exception: pass
	def texto(s,alvo):
		vs.TextOrigin(0,0); vs.CreateText(s); h=vs.LNewObj(); vs.SetPlanarRef(h,0); vs.SetClass(h,'Tesoura-Legenda'); vs.SetTextJust(h,1); vs.SetTextSize(h,0,len(s),6.)
		w=vs.GetTextWidth(h) if hasattr(vs,'GetTextWidth') else 0
		if w>0: vs.SetTextSize(h,0,len(s),max(3.,min(24.,6.*alvo*K/w)))
		saida.append(h); return h
	def flat(t):
		o=[]
		for x in (t if isinstance(t,(tuple,list)) else [t]): o+=flat(x) if isinstance(x,(tuple,list)) else [x]
		return o
	def lib(nome):
		"perfil W da biblioteca do desenho, pelo registro do simbolo"
		if nome[:2].upper() not in('W ','HP') and not nome.upper().startswith('GERDAU'): return None
		alvo=nome.upper().replace('GERDAU','').split(' - ')[0].replace(' ','').replace('X','x'); achou=[]
		def ver(h):
			while ok(h):
				t=vs.GetTypeN(h)
				if t==92: ver(vs.FInFolder(h))
				elif t==16 and vs.GetRField(h,REC,'Fabricante')=='GERDAU':
					p=vs.GetRField(h,REC,'Perfil')
					if p.upper().replace(' ','').replace('X','x') in(alvo,alvo+',0'): achou.append(h); return
				if achou: return
				h=vs.NextObj(h)
		if ok(vs.GetObject(REC)): ver(vs.FSymDef())
		if not achou: raise ValueError('Perfil fora da biblioteca do desenho: '+nome)
		f=lambda c: num(vs.GetRField(achou[0],REC,c))
		return dict(d=f('Altura mm'),bf=f('Largura mm'),tw=f('Alma mm'),tf=f('Mesa mm'),kgm=f('kg/m'),nome=vs.GetRField(achou[0],REC,'Perfil'),fab='GERDAU')
	pa=self.Params; v_=lambda p: float(getattr(pa,p).value)
	try:
		VAO,ESP,Q=v_('vao')*1000,v_('esp')*1000,int(pa.qtd.value)
		if not 1<=Q<=100: raise ValueError('Quantidade de tesouras: use de 1 a 100')
		if not 500<=ESP<=20000: raise ValueError('Espacamento: use de 0,5 a 20 m')
		if min(v_('cp'),v_('sc'),v_('vento'),v_('folga'))<0: raise ValueError('Cargas e chapa de ligacao: use valores positivos')
		R=tesoura(VAO,v_('incl')/100,v_('h0'),int(pa.n.value),TIPOS[int(pa.tipo.value)],[secao(str(getattr(pa,p).value),v_('folga'),lib) for p in('pbs','pbi','pmo','pdi')],ESP,v_('cp'),v_('sc'),v_('vento'))
	except ValueError as e:
		texto('TESOURA: '+str(e),6000); pa.obj.value=saida; return
	Z0=v_('cota')*1000
	# ---- registro das pecas (o mesmo da biblioteca de perfis)
	CP_=[('Fabricante',4),('Familia',4),('Perfil',4),('kg/m',3),('Altura mm',3),('Largura mm',3),('Alma mm',3),('Mesa mm',3),('Area cm2',3),('Aco',4),('Origem do peso',4),('Fonte',4),('Painel',4),('Funcao',4),('Comprimento mm',1),('Peso kg',3)]
	def campos(rec,L):
		r=vs.GetObject(rec); ja=[vs.GetFldName(r,i) for i in range(1,vs.NumFields(r)+1)] if ok(r) else []
		for c,t in L:
			if c not in ja: vs.NewField(rec,c,'' if t==4 else '0',t,0)
	campos(REC,CP_)
	def solido(pol,L):
		vs.BeginXtrd(0,L*K); vs.ClosePoly(); vs.BeginPoly()
		for x,y in pol[0]: vs.AddPoint((x*K,y*K))
		vs.EndPoly(); h=vs.LNewObj()
		for f in pol[1:]:
			vs.ClosePoly(); vs.BeginPoly()
			for x,y in f: vs.AddPoint((x*K,y*K))
			vs.EndPoly(); q=vs.LNewObj(); vs.AddHole(h,q); vs.DelObject(q)
		vs.EndXtrd(); return vs.LNewObj()
	def local(x,o,dx,dz):
		"secao: x -> Y do desenho, y -> plano da tesoura; eixo (dx,0,dz)"
		c=flat(vs.Get3DCntr(x)); cx,cy,cz=c[0],c[1],c[2]; u,v,w=(0.,1.,0.),(-dz,0.,dx),(dx,0.,dz)
		al=[o[j]*K+u[j]*cx+v[j]*cy+w[j]*cz for j in range(3)]
		D=math.degrees; rx=D(math.atan2(v[2],w[2])); vs.SetRot3D(x,rx,0.,90.,cx,cy,cz)
		c=flat(vs.Get3DCntr(x)); vs.Move3DObj(x,al[0]-c[0],al[1]-c[1],al[2]-c[2])
	etiq='T %s m'%br(VAO/1000)
	for k in range(Q):
		for fn,a,b,_,L in R['pecas']:
			s=R['S'][fn]; dx,dz=(b[0]-a[0])/L,(b[1]-a[1])/L; ext=[p for p,g_ in s['polis'] if g_>0]; furo=[p for p,g_ in s['polis'] if g_<0]
			for i,p in enumerate(ext):      # perfil duplo: dois solidos, cada um com o seu peso
				h=solido([p]+furo,L); local(h,(a[0],k*ESP,a[1]+Z0),dx,dz); vs.SetClass(h,CL[fn][0]); porclasse(h); vs.SetRecord(h,REC)
				m=len(ext)
				for c,t in(('Fabricante',s['fab']),('Familia','Tesoura'),('Perfil',s['nome'][1:] if m==2 else s['nome']),('kg/m',br(s['kgm']/m)),('Altura mm',br(s['ymax']-s['ymin'],1)),('Largura mm',br((s['xmax']-s['xmin']-(v_('folga') if m==2 else 0))/m,1)),('Area cm2',br(s['A']/100/m,3)),('Aco','A definir no projeto'),('Origem do peso',s['origem']),('Fonte','Biblioteca do desenho' if s['fab']=='GERDAU' else 'Medidas informadas'),('Painel',etiq),('Funcao',fn),('Comprimento mm','%d'%round(L)),('Peso kg',br(s['kgm']/m*L/1000,3))): vs.SetRField(h,REC,c,t)
				saida.append(h)
	# ---- planta: em Top/Plan o objeto mostra so o que e 2D; faixa do banzo superior e posicao dos nos
	bs=R['S']['Banzo superior']; m0,m1=bs['xmin'],bs['xmax']
	for k in range(Q):
		vs.BeginGroup(); vs.ClosePoly(); vs.BeginPoly()
		for x,y in((0,m0),(VAO,m0),(VAO,m1),(0,m1)): vs.AddPoint((x*K,(y+k*ESP)*K))
		vs.EndPoly(); L2=[vs.LNewObj()]
		for x in R['g']['X'][1:-1]:
			e=30. if abs(x-VAO/2)<1 else 0.      # cumeeira com traco maior
			vs.MoveTo((x*K,(m0-e+k*ESP)*K)); vs.LineTo((x*K,(m1+e+k*ESP)*K)); L2.append(vs.LNewObj())
		for h in L2: vs.SetPlanarRef(h,0); vs.SetClass(h,'Tesoura-Banzos'); porclasse(h)
		vs.EndGroup(); h=vs.LNewObj(); vs.SetPlanarRef(h,0); vs.SetClass(h,'Tesoura-Banzos'); saida.append(h)
	GR=R['grupos']; area=VAO*ESP/1e6; av=[]
	for k in GRUPOS:
		if k in GR and not GR[k]['ok']: av.append('%s: esbeltez %.0f'%(k,max(GR[k]['lc'],GR[k]['lt'])))
	if R['ang'][0]<30 or R['ang'][1]>60: av.append('Diagonais de %.0f a %.0f graus; usual 30 a 60'%R['ang'])
	F_=[('Tipo',4,TIPOS[int(pa.tipo.value)]),('Vao m',3,VAO/1000),('Inclinacao %',3,v_('incl')),('Altura no apoio mm',3,v_('h0')),('Altura na cumeeira mm',3,R['altura']),('Paineis por agua',1,int(pa.n.value)),('Quantidade',1,Q),('Espacamento m',3,ESP/1000),('Peso por tesoura kg',3,R['peso']),('Peso total kg',3,R['peso']*Q),('Peso kg/m2',3,R['peso']/area)]
	for k in GRUPOS:
		if k in GR: F_+=[(k,4,GR[k]['perfil']),(k+' kg/m',3,GR[k]['kgm']),(k+' compressao kN',3,GR[k]['compressao']),(k+' tracao kN',3,GR[k]['tracao']),(k+' esbeltez',3,max(GR[k]['lc'],GR[k]['lt']))]
	F_+=[('Reacao por apoio kN',3,R['reacao'][1]),('Reacao com vento kN',3,min(R['reacao_vento'][1:]) if v_('vento') else 0.),('Aviso',4,'; '.join(av) or 'Sem aviso de esbeltez ou angulo'),('Observacao',4,'Cargas caracteristicas, trelica de nos rotulados. Falta o dimensionamento (NBR 8800 ou NBR 14762) pelo responsavel tecnico')]
	campos(RT,[(a,t) for a,t,_ in F_])
	po=NIL      # a Marionete que contem as pecas
	vs.Locus((0,0)); lt=vs.LNewObj(); q=vs.GetParent(lt)
	for _ in range(8):
		if not ok(q): break
		if vs.GetTypeN(q)==86: po=q; break
		q=vs.GetParent(q)
	vs.DelObject(lt)
	if ok(po):
		if not [1 for i in range(1,vs.NumRecords(po)+1) if vs.GetName(vs.GetRecord(po,i))==RT]: vs.SetRecord(po,RT)
		for a,t,v in F_: vs.SetRField(po,RT,a,str(v) if t!=3 else br(v))
		try:
			PS='Tesoura_Metalica_BR'; pn=lambda a: a.replace('kg/m2','kg_m2').replace('kg/m','kg_m').replace('%','pct').replace(' ','_')
			if not vs.IFC_IsPsetDefined(PS):
				vs.IFC_DefPsetBegin(PS)
				for a,t,v in F_: vs.IFC_DefPsetAddMember(PS,pn(a),{4:'IfcText',3:'IfcReal',1:'IfcInteger'}[t])
				vs.IFC_DefPsetEnd(PS)
			if vs.IFC_GetIFCEntity2(po)[2]!='IfcElementAssembly': vs.IFC_SetIFCEntity(po,'IfcElementAssembly'); vs.IFC_AttachPset(po,PS)
			vs.IFC_SetEntityProp(po,'Name','Tesoura %s %s m'%(F_[0][2],br(VAO/1000))); vs.IFC_SetEntityProp(po,'ObjectType','TRUSS')
			for a,t,v in F_: vs.IFC_SetPsetProp(po,PS,pn(a),str(v))
		except Exception: pass      # sem o modulo IFC, o registro continua valendo
	if pa.legenda.value:
		s='TESOURA %s  %s m  i=%s%%  %s kg'%(F_[0][2].upper(),br(VAO/1000),br(v_('incl')),br(R['peso'],0))
		if Q>1: s+='  x %d = %s kg'%(Q,br(R['peso']*Q,0))
		if av: s+='\r'+'; '.join(av)
		h=texto(s,VAO*.7); vs.HMove(h,VAO*.1*K,-350*K)
	pa.obj.value=saida
