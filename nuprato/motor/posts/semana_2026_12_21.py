"""Semana 21/12 a 27/12/2026 (linha alto padrão; semana do Natal).
Fotos: Runway (nano-banana-pro, 3:4, 1K, 20 créditos cada; Kairogen com 0 crédito), em nuprato/tiktok/cenas/runway__cena__*.
Calendário: 2 posts seg/qua/sex (12:40 e 18:40), 1 post ter/qui (18:40), sáb 10:40, dom 17:40.
Decisão dos números de 14/12: os reels com a receita completa na legenda tiveram o maior alcance e os salvamentos
(pernil 6.399 de alcance, bacalhoada 54 salvamentos). Nos carrosséis desta semana: ficha completa dentro do post,
"salva" na anotação, receita inteira na legenda, capa de foto nas posições escuras e nenhum prato dos reels do Matheus.
python3 carrossel.py posts/semana_2026_12_21.py
"""
import os as _os, sys; sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from carrossel import ficha, busca, par

CENAS = _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))), 'tiktok', 'cenas')
def rw(nome, v=1): return f'{CENAS}/runway__cena__{nome}__3x4__v{v}.jpg'

FIM = dict(tipo='final', titulo='Bora fazer o seu?', texto='Fala o prato. O NuPrato adapta pra sua cozinha e te guia até o fim.')

POSTS = [
# 75. Seg 21/12 12:40, educação, capa carimbo MITO (creme)
('75-salgar-na-vespera', [
    dict(tema='creme', carimbo=('MITO', 'mito'), t=88, titulo='"Salgar a carne<br>na véspera<br><em>resseca."</em>'),
    dict(tema='escuro', olho='Por que é mito', titulo='O sal entra<br><em>e o suco&nbsp;fica.</em>',
         texto='Nas primeiras horas o sal puxa um pouco de líquido. Depois a carne reabsorve tudo, já temperada por dentro.'),
    dict(tema='creme', olho='O nome disso', titulo='Salga<br><em>a&nbsp;seco.</em>',
         texto='Sem marinada, sem líquido. Só sal espalhado na peça inteira e geladeira de um dia pro outro.'),
    dict(tema='papel', olho='Como faz', titulo='Na véspera da&nbsp;ceia', cima=True,
         visual=ficha('Salga a seco', ['seca bem a peça com papel', 'sal por toda a superfície', 'geladeira sem cobrir, de 12 a 24 horas', 'no dia, não lava: só seca e assa'], numero='75', rot=1)),
    dict(tema='escuro', olho='O cuidado', titulo='Sal na medida,<br><em>não a&nbsp;mais.</em>',
         texto='Peça que já vem temperada de fábrica não leva esse sal. E na hora de assar, nada de sal de novo por cima.'),
    dict(tema='verde', olho='Qual é a sua carne?', titulo='Cê fala o corte.<br><em>Ele ajusta sal e&nbsp;tempo.</em>',
         texto='O NuPrato adapta a receita pro tamanho da peça e pro seu forno, passo a passo.', nota='salva pro dia 23'),
    FIM,
]),

# 76. Seg 21/12 18:40, receber, capa foto
('76-brie-assado', [
    dict(tema='foto', foto=rw('brie'), fy=50, baixo=True, t=86, titulo='Entrada da ceia<br><em>em 15&nbsp;minutos.</em>'),
    dict(tema='creme', olho='O que é', titulo='Brie assado<br><em>com mel e&nbsp;nozes.</em>',
         texto='O queijo inteiro vai pro forno e sai cremoso por dentro. Cada um pega com uma torradinha. Ninguém fica esperando a ceia com fome.'),
    dict(tema='papel', olho='O que vai', titulo='Pra 6 pessoas', cima=True,
         visual=ficha('Brie assado', ['1 queijo brie inteiro, uns 250 g', '2 colheres de mel', 'um punhado de nozes picadas', 'alecrim e torradas ou pão fatiado'], numero='76', rot=-1)),
    dict(tema='escuro', olho='Como faz', titulo='Risca a casca<br><em>e vai pro&nbsp;forno.</em>',
         texto='Corta uma grade rasa por cima, põe num refratário pequeno e assa a 180 °C por uns 12 a 15 minutos, até amolecer.'),
    dict(tema='creme', olho='O final', titulo='Mel e nozes<br><em>só no&nbsp;fim.</em>',
         texto='Saiu do forno, rega o mel, joga as nozes e o alecrim. Vai pra mesa ainda quente, com as torradas em volta.'),
    dict(tema='verde', olho='Sem brie?', titulo='Cê conta o que tem.<br><em>Ele troca e&nbsp;explica.</em>',
         texto='Camembert funciona igual. O NuPrato adapta a receita pra sua cozinha e conta o que muda.', nota='marca quem chega cedo na ceia'),
    FIM,
]),

# 77. Ter 22/12 18:40, educação, capa antes e depois (papel)
('77-pure-de-restaurante', [
    dict(tema='papel', titulo='O purê de sempre<br><em>e o de&nbsp;restaurante.</em>', t=78, cima=True,
         visual=par(ficha('De sempre', [('x', 'batata no liquidificador'), ('x', 'leite frio'), ('x', 'vira cola')], rot=-2, fita=False),
                    ficha('De restaurante', ['batata no espremedor', 'leite quente', 'manteiga gelada no fim'], rot=1.5, fita=False),
                    rot_a='Do jeito comum', rot_b='Do jeito liso')),
    dict(tema='escuro', olho='O erro', titulo='Liquidificador<br><em>deixa&nbsp;elástico.</em>',
         texto='Bater demais solta o amido da batata e o purê fica grudento. Espremedor ou garfo amassam sem estragar.'),
    dict(tema='creme', olho='A batata', titulo='Cozinha começando<br><em>na água&nbsp;fria.</em>',
         texto='Batata em pedaços iguais, água fria com sal e fogo médio. Assim cozinha por igual, sem desmanchar por fora.'),
    dict(tema='papel', olho='O que vai', titulo='Pra 6 pessoas', cima=True,
         visual=ficha('Purê liso', ['1 kg de batata', '1 xícara de leite quente', '80 g de manteiga gelada em cubos', 'sal e noz-moscada'], numero='77', rot=-1, rodape='o leite entra aos poucos')),
    dict(tema='escuro', olho='O final', titulo='Manteiga<br><em>fora do&nbsp;fogo.</em>',
         texto='Com a batata amassada e o leite quente já misturado, desliga o fogo e vai juntando a manteiga gelada até brilhar.'),
    dict(tema='verde', olho='Pra mais gente?', titulo='Cê fala pra quantos.<br><em>Ele refaz a&nbsp;conta.</em>',
         texto='O NuPrato adapta a quantidade e te guia no ponto, passo a passo.', nota='salva pra ceia'),
    FIM,
]),

# 78. Qua 23/12 12:40, mecanismo, capa foto
('78-faltou-no-dia-24', [
    dict(tema='foto', foto=rw('despensa'), fy=40, t=86, titulo='Dia 24, mercado fechado<br><em>e faltou um&nbsp;ingrediente.</em>'),
    dict(tema='papel', olho='Cê fala assim', titulo='Do jeito que&nbsp;tá.', cima=True,
         visual=ficha('O que cê contou', ['vou fazer o molho do assado', 'a receita pede vinho tinto', 'não tem vinho em casa', 'tem caldo, vinagre e mel'], numero='78', rot=1.2)),
    dict(tema='escuro', olho='O que ele faz', titulo='Troca pelo que<br><em>tem na&nbsp;despensa.</em>',
         texto='Caldo no lugar do vinho, com um fio de vinagre pra dar a acidez. E explica o que muda no sabor.'),
    dict(tema='creme', olho='O que muda', titulo='Ele conta<br><em>a&nbsp;diferença.</em>',
         texto='Sem vinho, o molho fica menos encorpado. Então reduz uns minutos a mais e fecha com manteiga gelada.'),
    dict(tema='escuro', olho='E segue junto', titulo='Passo a passo<br><em>até&nbsp;servir.</em>',
         texto='Ajusta quantidade e tempo pra sua cozinha e te guia em cada etapa da receita.'),
    dict(tema='verde', olho='Como funciona', titulo='Fala o prato.<br><em>Conta o que&nbsp;tem.</em>',
         texto='A receita vem pra sua casa, com a troca explicada.', nota='o que sempre falta na sua ceia?'),
    FIM,
]),

# 79. Qua 23/12 18:40, receita, capa ficha + pílula (papel) e foto no card 2
('79-cheesecake-sem-forno', [
    dict(tema='papel', selo='Sobremesa da ceia', titulo='Cheesecake<br><em>sem&nbsp;forno.</em>', t=88, cima=True,
         visual=ficha('Pra 8 pessoas', ['200 g de biscoito maisena', '80 g de manteiga derretida', '300 g de cream cheese', '200 ml de creme de leite fresco gelado'], numero='79', rot=-1.2)),
    dict(tema='foto', foto=rw('cheesecake'), fy=55, baixo=True, olho='O resultado', t=84, titulo='Base crocante,<br><em>creme&nbsp;firme.</em>'),
    dict(tema='creme', olho='Passo 1', titulo='Biscoito<br><em>vira&nbsp;base.</em>',
         texto='Tritura o biscoito, mistura com a manteiga derretida e aperta no fundo de uma forma de aro removível. Geladeira enquanto faz o creme.'),
    dict(tema='escuro', olho='Passo 2', titulo='Creme fresco<br><em>bem&nbsp;gelado.</em>',
         texto='Bate o creme de leite fresco com 80 g de açúcar até formar picos macios. Junta o cream cheese em temperatura ambiente e mistura só até ficar liso.'),
    dict(tema='papel', olho='O tempo', titulo='Faz hoje,<br>serve amanhã', cima=True,
         visual=ficha('Antes de servir', ['pelo menos 6 horas de geladeira', 'calda de frutas vermelhas por cima', 'tira do aro só na hora'], rot=1, rodape='faca quente corta limpo')),
    dict(tema='verde', olho='Sem cream cheese?', titulo='Cê conta o que tem.<br><em>Ele troca e&nbsp;explica.</em>',
         texto='Mascarpone deixa ainda mais cremoso. O NuPrato ajusta a receita e conta o que muda.', nota='salva pra ceia'),
    FIM,
]),

# 80. Qui 24/12 18:40, educação do dia, capa foto
('80-molho-da-assadeira', [
    dict(tema='foto', foto=rw('molho'), fy=50, t=86, titulo='Não lava a assadeira.<br><em>O molho tá&nbsp;aí.</em>'),
    dict(tema='creme', olho='O que é', titulo='O fundo<br><em>é&nbsp;sabor.</em>',
         texto='Aquela parte dourada que grudou na assadeira é o que o assado tem de mais gostoso. Vira molho em 10 minutos.'),
    dict(tema='papel', olho='O que vai', titulo='Molho da ceia', cima=True,
         visual=ficha('Molho de assadeira', ['o fundo da assadeira do assado', '1 xícara de caldo quente', '1 colher de manteiga gelada', 'sal e pimenta-do-reino'], numero='80', rot=1, rodape='vinho tinto é opcional')),
    dict(tema='escuro', olho='Passo 1', titulo='Solta o fundo<br><em>com&nbsp;caldo.</em>',
         texto='Tira o assado e o excesso de gordura. Assadeira no fogo baixo, joga o caldo quente e raspa o fundo com colher de pau.'),
    dict(tema='creme', olho='Passo 2', titulo='Reduz<br><em>e&nbsp;coa.</em>',
         texto='Deixa ferver até reduzir uns pela metade e coa. Desliga, junta a manteiga gelada e mexe até brilhar. Prova o sal só no fim.'),
    dict(tema='verde', olho='Qual é o seu assado?', titulo='Cê fala o prato.<br><em>Ele te guia até&nbsp;servir.</em>',
         texto='O NuPrato adapta a receita pra sua panela e pro seu forno, passo a passo.', nota='feliz Natal, salva pra próxima'),
    FIM,
]),

# 81. Sex 25/12 12:40, educação salvável, capa busca (creme)
('81-comida-fora-da-geladeira', [
    dict(tema='creme', titulo='Cê já pesquisou <em>isso&nbsp;aqui?</em>', t=86,
         visual=busca('quanto tempo a comida da ceia pode ficar fora da geladeira', [('ruim', 'A noite inteira na mesa', 'e no dia 25 vai pro almoço'), ('ruim', 'Esfriar no fogão até amanhã', 'panela tampada fora da geladeira'), ('bom', 'Até 2 horas fora', 'depois, geladeira')])),
    dict(tema='escuro', olho='A regra', titulo='Até 2 horas<br><em>fora da&nbsp;geladeira.</em>',
         texto='Comida pronta em temperatura ambiente por mais de 2 horas já não é segura. No calor de dezembro, menos ainda.'),
    dict(tema='papel', olho='Como guardar', titulo='Pra esfriar rápido', cima=True,
         visual=ficha('Faz assim', ['divide em potes rasos', 'tampa e leva pra geladeira', 'assado em fatias, não a peça inteira', 'nada de esperar esfriar no fogão'], numero='81', rot=-1)),
    dict(tema='creme', olho='Quanto dura', titulo='Uns 3 a 4 dias<br><em>na&nbsp;geladeira.</em>',
         texto='Carne, arroz e acompanhamentos bem guardados. Maionese e salada com molho, antes disso. Na dúvida, não serve.'),
    dict(tema='escuro', olho='Pra esquentar', titulo='Bem quente<br><em>por&nbsp;inteiro.</em>',
         texto='Esquenta só a porção que vai comer, até ferver ou ficar bem quente no meio. E reaquece uma vez só.'),
    dict(tema='verde', olho='E o almoço do dia 25?', titulo='Cê conta o que tem.<br><em>Ele monta o&nbsp;prato.</em>',
         texto='O NuPrato adapta a receita pro que tá na sua geladeira e te guia até servir.', nota='salva e manda pra quem fez a ceia'),
    FIM,
]),

# 82. Sex 25/12 18:40, sobremesa do calor, capa foto
('82-affogato', [
    dict(tema='foto', foto=rw('affogato'), fy=50, t=86, titulo='A sobremesa de Natal<br><em>pro calor que&nbsp;faz.</em>'),
    dict(tema='creme', olho='O que é', titulo='Affogato:<br><em>sorvete e&nbsp;café.</em>',
         texto='Uma bola de sorvete de creme e um café forte bem quente por cima. Em italiano, "afogado". Fica pronto em 1 minuto.'),
    dict(tema='papel', olho='O que vai', titulo='Por pessoa', cima=True,
         visual=ficha('Affogato', ['1 bola de sorvete de creme', '1 café espresso ou bem forte, quente', 'raspas de chocolate amargo', 'copo baixo gelado'], numero='82', rot=1)),
    dict(tema='escuro', olho='O truque', titulo='Copo<br><em>no&nbsp;freezer.</em>',
         texto='Deixa os copos uns 15 minutos no freezer antes. O sorvete derrete mais devagar e o café não vira sopa.'),
    dict(tema='creme', olho='Na mesa', titulo='Café vai<br><em>na frente de&nbsp;todos.</em>',
         texto='Monta as bolas antes e despeja o café na hora, um copo de cada vez. É a parte que todo mundo quer ver.'),
    dict(tema='verde', olho='Sem máquina de café?', titulo='Cê conta o que tem.<br><em>Ele ajusta e&nbsp;explica.</em>',
         texto='Café coado bem forte também funciona. O NuPrato adapta a receita pra sua cozinha.', nota='comenta: com ou sem chocolate?'),
    FIM,
]),

# 83. Sáb 26/12 10:40, brunch, capa texto gigante + pílula (creme), oferta no card 6, foto no card 2
('83-brunch-do-dia-26', [
    dict(tema='creme', selo='Sábado depois do Natal', t=96, titulo='Brunch<br><em>do dia&nbsp;26.</em>'),
    dict(tema='foto', foto=rw('croque'), fy=50, baixo=True, olho='O prato', t=84, titulo='Croque monsieur<br><em>com o presunto da&nbsp;ceia.</em>'),
    dict(tema='papel', olho='O que vai', titulo='Pra 4 pessoas', cima=True,
         visual=ficha('Croque monsieur', ['8 fatias de pão de forma grosso', 'presunto ou tender fatiado', '150 g de queijo gruyère ou muçarela', 'molho branco: manteiga, farinha e leite'], numero='83', rot=-1)),
    dict(tema='escuro', olho='O molho', titulo='Molho branco<br><em>em 5&nbsp;minutos.</em>',
         texto='1 colher de manteiga, 1 de farinha, 1 xícara de leite, sal e noz-moscada. Mexe no fogo baixo até engrossar.'),
    dict(tema='creme', olho='Monta e gratina', titulo='Forno até<br><em>dourar.</em>',
         texto='Pão, molho, presunto, queijo e pão de novo. Molho e queijo por cima, forno a 200 °C por uns 10 minutos.'),
    dict(tema='verde', olho='Fim de semana', titulo='Escolhe o prato do seu brunch.<br><em>A 1ª receita guiada é&nbsp;grátis.</em>',
         texto='Cê fala o que tem e o NuPrato adapta a receita e te guia até servir.'),
    FIM,
]),

# 84. Dom 27/12 17:40, receber, capa foto
('84-mesa-de-reveillon', [
    dict(tema='foto', foto=rw('reveillon'), fy=50, baixo=True, t=86, titulo='Mesa de Réveillon<br><em>branca e&nbsp;dourada.</em>'),
    dict(tema='creme', olho='A base', titulo='Toalha branca<br><em>e louça&nbsp;branca.</em>',
         texto='Branco em tudo deixa a mesa limpa e elegante. O dourado entra só nos detalhes, pra não pesar.'),
    dict(tema='escuro', olho='O brilho', titulo='Dourado<br><em>no&nbsp;detalhe.</em>',
         texto='Talher, um fio no guardanapo ou as velas. Se o talher é prata, o dourado vai só nas velas e já basta.'),
    dict(tema='papel', olho='O centro', titulo='Baixo e&nbsp;claro', cima=True,
         visual=ficha('Monta assim', ['flores brancas baixas', 'velas curtas', 'uvas e romã em tigelas', 'nada que tape quem senta na frente'], numero='84', rot=-1)),
    dict(tema='creme', olho='O truque', titulo='Mesa posta<br><em>no dia&nbsp;30.</em>',
         texto='Na véspera a mesa já fica pronta. No dia 31 cê cuida só da comida e do brinde.'),
    dict(tema='verde', olho='E o cardápio?', titulo='Cê fala pra quantos.<br><em>Ele ajusta cada&nbsp;receita.</em>',
         texto='O NuPrato adapta a quantidade, o tempo e o forno da sua casa, e te guia até servir.', nota='salva pro dia 30'),
    FIM,
]),
]
