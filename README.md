# Elemento Estrutural: perfis nacionais para Vectorworks

Perfis metálicos de fabricantes brasileiros para o Vectorworks 2027 (Windows), com o **peso linear (kg/m)** visível, e geração de steel frame a partir da ferramenta Parede.

> Serve para modelagem e quantitativo. Não faz dimensionamento estrutural; o projeto precisa de responsável técnico.

## Conteúdo

| Pasta | O que tem |
|---|---|
| `dados/` | 88 perfis W e HP da Gerdau e 207 da ArcelorMittal (cantoneiras, U laminado, U dobrado e U enrijecido), com kg/m do catálogo |
| `vwx_perfis/instalar_perfis.py` | Coloca os perfis na janela Select Steel Shape |
| `vwx_perfis/biblioteca.py` | Pastas por fabricante, símbolos, registro, IFC e quantitativo |
| `vwx_perfis/lsf_vwx.py` | Steel frame: lê a parede, cria as peças e a lista de corte |
| `marionetes/tesoura_metalica.py` | Tesoura paramétrica em vários formatos (código para colar no nó) |
| `marionetes/galpao.py` | Viga de pórtico, terças, contraventamentos e longarinas |
| `marionetes/telhas_e_calhas.py` | Telhas de cobertura, laterais e oitões, calhas, condutores, cumeeira e rufos |
| `marionetes/pilar_metalico.py` | Pilar paramétrico simples, treliçado ou em caixa |
| `vwx_perfis/tesoura_calc.py`, `pilar_calc.py` | Cálculo da tesoura em Python puro; `ferramentas/montar_marionetes.py` junta cálculo e nó |
| `comandos/` | Scripts dos comandos de menu: criar biblioteca, atualizar peças, steel frame da parede |
| `testes/` | Testes que rodam fora do Vectorworks |

## Instalar

1. Baixe o repositório (Code > Download ZIP) e copie o conteúdo para
   `%APPDATA%\Nemetschek\Vectorworks\2027\Plug-ins\Perfis-BR`.
2. **Perfis Gerdau:** com Python 3 instalado, rode `python vwx_perfis\instalar_perfis.py` nessa pasta e reinicie o Vectorworks. Eles ficam no topo da série **AISC (Metric)** do Wide Flange, por exemplo `GERDAU W 310x38,7 - 38,7 kg/m`. A janela não aceita séries novas. A pasta do programa não é alterada.
3. **Comandos:** em Tools > Plug-ins > Plug-in Manager, crie um comando de menu (Menu Command) em Python para cada arquivo de `comandos/`, cole o conteúdo e adicione-o ao seu espaço de trabalho.

## Biblioteca, registro e IFC

- **Pastas:** `ARCELORMITTAL` (cinco famílias), `GERDAU` (Perfis W; Perfis HP e W (H)) e `SULMODULOS` (Montantes Ue; Guias U).
- **Registro `Perfil estrutural BR`:** fabricante, família, perfil, kg/m, medidas, área, aço, origem do peso, fonte, painel, função, comprimento e peso.
- **IFC:** peças de steel frame são `IfcMember`; as demais mantêm a entidade que o Vectorworks define. Recebem o conjunto comum da entidade, `Pset_ManufacturerTypeInformation` e `Perfil_Estrutural_BR`, com o peso linear.
- **Depois de mudar perfil ou comprimento,** rode o comando de atualizar peças: registro e IFC não se atualizam sozinhos.

## Usar o steel frame

Selecione as paredes na camada ativa e rode o comando. Cada parede vira um painel (P01, P02...) com guias, montantes a cada 400 mm, ombreiras e vergas. As peças recebem o registro `Perfil estrutural BR`, e a planilha `Lista de corte LSF` soma comprimento e peso. Rodar de novo na mesma parede cria outro painel; apague o anterior antes.

## Marionete: tesoura metálica

1. Crie um nó de Marionete, clique em Edit e cole `marionetes/tesoura_metalica.py`.
2. Dê nome ao nó (sem nome, os campos não aparecem no objeto).
3. Botão direito no nó: **Wrap Marionette Network**. Botão direito no Wrapper: **Convert to Object Node**.
4. Mude os valores na paleta de informações.

Os nós só geram geometria 3D, sem traços no plano da tela; a legenda fica no plano da camada e acompanha as vistas 3D.

- **Formato:** duas águas, meia água, shed, banzos paralelos, sem linha (banzo inferior inclinado), mansarda e alpendre preso na parede. Lanternim opcional nas de cumeeira central.
- **Treliçamento:** Pratt, Howe, Warren com montantes, W (Fink) e asnas.
- **Medidas:** vão, inclinação, altura no apoio (0 = em ponta), painéis por água, quantidade e espaçamento.

![Formatos](imagens/formatos_de_tesoura.png)

- **Perfis:** lista suspensa por grupo de barras com os perfis usuais (ArcelorMittal e Gerdau), opção Duplo (duas peças separadas pela chapa) e campo Outro perfil, que vale no lugar da lista: qualquer nome dos catálogos ou medidas em mm (`L 50x5`, `U 100x50x3`, `Ue 100x50x17x3`, `TQ 50x50x3`, `TC 48,3x3`). O Vectorworks limita o tamanho das listas; por isso elas não trazem os 295 perfis.
- **Giro (0, 90, -90, 180 graus):** por grupo de barras. No U simples a 90, a abertura fica para dentro da tesoura nos dois banzos, e montantes e diagonais entram entre as abas quando cabem. No duplo a 180, os dois U ficam frente a frente.

![Giro](imagens/giro_do_perfil_U.png)

- **Montante de apoio e montante do lanternim:** iguais aos montantes, ao banzo superior, ao banzo inferior ou com perfil próprio. O U a 90 graus abre para o meio do vão nos dois lados.
- **Esforços:** treliça de nós rotulados, com permanente (mais o peso da tesoura), sobrecarga e sucção do vento, valores característicos. As cargas iniciais são só exemplo.
- **Avisos:** esbeltez acima de 200 (compressão) ou 300 (tração), com comprimento entre nós e o menor raio de giração, e diagonais fora de 30 a 60 graus.
- **Não verifica:** resistência das barras, ligações, flambagem do banzo fora do plano entre contenções, flecha, nem combinações de norma. Isso cabe ao responsável técnico.
- **Registros:** cada peça recebe `Perfil estrutural BR`; a tesoura recebe `Tesoura metalica BR` e IFC (`IfcElementAssembly`, tipo TRUSS).

## Marionete: pilar metálico

Mesmos passos da tesoura, com `marionetes/pilar_metalico.py`. Um objeto cria a malha de pilares (filas no vão e pórticos no comprimento).

- **Tipos:** perfil simples ou duplo, treliçado de dois banzos e caixa de quatro cantoneiras. O U a 90 graus abre para dentro.
- **Inclui:** placa de base, placa de topo e chumbadores (medidas nominais).
- **Calcula:** peso, raios de giração e esbeltez (K informado pelo usuário). **Não verifica** resistência, placa, chumbadores nem fundação.

![Pilares](imagens/tipos_de_pilar.png)

## Marionete: galpão

`marionetes/galpao.py` completa a estrutura. Funciona **com tesoura** (outro objeto) ou com **viga de pórtico W**, com mísula. Inclui terças, correntes, mãos-francesas, contraventamentos em X da cobertura e verticais e longarinas laterais. As telhas e calhas ficam no nó 4.

Para encaixar os três objetos, insira todos na mesma origem e repita:

| Medida | Galpão | Tesoura | Pilar |
|---|---|---|---|
| Vão | Vao | Vao | Distancia entre filas |
| Espaçamento | Distancia entre porticos | Espacamento entre tesouras | Distancia entre porticos |
| Quantidade | N vãos | Quantidade = N + 1 | Porticos = N + 1 |
| Altura | Altura do pilar | Altura do banzo inferior | Altura do pilar |
| Tesoura | altura no apoio, inclinação, painéis | iguais | |

Faltam: estrutura dos oitões, chapas de ligação e parafusos, telhado em arco, borboleta e shed repetido.

![Galpão](imagens/galpao_montado.png)

## Três nós ligados

**Base, fundação e pilares → Tesoura → Galpão → Telhas e calhas.** Cada medida é definida uma vez e segue pela porta `Dados`.

| Nó | Define | Recebe |
|---|---|---|
| 1. Base, fundação e pilares | vão, espaçamento, número de pórticos e de filas, alturas, cota, fundação | |
| 2. Tesoura | formato, inclinação, altura no apoio, painéis, perfis | vão, espaçamento, quantidade, altura |
| 3. Galpão | terças, contraventamentos, longarinas, viga de pórtico | tudo dos anteriores |
| 4. Telhas e calhas | telha por fabricante, portão, mureta, calhas, condutores, arremates | tudo dos anteriores |

- Ligue a saída `Dados` de um nó à entrada `Dados` do seguinte, em planta (Top/Plan), e clique em **Run**. Rodar de novo substitui o resultado.
- Campos recebidos do nó anterior são ignorados no nó que recebe. Sem ligação, cada nó funciona sozinho.
- Três ou mais filas de pilares criam naves lado a lado; com formato Shed, viram shed repetido.
- Formato **Sem tesoura (pórtico)** faz o Galpão criar vigas W.
- Não junte os três num Wrapper: os campos passam do limite de 32.767 caracteres do Vectorworks.
- Fundação: volumes e medidas informadas. O dimensionamento depende de sondagem e projeto (NBR 6122 e NBR 6118).

## Origem dos pesos

- **Gerdau W e HP:** kg/m publicado no catálogo Perfis Estruturais Gerdau.
- **ArcelorMittal:** kg/m publicado nos catálogos Barras e Perfis e Perfil UDC (este em kg/6 m, dividido por 6). Do UDC entraram só as espessuras 2,00, 2,25, 2,65 e 3,00 mm. O U laminado é desenhado com aba de espessura média, calculada pelo peso.
- **Sulmódulos 90 x 0,95:** kg/m **calculado** pela seção com aço de 7,85 t/m³ e cantos vivos: 1,43 (montante) e 1,27 (guia). Não é valor publicado pelo fabricante.

## Situação

- Testado no Vectorworks 2027: biblioteca, registro, IFC das peças, planilhas e painel numa parede com um vão, tudo por script.
- Ainda não testado: os comandos pelo menu, a exportação do arquivo IFC e paredes com portas e janelas da biblioteca.
- A fazer: bloqueadores, fitas de contraventamento, furos, outros perfis (cantoneiras, U, I, tubos, U e Z dobrados) e outros fabricantes.

Os nomes dos fabricantes identificam a origem das medidas; este projeto não tem vínculo com eles.

## Telhas por fabricante

`dados/telhas.csv` traz fabricante, modelo, largura útil, espessura e kg/m² com a fonte. A largura útil e os pesos vêm das fontes; altura e passo da onda foram deduzidos do nome do modelo e servem só ao desenho. O peso da Gravia foi convertido de kg/m para kg/m². Na TP-40 da Kingspan Isoeste a fonte lista espessuras e pesos na mesma ordem, sem ligar um ao outro. Confira com a ficha do fabricante antes de comprar.

A calha recebe um aviso quando a vazão da chuva informada passa da capacidade calculada (Manning). É pré-verificação, não projeto de drenagem.
