@Marionette.NodeDefinition
class Params(metaclass = Marionette.OrderedClass):
	this = Marionette.Node( 'Telhas e calhas' )
	this.SetDescription( 'Quarto no do galpao: telhas de cobertura, laterais e oitoes, calhas, condutores, cumeeira e rufos. Ligar a entrada Dados na saida Dados do no Galpao.' )
	this.SetListAbsorb()
	a01_cob = Marionette.OIPControl( 'Telha de cobertura', Marionette.WidgetType.Bool, True)
	a02_lat = Marionette.OIPControl( 'Telha lateral', Marionette.WidgetType.Bool, True)
	a03_oit = Marionette.OIPControl( 'Fechamento dos oitoes', Marionette.WidgetType.Bool, True)
	a04_des = Marionette.OIPControl( 'Desenho da telha', Marionette.WidgetType.Popup, 1, ['Lisa (leve)', 'Trapezoidal'])
	a05_mcob = Marionette.OIPControl( 'Telha da cobertura: fabricante', Marionette.WidgetType.Popup, 1, #LISTA_TELHA#)
	a06_mlat = Marionette.OIPControl( 'Telha lateral e oitao: fabricante', Marionette.WidgetType.Popup, 0, #LISTA_TELHA_LAT#)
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
	#CALCULO#
	#CALCULO_GALPAO#
	#CALCULO_FECHAMENTO#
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
#TELHAS#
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
