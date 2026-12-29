@Marionette.NodeDefinition
class Params(metaclass = Marionette.OrderedClass):
	this = Marionette.Node( 'Galpao' )
	this.SetDescription( 'Completa o galpao: viga de portico W ou apoio sobre tesoura, tercas, correntes, maos-francesas, contraventamentos, longarinas. As telhas e calhas ficam no no Telhas e calhas. Usar o mesmo vao, inclinacao e espacamento da tesoura e do pilar. Quantitativo; nao substitui o dimensionamento.' )
	this.SetListAbsorb()
	a01_forma = Marionette.OIPControl( 'Telhado (vem do no 2)', Marionette.WidgetType.Popup, 0, ['Duas aguas', 'Meia agua'])
	a02_vao = Marionette.OIPControl( 'Vao (m) (vem do no 1)', Marionette.WidgetType.Real, 12)
	a03_incl = Marionette.OIPControl( 'Inclinacao (%) (vem do no 2)', Marionette.WidgetType.Real, 15)
	a04_modulos = Marionette.OIPControl( 'Quantidade de vaos no comprimento (vem do no 1)', Marionette.WidgetType.Int, 4)
	a05_espac = Marionette.OIPControl( 'Distancia entre porticos (m) (vem do no 1)', Marionette.WidgetType.Real, 6)
	a06_hpilar = Marionette.OIPControl( 'Altura do pilar (m) (vem do no 1)', Marionette.WidgetType.Real, 6)
	a07_cota = Marionette.OIPControl( 'Cota da base (m) (vem do no 1)', Marionette.WidgetType.Real, 0)
	a08_meio = Marionette.OIPControl( 'Meia largura do pilar (mm) (vem do no 1)', Marionette.WidgetType.Real, 215)
	b01_viga = Marionette.OIPControl( 'Estrutura principal (vem do no 2)', Marionette.WidgetType.Popup, 0, ['Com tesoura (outro objeto)', 'Viga de portico W'])
	b02_h0 = Marionette.OIPControl( 'Tesoura: altura no apoio (mm) (vem do no 2)', Marionette.WidgetType.Real, 800)
	b03_topo = Marionette.OIPControl( 'Tesoura: do eixo ao topo do banzo (mm) (vem do no 2)', Marionette.WidgetType.Real, 40)
	b04_vperfil = Marionette.OIPControl( 'Viga: perfil', Marionette.WidgetType.Popup, 17, ['W 150x13,0 - 13,0 kg/m (Gerdau)', 'W 200x15,0 - 15,0 kg/m (Gerdau)', 'W 250x17,9 - 17,9 kg/m (Gerdau)', 'W 150x18,0 - 18,0 kg/m (Gerdau)', 'W 200x19,3 - 19,3 kg/m (Gerdau)', 'W 310x21,0 - 21,0 kg/m (Gerdau)', 'W 250x22,3 - 22,3 kg/m (Gerdau)', 'W 200x22,5 - 22,5 kg/m (Gerdau)', 'W 150x22,5 (H) - 22,5 kg/m (Gerdau)', 'W 310x23,8 - 23,8 kg/m (Gerdau)', 'W 150x24,0 - 24,0 kg/m (Gerdau)', 'W 250x25,3 - 25,3 kg/m (Gerdau)', 'W 200x26,6 - 26,6 kg/m (Gerdau)', 'W 310x28,3 - 28,3 kg/m (Gerdau)', 'W 250x28,4 - 28,4 kg/m (Gerdau)', 'W 150x29,8 (H) - 29,8 kg/m (Gerdau)', 'W 200x31,3 - 31,3 kg/m (Gerdau)', 'W 310x32,7 - 32,7 kg/m (Gerdau)', 'W 250x32,7 - 32,7 kg/m (Gerdau)', 'W 360x32,9 - 32,9 kg/m (Gerdau)', 'W 200x35,9 (H) - 35,9 kg/m (Gerdau)', 'W 150x37,1 (H) - 37,1 kg/m (Gerdau)', 'W 250x38,5 - 38,5 kg/m (Gerdau)', 'W 310x38,7 - 38,7 kg/m (Gerdau)', 'W 410x38,8 - 38,8 kg/m (Gerdau)', 'W 360x39,0 - 39,0 kg/m (Gerdau)', 'W 200x41,7 (H) - 41,7 kg/m (Gerdau)', 'W 310x44,5 - 44,5 kg/m (Gerdau)', 'W 360x44,6 - 44,6 kg/m (Gerdau)', 'W 250x44,8 - 44,8 kg/m (Gerdau)', 'W 410x46,1 - 46,1 kg/m (Gerdau)', 'W 200x46,1 (H) - 46,1 kg/m (Gerdau)', 'W 360x51,0 - 51,0 kg/m (Gerdau)', 'W 460x52,0 - 52,0 kg/m (Gerdau)', 'W 310x52,0 - 52,0 kg/m (Gerdau)', 'W 200x52,0 (H) - 52,0 kg/m (Gerdau)', 'W 410x53,0 - 53,0 kg/m (Gerdau)', 'W 360x58,0 - 58,0 kg/m (Gerdau)', 'W 200x59,0 (H) - 59,0 kg/m (Gerdau)', 'W 460x60,0 - 60,0 kg/m (Gerdau)', 'W 410x60,0 - 60,0 kg/m (Gerdau)', 'W 360x64,0 - 64,0 kg/m (Gerdau)', 'W 530x66,0 - 66,0 kg/m (Gerdau)', 'W 410x67,0 - 67,0 kg/m (Gerdau)', 'W 460x68,0 - 68,0 kg/m (Gerdau)', 'W 200x71,0 (H) - 71,0 kg/m (Gerdau)', 'W 530x72,0 - 72,0 kg/m (Gerdau)', 'W 360x72,0 - 72,0 kg/m (Gerdau)', 'W 250x73,0 (H) - 73,0 kg/m (Gerdau)', 'W 530x74,0 - 74,0 kg/m (Gerdau)', 'W 460x74,0 - 74,0 kg/m (Gerdau)', 'W 410x75,0 - 75,0 kg/m (Gerdau)', 'W 360x79,0 - 79,0 kg/m (Gerdau)', 'W 250x80,0 (H) - 80,0 kg/m (Gerdau)', 'W 530x82,0 - 82,0 kg/m (Gerdau)', 'W 460x82,0 - 82,0 kg/m (Gerdau)', 'W 530x85,0 - 85,0 kg/m (Gerdau)', 'W 410x85,0 - 85,0 kg/m (Gerdau)', 'W 200x86,0 (H) - 86,0 kg/m (Gerdau)', 'W 460x89,0 - 89,0 kg/m (Gerdau)', 'W 250x89,0 (H) - 89,0 kg/m (Gerdau)'])
	b05_voutro = Marionette.OIPControl( 'Viga: outro perfil', Marionette.WidgetType.Text, '')
	b06_misula = Marionette.OIPControl( 'Viga: comprimento da misula (mm), 0 = sem', Marionette.WidgetType.Real, 1200)
	c01_tem = Marionette.OIPControl( 'Tercas', Marionette.WidgetType.Bool, True)
	c02_tperfil = Marionette.OIPControl( 'Terca: perfil', Marionette.WidgetType.Popup, 48, ['U 75x40x2 - 2,3 kg/m (Arcelor)', 'U 75x40x2,65 - 3 kg/m (Arcelor)', 'U 75x40x3 - 3,37 kg/m (Arcelor)', 'U 100x40x2 - 2,7 kg/m (Arcelor)', 'U 100x40x2,65 - 3,52 kg/m (Arcelor)', 'U 100x40x3 - 3,95 kg/m (Arcelor)', 'U 100x50x2 - 3,02 kg/m (Arcelor)', 'U 100x50x2,65 - 3,93 kg/m (Arcelor)', 'U 100x50x3 - 4,43 kg/m (Arcelor)', 'U 120x40x2 - 3,02 kg/m (Arcelor)', 'U 120x40x2,65 - 3,93 kg/m (Arcelor)', 'U 120x40x3 - 4,43 kg/m (Arcelor)', 'U 127x50x2 - 3,43 kg/m (Arcelor)', 'U 127x50x2,65 - 4,5 kg/m (Arcelor)', 'U 127x50x3 - 5,07 kg/m (Arcelor)', 'U 150x50x2 - 3,8 kg/m (Arcelor)', 'U 150x50x2,65 - 4,97 kg/m (Arcelor)', 'U 150x50x3 - 5,6 kg/m (Arcelor)', 'U 150x60x2 - 4,12 kg/m (Arcelor)', 'U 150x60x2,65 - 5,38 kg/m (Arcelor)', 'U 150x60x3 - 6,08 kg/m (Arcelor)', 'U 200x50x2 - 4,58 kg/m (Arcelor)', 'U 200x50x2,65 - 6,02 kg/m (Arcelor)', 'U 200x50x3 - 6,78 kg/m (Arcelor)', 'U 200x75x2 - 5,37 kg/m (Arcelor)', 'U 200x75x2,65 - 7,05 kg/m (Arcelor)', 'U 200x75x3 - 7,97 kg/m (Arcelor)', 'U 300x75x2 - 6,93 kg/m (Arcelor)', 'U 300x75x2,65 - 9,13 kg/m (Arcelor)', 'U 300x75x3 - 10,32 kg/m (Arcelor)', 'Ue 75x40x15x2 - 2,65 kg/m (Arcelor)', 'Ue 75x40x15x2,65 - 3,42 kg/m (Arcelor)', 'Ue 75x40x15x3 - 3,87 kg/m (Arcelor)', 'Ue 90x60x20x2 - 3,67 kg/m (Arcelor)', 'Ue 90x60x20x2,65 - 4,77 kg/m (Arcelor)', 'Ue 90x60x20x3 - 5,32 kg/m (Arcelor)', 'Ue 100x40x15x2 - 3,05 kg/m (Arcelor)', 'Ue 100x40x15x2,65 - 3,95 kg/m (Arcelor)', 'Ue 100x40x15x3 - 4,47 kg/m (Arcelor)', 'Ue 100x50x17x2 - 3,42 kg/m (Arcelor)', 'Ue 100x50x17x2,65 - 4,45 kg/m (Arcelor)', 'Ue 100x50x17x3 - 5,03 kg/m (Arcelor)', 'Ue 127x50x17x2 - 3,85 kg/m (Arcelor)', 'Ue 127x50x17x2,65 - 5 kg/m (Arcelor)', 'Ue 127x50x17x3 - 5,65 kg/m (Arcelor)', 'Ue 150x50x17x2 - 4,2 kg/m (Arcelor)', 'Ue 150x50x17x2,65 - 5,5 kg/m (Arcelor)', 'Ue 150x50x17x3 - 6,22 kg/m (Arcelor)', 'Ue 150x60x20x2 - 4,62 kg/m (Arcelor)', 'Ue 150x60x20x2,65 - 6,02 kg/m (Arcelor)', 'Ue 150x60x20x3 - 6,78 kg/m (Arcelor)', 'Ue 200x75x25x2 - 5,98 kg/m (Arcelor)', 'Ue 200x75x25x2,65 - 7,82 kg/m (Arcelor)', 'Ue 200x75x25x3 - 8,85 kg/m (Arcelor)', 'Ue 250x75x25x2 - 6,75 kg/m (Arcelor)', 'Ue 250x75x25x2,65 - 8,82 kg/m (Arcelor)', 'Ue 250x75x25x3 - 9,98 kg/m (Arcelor)', 'Ue 300x75x25x2 - 7,5 kg/m (Arcelor)', 'Ue 300x75x25x2,65 - 9,9 kg/m (Arcelor)', 'Ue 300x75x25x3 - 11,22 kg/m (Arcelor)'])
	c03_toutro = Marionette.OIPControl( 'Terca: outro perfil', Marionette.WidgetType.Text, '')
	c04_paineis = Marionette.OIPControl( 'Tercas nos nos: paineis por agua, 0 = pela distancia', Marionette.WidgetType.Int, 5)
	c05_dmax = Marionette.OIPControl( 'Terca: distancia maxima (mm)', Marionette.WidgetType.Real, 1500)
	c06_corr = Marionette.OIPControl( 'Correntes por vao', Marionette.WidgetType.Int, 1)
	c07_cperfil = Marionette.OIPControl( 'Corrente: perfil', Marionette.WidgetType.Popup, 1, ['BR 9,5 - 0,56 kg/m', 'BR 12,7 - 0,99 kg/m', 'BR 15,9 - 1,56 kg/m', 'BR 19,1 - 2,25 kg/m', 'BR 22,2 - 3,04 kg/m', 'BR 25,4 - 3,98 kg/m', 'L 40x3 - 1,84 kg/m (Arcelor)', 'L 40x4 - 2,42 kg/m (Arcelor)', 'L 40x5 - 2,97 kg/m (Arcelor)', 'L 45x3 - 2,09 kg/m (Arcelor)', 'L 45x4 - 2,74 kg/m (Arcelor)', 'L 45x5 - 3,38 kg/m (Arcelor)', 'L 45x6 - 4,07 kg/m (Arcelor)', 'L 50x3 - 2,33 kg/m (Arcelor)', 'L 50x4 - 3,06 kg/m (Arcelor)', 'L 50x5 - 3,77 kg/m (Arcelor)', 'L 50x6 - 4,47 kg/m (Arcelor)', 'L 60x4 - 3,7 kg/m (Arcelor)', 'L 60x5 - 4,57 kg/m (Arcelor)', 'L 60x6 - 5,42 kg/m (Arcelor)', 'L 65x4 - 4,03 kg/m (Arcelor)', 'L 65x5 - 4,98 kg/m (Arcelor)', 'L 65x6 - 5,91 kg/m (Arcelor)', 'L 75x5 - 5,71 kg/m (Arcelor)', 'L 75x6 - 6,87 kg/m (Arcelor)'])
	d01_mao = Marionette.OIPControl( 'Maos-francesas', Marionette.WidgetType.Bool, True)
	d02_mcada = Marionette.OIPControl( 'Mao-francesa a cada quantas tercas', Marionette.WidgetType.Int, 2)
	d03_mperfil = Marionette.OIPControl( 'Mao-francesa: perfil', Marionette.WidgetType.Popup, 7, ['BR 9,5 - 0,56 kg/m', 'BR 12,7 - 0,99 kg/m', 'BR 15,9 - 1,56 kg/m', 'BR 19,1 - 2,25 kg/m', 'BR 22,2 - 3,04 kg/m', 'BR 25,4 - 3,98 kg/m', 'L 40x3 - 1,84 kg/m (Arcelor)', 'L 40x4 - 2,42 kg/m (Arcelor)', 'L 40x5 - 2,97 kg/m (Arcelor)', 'L 45x3 - 2,09 kg/m (Arcelor)', 'L 45x4 - 2,74 kg/m (Arcelor)', 'L 45x5 - 3,38 kg/m (Arcelor)', 'L 45x6 - 4,07 kg/m (Arcelor)', 'L 50x3 - 2,33 kg/m (Arcelor)', 'L 50x4 - 3,06 kg/m (Arcelor)', 'L 50x5 - 3,77 kg/m (Arcelor)', 'L 50x6 - 4,47 kg/m (Arcelor)', 'L 60x4 - 3,7 kg/m (Arcelor)', 'L 60x5 - 4,57 kg/m (Arcelor)', 'L 60x6 - 5,42 kg/m (Arcelor)', 'L 65x4 - 4,03 kg/m (Arcelor)', 'L 65x5 - 4,98 kg/m (Arcelor)', 'L 65x6 - 5,91 kg/m (Arcelor)', 'L 75x5 - 5,71 kg/m (Arcelor)', 'L 75x6 - 6,87 kg/m (Arcelor)'])
	e01_xcob = Marionette.OIPControl( 'Contraventamento da cobertura', Marionette.WidgetType.Popup, 1, ['Sem', 'Vaos das pontas', 'Pontas e centro', 'Todos'])
	e02_xpain = Marionette.OIPControl( 'Cobertura: X por agua', Marionette.WidgetType.Int, 2)
	e03_xcperfil = Marionette.OIPControl( 'Cobertura: perfil', Marionette.WidgetType.Popup, 2, ['BR 9,5 - 0,56 kg/m', 'BR 12,7 - 0,99 kg/m', 'BR 15,9 - 1,56 kg/m', 'BR 19,1 - 2,25 kg/m', 'BR 22,2 - 3,04 kg/m', 'BR 25,4 - 3,98 kg/m', 'L 40x3 - 1,84 kg/m (Arcelor)', 'L 40x4 - 2,42 kg/m (Arcelor)', 'L 40x5 - 2,97 kg/m (Arcelor)', 'L 45x3 - 2,09 kg/m (Arcelor)', 'L 45x4 - 2,74 kg/m (Arcelor)', 'L 45x5 - 3,38 kg/m (Arcelor)', 'L 45x6 - 4,07 kg/m (Arcelor)', 'L 50x3 - 2,33 kg/m (Arcelor)', 'L 50x4 - 3,06 kg/m (Arcelor)', 'L 50x5 - 3,77 kg/m (Arcelor)', 'L 50x6 - 4,47 kg/m (Arcelor)', 'L 60x4 - 3,7 kg/m (Arcelor)', 'L 60x5 - 4,57 kg/m (Arcelor)', 'L 60x6 - 5,42 kg/m (Arcelor)', 'L 65x4 - 4,03 kg/m (Arcelor)', 'L 65x5 - 4,98 kg/m (Arcelor)', 'L 65x6 - 5,91 kg/m (Arcelor)', 'L 75x5 - 5,71 kg/m (Arcelor)', 'L 75x6 - 6,87 kg/m (Arcelor)'])
	e04_xver = Marionette.OIPControl( 'Contraventamento vertical', Marionette.WidgetType.Popup, 1, ['Sem', 'Vaos das pontas', 'Pontas e centro', 'Todos'])
	e05_xvperfil = Marionette.OIPControl( 'Vertical: perfil', Marionette.WidgetType.Popup, 3, ['BR 9,5 - 0,56 kg/m', 'BR 12,7 - 0,99 kg/m', 'BR 15,9 - 1,56 kg/m', 'BR 19,1 - 2,25 kg/m', 'BR 22,2 - 3,04 kg/m', 'BR 25,4 - 3,98 kg/m', 'L 40x3 - 1,84 kg/m (Arcelor)', 'L 40x4 - 2,42 kg/m (Arcelor)', 'L 40x5 - 2,97 kg/m (Arcelor)', 'L 45x3 - 2,09 kg/m (Arcelor)', 'L 45x4 - 2,74 kg/m (Arcelor)', 'L 45x5 - 3,38 kg/m (Arcelor)', 'L 45x6 - 4,07 kg/m (Arcelor)', 'L 50x3 - 2,33 kg/m (Arcelor)', 'L 50x4 - 3,06 kg/m (Arcelor)', 'L 50x5 - 3,77 kg/m (Arcelor)', 'L 50x6 - 4,47 kg/m (Arcelor)', 'L 60x4 - 3,7 kg/m (Arcelor)', 'L 60x5 - 4,57 kg/m (Arcelor)', 'L 60x6 - 5,42 kg/m (Arcelor)', 'L 65x4 - 4,03 kg/m (Arcelor)', 'L 65x5 - 4,98 kg/m (Arcelor)', 'L 65x6 - 5,91 kg/m (Arcelor)', 'L 75x5 - 5,71 kg/m (Arcelor)', 'L 75x6 - 6,87 kg/m (Arcelor)'])
	f01_longa = Marionette.OIPControl( 'Longarinas de fechamento lateral', Marionette.WidgetType.Bool, True)
	f02_lperfil = Marionette.OIPControl( 'Longarina: perfil', Marionette.WidgetType.Popup, 42, ['U 75x40x2 - 2,3 kg/m (Arcelor)', 'U 75x40x2,65 - 3 kg/m (Arcelor)', 'U 75x40x3 - 3,37 kg/m (Arcelor)', 'U 100x40x2 - 2,7 kg/m (Arcelor)', 'U 100x40x2,65 - 3,52 kg/m (Arcelor)', 'U 100x40x3 - 3,95 kg/m (Arcelor)', 'U 100x50x2 - 3,02 kg/m (Arcelor)', 'U 100x50x2,65 - 3,93 kg/m (Arcelor)', 'U 100x50x3 - 4,43 kg/m (Arcelor)', 'U 120x40x2 - 3,02 kg/m (Arcelor)', 'U 120x40x2,65 - 3,93 kg/m (Arcelor)', 'U 120x40x3 - 4,43 kg/m (Arcelor)', 'U 127x50x2 - 3,43 kg/m (Arcelor)', 'U 127x50x2,65 - 4,5 kg/m (Arcelor)', 'U 127x50x3 - 5,07 kg/m (Arcelor)', 'U 150x50x2 - 3,8 kg/m (Arcelor)', 'U 150x50x2,65 - 4,97 kg/m (Arcelor)', 'U 150x50x3 - 5,6 kg/m (Arcelor)', 'U 150x60x2 - 4,12 kg/m (Arcelor)', 'U 150x60x2,65 - 5,38 kg/m (Arcelor)', 'U 150x60x3 - 6,08 kg/m (Arcelor)', 'U 200x50x2 - 4,58 kg/m (Arcelor)', 'U 200x50x2,65 - 6,02 kg/m (Arcelor)', 'U 200x50x3 - 6,78 kg/m (Arcelor)', 'U 200x75x2 - 5,37 kg/m (Arcelor)', 'U 200x75x2,65 - 7,05 kg/m (Arcelor)', 'U 200x75x3 - 7,97 kg/m (Arcelor)', 'U 300x75x2 - 6,93 kg/m (Arcelor)', 'U 300x75x2,65 - 9,13 kg/m (Arcelor)', 'U 300x75x3 - 10,32 kg/m (Arcelor)', 'Ue 75x40x15x2 - 2,65 kg/m (Arcelor)', 'Ue 75x40x15x2,65 - 3,42 kg/m (Arcelor)', 'Ue 75x40x15x3 - 3,87 kg/m (Arcelor)', 'Ue 90x60x20x2 - 3,67 kg/m (Arcelor)', 'Ue 90x60x20x2,65 - 4,77 kg/m (Arcelor)', 'Ue 90x60x20x3 - 5,32 kg/m (Arcelor)', 'Ue 100x40x15x2 - 3,05 kg/m (Arcelor)', 'Ue 100x40x15x2,65 - 3,95 kg/m (Arcelor)', 'Ue 100x40x15x3 - 4,47 kg/m (Arcelor)', 'Ue 100x50x17x2 - 3,42 kg/m (Arcelor)', 'Ue 100x50x17x2,65 - 4,45 kg/m (Arcelor)', 'Ue 100x50x17x3 - 5,03 kg/m (Arcelor)', 'Ue 127x50x17x2 - 3,85 kg/m (Arcelor)', 'Ue 127x50x17x2,65 - 5 kg/m (Arcelor)', 'Ue 127x50x17x3 - 5,65 kg/m (Arcelor)', 'Ue 150x50x17x2 - 4,2 kg/m (Arcelor)', 'Ue 150x50x17x2,65 - 5,5 kg/m (Arcelor)', 'Ue 150x50x17x3 - 6,22 kg/m (Arcelor)', 'Ue 150x60x20x2 - 4,62 kg/m (Arcelor)', 'Ue 150x60x20x2,65 - 6,02 kg/m (Arcelor)', 'Ue 150x60x20x3 - 6,78 kg/m (Arcelor)', 'Ue 200x75x25x2 - 5,98 kg/m (Arcelor)', 'Ue 200x75x25x2,65 - 7,82 kg/m (Arcelor)', 'Ue 200x75x25x3 - 8,85 kg/m (Arcelor)', 'Ue 250x75x25x2 - 6,75 kg/m (Arcelor)', 'Ue 250x75x25x2,65 - 8,82 kg/m (Arcelor)', 'Ue 250x75x25x3 - 9,98 kg/m (Arcelor)', 'Ue 300x75x25x2 - 7,5 kg/m (Arcelor)', 'Ue 300x75x25x2,65 - 9,9 kg/m (Arcelor)', 'Ue 300x75x25x3 - 11,22 kg/m (Arcelor)'])
	f03_ldist = Marionette.OIPControl( 'Longarina: distancia maxima (mm)', Marionette.WidgetType.Real, 1500)
	h01_legenda = Marionette.OIPControl( 'Mostrar legenda', Marionette.WidgetType.Bool, True)
	entra = Marionette.PortIn([], 'Dados')
	obj = Marionette.PortOut('hObjs')
	dados = Marionette.PortOut('Dados')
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
	NIL=vs.Handle(0)
	ok=lambda h: bool(h) and h!=NIL
	K=float(vs.GetUnits()[3])/25.4
	REC,RT='Perfil estrutural BR','Galpao metalico BR'
	br=lambda v,c=2: (('%.*f'%(c,v)).rstrip('0').rstrip('.') if c else '%.0f'%v).replace('.',',') or '0'
	CL={'Viga de portico':('Galpao-Porticos',(70,120,185)),'Misula':('Galpao-Porticos',(70,120,185)),'Terca':('Galpao-Tercas',(165,170,175)),'Corrente':('Galpao-Correntes',(205,90,140)),'Mao-francesa':('Galpao-Maos-francesas',(40,175,180)),'Contraventamento da cobertura':('Galpao-Contraventamentos',(45,65,160)),'Contraventamento vertical':('Galpao-Contraventamentos',(45,65,160)),'Longarina de fechamento':('Galpao-Longarinas',(190,190,185)),'Telha da cobertura':('Galpao-Telhas',(120,170,215)),'Telha de fechamento':('Galpao-Telhas',(120,170,215)),'Legenda':('Galpao-Legenda',(0,0,0))}
	ativa=vs.ActiveClass()
	for c_,rgb in CL.values():
		if not ok(vs.GetObject(c_)):
			vs.NameClass(c_); q_=tuple(x*257 for x in rgb); vs.SetClUseGraphic(c_,True); vs.SetClPenFore(c_,(0,0,0)); vs.SetClFillFore(c_,q_); vs.SetClFillBack(c_,q_); vs.SetClFPat(c_,0 if c_=='Galpao-Legenda' else 2)
	vs.NameClass(ativa)
	saida=[]
	def porclasse(h):
		for f in(vs.SetFillColorByClass,vs.SetPenColorByClass,vs.SetFPatByClass,vs.SetLSByClass,vs.SetLWByClass):
			try: f(h)
			except Exception: pass
	def texto(s,alvo):
		vs.TextOrigin(0,0); vs.CreateText(s); h=vs.LNewObj(); vs.SetPlanarRefIDToGround(h); vs.SetClass(h,'Galpao-Legenda'); vs.SetTextJust(h,1); vs.SetTextSize(h,0,len(s),6.)
		w=vs.GetTextWidth(h) if hasattr(vs,'GetTextWidth') else 0
		if w>0: vs.SetTextSize(h,0,len(s),max(3.,min(18.,6.*alvo*K/w)))
		saida.append(h); return h
	def flat(t):
		o=[]
		for x in (t if isinstance(t,(tuple,list)) else [t]): o+=flat(x) if isinstance(x,(tuple,list)) else [x]
		return o
	CAT=catalogo('''
ARCELORMITTAL|L 40x3|L 40x3|1,84
ARCELORMITTAL|L 40x4|L 40x4|2,42
ARCELORMITTAL|L 40x5|L 40x5|2,97
ARCELORMITTAL|L 45x3|L 45x3|2,09
ARCELORMITTAL|L 45x4|L 45x4|2,74
ARCELORMITTAL|L 45x5|L 45x5|3,38
ARCELORMITTAL|L 45x6|L 45x6|4,07
ARCELORMITTAL|L 50x3|L 50x3|2,33
ARCELORMITTAL|L 50x4|L 50x4|3,06
ARCELORMITTAL|L 50x5|L 50x5|3,77
ARCELORMITTAL|L 50x6|L 50x6|4,47
ARCELORMITTAL|L 60x4|L 60x4|3,7
ARCELORMITTAL|L 60x5|L 60x5|4,57
ARCELORMITTAL|L 60x6|L 60x6|5,42
ARCELORMITTAL|L 65x4|L 65x4|4,03
ARCELORMITTAL|L 65x5|L 65x5|4,98
ARCELORMITTAL|L 65x6|L 65x6|5,91
ARCELORMITTAL|L 75x5|L 75x5|5,71
ARCELORMITTAL|L 75x6|L 75x6|6,87
ARCELORMITTAL|L 75x7|L 75x7|7,92
ARCELORMITTAL|L 75x8|L 75x8|8,95
ARCELORMITTAL|L 75x9|L 75x9|10,03
ARCELORMITTAL|L 75x10|L 75x10|11
ARCELORMITTAL|L 90x6|L 90x6|8,3
ARCELORMITTAL|L 90x7|L 90x7|9,6
ARCELORMITTAL|L 90x8|L 90x8|10,9
ARCELORMITTAL|L 90x9|L 90x9|12,2
ARCELORMITTAL|L 90x10|L 90x10|13,4
ARCELORMITTAL|L 100x6|L 100x6|9,3
ARCELORMITTAL|L 100x7|L 100x7|10,7
ARCELORMITTAL|L 100x8|L 100x8|12,2
ARCELORMITTAL|L 100x9|L 100x9|13,49
ARCELORMITTAL|L 100x10|L 100x10|15
ARCELORMITTAL|L 100x12|L 100x12|17,8
ARCELORMITTAL|L 12,7x3,17|L 12,7x3,17|0,55
ARCELORMITTAL|L 15,87x2,5|L 15,87x2,5|0,57
ARCELORMITTAL|L 15,87x3,17|L 15,87x3,17|0,71
ARCELORMITTAL|L 19,05x2,5|L 19,05x2,5|0,7
ARCELORMITTAL|L 19,05x3,17|L 19,05x3,17|0,87
ARCELORMITTAL|L 22,22x3,17|L 22,22x3,17|1,04
ARCELORMITTAL|L 25,4x3,17|L 25,4x3,17|1,19
ARCELORMITTAL|L 25,4x4,76|L 25,4x4,76|1,73
ARCELORMITTAL|L 25,4x6,35|L 25,4x6,35|2,22
ARCELORMITTAL|L 31,75x3,17|L 31,75x3,17|1,53
ARCELORMITTAL|L 31,75x4,76|L 31,75x4,76|2,22
ARCELORMITTAL|L 31,75x6,35|L 31,75x6,35|2,86
ARCELORMITTAL|L 38,1x3,17|L 38,1x3,17|1,84
ARCELORMITTAL|L 38,1x4,76|L 38,1x4,76|2,69
ARCELORMITTAL|L 38,1x6,35|L 38,1x6,35|3,5
ARCELORMITTAL|L 44,45x3,17|L 44,45x3,17|2,16
ARCELORMITTAL|L 44,45x4,76|L 44,45x4,76|3,17
ARCELORMITTAL|L 44,45x6,35|L 44,45x6,35|4,14
ARCELORMITTAL|L 50,8x3,17|L 50,8x3,17|2,46
ARCELORMITTAL|L 50,8x4,76|L 50,8x4,76|3,63
ARCELORMITTAL|L 50,8x6,35|L 50,8x6,35|4,75
ARCELORMITTAL|L 50,8x7,94|L 50,8x7,94|5,83
ARCELORMITTAL|L 50,8x9,53|L 50,8x9,53|6,99
ARCELORMITTAL|L 63,5x4,76|L 63,5x4,76|4,57
ARCELORMITTAL|L 63,5x6,35|L 63,5x6,35|6,1
ARCELORMITTAL|L 63,5x7,94|L 63,5x7,94|7,45
ARCELORMITTAL|L 63,5x9,53|L 63,5x9,53|8,78
ARCELORMITTAL|L 76,2x4,76|L 76,2x4,76|5,52
ARCELORMITTAL|L 76,2x6,35|L 76,2x6,35|7,29
ARCELORMITTAL|L 76,2x7,94|L 76,2x7,94|9,07
ARCELORMITTAL|L 76,2x9,53|L 76,2x9,53|10,71
ARCELORMITTAL|L 76,2x12,7|L 76,2x12,7|14
ARCELORMITTAL|L 88,9x6,35|L 88,9x6,35|8,62
ARCELORMITTAL|L 88,9x7,94|L 88,9x7,94|10,71
ARCELORMITTAL|L 88,9x9,53|L 88,9x9,53|12,65
ARCELORMITTAL|L 101,6x6,35|L 101,6x6,35|9,82
ARCELORMITTAL|L 101,6x7,94|L 101,6x7,94|12,23
ARCELORMITTAL|L 101,6x9,53|L 101,6x9,53|14,58
ARCELORMITTAL|L 101,6x12,7|L 101,6x12,7|19,05
ARCELORMITTAL|L 101,6x15,87|L 101,6x15,87|23,36
ARCELORMITTAL|L 127x7,94|L 127x7,94|15,33
ARCELORMITTAL|L 127x9,53|L 127x9,53|18,31
ARCELORMITTAL|L 127x12,7|L 127x12,7|24,11
ARCELORMITTAL|U 76,2 x 6,1|UL 76,2x35,81x4,32x7,11|6,1
ARCELORMITTAL|U 76,2 x 7,44|UL 76,2x38,05x6,55x7,12|7,44
ARCELORMITTAL|U 101,6 x 8,04|UL 101,6x40,23x4,57x7,85|8,04
ARCELORMITTAL|U 101,6 x 9,3|UL 101,6x41,83x6,27x7,7|9,3
ARCELORMITTAL|U 152,4 x 12,2|UL 152,4x48,77x5,08x8,93|12,2
ARCELORMITTAL|U 152,4 x 15,62|UL 152,4x51,66x7,98x8,86|15,62
ARCELORMITTAL|U 45x17x2|U 45x17x2|1,11
ARCELORMITTAL|U 45x17x2,25|U 45x17x2,25|1,24
ARCELORMITTAL|U 45x17x2,65|U 45x17x2,65|1,42
ARCELORMITTAL|U 45x17x3|U 45x17x3|1,58
ARCELORMITTAL|U 50x25x2|U 50x25x2|1,45
ARCELORMITTAL|U 50x25x2,25|U 50x25x2,25|1,61
ARCELORMITTAL|U 50x25x2,65|U 50x25x2,65|1,85
ARCELORMITTAL|U 50x25x3|U 50x25x3|2,07
ARCELORMITTAL|U 68x30x2|U 68x30x2|1,88
ARCELORMITTAL|U 68x30x2,25|U 68x30x2,25|2,1
ARCELORMITTAL|U 68x30x2,65|U 68x30x2,65|2,43
ARCELORMITTAL|U 68x30x3|U 68x30x3|2,73
ARCELORMITTAL|U 75x40x2|U 75x40x2|2,3
ARCELORMITTAL|U 75x40x2,25|U 75x40x2,25|2,58
ARCELORMITTAL|U 75x40x2,65|U 75x40x2,65|3
ARCELORMITTAL|U 75x40x3|U 75x40x3|3,37
ARCELORMITTAL|U 92x30x2|U 92x30x2|2,27
ARCELORMITTAL|U 92x30x2,25|U 92x30x2,25|2,53
ARCELORMITTAL|U 92x30x2,65|U 92x30x2,65|2,93
ARCELORMITTAL|U 92x30x3|U 92x30x3|3,3
ARCELORMITTAL|U 98x25x2|U 98x25x2|2,2
ARCELORMITTAL|U 98x25x2,25|U 98x25x2,25|2,45
ARCELORMITTAL|U 98x25x2,65|U 98x25x2,65|2,85
ARCELORMITTAL|U 98x25x3|U 98x25x3|3,2
ARCELORMITTAL|U 100x40x2|U 100x40x2|2,7
ARCELORMITTAL|U 100x40x2,25|U 100x40x2,25|3,02
ARCELORMITTAL|U 100x40x2,65|U 100x40x2,65|3,52
ARCELORMITTAL|U 100x40x3|U 100x40x3|3,95
ARCELORMITTAL|U 100x50x2|U 100x50x2|3,02
ARCELORMITTAL|U 100x50x2,25|U 100x50x2,25|3,37
ARCELORMITTAL|U 100x50x2,65|U 100x50x2,65|3,93
ARCELORMITTAL|U 100x50x3|U 100x50x3|4,43
ARCELORMITTAL|U 120x30x2|U 120x30x2|2,7
ARCELORMITTAL|U 120x30x2,25|U 120x30x2,25|3,02
ARCELORMITTAL|U 120x30x2,65|U 120x30x2,65|3,52
ARCELORMITTAL|U 120x30x3|U 120x30x3|3,95
ARCELORMITTAL|U 120x40x2|U 120x40x2|3,02
ARCELORMITTAL|U 120x40x2,25|U 120x40x2,25|3,37
ARCELORMITTAL|U 120x40x2,65|U 120x40x2,65|3,93
ARCELORMITTAL|U 120x40x3|U 120x40x3|4,43
ARCELORMITTAL|U 127x50x2|U 127x50x2|3,43
ARCELORMITTAL|U 127x50x2,25|U 127x50x2,25|3,85
ARCELORMITTAL|U 127x50x2,65|U 127x50x2,65|4,5
ARCELORMITTAL|U 127x50x3|U 127x50x3|5,07
ARCELORMITTAL|U 150x50x2|U 150x50x2|3,8
ARCELORMITTAL|U 150x50x2,25|U 150x50x2,25|4,25
ARCELORMITTAL|U 150x50x2,65|U 150x50x2,65|4,97
ARCELORMITTAL|U 150x50x3|U 150x50x3|5,6
ARCELORMITTAL|U 150x60x2|U 150x60x2|4,12
ARCELORMITTAL|U 150x60x2,25|U 150x60x2,25|4,62
ARCELORMITTAL|U 150x60x2,65|U 150x60x2,65|5,38
ARCELORMITTAL|U 150x60x3|U 150x60x3|6,08
ARCELORMITTAL|U 200x50x2|U 200x50x2|4,58
ARCELORMITTAL|U 200x50x2,25|U 200x50x2,25|5,13
ARCELORMITTAL|U 200x50x2,65|U 200x50x2,65|6,02
ARCELORMITTAL|U 200x50x3|U 200x50x3|6,78
ARCELORMITTAL|U 200x75x2|U 200x75x2|5,37
ARCELORMITTAL|U 200x75x2,25|U 200x75x2,25|6,02
ARCELORMITTAL|U 200x75x2,65|U 200x75x2,65|7,05
ARCELORMITTAL|U 200x75x3|U 200x75x3|7,97
ARCELORMITTAL|U 300x75x2|U 300x75x2|6,93
ARCELORMITTAL|U 300x75x2,25|U 300x75x2,25|7,78
ARCELORMITTAL|U 300x75x2,65|U 300x75x2,65|9,13
ARCELORMITTAL|U 300x75x3|U 300x75x3|10,32
ARCELORMITTAL|Ue 50x25x10x2|Ue 50x25x10x2|1,63
ARCELORMITTAL|Ue 50x25x10x2,25|Ue 50x25x10x2,25|1,8
ARCELORMITTAL|Ue 50x25x10x2,65|Ue 50x25x10x2,65|2,12
ARCELORMITTAL|Ue 50x25x10x3|Ue 50x25x10x3|2,4
ARCELORMITTAL|Ue 70x40x17x2|Ue 70x40x17x2|2,57
ARCELORMITTAL|Ue 70x40x17x2,25|Ue 70x40x17x2,25|2,92
ARCELORMITTAL|Ue 70x40x17x2,65|Ue 70x40x17x2,65|3,3
ARCELORMITTAL|Ue 70x40x17x3|Ue 70x40x17x3|3,7
ARCELORMITTAL|Ue 75x25x15x2|Ue 75x25x15x2|2,18
ARCELORMITTAL|Ue 75x25x15x2,25|Ue 75x25x15x2,25|2,42
ARCELORMITTAL|Ue 75x25x15x2,65|Ue 75x25x15x2,65|2,78
ARCELORMITTAL|Ue 75x25x15x3|Ue 75x25x15x3|3,15
ARCELORMITTAL|Ue 75x40x15x2|Ue 75x40x15x2|2,65
ARCELORMITTAL|Ue 75x40x15x2,25|Ue 75x40x15x2,25|2,95
ARCELORMITTAL|Ue 75x40x15x2,65|Ue 75x40x15x2,65|3,42
ARCELORMITTAL|Ue 75x40x15x3|Ue 75x40x15x3|3,87
ARCELORMITTAL|Ue 90x60x20x2|Ue 90x60x20x2|3,67
ARCELORMITTAL|Ue 90x60x20x2,25|Ue 90x60x20x2,25|4,1
ARCELORMITTAL|Ue 90x60x20x2,65|Ue 90x60x20x2,65|4,77
ARCELORMITTAL|Ue 90x60x20x3|Ue 90x60x20x3|5,32
ARCELORMITTAL|Ue 100x40x15x2|Ue 100x40x15x2|3,05
ARCELORMITTAL|Ue 100x40x15x2,25|Ue 100x40x15x2,25|3,38
ARCELORMITTAL|Ue 100x40x15x2,65|Ue 100x40x15x2,65|3,95
ARCELORMITTAL|Ue 100x40x15x3|Ue 100x40x15x3|4,47
ARCELORMITTAL|Ue 100x50x17x2|Ue 100x50x17x2|3,42
ARCELORMITTAL|Ue 100x50x17x2,25|Ue 100x50x17x2,25|3,82
ARCELORMITTAL|Ue 100x50x17x2,65|Ue 100x50x17x2,65|4,45
ARCELORMITTAL|Ue 100x50x17x3|Ue 100x50x17x3|5,03
ARCELORMITTAL|Ue 127x25x15x2|Ue 127x25x15x2|3
ARCELORMITTAL|Ue 127x25x15x2,25|Ue 127x25x15x2,25|3,33
ARCELORMITTAL|Ue 127x25x15x2,65|Ue 127x25x15x2,65|3,87
ARCELORMITTAL|Ue 127x25x15x3|Ue 127x25x15x3|4,38
ARCELORMITTAL|Ue 127x50x17x2|Ue 127x50x17x2|3,85
ARCELORMITTAL|Ue 127x50x17x2,25|Ue 127x50x17x2,25|4,3
ARCELORMITTAL|Ue 127x50x17x2,65|Ue 127x50x17x2,65|5
ARCELORMITTAL|Ue 127x50x17x3|Ue 127x50x17x3|5,65
ARCELORMITTAL|Ue 150x50x17x2|Ue 150x50x17x2|4,2
ARCELORMITTAL|Ue 150x50x17x2,25|Ue 150x50x17x2,25|4,7
ARCELORMITTAL|Ue 150x50x17x2,65|Ue 150x50x17x2,65|5,5
ARCELORMITTAL|Ue 150x50x17x3|Ue 150x50x17x3|6,22
ARCELORMITTAL|Ue 150x60x20x2|Ue 150x60x20x2|4,62
ARCELORMITTAL|Ue 150x60x20x2,25|Ue 150x60x20x2,25|5,15
ARCELORMITTAL|Ue 150x60x20x2,65|Ue 150x60x20x2,65|6,02
ARCELORMITTAL|Ue 150x60x20x3|Ue 150x60x20x3|6,78
ARCELORMITTAL|Ue 200x75x25x2|Ue 200x75x25x2|5,98
ARCELORMITTAL|Ue 200x75x25x2,25|Ue 200x75x25x2,25|6,72
ARCELORMITTAL|Ue 200x75x25x2,65|Ue 200x75x25x2,65|7,82
ARCELORMITTAL|Ue 200x75x25x3|Ue 200x75x25x3|8,85
ARCELORMITTAL|Ue 210x30x15x2|Ue 210x30x15x2|4,47
ARCELORMITTAL|Ue 210x30x15x2,25|Ue 210x30x15x2,25|4,98
ARCELORMITTAL|Ue 210x30x15x2,65|Ue 210x30x15x2,65|5,8
ARCELORMITTAL|Ue 210x30x15x3|Ue 210x30x15x3|6,5
ARCELORMITTAL|Ue 250x75x25x2|Ue 250x75x25x2|6,75
ARCELORMITTAL|Ue 250x75x25x2,25|Ue 250x75x25x2,25|7,6
ARCELORMITTAL|Ue 250x75x25x2,65|Ue 250x75x25x2,65|8,82
ARCELORMITTAL|Ue 250x75x25x3|Ue 250x75x25x3|9,98
ARCELORMITTAL|Ue 300x75x25x2|Ue 300x75x25x2|7,5
ARCELORMITTAL|Ue 300x75x25x2,25|Ue 300x75x25x2,25|8,45
ARCELORMITTAL|Ue 300x75x25x2,65|Ue 300x75x25x2,65|9,9
ARCELORMITTAL|Ue 300x75x25x3|Ue 300x75x25x3|11,22
GERDAU|W 610x174,0|616x325x14,0x21,6|174,0
GERDAU|W 610x155,0|611x324x12,7x19,0|155,0
GERDAU|W 610x140,0|617x230x13,1x22,2|140,0
GERDAU|W 610x125,0|612x229x11,9x19,6|125,0
GERDAU|W 610x113,0|608x228x11,2x17,3|113,0
GERDAU|W 610x101,0|603x228x10,5x14,9|101,0
GERDAU|W 530x109,0|539x211x11,6x18,8|109,0
GERDAU|W 530x101,0|537x210x10,9x17,4|101,0
GERDAU|W 530x92,0|533x209x10,2x15,6|92,0
GERDAU|W 530x85,0|535x166x10,3x16,5|85,0
GERDAU|W 530x82,0|528x209x9,5x13,3|82,0
GERDAU|W 530x74,0|529x166x9,7x13,6|74,0
GERDAU|W 530x72,0|524x207x9,0x10,9|72,0
GERDAU|W 530x66,0|525x165x8,9x11,4|66,0
GERDAU|W 460x106,0|469x194x12,6x20,6|106,0
GERDAU|W 460x97,0|466x193x11,4x19,0|97,0
GERDAU|W 460x89,0|463x192x10,5x17,7|89,0
GERDAU|W 460x82,0|460x191x9,9x16,0|82,0
GERDAU|W 460x74,0|457x190x9,0x14,5|74,0
GERDAU|W 460x68,0|459x154x9,1x15,4|68,0
GERDAU|W 460x60,0|455x153x8,0x13,3|60,0
GERDAU|W 460x52,0|450x152x7,6x10,8|52,0
GERDAU|W 410x85,0|417x181x10,9x18,2|85,0
GERDAU|W 410x75,0|413x180x9,7x16,0|75,0
GERDAU|W 410x67,0|410x179x8,8x14,4|67,0
GERDAU|W 410x60,0|407x178x7,7x12,8|60,0
GERDAU|W 410x53,0|403x177x7,5x10,9|53,0
GERDAU|W 410x46,1|403x140x7,0x11,2|46,1
GERDAU|W 410x38,8|399x140x6,4x8,8|38,8
GERDAU|W 360x122,0 (H)|363x257x13,0x21,7|122,0
GERDAU|W 360x110,0 (H)|360x256x11,4x19,9|110,0
GERDAU|W 360x101,0 (H)|357x255x10,5x18,3|101,0
GERDAU|W 360x91,0 (H)|353x254x9,5x16,4|91,0
GERDAU|W 360x79,0|354x205x9,4x16,8|79,0
GERDAU|W 360x72,0|350x204x8,6x15,1|72,0
GERDAU|W 360x64,0|347x203x7,7x13,5|64,0
GERDAU|W 360x58,0|358x172x7,9x13,1|58,0
GERDAU|W 360x51,0|355x171x7,2x11,6|51,0
GERDAU|W 360x44,6|352x171x6,9x9,8|44,6
GERDAU|W 360x39,0|353x128x6,5x10,7|39,0
GERDAU|W 360x32,9|349x127x5,8x8,5|32,9
GERDAU|HP 310x125,0 (H)|312x312x17,4x17,4|125,0
GERDAU|W 310x117,0 (H)|314x307x11,9x18,7|117,0
GERDAU|HP 310x110,0 (H)|308x310x15,4x15,5|110,0
GERDAU|W 310x107,0 (H)|311x306x10,9x17,0|107,0
GERDAU|W 310x97,0 (H)|308x305x9,9x15,4|97,0
GERDAU|HP 310x93,0 (H)|303x308x13,1x13,1|93,0
GERDAU|HP 310x79,0 (H)|299x306x11,0x11,0|79,0
GERDAU|W 310x52,0|317x167x7,6x13,2|52,0
GERDAU|W 310x44,5|313x166x6,6x11,2|44,5
GERDAU|W 310x38,7|310x165x5,8x9,7|38,7
GERDAU|W 310x32,7|313x102x6,6x10,8|32,7
GERDAU|W 310x28,3|309x102x6,0x8,9|28,3
GERDAU|W 310x23,8|305x101x5,6x6,7|23,8
GERDAU|W 310x21,0|303x101x5,1x5,7|21,0
GERDAU|W 250x115,0 (H)|269x259x13,5x22,1|115,0
GERDAU|W 250x101,0 (H)|264x257x11,9x19,6|101,0
GERDAU|W 250x89,0 (H)|260x256x10,7x17,3|89,0
GERDAU|HP 250x85,0 (H)|254x260x14,4x14,4|85,0
GERDAU|W 250x80,0 (H)|256x255x9,4x15,6|80,0
GERDAU|W 250x73,0 (H)|253x254x8,6x14,2|73,0
GERDAU|HP 250x62,0 (H)|246x256x10,5x10,7|62,0
GERDAU|W 250x44,8|266x148x7,6x13,0|44,8
GERDAU|W 250x38,5|262x147x6,6x11,2|38,5
GERDAU|W 250x32,7|258x146x6,1x9,1|32,7
GERDAU|W 250x28,4|260x102x6,4x10,0|28,4
GERDAU|W 250x25,3|257x102x6,1x8,4|25,3
GERDAU|W 250x22,3|254x102x5,8x6,9|22,3
GERDAU|W 250x17,9|251x101x4,8x5,3|17,9
GERDAU|W 200x86,0 (H)|222x209x13,0x20,6|86,0
GERDAU|W 200x71,0 (H)|216x206x10,2x17,4|71,0
GERDAU|W 200x59,0 (H)|210x205x9,1x14,2|59,0
GERDAU|HP 200x53,0 (H)|204x207x11,3x11,3|53,0
GERDAU|W 200x52,0 (H)|206x204x7,9x12,6|52,0
GERDAU|W 200x46,1 (H)|203x203x7,2x11,0|46,1
GERDAU|W 200x41,7 (H)|205x166x7,2x11,8|41,7
GERDAU|W 200x35,9 (H)|201x165x6,2x10,2|35,9
GERDAU|W 200x31,3|210x134x6,4x10,2|31,3
GERDAU|W 200x26,6|207x133x5,8x8,4|26,6
GERDAU|W 200x22,5|206x102x6,2x8,0|22,5
GERDAU|W 200x19,3|203x102x5,8x6,5|19,3
GERDAU|W 200x15,0|200x100x4,3x5,2|15,0
GERDAU|W 150x37,1 (H)|162x154x8,1x11,6|37,1
GERDAU|W 150x29,8 (H)|157x153x6,6x9,3|29,8
GERDAU|W 150x24,0|160x102x6,6x10,3|24,0
GERDAU|W 150x22,5 (H)|152x152x5,8x6,6|22,5
GERDAU|W 150x18,0|153x102x5,8x7,1|18,0
GERDAU|W 150x13,0|148x100x4,3x4,9|13,0
''')
	L_VIGA=['W 150x13,0 - 13,0 kg/m (Gerdau)', 'W 200x15,0 - 15,0 kg/m (Gerdau)', 'W 250x17,9 - 17,9 kg/m (Gerdau)', 'W 150x18,0 - 18,0 kg/m (Gerdau)', 'W 200x19,3 - 19,3 kg/m (Gerdau)', 'W 310x21,0 - 21,0 kg/m (Gerdau)', 'W 250x22,3 - 22,3 kg/m (Gerdau)', 'W 200x22,5 - 22,5 kg/m (Gerdau)', 'W 150x22,5 (H) - 22,5 kg/m (Gerdau)', 'W 310x23,8 - 23,8 kg/m (Gerdau)', 'W 150x24,0 - 24,0 kg/m (Gerdau)', 'W 250x25,3 - 25,3 kg/m (Gerdau)', 'W 200x26,6 - 26,6 kg/m (Gerdau)', 'W 310x28,3 - 28,3 kg/m (Gerdau)', 'W 250x28,4 - 28,4 kg/m (Gerdau)', 'W 150x29,8 (H) - 29,8 kg/m (Gerdau)', 'W 200x31,3 - 31,3 kg/m (Gerdau)', 'W 310x32,7 - 32,7 kg/m (Gerdau)', 'W 250x32,7 - 32,7 kg/m (Gerdau)', 'W 360x32,9 - 32,9 kg/m (Gerdau)', 'W 200x35,9 (H) - 35,9 kg/m (Gerdau)', 'W 150x37,1 (H) - 37,1 kg/m (Gerdau)', 'W 250x38,5 - 38,5 kg/m (Gerdau)', 'W 310x38,7 - 38,7 kg/m (Gerdau)', 'W 410x38,8 - 38,8 kg/m (Gerdau)', 'W 360x39,0 - 39,0 kg/m (Gerdau)', 'W 200x41,7 (H) - 41,7 kg/m (Gerdau)', 'W 310x44,5 - 44,5 kg/m (Gerdau)', 'W 360x44,6 - 44,6 kg/m (Gerdau)', 'W 250x44,8 - 44,8 kg/m (Gerdau)', 'W 410x46,1 - 46,1 kg/m (Gerdau)', 'W 200x46,1 (H) - 46,1 kg/m (Gerdau)', 'W 360x51,0 - 51,0 kg/m (Gerdau)', 'W 460x52,0 - 52,0 kg/m (Gerdau)', 'W 310x52,0 - 52,0 kg/m (Gerdau)', 'W 200x52,0 (H) - 52,0 kg/m (Gerdau)', 'W 410x53,0 - 53,0 kg/m (Gerdau)', 'W 360x58,0 - 58,0 kg/m (Gerdau)', 'W 200x59,0 (H) - 59,0 kg/m (Gerdau)', 'W 460x60,0 - 60,0 kg/m (Gerdau)', 'W 410x60,0 - 60,0 kg/m (Gerdau)', 'W 360x64,0 - 64,0 kg/m (Gerdau)', 'W 530x66,0 - 66,0 kg/m (Gerdau)', 'W 410x67,0 - 67,0 kg/m (Gerdau)', 'W 460x68,0 - 68,0 kg/m (Gerdau)', 'W 200x71,0 (H) - 71,0 kg/m (Gerdau)', 'W 530x72,0 - 72,0 kg/m (Gerdau)', 'W 360x72,0 - 72,0 kg/m (Gerdau)', 'W 250x73,0 (H) - 73,0 kg/m (Gerdau)', 'W 530x74,0 - 74,0 kg/m (Gerdau)', 'W 460x74,0 - 74,0 kg/m (Gerdau)', 'W 410x75,0 - 75,0 kg/m (Gerdau)', 'W 360x79,0 - 79,0 kg/m (Gerdau)', 'W 250x80,0 (H) - 80,0 kg/m (Gerdau)', 'W 530x82,0 - 82,0 kg/m (Gerdau)', 'W 460x82,0 - 82,0 kg/m (Gerdau)', 'W 530x85,0 - 85,0 kg/m (Gerdau)', 'W 410x85,0 - 85,0 kg/m (Gerdau)', 'W 200x86,0 (H) - 86,0 kg/m (Gerdau)', 'W 460x89,0 - 89,0 kg/m (Gerdau)', 'W 250x89,0 (H) - 89,0 kg/m (Gerdau)']
	L_TERCA=['U 75x40x2 - 2,3 kg/m (Arcelor)', 'U 75x40x2,65 - 3 kg/m (Arcelor)', 'U 75x40x3 - 3,37 kg/m (Arcelor)', 'U 100x40x2 - 2,7 kg/m (Arcelor)', 'U 100x40x2,65 - 3,52 kg/m (Arcelor)', 'U 100x40x3 - 3,95 kg/m (Arcelor)', 'U 100x50x2 - 3,02 kg/m (Arcelor)', 'U 100x50x2,65 - 3,93 kg/m (Arcelor)', 'U 100x50x3 - 4,43 kg/m (Arcelor)', 'U 120x40x2 - 3,02 kg/m (Arcelor)', 'U 120x40x2,65 - 3,93 kg/m (Arcelor)', 'U 120x40x3 - 4,43 kg/m (Arcelor)', 'U 127x50x2 - 3,43 kg/m (Arcelor)', 'U 127x50x2,65 - 4,5 kg/m (Arcelor)', 'U 127x50x3 - 5,07 kg/m (Arcelor)', 'U 150x50x2 - 3,8 kg/m (Arcelor)', 'U 150x50x2,65 - 4,97 kg/m (Arcelor)', 'U 150x50x3 - 5,6 kg/m (Arcelor)', 'U 150x60x2 - 4,12 kg/m (Arcelor)', 'U 150x60x2,65 - 5,38 kg/m (Arcelor)', 'U 150x60x3 - 6,08 kg/m (Arcelor)', 'U 200x50x2 - 4,58 kg/m (Arcelor)', 'U 200x50x2,65 - 6,02 kg/m (Arcelor)', 'U 200x50x3 - 6,78 kg/m (Arcelor)', 'U 200x75x2 - 5,37 kg/m (Arcelor)', 'U 200x75x2,65 - 7,05 kg/m (Arcelor)', 'U 200x75x3 - 7,97 kg/m (Arcelor)', 'U 300x75x2 - 6,93 kg/m (Arcelor)', 'U 300x75x2,65 - 9,13 kg/m (Arcelor)', 'U 300x75x3 - 10,32 kg/m (Arcelor)', 'Ue 75x40x15x2 - 2,65 kg/m (Arcelor)', 'Ue 75x40x15x2,65 - 3,42 kg/m (Arcelor)', 'Ue 75x40x15x3 - 3,87 kg/m (Arcelor)', 'Ue 90x60x20x2 - 3,67 kg/m (Arcelor)', 'Ue 90x60x20x2,65 - 4,77 kg/m (Arcelor)', 'Ue 90x60x20x3 - 5,32 kg/m (Arcelor)', 'Ue 100x40x15x2 - 3,05 kg/m (Arcelor)', 'Ue 100x40x15x2,65 - 3,95 kg/m (Arcelor)', 'Ue 100x40x15x3 - 4,47 kg/m (Arcelor)', 'Ue 100x50x17x2 - 3,42 kg/m (Arcelor)', 'Ue 100x50x17x2,65 - 4,45 kg/m (Arcelor)', 'Ue 100x50x17x3 - 5,03 kg/m (Arcelor)', 'Ue 127x50x17x2 - 3,85 kg/m (Arcelor)', 'Ue 127x50x17x2,65 - 5 kg/m (Arcelor)', 'Ue 127x50x17x3 - 5,65 kg/m (Arcelor)', 'Ue 150x50x17x2 - 4,2 kg/m (Arcelor)', 'Ue 150x50x17x2,65 - 5,5 kg/m (Arcelor)', 'Ue 150x50x17x3 - 6,22 kg/m (Arcelor)', 'Ue 150x60x20x2 - 4,62 kg/m (Arcelor)', 'Ue 150x60x20x2,65 - 6,02 kg/m (Arcelor)', 'Ue 150x60x20x3 - 6,78 kg/m (Arcelor)', 'Ue 200x75x25x2 - 5,98 kg/m (Arcelor)', 'Ue 200x75x25x2,65 - 7,82 kg/m (Arcelor)', 'Ue 200x75x25x3 - 8,85 kg/m (Arcelor)', 'Ue 250x75x25x2 - 6,75 kg/m (Arcelor)', 'Ue 250x75x25x2,65 - 8,82 kg/m (Arcelor)', 'Ue 250x75x25x3 - 9,98 kg/m (Arcelor)', 'Ue 300x75x25x2 - 7,5 kg/m (Arcelor)', 'Ue 300x75x25x2,65 - 9,9 kg/m (Arcelor)', 'Ue 300x75x25x3 - 11,22 kg/m (Arcelor)']
	L_CONTRA=['BR 9,5 - 0,56 kg/m', 'BR 12,7 - 0,99 kg/m', 'BR 15,9 - 1,56 kg/m', 'BR 19,1 - 2,25 kg/m', 'BR 22,2 - 3,04 kg/m', 'BR 25,4 - 3,98 kg/m', 'L 40x3 - 1,84 kg/m (Arcelor)', 'L 40x4 - 2,42 kg/m (Arcelor)', 'L 40x5 - 2,97 kg/m (Arcelor)', 'L 45x3 - 2,09 kg/m (Arcelor)', 'L 45x4 - 2,74 kg/m (Arcelor)', 'L 45x5 - 3,38 kg/m (Arcelor)', 'L 45x6 - 4,07 kg/m (Arcelor)', 'L 50x3 - 2,33 kg/m (Arcelor)', 'L 50x4 - 3,06 kg/m (Arcelor)', 'L 50x5 - 3,77 kg/m (Arcelor)', 'L 50x6 - 4,47 kg/m (Arcelor)', 'L 60x4 - 3,7 kg/m (Arcelor)', 'L 60x5 - 4,57 kg/m (Arcelor)', 'L 60x6 - 5,42 kg/m (Arcelor)', 'L 65x4 - 4,03 kg/m (Arcelor)', 'L 65x5 - 4,98 kg/m (Arcelor)', 'L 65x6 - 5,91 kg/m (Arcelor)', 'L 75x5 - 5,71 kg/m (Arcelor)', 'L 75x6 - 6,87 kg/m (Arcelor)']
	def recebe(porta):
		"dados do no anterior; None se nada estiver ligado"
		v=porta.value
		while isinstance(v,(list,tuple)): v=v[0] if v else None
		return dict(v) if isinstance(v,dict) else None
	pa=self.Params; DE=recebe(pa.entra); OV={}; EX={}; NSP=1; er=''
	if DE:
		er=DE.get('erro') or ('' if DE.get('vao') else 'ligue a saida Dados da Tesoura')
		if not er:      # medidas dos nos anteriores valem no lugar dos campos
			NSP=max(1,DE['filas']-1); OV={'a02_vao':DE['vao'],'a04_modulos':max(1,DE['porticos']-1),'a05_espac':DE['espac'],'a06_hpilar':DE['hpilar'],'a07_cota':DE['cota']}; EX={'hult':DE['hult']*1000}
			if DE['meio'] is not None: OV['a08_meio']=DE['meio']
			if DE['porticos']<2: er='use 2 ou mais porticos no no Base e pilares'
			elif DE.get('tesoura'):
				if DE['formato'] in('Mansarda','Alpendre') or DE['lant']: er='tercas ainda nao acompanham mansarda, alpendre e lanternim'
				OV.update({'a01_forma':1 if DE['formato']=='Meia agua' else 0,'a03_incl':DE['incl']*100,'b01_viga':0,'b02_h0':DE['h0'],'b03_topo':DE['topo']}); EX.update(cume=DE['cume'],X=DE['X'],eixo=DE['eixo'],incl_inf=DE['incl_inf'])
			else: OV['b01_viga']=1
			if not DE.get('tesoura') and int(pa.a01_forma.value)==1 and abs(DE['hult']-DE['hpilar'])>.001: OV['a03_incl']=(DE['hult']-DE['hpilar'])/DE['vao']*100
	v_=lambda p: float(OV.get(p,getattr(pa,p).value)); n_=lambda p: int(OV.get(p,getattr(pa,p).value))
	def escolha(op,lista,outro=None):
		tx=str(outro.value or '').strip() if outro else ''
		if not tx: i=int(op.value); tx=lista[i if 0<=i<len(lista) else 0]
		return do_catalogo(CAT,tx) or secao(tx)
	try:
		if er: raise ValueError(er)
		VG=n_('b01_viga')==1; VI=escolha(pa.b04_vperfil,L_VIGA,pa.b05_voutro) if VG else None; mis=v_('b06_misula') if VG else 0.
		if VG and 'tw' not in VI: raise ValueError('Viga de portico: use perfil W ou HP da lista')
		if v_('a08_meio')<0 or v_('b03_topo')<0 or n_('d02_mcada')<1 or n_('e02_xpain')<1 or not 0<=n_('c06_corr')<=5 or not 300<=v_('c05_dmax')<=5000 or not 300<=v_('f03_ldist')<=6000: raise ValueError('Confira distancias de tercas e longarinas, correntes (0 a 5) e quantidades')
		R=dict(pecas=[],grupos={},peso=0.,area=0.)
		for sp in range(NSP):      # filas de pilares a mais: naves lado a lado
			r_=galpao(v_('a02_vao')*1000,v_('a03_incl')/100,n_('a04_modulos'),v_('a05_espac')*1000,v_('a06_hpilar')*1000,v_('b02_h0'),v_('a08_meio'),n_('a01_forma')==1,VI,mis,escolha(pa.c02_tperfil,L_TERCA,pa.c03_toutro) if pa.c01_tem.value else None,max(0,n_('c04_paineis')),v_('c05_dmax'),v_('b03_topo'),n_('c06_corr'),escolha(pa.c07_cperfil,L_CONTRA),escolha(pa.d03_mperfil,L_CONTRA) if pa.d01_mao.value else None,n_('d02_mcada'),escolha(pa.e03_xcperfil,L_CONTRA) if n_('e01_xcob') else None,VAOS_X[n_('e01_xcob')],n_('e02_xpain'),escolha(pa.e05_xvperfil,L_CONTRA) if n_('e04_xver') else None,VAOS_X[n_('e04_xver')],escolha(pa.f02_lperfil,L_TERCA) if pa.f01_longa.value else None,v_('f03_ldist'),False,False,0.,v_('a07_cota')*1000,lados=(sp==0,sp==NSP-1),**EX)
			for p in r_['pecas']: p['a']=(p['a'][0]+sp*v_('a02_vao')*1000,p['a'][1],p['a'][2]); R['pecas'].append(p)
			for a,g in r_['grupos'].items(): t=R['grupos'].setdefault(a,[0,0.,0.]); R['grupos'][a]=[x+y for x,y in zip(t,g)]
			R['peso']+=r_['peso']; R['area']+=r_['area']; R['comprimento']=r_['comprimento']; R['fech']=dict(r_['fech'],naves=NSP); R['folga']=max(R.get('folga',0.),r_['folga'])
	except ValueError as e:
		texto('GALPAO: '+str(e),8000); pa.obj.value=saida; pa.dados.value={'erro':'corrija o no Galpao'}; return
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
	def posicionar(h,p):
		"leva o solido criado na origem para a posicao da peca"
		u,v,w,a=p['u'],p['v'],p['w'],p['a']; c=flat(vs.Get3DCntr(h)); al=[a[j]*K+u[j]*c[0]+v[j]*c[1]+w[j]*c[2] for j in range(3)]; r=angulos(u,v,w)
		vs.SetRot3D(h,r[0],r[1],r[2],c[0],c[1],c[2]); c=flat(vs.Get3DCntr(h)); vs.Move3DObj(h,al[0]-c[0],al[1]-c[1],al[2]-c[2])
	etiq='G %s x %s m'%(br(v_('a02_vao')),br(R['comprimento']/1000))
	FT={'GERDAU':'Catalogo Perfis Estruturais Gerdau','ARCELORMITTAL':'Catalogos Barras e Perfis e Perfil UDC ArcelorMittal'}
	for p in R['pecas']:
		s=p.get('sec'); fn=p['fn']; PL=[q for q,g in s['polis']] if s else [p['pol']]
		h=solido(PL,0,p['L']); posicionar(h,p); vs.SetClass(h,CL[fn][0]); porclasse(h); vs.SetRecord(h,REC)
		if s: D={'Fabricante':s['fab'],'Perfil':s['nome'],'kg/m':br(s['kgm']),'Altura mm':br(s['ymax']-s['ymin'],1),'Largura mm':br(s['xmax']-s['xmin'],1),'Area cm2':br(s['A']/100,3),'Origem do peso':s['origem'],'Fonte':FT.get(s['fab'],'Medidas informadas'),'Comprimento mm':'%d'%round(p['L'])}
		else: D={'Fabricante':'GENERICO','Perfil':p['nome'],'Origem do peso':'Calculado pelo volume, aco 7,85' if fn=='Misula' else 'Peso por m2 informado','Fonte':'Medidas informadas'}
		for c,t in dict({'Familia':'Galpao','Painel':etiq,'Funcao':fn,'Aco':'A definir no projeto','Peso kg':br(p['kg'],3)},**D).items(): vs.SetRField(h,REC,c,t)
		saida.append(h)
	# sem tracos 2D: em planta aparece o proprio 3D, e nada fica virado para a tela nas isometricas
	NM=lambda fn: next((p['sec']['nome'] for p in R['pecas'] if p['fn']==fn and p.get('sec')),'Sem'); av=[]
	if pa.c01_tem.value and R['folga']>v_('c05_dmax')+30: av.append('Tercas a cada %.2f m, acima do limite de %.2f m: aumente os paineis por agua'%(R['folga']/1000,v_('c05_dmax')/1000))
	F_=[('Telhado',4,('Duas aguas','Meia agua')[n_('a01_forma')]),('Vao m',3,v_('a02_vao')),('Comprimento m',3,R['comprimento']/1000),('Inclinacao %',3,v_('a03_incl')),('Altura do pilar m',3,v_('a06_hpilar')),('Area em planta m2',3,R['area']),('Estrutura principal',4,'Viga de portico '+NM('Viga de portico') if VG else 'Tesoura em outro objeto'),('Peso total kg',3,R['peso']),('Peso kg/m2',3,R['peso']/R['area'])]
	for fn in('Viga de portico','Terca','Corrente','Mao-francesa','Contraventamento da cobertura','Contraventamento vertical','Longarina de fechamento'):
		g=R['grupos'].get(fn,[0,0.,0.]); F_+=[(fn,4,NM(fn)),(fn+' un',1,g[0]),(fn+' kg',3,g[2])]
	F_+=[('Distancia entre tercas m',3,R['folga']/1000),('Aviso',4,'; '.join(av) or 'Sem aviso'),('Observacao',4,'Nao inclui tesouras e pilares. Ligacoes nao detalhadas. Falta o dimensionamento (NBR 8800 ou NBR 14762, vento pela NBR 6123) pelo responsavel tecnico')]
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
			PS='Galpao_Metalico_BR'; pn=lambda a: a.replace('kg/m2','kg_m2').replace('%','pct').replace(' ','_'); ent='IfcElementAssembly'
			if not vs.IFC_IsPsetDefined(PS):
				vs.IFC_DefPsetBegin(PS)
				for a,t,v in F_: vs.IFC_DefPsetAddMember(PS,pn(a),{4:'IfcText',3:'IfcReal',1:'IfcInteger'}[t])
				vs.IFC_DefPsetEnd(PS)
			if vs.IFC_GetIFCEntity2(po)[2]!=ent: vs.IFC_SetIFCEntity(po,ent)
			vs.IFC_AttachPset(po,PS); vs.IFC_SetEntityProp(po,'Name','Galpao %s x %s m'%(br(v_('a02_vao')),br(R['comprimento']/1000))); vs.IFC_SetEntityProp(po,'ObjectType','GALPAO')
			for a,t,v in F_: vs.IFC_SetPsetProp(po,PS,pn(a),str(v))
		except Exception: pass      # sem o modulo IFC, o registro continua valendo
	if pa.h01_legenda.value:
		s=('GALPAO %d naves de '%NSP if NSP>1 else 'GALPAO ')+'%s x %s m  i=%s%%\r%s: %s kg  (%s kg/m2)'%(br(v_('a02_vao')),br(R['comprimento']/1000),br(v_('a03_incl')),'Porticos e secundarios' if VG else 'Secundarios, sem tesouras e pilares',br(R['peso'],0),br(R['peso']/R['area'],1))
		if av: s+='\r'+'; '.join(av)
		h=texto(s,v_('a02_vao')*700); vs.HMove(h,v_('a02_vao')*100*K,-(1200 if not OV else 2900)*K)
	pa.obj.value=saida; pa.dados.value={'fech':R['fech']}
