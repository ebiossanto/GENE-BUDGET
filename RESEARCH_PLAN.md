# **Plano rigoroso de pesquisa**

## **Título provisório**

**GENE-BUDGET: Modificação Genético-Bioenergética de Problemas Computacionais em Sistemas Vivos sob Insuficiência Energética**

### **Pergunta central**

> **Como um sistema vivo modifica o problema computacional que enfrenta quando seu orçamento energético é insuficiente para executar uma busca completa?**

A pesquisa deve evitar a ideia simplista de que “o DNA executa um algoritmo”. A formulação mais rigorosa é:

> O DNA codifica componentes, restrições e mecanismos regulatórios; o ambiente fornece sinais e pressões; o metabolismo define os recursos disponíveis; e a dinâmica celular produz uma política fenotípica de busca, decisão e verificação.

O sistema vivo não enfrenta necessariamente um problema pronto e fixo. Ele pode modificar:

1. o conjunto de alternativas consideradas;  
2. a resolução com que percebe o ambiente;  
3. o limiar para aceitar uma resposta;  
4. o tempo dedicado à busca;  
5. a precisão da verificação;  
6. a quantidade de paralelismo celular ou molecular;  
7. a própria rede regulatória que controla a resposta.

Isso leva a uma hipótese forte e testável:

> **Quando a energia é insuficiente, o sistema vivo não apenas executa menos computação. Ele transforma o problema efetivo por regulação genética, alteração de limiares, poda de alternativas, reutilização de memória e aceitação de respostas de menor custo.**

---

# **1\. Fundamentação integrada**

## **1.1 Contribuição das redes adaptativas por fluxo energético**

O repositório [Redes Adaptativas por Fluxo de Energia](https://github.com/ebiossanto/redes-adaptativas-fluxo-energetico.git) propõe redes cujas conexões e condutâncias se modificam em resposta ao fluxo que passa por elas. Sua lei central é:

τg˙e=ge(Δϕe2−c−kgeγ−1),\\tau \\dot g\_e \= g\_e\\left(\\Delta\\phi\_e^2-c-k g\_e^{\\gamma-1}\\right),τg˙​e​=ge​(Δϕe2​−c−kgeγ−1​),

onde:

* geg\_ege​ é a condutância da ligação;  
* Δϕe\\Delta\\phi\_eΔϕe​ é o gradiente energético ou informacional;  
* ccc representa custo de manutenção;  
* kgeγ−1k g\_e^{\\gamma-1}kgeγ−1​ representa regularização ou custo estrutural;  
* τ\\tauτ é a escala temporal de adaptação.

O modelo dispõe de funcional de Lyapunov, transições de bifurcação, decomposição de Hodge e memória fracionária. Também propõe um índice de resiliência R∗=λadapt/λdamageR^\*=\\lambda\_{\\mathrm{adapt}}/\\lambda\_{\\mathrm{damage}}R∗=λadapt​/λdamage​, com mitigação quando R∗≤1R^\*\\leq1R∗≤1. Entretanto, o próprio repositório o classifica como rascunho de pesquisa ainda sem revisão por pares e com verificações predominantemente numéricas. [\[github.com\]](https://github.com/ebiossanto/redes-adaptativas-fluxo-energetico)

Na nova pesquisa, essa lei deixará de representar apenas uma rede abstrata e será reinterpretada como modelo de:

* regulação gênica;  
* fluxo metabólico;  
* conectividade funcional;  
* ativação e silenciamento de vias;  
* formação e eliminação de alternativas fenotípicas.

## **1.2 Contribuição do MUTARIC**

O [IA-RESEARCH-MUTARIC](https://github.com/ebiossanto/IA-RESEARCH-MUTARIC.git) fornece conceitos úteis para:

* estado ótimo ou alvo S∗S^\*S∗;  
* tensão causada pela distância ao alvo;  
* resíduo energético ou informacional;  
* limiar adaptativo τ\\tauτ;  
* homeostase;  
* retroalimentação em que o estado produzido modifica as regras das transições futuras.

O resultado mais pertinente é que, no protótipo, o aumento do limiar de exaustão de 0,700{,}700,70 para 0,900{,}900,90 levou o sistema a incorporar cerca de 60% menos relações novas sob estímulo fraco. Isso é exatamente uma forma operacional de redução de busca sob restrição. O repositório, porém, declara que o mundo experimental ainda é roteirizado, que os parâmetros foram em parte escolhidos após observar os dados e que não há ainda pré-registro nem validação biológica. [\[github.com\]](https://github.com/ebiossanto/IA-RESEARCH-MUTARIC)

A pesquisa aproveitará o mecanismo, mas substituirá:

* “emoção artificial” por estado fisiológico;  
* carga de hardware por ATP/ADP ou potencial energético;  
* relações novas por estados regulatórios, rotas ou respostas;  
* alvo artificial por faixa homeostática;  
* resíduo de Landauer literal por um **resíduo operacional**, sem alegar equivalência termodinâmica não demonstrada.

## **1.3 Fundamentação genética**

O genótipo não determina isoladamente a resposta. A pesquisa deve adotar explicitamente:

fenoˊtipo=f(G,E,B,H,ξ),\\text{fenótipo} \= f(G,E,B,H,\\xi),fenoˊtipo=f(G,E,B,H,ξ),

onde:

* GGG: genótipo;  
* EEE: ambiente;  
* BBB: orçamento bioenergético;  
* HHH: história e memória do sistema;  
* ξ\\xiξ: ruído molecular.

Interações genótipo × ambiente influenciam regulação gênica e características complexas. Assim, o mesmo orçamento energético pode gerar respostas diferentes em genótipos distintos, e o mesmo genótipo pode adotar políticas distintas conforme o ambiente. [\[pmc.ncbi.nlm.nih.gov\]](https://pmc.ncbi.nlm.nih.gov/articles/PMC11492161/)

Modelos finos de redes regulatórias de dois genes já indicam que a disponibilidade de ATP pode alterar os atratores de decisão celular e a dinâmica estocástica da escolha de destino. Isso dá apoio direto à hipótese de que energia não altera apenas a velocidade do processamento, mas pode modificar quais decisões são dinamicamente acessíveis. [\[pmc.ncbi.nlm.nih.gov\]](https://pmc.ncbi.nlm.nih.gov/articles/PMC11285517/)

---

# **2\. Definições operacionais**

Esta etapa é indispensável. Sem ela, “busca”, “decisão” e “verificação” seriam apenas analogias.

## **2.1 Ambiente**

Defina o ambiente como uma sequência temporal de estados:

E0:T=(e0,e1,…,eT),E\_{0:T}=(e\_0,e\_1,\\ldots,e\_T),E0:T​=(e0​,e1​,…,eT​),

em que cada ete\_tet​ contém variáveis mensuráveis, como:

* concentração de glicose;  
* disponibilidade de nitrogênio;  
* oxigênio;  
* temperatura;  
* pH;  
* osmolaridade;  
* presença de toxina;  
* sinais de outras células;  
* disponibilidade espacial de recursos.

O ambiente não é “regido pelo DNA”. O DNA regula a **capacidade do organismo de perceber, representar e responder** a esse ambiente.

## **2.2 Busca biológica**

Busca será definida como:

> Processo físico pelo qual o sistema gera, alcança ou amostra mais de um estado candidato antes de estabilizar uma resposta.

Exemplos mensuráveis:

* exploração de rotas metabólicas;  
* flutuação entre estados de expressão gênica;  
* geração de variantes regulatórias;  
* deslocamento de um microrganismo entre fontes;  
* teste de substratos por transportadores e sensores;  
* exploração de estados fenotípicos por uma população.

Formalmente:

SG,E={s1,s2,…,sn}\\mathcal{S}\_{G,E} \= \\{s\_1,s\_2,\\ldots,s\_n\\}SG,E​={s1​,s2​,…,sn​}

é o conjunto de respostas permitidas pelo genótipo GGG no ambiente EEE.

A busca realizada será a trajetória:

π=(st0,st1,…,stf).\\pi=(s\_{t\_0},s\_{t\_1},\\ldots,s\_{t\_f}).π=(st0​​,st1​​,…,stf​​).

O custo será:

CB(π)=(TB, ATPB, NB, DB, εB),C\_B(\\pi) \= \\left( T\_B,\\, ATP\_B,\\, N\_B,\\, D\_B,\\, \\varepsilon\_B \\right),CB​(π)=(TB​,ATPB​,NB​,DB​,εB​),

com tempo, ATP, número de agentes ou moléculas, dissipação e erro.

## **2.3 Decisão**

Decisão será definida como uma transição estável ou suficientemente persistente para uma política de ação:

d:(G,E,B,H)⟶a.d: (G,E,B,H)\\longrightarrow a.d:(G,E,B,H)⟶a.

Uma decisão celular pode ser:

* crescer ou entrar em quiescência;  
* utilizar glicose ou uma fonte alternativa;  
* reparar ou tolerar dano;  
* proliferar ou diferenciar;  
* migrar ou permanecer;  
* ativar autofagia;  
* induzir resposta de estresse.

Não se exige intenção ou consciência. Exige-se apenas:

1. alternativas distintas;  
2. mecanismo seletivo;  
3. resultado observável;  
4. persistência mínima previamente definida.

## **2.4 Verificação**

Verificação será definida como:

> Processo pelo qual uma resposta candidata é testada contra restrições de viabilidade internas e externas.

Uma resposta sss é aceita se:

V(s∣G,E,B)=1.V(s\|G,E,B)=1.V(s∣G,E,B)=1.

Dependendo do sistema, isso pode significar:

* balanço estequiométrico viável;  
* produção líquida positiva de ATP;  
* crescimento acima de um limiar;  
* manutenção da razão ATP/ADP;  
* expressão de marcador;  
* sobrevivência por determinado período;  
* redução do erro homeostático.

A verificação biológica pode ser imperfeita. Portanto:

V∈\[0,1\]V \\in \[0,1\]V∈\[0,1\]

pode representar a probabilidade de aceitação.

## **2.5 Busca completa**

Busca completa será a avaliação de todas as alternativas do espaço formal escolhido:

Cexaustiva∝∣SG,E∣.C\_{\\mathrm{exaustiva}} \\propto \|\\mathcal{S}\_{G,E}\|.Cexaustiva​∝∣SG,E​∣.

Na biologia real, esse espaço quase nunca é enumerado. Ele será definido no modelo computacional ou em um ensaio experimental controlado.

## **2.6 Modificação do problema**

O problema foi modificado quando o sistema altera pelo menos um destes componentes:

P=(S,V,U,ε,Tmax⁡),P=(\\mathcal{S},V,U,\\varepsilon,T\_{\\max}),P=(S,V,U,ε,Tmax​),

onde:

* S\\mathcal{S}S: alternativas;  
* VVV: regra de viabilidade;  
* UUU: função de utilidade;  
* ε\\varepsilonε: tolerância ao erro;  
* Tmax⁡T\_{\\max}Tmax​: horizonte disponível.

A transformação será:

MG,B,H,E(P)=P′=(S′,V′,U′,ε′,Tmax⁡′).\\mathcal{M}\_{G,B,H,E}(P) \= P'= (\\mathcal{S}',V',U',\\varepsilon',T'\_{\\max}).MG,B,H,E​(P)=P′=(S′,V′,U′,ε′,Tmax′​).

Esse é o núcleo formal da pesquisa.

---

# **3\. Modelo causal central**

## **3.1 Arquitetura DNA–ambiente–energia–fenótipo**

A arquitetura proposta contém seis camadas:

Et→Xt→Rt→Mt→At→Et+1,E\_t \\rightarrow X\_t \\rightarrow R\_t \\rightarrow M\_t \\rightarrow A\_t \\rightarrow E\_{t+1},Et​→Xt​→Rt​→Mt​→At​→Et+1​,

sendo:

* EtE\_tEt​: ambiente;  
* XtX\_tXt​: sensores e percepção;  
* RtR\_tRt​: rede regulatória gênica;  
* MtM\_tMt​: estado metabólico;  
* AtA\_tAt​: ação ou fenótipo;  
* Et+1E\_{t+1}Et+1​: ambiente após a ação.

O DNA GGG parametriza XXX, RRR e partes de MMM, mas não determina sozinho a trajetória.

## **3.2 Estado bioenergético**

Defina:

Bt=w1\[ATP/ADP\]+w2\[NADH/NAD+\]+w3Δp−w4ROS−w5D,B\_t= w\_1\[\\mathrm{ATP/ADP}\] \+w\_2\[\\mathrm{NADH/NAD^+}\] \+w\_3\\Delta p \-w\_4 ROS \-w\_5 D,Bt​=w1​\[ATP/ADP\]+w2​\[NADH/NAD+\]+w3​Δp−w4​ROS−w5​D,

onde Δp\\Delta pΔp representa força próton-motriz e DDD dano celular.

No primeiro modelo, BtB\_tBt​ deve ser normalizado:

Bt∈\[0,1\].B\_t\\in\[0,1\].Bt​∈\[0,1\].

Interpretação:

* Bt\>0,7B\_t\>0{,}7Bt​\>0,7: energia abundante;  
* 0,4\<Bt≤0,70{,}4\<B\_t\\leq0{,}70,4\<Bt​≤0,7: regime intermediário;  
* 0,2\<Bt≤0,40{,}2\<B\_t\\leq0{,}40,2\<Bt​≤0,4: estresse energético;  
* Bt≤0,2B\_t\\leq0{,}2Bt​≤0,2: regime crítico.

Esses limiares são iniciais para simulação, não valores biológicos universais.

## **3.3 Modificação da rede regulatória**

Para cada ligação regulatória i→ji\\rightarrow ji→j:

τgg˙ij=gij\[Δxij2−cij(Bt)−kgijγ−1\].\\tau\_g\\dot g\_{ij} \= g\_{ij} \\left\[ \\Delta x\_{ij}^2 \-c\_{ij}(B\_t) \-k g\_{ij}^{\\gamma-1} \\right\].τg​g˙​ij​=gij​\[Δxij2​−cij​(Bt​)−kgijγ−1​\].

O custo deve aumentar quando a energia diminui:

cij(Bt)=c0,ij+α(1−Bt).c\_{ij}(B\_t) \= c\_{0,ij} \+ \\alpha(1-B\_t).cij​(Bt​)=c0,ij​+α(1−Bt​).

Consequência esperada:

* baixa energia aumenta o custo de manter conexões;  
* ligações com pouco fluxo funcional enfraquecem;  
* a rede fica menor, mais seletiva ou mais modular;  
* o espaço de estados acessíveis diminui;  
* a célula passa de busca ampla para uma política conservadora.

Essa é a transferência mais direta do modelo de redes adaptativas para genética regulatória. A convergência e as bifurcações do modelo original são pontos de partida, mas as provas precisarão ser reavaliadas após introduzir BtB\_tBt​, ruído, expressão gênica e ambiente variável. [\[github.com\]](https://github.com/ebiossanto/redes-adaptativas-fluxo-energetico)

---

# **4\. Hipótese principal e previsões**

## **Hipótese H0**

A redução de energia apenas torna mais lenta a execução do mesmo problema:

P′=P,T′\>T.P'=P,\\qquad T' \> T.P′=P,T′\>T.

## **Hipótese H1**

A redução de energia modifica o problema efetivo:

P′≠P.P'\\neq P.P′=P.

Essa modificação ocorre por uma combinação de:

M=Poda+Limiar+Compressa\~o+Memoˊria+Aproximac\\ca\~o+Abandono.\\mathcal{M} \= \\mathcal{Poda} \+ \\mathcal{Limiar} \+ \\mathcal{Compressão} \+ \\mathcal{Memória} \+ \\mathcal{Aproximação} \+ \\mathcal{Abandono}.M=Poda+Limiar+Compressa\~o+Memoˊria+Aproximac\\c​a\~o+Abandono.

## **Previsões falsificáveis**

### **H1a. Poda do espaço de busca**

B↓⇒∣Sacessıˊvel∣↓.B\\downarrow \\Rightarrow \|\\mathcal{S}\_{acessível}\|\\downarrow.B↓⇒∣Sacessıˊvel​∣↓.

### **H1b. Aumento do limiar sensorial**

Sinais fracos deixam de produzir resposta quando o orçamento cai:

θ(B)=θ0+α(1−B).\\theta(B) \= \\theta\_0+\\alpha(1-B).θ(B)=θ0​+α(1−B).

### **H1c. Redução de precisão**

B↓⇒εaceita↑.B\\downarrow \\Rightarrow \\varepsilon\_{\\mathrm{aceita}}\\uparrow.B↓⇒εaceita​↑.

### **H1d. Maior dependência de memória**

Sob baixa energia, respostas previamente bem-sucedidas serão escolhidas com maior frequência.

### **H1e. Mudança de atratores**

A escassez não apenas reduz a taxa de transição. Ela elimina ou cria atratores fenotípicos. Modelos de redes regulatórias dependentes de ATP já sugerem que a energia pode alterar a capacidade decisória e os estados celulares disponíveis. [\[pmc.ncbi.nlm.nih.gov\]](https://pmc.ncbi.nlm.nih.gov/articles/PMC11285517/)

### **H1f. Realocação energia–proteoma**

A redução energética deverá alterar simultaneamente gasto energético e alocação proteica, e não apenas ATP. Modelos recentes integram provisão energética e biossíntese de macromoléculas para estimar custos de características em diferentes ambientes e fundos genéticos. [\[journals.plos.org\]](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.3003995)

### **H1g. Histerese**

Após restauração de energia, o sistema poderá não retornar imediatamente ao estado anterior:

PB↑′≠Pinicial.P'\_{B\\uparrow} \\neq P\_{inicial}.PB↑′​=Pinicial​.

Essa previsão pode ser modelada com memória fracionária de Caputo, já presente no trabalho de redes adaptativas. [\[github.com\]](https://github.com/ebiossanto/redes-adaptativas-fluxo-energetico)

---

# **5\. Métricas principais**

## **5.1 Índice de Redução do Espaço Acessível**

IREA=1−∣Sacessıˊvel(B)∣∣Sacessıˊvel(Balto)∣.IREA \= 1- \\frac{\|\\mathcal{S}\_{acessível}(B)\|} {\|\\mathcal{S}\_{acessível}(B\_{alto})\|}.IREA=1−∣Sacessıˊvel​(Balto​)∣∣Sacessıˊvel​(B)∣​.

* IREA=0IREA=0IREA=0: nenhuma redução;  
* IREA=1IREA=1IREA=1: eliminação total das alternativas.

## **5.2 Assimetria busca–verificação**

ABVE=ATPbuscaATPverificac\\ca\~o,ABVT=TbuscaTverificac\\ca\~o.ABV\_E \= \\frac{ATP\_{\\mathrm{busca}}} {ATP\_{\\mathrm{verificação}}}, \\qquad ABV\_T \= \\frac{T\_{\\mathrm{busca}}} {T\_{\\mathrm{verificação}}}.ABVE​=ATPverificac\\c​a\~o​ATPbusca​​,ABVT​=Tverificac\\c​a\~o​Tbusca​​.

## **5.3 Distorção do problema**

DP=wSdS(S,S′)+wVdV(V,V′)+wUdU(U,U′)+wε∣ε−ε′∣.DP \= w\_Sd\_S(\\mathcal{S},\\mathcal{S}') \+ w\_Vd\_V(V,V') \+ w\_Ud\_U(U,U') \+ w\_\\varepsilon\|\\varepsilon-\\varepsilon'\|.DP=wS​dS​(S,S′)+wV​dV​(V,V′)+wU​dU​(U,U′)+wε​∣ε−ε′∣.

## **5.4 Informação ambiental adquirida por energia**

IEE=I(E;A)Econsumida,IEE \= \\frac{I(E;A)} {E\_{\\mathrm{consumida}}},IEE=Econsumida​I(E;A)​,

onde I(E;A)I(E;A)I(E;A) é a informação mútua entre o estado ambiental e a resposta produzida.

## **5.5 Distância do ótimo**

Regret=U(a∗)−U(a).Regret \= U(a^\*)-U(a).Regret=U(a∗)−U(a).

A previsão é que a célula possa aceitar maior *regret* quando preservar energia produz maior sobrevivência total.

## **5.6 Índice de resiliência adaptativa**

Adapte o R∗R^\*R∗ do repositório:

R∗=λadaptac\\ca\~oλdano.R^\*= \\frac{\\lambda\_{\\mathrm{adaptação}}} {\\lambda\_{\\mathrm{dano}}}.R∗=λdano​λadaptac\\c​a\~o​​.

* R∗\>1R^\*\>1R∗\>1: adaptação acompanha o dano;  
* R∗≈1R^\*\\approx1R∗≈1: limiar crítico;  
* R∗\<1R^\*\<1R∗\<1: ativação de mitigação, quiescência ou redução de busca.

---

# **6\. Programa experimental em quatro níveis**

## **Fase I: modelo computacional mínimo**

### **Sistema**

Rede regulatória de dois genes em *toggle switch*, acoplada a:

* variável de ATP;  
* custo de transcrição;  
* custo de tradução;  
* custo de manutenção proteica;  
* dois ambientes;  
* duas alternativas fenotípicas.

Paisagens de redes regulatórias podem ser extraídas de trajetórias por Monte Carlo cinético, medindo estabilidade, velocidade e variância dos movimentos celulares. [\[pmc.ncbi.nlm.nih.gov\]](https://pmc.ncbi.nlm.nih.gov/articles/PMC7896034/)

### **Condições**

Use pelo menos cinco níveis energéticos:

B∈{1,00,0,75,0,50,0,30,0,15}.B\\in\\{1{,}00,0{,}75,0{,}50,0{,}30,0{,}15\\}.B∈{1,00,0,75,0,50,0,30,0,15}.

Para cada nível:

* n≥1000n\\geq1000n≥1000 trajetórias estocásticas;  
* 30 sementes independentes;  
* duração de pelo menos 100 vezes a constante de relaxação;  
* três taxas de mudança ambiental;  
* dois genótipos;  
* uma ablação sem adaptação das conexões.

### **Comparadores**

1. rede fixa;  
2. rede adaptativa OTRA;  
3. rede adaptativa sem memória;  
4. rede com limiar MUTARIC;  
5. política de busca exaustiva;  
6. política aleatória;  
7. política ótima calculada por programação dinâmica.

### **Resultado primário**

Demonstrar que:

P′(B)≠P(B=1)P'(B)\\neq P(B=1)P′(B)=P(B=1)

por alteração estatisticamente significativa de:

* número de estados visitados;  
* número de atratores;  
* limiar de decisão;  
* informação mútua;  
* custo energético;  
* distância da solução ótima.

---

## **Fase II: redes metabólicas reais**

### **Organismo inicial**

**Saccharomyces cerevisiae** é a melhor escolha inicial, porque oferece:

* metabolismo bem caracterizado;  
* manipulação de glicose;  
* transição entre fermentação e respiração;  
* genética acessível;  
* modelos metabólicos públicos;  
* possibilidade de medir crescimento e ATP.

Como alternativa bacteriana, use **Escherichia coli K-12 MG1655**.

### **Perturbações**

* glicose: 0,05%, 0,2%, 1% e 2%;  
* oxigênio: aeróbio, microaeróbio e anaeróbio;  
* oligomicina ou inibidor equivalente em ensaios celulares apropriados;  
* estresse osmótico;  
* alternância de fontes de carbono;  
* pulsos de fome e realimentação.

As concentrações finais devem ser refinadas em ensaio piloto e submetidas a controle de viabilidade.

### **Medidas**

* razão ATP/ADP;  
* taxa de crescimento;  
* consumo de oxigênio;  
* acidificação extracelular;  
* RNA-seq ou painel de RT-qPCR;  
* proteômica, se disponível;  
* fluxos metabólicos;  
* tempo de resposta;  
* heterogeneidade célula a célula;  
* número de vias ativas;  
* recuperação após restauração energética.

### **Genes-alvo iniciais**

Em levedura:

* **SNF1**, regulador central de baixa glicose;  
* **TOR1/TOR2**, crescimento e nutrientes;  
* **GCN2/GCN4**, escassez de aminoácidos;  
* **HAP4**, respiração;  
* **MIG1**, repressão por glicose;  
* **ATG1**, autofagia.

O objetivo não é testar todos simultaneamente. O eixo inicial recomendado é:

glicose→Snf1/Mig1→respirac¸a˜o/fermentac¸a˜o/quiesceˆncia.\\text{glicose}\\rightarrow\\text{Snf1/Mig1}\\rightarrow \\text{respiração/fermentação/quiescência}.glicose→Snf1/Mig1→respirac¸​a˜o/fermentac¸​a˜o/quiesceˆncia.

---

## **Fase III: intervenção genética causal**

### **Grupos**

1. tipo selvagem;  
2. *knockout* ou repressão de sensor energético;  
3. superexpressão do regulador;  
4. mutante com limiar alterado;  
5. resgate genético;  
6. controle de manipulação.

### **Pergunta causal**

O DNA regula somente a capacidade da resposta ou também a forma como o problema é reduzido?

Compare:

MG1,B,E(P)eMG2,B,E(P).\\mathcal{M}\_{G\_1,B,E}(P) \\quad\\text{e}\\quad \\mathcal{M}\_{G\_2,B,E}(P).MG1​,B,E​(P)eMG2​,B,E​(P).

### **Evidência necessária**

A inferência causal exige:

1. manipulação genética;  
2. mudança prevista na transformação P→P′P\\rightarrow P'P→P′;  
3. restauração parcial ou integral no resgate;  
4. ausência de efeito equivalente no controle;  
5. replicação em pelo menos três experimentos independentes.

---

## **Fase IV: ambiente dinâmico e competição**

Construir um ambiente com recursos variáveis:

* uma fonte rica, rara e custosa de localizar;  
* uma fonte pobre, frequente e segura;  
* períodos imprevisíveis de escassez;  
* alternância temporal;  
* competição entre linhagens.

### **Teste central**

Sob energia abundante, a população deve explorar maior diversidade de respostas. Sob energia limitada, deverá:

* reduzir exploração;  
* reutilizar respostas anteriores;  
* aumentar limiares;  
* favorecer estados conservadores;  
* aceitar retornos menores, mas mais seguros;  
* mudar a própria estrutura regulatória.

---

# **7\. Estatística e reprodutibilidade**

## **7.1 Pré-registro**

Antes da análise final, registrar:

* hipótese primária;  
* métrica primária;  
* exclusões;  
* tamanho amostral;  
* parâmetros;  
* análise estatística;  
* critérios de sucesso;  
* sementes computacionais.

Uma opção prática é o **Open Science Framework**.

## **7.2 Plano estatístico**

Para experimentos biológicos:

* mínimo de 3 réplicas biológicas independentes;  
* preferencialmente 6 ou mais para estimativas de interação;  
* réplicas técnicas não devem ser tratadas como amostras independentes;  
* modelo misto com lote como efeito aleatório;  
* fatores fixos: genótipo, energia, ambiente e tempo;  
* interação principal: genótipo × energia × ambiente;  
* controle de múltiplos testes por Benjamini–Hochberg;  
* apresentação obrigatória de tamanho de efeito e intervalo de confiança de 95%.

Modelo:

Y=β0+βGG+βBB+βEE+βGBGB+βBEBE+βGEGE+βGBEGBE+ulote+ϵ.Y \= \\beta\_0+ \\beta\_GG+ \\beta\_BB+ \\beta\_EE+ \\beta\_{GB}GB+ \\beta\_{BE}BE+ \\beta\_{GE}GE+ \\beta\_{GBE}GBE+ u\_{\\mathrm{lote}}+\\epsilon.Y=β0​+βG​G+βB​B+βE​E+βGB​GB+βBE​BE+βGE​GE+βGBE​GBE+ulote​+ϵ.

## **7.3 Critério mínimo de confirmação**

A hipótese principal será sustentada apenas se:

1. baixa energia alterar ao menos dois componentes de PPP;  
2. a alteração superar simples desaceleração temporal;  
3. a manipulação genética modificar essa transformação;  
4. o efeito se repetir fora da distribuição de treinamento;  
5. o resultado resistir a controles de dano celular geral;  
6. houver relação dose–resposta;  
7. a política modificada produzir vantagem de viabilidade ou economia de energia.

---

# **8\. Falsificação e controles críticos**

## **Controle 1: lentidão versus reformulação**

Equalizar o número de eventos, não apenas o tempo cronológico. Se a diferença desaparecer, havia lentidão, não transformação do problema.

## **Controle 2: dano inespecífico**

Baixa energia pode simplesmente destruir a célula. Medir:

* viabilidade;  
* integridade de membrana;  
* ROS;  
* apoptose ou morte;  
* capacidade de recuperação.

## **Controle 3: custo oculto**

Uma resposta aparentemente barata pode transferir custo para:

* síntese de proteínas;  
* degradação;  
* manutenção de memória;  
* crescimento futuro;  
* reprodução.

## **Controle 4: espaço de busca definido pelo pesquisador**

Usar pelo menos três definições:

1. estados de expressão;  
2. fluxos metabólicos;  
3. ações fenotípicas.

## **Controle 5: parâmetros pós-hoc**

O próprio MUTARIC reconhece que alguns parâmetros foram definidos após observação e que o mundo inicial é roteirizado. O novo estudo deve congelar parâmetros antes do teste final e manter um conjunto de validação intocado. [\[github.com\]](https://github.com/ebiossanto/IA-RESEARCH-MUTARIC)

## **Controle 6: comparação com modelos simples**

Toda arquitetura sofisticada deve ser comparada com:

* regressão logística;  
* modelo linear;  
* rede fixa;  
* controle aleatório;  
* política “sempre conservadora”;  
* política “sempre exploratória”.

Se um modelo simples explicar o mesmo resultado, a interpretação mais complexa deve ser rejeitada.

---

# **9\. Plano de execução em 24 meses**

| Período | Trabalho | Entregável |
| ----- | ----- | ----- |
| Meses 1–3 | Definições formais e revisão sistemática | Protocolo e glossário |
| Meses 4–6 | Modelo regulatório mínimo | Simulador validado |
| Meses 7–9 | Integração OTRA–MUTARIC–ATP | Artigo metodológico |
| Meses 10–12 | Redes metabólicas e FBA | Benchmark público |
| Meses 13–15 | Piloto com levedura | Relatório experimental |
| Meses 16–18 | Intervenções genéticas | Evidência causal |
| Meses 19–21 | Ambiente dinâmico e competição | Teste ecológico |
| Meses 22–24 | Replicação, auditoria e publicação | Preprint, dados e código |

---

# **10\. Arquitetura recomendada do novo repositório**

Plain Text  
GENE-BUDGET/  
├── README.md  
├── CITATION.cff  
├── LICENSE  
├── PROTOCOL.md  
├── PREREGISTRATION.md  
├── CLAIMS\_LEDGER.md  
├── docs/  
│ ├── definicoes\_operacionais.md  
│ ├── modelo\_causal.md  
│ ├── fundamentos\_geneticos.md  
│ ├── hipoteses\_falsificaveis.md  
│ └── limitacoes.md  
├── formal/  
│ ├── problem\_transformation.md  
│ ├── propositions.md  
│ └── proofs/  
├── src/  
│ ├── grn/  
│ ├── metabolism/  
│ ├── otra/  
│ ├── mutaric\_adapter/  
│ └── statistics/  
├── experiments/  
│ ├── E01\_energy\_levels/  
│ ├── E02\_network\_pruning/  
│ ├── E03\_threshold\_shift/  
│ ├── E04\_memory/  
│ ├── E05\_genotype\_environment/  
│ └── E06\_recovery\_hysteresis/  
├── biological\_protocols/  
├── data/  
│ ├── raw/  
│ ├── processed/  
│ └── metadata/  
├── tests/  
├── results/  
└── papers/

O `CLAIMS_LEDGER.md` deve classificar toda afirmação como:

* `[D]` definição;  
* `[T]` teorema;  
* `[S]` resultado de simulação;  
* `[E]` resultado experimental;  
* `[A]` analogia;  
* `[C]` conjectura;  
* `[R]` refutado;  
* `[L]` limitação.

---

# **11\. Resposta científica esperada**

Se a hipótese for confirmada, a resposta à pergunta será:

> Quando a energia não permite busca completa, o sistema vivo converte o problema original em outro problema menor, menos preciso e mais conservador. Essa transformação é orientada por redes regulatórias codificadas geneticamente, modulada pelo ambiente e pelo estado metabólico, e realizada por poda de estados, aumento de limiares, mudança de atratores, reutilização de memória, redução de resolução e aceitação de soluções satisfatórias.

Em forma compacta:

P→ambienteDNA \+ metabolismo \+ histoˊriaP′.P \\xrightarrow\[\\text{ambiente}\] {\\text{DNA \+ metabolismo \+ história}} P'.PDNA \+ metabolismo \+ histoˊriaambiente​P′.

O ponto mais original da pesquisa será demonstrar que:

escassez energeˊtica≠mera lentida˜o.\\text{escassez energética} \\neq \\text{mera lentidão}.escassez energeˊtica=mera lentida˜o.

Ela pode produzir:

mudanc¸a do problema efetivamente resolvido.\\text{mudança do problema efetivamente resolvido}.mudanc¸​a do problema efetivamente resolvido.

Isso não responderá formalmente P=NPP=NPP=NP. Sua contribuição será mais sólida: estabelecer uma **teoria causal e mensurável de transformação bioenergética de problemas em sistemas vivos**, conectando genética, metabolismo, redes adaptativas e comportamento sob restrição de recursos.

