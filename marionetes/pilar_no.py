@Marionette.NodeDefinition
class Params(metaclass = Marionette.OrderedClass):
	this = Marionette.Node( 'Base, fundacao e pilares' )
	this.SetDescription( 'Primeiro no do galpao: define vao, espacamento, quantidade e altura, e passa essas medidas pela porta Dados. Pilares, placas, chumbadores e fundacao. O campo Outro perfil, se preenchido, vale no lugar da lista. Quantitativo e esbeltez; nao substitui o dimensionamento.' )
	this.SetListAbsorb()
	a01_tipo = Marionette.OIPControl( 'Tipo de pilar', Marionette.WidgetType.Popup, 1, ['Perfil simples ou duplo', 'Trelicado (dois banzos)', 'Trelicado em caixa (quatro cantoneiras)'])
	a02_altura = Marionette.OIPControl( 'Altura do pilar (m)', Marionette.WidgetType.Real, 6)
	a03_cota = Marionette.OIPControl( 'Cota da base (m)', Marionette.WidgetType.Real, 0)
	a04_perfil = Marionette.OIPControl( 'Perfil do pilar ou dos banzos', Marionette.WidgetType.Popup, #PADRAO_PILAR#, #LISTA_PILAR#)
	a05_duplo = Marionette.OIPControl( 'Duplo (perfil U ou L)', Marionette.WidgetType.Bool, False)
	a06_giro = Marionette.OIPControl( 'Giro do perfil (graus)', Marionette.WidgetType.Popup, 1, ['0', '90', '-90', '180'])
	a07_outro = Marionette.OIPControl( 'Outro perfil do pilar', Marionette.WidgetType.Text, '')
	a08_folga = Marionette.OIPControl( 'Perfil duplo: afastamento (mm)', Marionette.WidgetType.Real, 8)
	b01_largura = Marionette.OIPControl( 'Trelicado: largura no plano da tesoura (mm)', Marionette.WidgetType.Real, 400)
	b02_largura2 = Marionette.OIPControl( 'Caixa: largura no sentido longitudinal (mm)', Marionette.WidgetType.Real, 400)
	b03_passo = Marionette.OIPControl( 'Trelicado: passo (mm)', Marionette.WidgetType.Real, 500)
	b04_trelica = Marionette.OIPControl( 'Trelicado: desenho', Marionette.WidgetType.Popup, 0, ['Travessas e diagonais alternadas', 'Travessas e diagonais paralelas', 'Zigue-zague'])
	b05_tperfil = Marionette.OIPControl( 'Trelicado: perfil da trelica', Marionette.WidgetType.Popup, #PADRAO_ALMA#, #LISTA_ALMA#)
	b06_toutro = Marionette.OIPControl( 'Trelicado: outro perfil da trelica', Marionette.WidgetType.Text, '')
	c01_base = Marionette.OIPControl( 'Placa de base: espessura (mm), 0 = sem', Marionette.WidgetType.Real, 19)
	c02_sobra = Marionette.OIPControl( 'Placa de base: sobra em volta (mm)', Marionette.WidgetType.Real, 80)
	c03_topo = Marionette.OIPControl( 'Placa de topo: espessura (mm), 0 = sem', Marionette.WidgetType.Real, 12.5)
	c04_nchumb = Marionette.OIPControl( 'Chumbadores por pilar', Marionette.WidgetType.Popup, 1, ['Sem', '4', '6', '8'])
	c05_dchumb = Marionette.OIPControl( 'Chumbador: diametro (mm)', Marionette.WidgetType.Popup, 1, ['16', '19', '22', '25', '32', '38'])
	c06_lchumb = Marionette.OIPControl( 'Chumbador: comprimento enterrado (mm)', Marionette.WidgetType.Real, 500)
	d01_filas = Marionette.OIPControl( 'Filas de pilares (no vao)', Marionette.WidgetType.Int, 2)
	d02_vao = Marionette.OIPControl( 'Distancia entre filas (m)', Marionette.WidgetType.Real, 12)
	d03_porticos = Marionette.OIPControl( 'Porticos (no comprimento)', Marionette.WidgetType.Int, 5)
	d04_espac = Marionette.OIPControl( 'Distancia entre porticos (m)', Marionette.WidgetType.Real, 6)
	d05_hult = Marionette.OIPControl( 'Altura dos pilares da ultima fila (m), 0 = igual', Marionette.WidgetType.Real, 0)
	e01_k = Marionette.OIPControl( 'Coeficiente de flambagem K no plano', Marionette.WidgetType.Real, 2)
	e02_lf = Marionette.OIPControl( 'Altura entre contencoes fora do plano (m), 0 = toda', Marionette.WidgetType.Real, 0)
	g01_fund = Marionette.OIPControl( 'Fundacao', Marionette.WidgetType.Popup, 1, ['Sem', 'Bloco ou sapata', 'Bloco sobre estacas'])
	g02_bx = Marionette.OIPControl( 'Bloco: medida no vao (mm)', Marionette.WidgetType.Real, 1200)
	g03_by = Marionette.OIPControl( 'Bloco: medida no comprimento (mm)', Marionette.WidgetType.Real, 1000)
	g04_bh = Marionette.OIPControl( 'Bloco: altura (mm)', Marionette.WidgetType.Real, 500)
	g05_arr = Marionette.OIPControl( 'Arranque: altura (mm)', Marionette.WidgetType.Real, 400)
	g06_graute = Marionette.OIPControl( 'Graute sob a placa (mm)', Marionette.WidgetType.Real, 30)
	g07_magro = Marionette.OIPControl( 'Concreto magro (mm)', Marionette.WidgetType.Real, 50)
	g08_ne = Marionette.OIPControl( 'Estacas por bloco', Marionette.WidgetType.Popup, 1, ['1', '2', '4'])
	g09_de = Marionette.OIPControl( 'Estaca: diametro (mm)', Marionette.WidgetType.Real, 300)
	g10_le = Marionette.OIPControl( 'Estaca: comprimento (m)', Marionette.WidgetType.Real, 8)
	g11_vbh = Marionette.OIPControl( 'Viga baldrame: altura (mm), 0 = sem', Marionette.WidgetType.Real, 400)
	g12_vbl = Marionette.OIPControl( 'Viga baldrame: largura (mm)', Marionette.WidgetType.Real, 200)
	f01_legenda = Marionette.OIPControl( 'Mostrar legenda', Marionette.WidgetType.Bool, True)
	obj = Marionette.PortOut('hObjs')
	dados = Marionette.PortOut('Dados')
	this.SetLinksObjects()

def RunNode(self):
	#CALCULO#
	#CALCULO_PILAR#
	NIL=vs.Handle(0)
	ok=lambda h: bool(h) and h!=NIL
	K=float(vs.GetUnits()[3])/25.4
	REC,RT='Perfil estrutural BR','Pilar metalico BR'
	br=lambda v,c=2: (('%.*f'%(c,v)).rstrip('0').rstrip('.') if c else '%.0f'%v).replace('.',',') or '0'
	CL={'Pilar':('Pilar-Perfis',(120,135,150)),'Banzo do pilar':('Pilar-Perfis',(120,135,150)),'Trelica do pilar':('Pilar-Trelica',(200,150,85)),'Placa de base':('Pilar-Placas',(150,160,170)),'Placa de topo':('Pilar-Placas',(150,160,170)),'Chumbador':('Pilar-Chumbadores',(90,90,90)),'Concreto':('Fundacao-Concreto',(200,200,195)),'Concreto magro':('Fundacao-Concreto magro',(225,222,210)),'Estaca':('Fundacao-Estacas',(180,175,165)),'Legenda':('Pilar-Legenda',(0,0,0))}
	ativa=vs.ActiveClass()
	for c_,rgb in CL.values():
		if not ok(vs.GetObject(c_)):
			vs.NameClass(c_); q_=tuple(x*257 for x in rgb); vs.SetClUseGraphic(c_,True); vs.SetClPenFore(c_,(0,0,0)); vs.SetClFillFore(c_,q_); vs.SetClFillBack(c_,q_); vs.SetClFPat(c_,0 if c_=='Pilar-Legenda' else 2)
	vs.NameClass(ativa)
	saida=[]
	def porclasse(h):
		for f in(vs.SetFillColorByClass,vs.SetPenColorByClass,vs.SetFPatByClass,vs.SetLSByClass,vs.SetLWByClass):
			try: f(h)
			except Exception: pass
	def texto(s,alvo):
		vs.TextOrigin(0,0); vs.CreateText(s); h=vs.LNewObj(); vs.SetPlanarRef(h,0); vs.SetClass(h,'Pilar-Legenda'); vs.SetTextJust(h,1); vs.SetTextSize(h,0,len(s),6.)
		w=vs.GetTextWidth(h) if hasattr(vs,'GetTextWidth') else 0
		if w>0: vs.SetTextSize(h,0,len(s),max(3.,min(18.,6.*alvo*K/w)))
		saida.append(h); return h
	def flat(t):
		o=[]
		for x in (t if isinstance(t,(tuple,list)) else [t]): o+=flat(x) if isinstance(x,(tuple,list)) else [x]
		return o
	CAT=catalogo('''
#CATALOGO#
''')
	L_PILAR=#LISTA_PILAR#
	L_ALMA=#LISTA_ALMA#
	pa=self.Params; v_=lambda p: float(getattr(pa,p).value); FG=v_('a08_folga')
	def escolha(outro,op,lista,dup,gi):
		tx=str(outro.value or '').strip()
		if not tx: i=int(op.value); tx=lista[i if 0<=i<len(lista) else 0]
		s=do_catalogo(CAT,tx,dup,FG,gi)
		if s: return s
		if dup and tx[0]!='2' and tx[:1].upper() in('L','U'): tx='2'+tx
		return secao(tx,FG,None,gi)
	try:
		TP=TIPOS_P[int(pa.a01_tipo.value)]; tre=TP!=TIPOS_P[0]; FI,PO=int(pa.d01_filas.value),int(pa.d03_porticos.value)
		if not(1<=FI<=20 and 1<=PO<=60): raise ValueError('Malha: ate 20 filas e 60 porticos')
		if (FI>1 and not 1<=v_('d02_vao')<=60) or (PO>1 and not 1<=v_('d04_espac')<=30): raise ValueError('Malha: confira as distancias entre filas e porticos')
		if min(v_('c01_base'),v_('c03_topo'),v_('e02_lf'),FG)<0 or v_('c02_sobra')<30 or not .5<=v_('e01_k')<=3: raise ValueError('Confira placas (sobra minima 30 mm), K (0,5 a 3) e afastamento')
		S1=escolha(pa.a07_outro,pa.a04_perfil,L_PILAR,bool(pa.a05_duplo.value) and TP!=TIPOS_P[2],(0,90,-90,180)[int(pa.a06_giro.value)] if TP!=TIPOS_P[2] else 0)
		S2=escolha(pa.b06_toutro,pa.b05_tperfil,L_ALMA,False,0) if tre else None
		HT=v_('a02_altura')*1000
		HF=v_('d05_hult')*1000 or HT
		RF=[pilar(TP,HT+(HF-HT)*(i/float(FI-1) if FI>1 else 0),S1,S2,v_('b01_largura'),v_('b02_largura2'),v_('b03_passo'),TRELICA_P[int(pa.b04_trelica.value)],v_('c01_base'),v_('c03_topo'),v_('c02_sobra'),v_('e01_k'),v_('e02_lf')*1000) for i in range(FI)]; R=RF[0]
		FV,FE=fundacao(FUND[int(pa.g01_fund.value)],R['caixa'],v_('c02_sobra'),v_('g02_bx'),v_('g03_by'),v_('g04_bh'),v_('g05_arr'),v_('g06_graute'),v_('g07_magro'),(1,2,4)[int(pa.g08_ne.value)],v_('g09_de'),v_('g10_le')*1000)
	except ValueError as e:
		texto('PILAR: '+str(e),4000); pa.obj.value=saida; pa.dados.value={'erro':'corrija o no Base e pilares'}; return
	Z0=v_('a03_cota')*1000; NP=FI*PO
	CP_=[('Fabricante',4),('Familia',4),('Perfil',4),('kg/m',3),('Altura mm',3),('Largura mm',3),('Alma mm',3),('Mesa mm',3),('Area cm2',3),('Aco',4),('Origem do peso',4),('Fonte',4),('Painel',4),('Funcao',4),('Comprimento mm',1),('Peso kg',3)]
	def campos(rec,L):
		r=vs.GetObject(rec); ja=[vs.GetFldName(r,i) for i in range(1,vs.NumFields(r)+1)] if ok(r) else []
		for c,t in L:
			if c not in ja: vs.NewField(rec,c,'' if t==4 else '0',t,0)
	campos(REC,CP_)
	def poli(p):
		vs.ClosePoly(); vs.BeginPoly()
		for x,y in p: vs.AddPoint((x*K,y*K))
		vs.EndPoly(); return vs.LNewObj()
	def solido(pol,z0,z1):
		vs.BeginXtrd(z0*K,z1*K); h=poli(pol[0])
		for f in pol[1:]:
			q=poli(f); vs.AddHole(h,q); vs.DelObject(q)
		vs.EndXtrd(); return vs.LNewObj()
	def inclinada(x,a,w,u):
		"secao: x -> u, y -> w x u, extrusao -> w"
		v=(w[1]*u[2]-w[2]*u[1],w[2]*u[0]-w[0]*u[2],w[0]*u[1]-w[1]*u[0]); c=flat(vs.Get3DCntr(x)); al=[a[j]*K+u[j]*c[0]+v[j]*c[1]+w[j]*c[2] for j in range(3)]
		D=math.degrees; ch=math.hypot(u[0],u[1]); rx=D(math.atan2(v[2],w[2])); ry=D(math.atan2(-u[2],ch)); rz=D(math.atan2(u[1],u[0])); cc=(c[0],c[1],c[2])
		vs.SetRot3D(x,rx,ry,rz,*cc); c=flat(vs.Get3DCntr(x)); vs.Move3DObj(x,al[0]-c[0],al[1]-c[1],al[2]-c[2])
	etiq='C %s m'%br(HT/1000)
	def dados(h,fn,D):
		vs.SetClass(h,CL[fn][0]); porclasse(h); vs.SetRecord(h,REC)
		for c,t in dict({'Familia':'Pilar','Painel':etiq,'Funcao':fn,'Aco':'A definir no projeto'},**D).items(): vs.SetRField(h,REC,c,t)
		saida.append(h)
	FT={'GERDAU':'Catalogo Perfis Estruturais Gerdau','ARCELORMITTAL':'Catalogos Barras e Perfis e Perfil UDC ArcelorMittal'}
	def linear(h,fn,s,L,m):
		md=[s['ymax']-s['ymin'],(s['xmax']-s['xmin']-(FG if m==2 else 0))/m]
		if s['giro'] in(90,-90): md.reverse()
		dados(h,fn,{'Fabricante':s['fab'],'Perfil':s['nome'][1:] if m==2 else s['nome'],'kg/m':br(s['kgm']/m),'Altura mm':br(md[0],1),'Largura mm':br(md[1],1),'Area cm2':br(s['A']/100/m,3),'Origem do peso':s['origem'],'Fonte':FT.get(s['fab'],'Medidas informadas'),'Comprimento mm':'%d'%round(L),'Peso kg':br(s['kgm']/m*L/1000,3)})
	NCH=(0,4,6,8)[int(pa.c04_nchumb.value)] if v_('c01_base') else 0; DCH=(16.,19.,22.,25.,32.,38.)[int(pa.c05_dchumb.value)]; LCH=v_('c06_lchumb'); CH=chumbadores(R['caixa'],v_('c02_sobra'),NCH) if NCH else []
	kch=math.pi*DCH*DCH/4*(LCH+v_('c01_base')+60)*ACO
	for i in range(FI):
		R=RF[i]
		for j in range(PO):
			X0,Y0=i*v_('d02_vao')*1000,j*v_('d04_espac')*1000
			for p in R['pecas']:
				s=p['sec']
				if p['tipo']=='v':
					ext=[[(x+p['x']+X0,y+p['y']+Y0) for x,y in q] for q,g in p['pol'] if g>0]; furo=[[(x+p['x']+X0,y+p['y']+Y0) for x,y in q] for q,g in p['pol'] if g<0]
					for e in ext: linear(solido([e]+furo,p['z0']+Z0,p['z1']+Z0),p['fn'],s,p['comp'],len(ext))
				else:
					a,c,L=p['a'],p['c'],p['comp']; w=tuple((c[k]-a[k])/L for k in range(3)); h=solido([q for q,g in s['polis']],0,L); inclinada(h,(a[0]+X0,a[1]+Y0,a[2]+Z0),w,p['N']); linear(h,p['fn'],s,L,1)
			for fn,x0,y0,x1,y1,z0,z1,kg in R['placas']:
				h=solido([[(x0+X0,y0+Y0),(x1+X0,y0+Y0),(x1+X0,y1+Y0),(x0+X0,y1+Y0)]],z0+Z0,z1+Z0); a,b=max(x1-x0,y1-y0),min(x1-x0,y1-y0)
				dados(h,fn,{'Fabricante':'GENERICO','Perfil':'CH %sx%sx%s'%(br(a,0),br(b,0),br(z1-z0)),'Altura mm':br(a,0),'Largura mm':br(b,0),'Mesa mm':br(z1-z0),'Origem do peso':'Calculado pelo volume, aco 7,85','Fonte':'Medidas informadas','Peso kg':br(kg,3)})
			for x,y in CH:
				h=solido([[(x+X0+DCH/2*math.cos(math.pi*k/8),y+Y0+DCH/2*math.sin(math.pi*k/8)) for k in range(16)]],Z0-LCH,Z0+v_('c01_base')+60)
				dados(h,'Chumbador',{'Fabricante':'GENERICO','Perfil':'Chumbador %s mm'%br(DCH),'kg/m':br(math.pi*DCH*DCH/4*ACO*1000),'Largura mm':br(DCH),'Origem do peso':'Calculado, aco 7,85','Fonte':'Medidas informadas','Comprimento mm':'%d'%round(LCH+v_('c01_base')+60),'Peso kg':br(kch,3)})
			# planta 2D: contorno da placa e corte do pilar
			vs.BeginGroup(); L2=[]
			if v_('c01_base'):
				_,x0,y0,x1,y1=R['placas'][0][:5]; h=poli([(x0+X0,y0+Y0),(x1+X0,y0+Y0),(x1+X0,y1+Y0),(x0+X0,y1+Y0)]); L2.append((h,'Pilar-Placas'))
			for x,y in CH: h=poli([(x+X0+DCH/2*math.cos(math.pi*k/6),y+Y0+DCH/2*math.sin(math.pi*k/6)) for k in range(12)]); L2.append((h,'Pilar-Chumbadores'))
			for q,g in R['secao']: h=poli([(x+X0,y+Y0) for x,y in q]); L2.append((h,'Pilar-Perfis' if g>0 else 'Pilar-Placas'))
			for h,c in L2: vs.SetPlanarRef(h,0); vs.SetClass(h,c); porclasse(h)
			vs.EndGroup(); h=vs.LNewObj(); vs.SetPlanarRef(h,0); vs.SetClass(h,'Pilar-Perfis'); saida.append(h)
	# ---- concreto: registro proprio, para nao somar no aco
	RC='Concreto BR'; R=RF[0]; vol=0.
	campos(RC,[('Elemento',4),('Dimensoes',4),('Volume m3',3),('Forma m2',3),('Peso kg',3),('Painel',4),('Observacao',4)])
	def concreto(h,nome,dim,V,forma):
		vs.SetClass(h,CL.get(nome,CL['Concreto'])[0]); porclasse(h); vs.SetRecord(h,RC)
		for c,t in(('Elemento',nome),('Dimensoes',dim),('Volume m3',br(V,3)),('Forma m2',br(forma,2)),('Peso kg',br(V*2500,0)),('Painel',etiq),('Observacao','Medidas informadas; depende de sondagem e projeto de fundacoes (NBR 6122 e NBR 6118)')): vs.SetRField(h,RC,c,t)
		saida.append(h); return V
	def bloco(nome,x0,y0,x1,y1,z0,z1):
		V=(x1-x0)*(y1-y0)*(z1-z0)/1e9; return concreto(solido([[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]],z0+Z0,z1+Z0),nome,'%s x %s x %s mm'%(br(x1-x0,0),br(y1-y0,0),br(z1-z0,0)),V,0. if nome=='Concreto magro' else 2*((x1-x0)+(y1-y0))*(z1-z0)/1e6)
	XF=[i*v_('d02_vao')*1000 for i in range(FI)]; YP=[j*v_('d04_espac')*1000 for j in range(PO)]
	for X0 in XF:
		for Y0 in YP:
			for nome,x0,y0,x1,y1,z0,z1 in FV: vol+=bloco(nome,x0+X0,y0+Y0,x1+X0,y1+Y0,z0,z1)
			for x,y,z0,z1 in FE:
				de=v_('g09_de'); h=solido([[(x+X0+de/2*math.cos(math.pi*k/12),y+Y0+de/2*math.sin(math.pi*k/12)) for k in range(24)]],z0+Z0,z1+Z0); vol+=concreto(h,'Estaca','D %s x %s m'%(br(de,0),br((z1-z0)/1000)),math.pi*de*de/4*(z1-z0)/1e9,0.)
	if FV and v_('g11_vbh')>0:
		q=FV[0]; zt=q[6]; zb=zt-v_('g11_vbh'); l=v_('g12_vbl')/2; xm,ym=(q[1]+q[3])/2,(q[2]+q[4])/2
		for X0 in sorted(set([XF[0],XF[-1]])):
			for a,b in zip(YP,YP[1:]): vol+=bloco('Viga baldrame',X0+xm-l,a+q[4],X0+xm+l,b+q[2],zb,zt)
		for Y0 in sorted(set([YP[0],YP[-1]])):
			for a,b in zip(XF,XF[1:]): vol+=bloco('Viga baldrame',a+q[3],Y0+ym-l,b+q[1],Y0+ym+l,zb,zt)
	if FV:      # planta 2D do bloco
		b=[q for q in FV if q[0][:5]=='Bloco'][0]; vs.BeginGroup(); L2=[poli([(b[1]+x,b[2]+y),(b[3]+x,b[2]+y),(b[3]+x,b[4]+y),(b[1]+x,b[4]+y)]) for x in XF for y in YP]
		for h in L2: vs.SetPlanarRef(h,0); vs.SetClass(h,'Fundacao-Concreto'); porclasse(h); vs.SetFPat(h,0)
		vs.EndGroup(); h=vs.LNewObj(); vs.SetPlanarRef(h,0); vs.SetClass(h,'Fundacao-Concreto'); saida.append(h)
	PU=R['peso']+kch*NCH; av=[]; lm=max((r['lam'] for r in RF),key=max); PTOT=sum(r['peso']+kch*NCH for r in RF)*PO
	if max(lm)>200: av.append('Esbeltez %.0f, acima de 200'%max(lm))
	F_=[('Tipo',4,TP),('Altura m',3,HT/1000),('Perfil',4,S1['nome']),('kg/m do pilar',3,R['kgm']),('Perfil da trelica',4,S2['nome'] if tre else ''),('Quantidade',1,NP),('Peso por pilar kg',3,PU),('Peso total kg',3,PTOT),('Altura da ultima fila m',3,HF/1000),('Fundacao',4,FUND[int(pa.g01_fund.value)]),('Concreto m3',3,vol),('Area cm2',3,R['A']/100),('Raio de giracao no plano cm',3,R['rx']/10),('Raio de giracao fora do plano cm',3,R['ry']/10),('Esbeltez no plano',3,lm[0]),('Esbeltez fora do plano',3,lm[1]),('Esbeltez local do banzo',3,lm[2] if tre else 0.),('Placa de base',4,'CH %sx%sx%s'%(br(R['placas'][0][3]-R['placas'][0][1],0),br(R['placas'][0][4]-R['placas'][0][2],0),br(v_('c01_base'))) if v_('c01_base') else 'Sem'),('Chumbadores',4,'%d x %s mm, %s mm'%(NCH,br(DCH),br(LCH,0)) if NCH else 'Sem'),('Aviso',4,'; '.join(av) or 'Sem aviso de esbeltez'),('Observacao',4,'Placas e chumbadores nominais. K informado pelo usuario. No trelicado a esbeltez nao inclui a deformacao por cortante. Falta o dimensionamento (NBR 8800 ou NBR 14762) pelo responsavel tecnico')]
	campos(RT,[(a,t) for a,t,_ in F_])
	po=NIL; vs.Locus((0,0)); lt=vs.LNewObj(); q=vs.GetParent(lt)
	for _ in range(8):
		if not ok(q): break
		if vs.GetTypeN(q)==86: po=q; break
		q=vs.GetParent(q)
	vs.DelObject(lt)
	if ok(po):
		if not [1 for i in range(1,vs.NumRecords(po)+1) if vs.GetName(vs.GetRecord(po,i))==RT]: vs.SetRecord(po,RT)
		for a,t,v in F_: vs.SetRField(po,RT,a,str(v) if t!=3 else br(v))
		try:
			PS='Pilar_Metalico_BR'; pn=lambda a: a.replace('kg/m','kg_m').replace(' ','_'); ent='IfcColumn' if NP==1 else 'IfcElementAssembly'
			if not vs.IFC_IsPsetDefined(PS):
				vs.IFC_DefPsetBegin(PS)
				for a,t,v in F_: vs.IFC_DefPsetAddMember(PS,pn(a),{4:'IfcText',3:'IfcReal',1:'IfcInteger'}[t])
				vs.IFC_DefPsetEnd(PS)
			if vs.IFC_GetIFCEntity2(po)[2]!=ent: vs.IFC_SetIFCEntity(po,ent)
			vs.IFC_AttachPset(po,PS); vs.IFC_SetEntityProp(po,'Name','Pilar %s %s m'%(S1['nome'],br(HT/1000))); vs.IFC_SetEntityProp(po,'ObjectType','COLUMN')
			for a,t,v in F_: vs.IFC_SetPsetProp(po,PS,pn(a),str(v))
		except Exception: pass      # sem o modulo IFC, o registro continua valendo
	if pa.f01_legenda.value:
		s='PILAR %s%s  h=%s m  %s kg'%(S1['nome'],' trelicado' if TP==TIPOS_P[1] else ' em caixa' if tre else '',br(HT/1000),br(PU,0))
		if NP>1: s+='  x %d = %s kg'%(NP,br(PTOT,0))
		if vol: s+='\r%s m3 de concreto'%br(vol,1)
		if av: s+='\r'+'; '.join(av)
		h=texto(s,4000); vs.HMove(h,R['caixa'][0]*K,(R['caixa'][1]-v_('c02_sobra')-800)*K)
	pa.obj.value=saida
	pa.dados.value={'vao':v_('d02_vao') if FI>1 else 0.,'filas':FI,'porticos':PO,'espac':v_('d04_espac'),'cota':v_('a03_cota'),'hpilar':HT/1000,'hult':HF/1000,'meio':max(-R['caixa'][0],R['caixa'][2])}
