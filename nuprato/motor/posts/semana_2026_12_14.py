"""Semana 14/12 a 20/12/2026 (linha alto padrão; semana antes do Natal).
Fotos: Runway (nano-banana-pro, 3:4, 1K, 20 créditos cada; Kairogen com 0 crédito), em nuprato/tiktok/cenas/runway__cena__*.
Calendário: 2 posts seg/qua/sex (12:40 e 18:40), 1 post ter/qui (18:40), sáb 10:40, dom 17:40.
Decisão dos números de 07/12: o alcance da semana veio dos reels de Natal com "comenta RECEITA" (até 1.198 contas);
carrossel ficou em 1 a 3. Carrosséis desta semana entram no tema da ceia, com capa de foto nas posições escuras,
pedido de comentário na anotação e sem repetir prato dos reels do Matheus da semana.
python3 carrossel.py posts/semana_2026_12_14.py
"""
import os as _os, sys; sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from carrossel import ficha, busca, par

CENAS = _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))), 'tiktok', 'cenas')
def rw(nome, v=1): return f'{CENAS}/runway__cena__{nome}__3x4__v{v}.jpg'

FIM = dict(tipo='final', titulo='Bora fazer o seu?', texto='Fala o prato. O NuPrato adapta pra sua cozinha e te guia até o fim.')

POSTS = [
# 65. Seg 14/12 12:40, educação, capa carimbo MITO (creme)
('65-selar-a-carne', [
    dict(tema='creme', carimbo=('MITO', 'mito'), t=88, titulo='"Selar a carne<br><em>segura o&nbsp;suco."</em>'),
    dict(tema='escuro', olho='Por que é mito', titulo='Carne não tem<br><em>poro pra&nbsp;fechar.</em>',
         texto='A crosta dourada não impede o líquido de sair. Carne selada perde suco do mesmo jeito que a outra.'),
    dict(tema='creme', olho='Então pra que selar?', titulo='Sabor<br><em>e&nbsp;cor.</em>',
         texto='Na frigideira bem quente, a superfície doura e ganha aquele gosto tostado. É isso que faz o prato parecer de restaurante.'),
    dict(tema='papel', olho='O que segura o suco', titulo='De verdade', cima=True,
         visual=ficha('Faz assim', ['não passar do ponto', 'carne seca por fora antes de ir pra panela', 'frigideira sem amontoar', 'descansar uns minutos antes de cortar'], numero='65', rot=1)),
    dict(tema='escuro', olho='Na ceia', titulo='Peça grande<br><em>também&nbsp;descansa.</em>',
         texto='Assado inteiro saindo do forno vai pra tábua coberto com papel-alumínio por uns 15 minutos. Aí corta.'),
    dict(tema='verde', olho='Ponto da sua carne', titulo='Cê fala o corte.<br><em>Ele te guia no&nbsp;ponto.</em>',
         texto='O NuPrato adapta a receita pra sua panela e pro seu forno, passo a passo.', nota='comenta qual carne vai na sua ceia'),
    FIM,
]),

# 66. Seg 14/12 18:40, receber, capa foto
('66-mesa-de-natal', [
    dict(tema='foto', foto=rw('mesaposta'), fy=50, baixo=True, t=86, titulo='Mesa de Natal bonita<br><em>com o que já&nbsp;tem.</em>'),
    dict(tema='creme', olho='A base', titulo='Louça branca<br><em>combina com&nbsp;tudo.</em>',
         texto='Não precisa de jogo novo. Prato branco, taça transparente e talher limpo já deixam a mesa elegante.'),
    dict(tema='escuro', olho='O detalhe', titulo='Guardanapo<br><em>com&nbsp;alecrim.</em>',
         texto='Guardanapo de pano dobrado e um raminho de alecrim por cima. Cheira bem e custa quase nada.'),
    dict(tema='papel', olho='O centro', titulo='Baixo e&nbsp;natural', cima=True,
         visual=ficha('Monta assim', ['galhos de eucalipto ou ervas', 'velas baixas', 'frutas da estação espalhadas', 'nada que tape quem senta na frente'], numero='66', rot=-1)),
    dict(tema='creme', olho='O truque', titulo='Mesa posta<br><em>na&nbsp;véspera.</em>',
         texto='Dia 23 à noite a mesa já fica pronta. No dia 24 cê só cuida da comida.'),
    dict(tema='verde', olho='E o cardápio?', titulo='Cê fala pra quantos.<br><em>Ele ajusta cada&nbsp;receita.</em>',
         texto='O NuPrato adapta a quantidade, o tempo e o forno da sua casa, e te guia até servir.', nota='marca quem põe a mesa'),
    FIM,
]),

# 67. Ter 15/12 18:40, receita, capa ficha (papel) + foto no card 2
('67-tiramisu', [
    dict(tema='papel', selo='Sobremesa da ceia', titulo='Tiramisù<br><em>sem ovo&nbsp;cru.</em>', t=88, cima=True,
         visual=ficha('Pra 6 pessoas', ['250 g de mascarpone', '200 ml de creme de leite fresco gelado', '80 g de açúcar', 'biscoito champanhe, café forte e cacau'], numero='67', rot=-1.2)),
    dict(tema='foto', foto=rw('tiramisu'), fy=55, baixo=True, olho='O resultado', t=84, titulo='Camadas firmes,<br><em>creme&nbsp;leve.</em>'),
    dict(tema='creme', olho='Passo 1', titulo='Creme fresco<br><em>vira&nbsp;chantilly.</em>',
         texto='Bate o creme de leite fresco bem gelado com o açúcar até formar picos macios. Junta o mascarpone e mistura só até ficar liso.'),
    dict(tema='escuro', olho='Passo 2', titulo='Biscoito<br><em>só&nbsp;mergulha.</em>',
         texto='Um segundo de cada lado no café frio. Se encharcar, desmancha. Uma camada de biscoito, uma de creme, e repete.'),
    dict(tema='papel', olho='O tempo', titulo='Faz na&nbsp;véspera', cima=True,
         visual=ficha('Antes de servir', ['umas 6 horas de geladeira', 'melhor ainda de um dia pro outro', 'cacau peneirado só na hora'], rot=1, rodape='cacau antes empapa')),
    dict(tema='verde', olho='Sem mascarpone?', titulo='Cê conta o que tem.<br><em>Ele troca e&nbsp;explica.</em>',
         texto='Cream cheese com o mesmo creme fresco funciona e fica mais azedinho. O NuPrato ajusta e conta o que muda.', nota='salva pra ceia'),
    FIM,
]),

# 68. Qua 16/12 12:40, mecanismo, capa foto
('68-ceia-pra-10', [
    dict(tema='foto', foto=rw('ceiagrande'), fy=45, t=86, titulo='A ceia era pra 6.<br><em>Agora vem&nbsp;10.</em>'),
    dict(tema='papel', olho='Cê fala assim', titulo='Do jeito que&nbsp;tá.', cima=True,
         visual=ficha('O que cê contou', ['assado, arroz e salada pra 6', 'agora são 10 pessoas', 'forno pequeno, 1 assadeira por vez', 'fogão de 4 bocas'], numero='68', rot=1.2)),
    dict(tema='escuro', olho='O que ele faz', titulo='Refaz a conta<br><em>de cada&nbsp;receita.</em>',
         texto='Quantidade de carne, de arroz e de folhas pra 10. E explica o que mudou em cada uma.'),
    dict(tema='creme', olho='O que não multiplica igual', titulo='Sal e tempo<br><em>não&nbsp;dobram.</em>',
         texto='Mais comida não pede o dobro de sal nem o dobro de forno. O NuPrato ajusta aos poucos e te avisa quando provar.'),
    dict(tema='escuro', olho='E o forno pequeno?', titulo='Ele organiza<br><em>a&nbsp;ordem.</em>',
         texto='O que aguenta esperar vai primeiro, o assado entra por último e a salada só é temperada na hora de servir.'),
    dict(tema='verde', olho='Como funciona', titulo='Fala o prato.<br><em>Conta pra&nbsp;quantos.</em>',
         texto='E o que tem na sua cozinha. A receita vem pra sua casa, passo a passo.', nota='quantos vêm na sua ceia?'),
    FIM,
]),

# 69. Qua 16/12 18:40, educação, capa antes e depois (papel)
('69-cuscuz-marroquino', [
    dict(tema='papel', titulo='Acompanhamento<br>da ceia<br><em>em 5&nbsp;minutos.</em>', t=78, cima=True,
         visual=par(ficha('Arroz', [('x', 'uns 20 a 25 min'), ('x', 'panela no fogo'), ('x', 'boca do fogão ocupada')], rot=-2, fita=False),
                    ficha('Cuscuz marroquino', ['5 min', 'só água fervente', 'sem fogo nenhum'], rot=1.5, fita=False),
                    rot_a='Do jeito de sempre', rot_b='Do jeito rápido')),
    dict(tema='escuro', olho='O que é', titulo='Sêmola de trigo<br><em>que só&nbsp;hidrata.</em>',
         texto='É diferente do cuscuz de milho. Vem pré-cozido: cê joga a água quente por cima, tampa e pronto.'),
    dict(tema='papel', olho='A medida', titulo='Um pra&nbsp;um', cima=True,
         visual=ficha('Pra 6 pessoas', ['2 xícaras de cuscuz marroquino', '2 xícaras de caldo ou água fervente', 'azeite e sal', 'tampa por 5 minutos'], numero='69', rot=-1, rodape='solta com o garfo depois')),
    dict(tema='creme', olho='O que deixa bonito', titulo='Legume assado<br><em>e muita&nbsp;erva.</em>',
         texto='Abobrinha, pimentão e cebola roxa assados, hortelã, salsinha, raspas de limão, damasco picado e amêndoa tostada.'),
    dict(tema='escuro', olho='Na ceia', titulo='Libera o forno<br><em>e o&nbsp;fogão.</em>',
         texto='Enquanto o assado ocupa o forno, o acompanhamento fica pronto numa tigela. Serve morno ou em temperatura ambiente.'),
    dict(tema='verde', olho='Pra mais gente?', titulo='Cê fala pra quantos.<br><em>Ele ajusta a&nbsp;tigela.</em>',
         texto='O NuPrato adapta a receita e troca o que faltar na sua despensa.', nota='salva pra ceia'),
    FIM,
]),

# 70. Qui 17/12 18:40, receita, capa foto
('70-salada-da-ceia', [
    dict(tema='foto', foto=rw('salada'), fy=55, t=86, titulo='A salada que some<br><em>primeiro da&nbsp;ceia.</em>'),
    dict(tema='creme', olho='A regra', titulo='Doce, crocante<br><em>e&nbsp;ácido.</em>',
         texto='Folha amarga, fruta doce, castanha tostada e um queijo macio. Cada garfada tem um pouco de tudo.'),
    dict(tema='papel', olho='O que vai', titulo='Pra 8 pessoas', cima=True,
         visual=ficha('Salada da ceia', ['rúcula e folhas verdes', '1 manga madura em fatias', 'castanha de caju tostada', 'queijo branco, cebola roxa e romã'], numero='70', rot=1)),
    dict(tema='escuro', olho='O molho', titulo='Mostarda<br><em>e&nbsp;mel.</em>',
         texto='3 colheres de azeite, 1 de mostarda, 1 de mel, 1 de suco de limão e sal. Chacoalha num pote fechado.'),
    dict(tema='creme', olho='O detalhe', titulo='Tempera<br><em>na hora de&nbsp;servir.</em>',
         texto='Folha temperada antes murcha na travessa. Monta tudo, deixa o molho do lado e junta só quando for pra mesa.'),
    dict(tema='verde', olho='Sem manga ou sem romã?', titulo='Cê conta o que tem.<br><em>Ele troca e&nbsp;explica.</em>',
         texto='Pera no lugar da manga, cranberry seca no lugar da romã: o NuPrato adapta a receita pra sua cozinha.', nota='comenta se leva fruta na salada'),
    FIM,
]),

# 71. Sex 18/12 12:40, educação salvável, capa busca (creme)
('71-ceia-sem-correria', [
    dict(tema='creme', titulo='Cê já pesquisou <em>isso&nbsp;aqui?</em>', t=86,
         visual=busca('como fazer a ceia sem passar o dia 24 na cozinha', [('ruim', 'Deixar tudo pro dia 24', 'o forno não dá conta'), ('ruim', 'Testar receita nova no dia', 'sem tempo pra errar'), ('bom', 'Dividir em 3 dias', 'e o dia 24 fica leve')])),
    dict(tema='escuro', olho='Dia 22', titulo='Compra<br><em>e&nbsp;planeja.</em>',
         texto='Compra o que não estraga e o que precisa de tempo. Bacalhau começa a dessalgar aqui, na geladeira.'),
    dict(tema='papel', olho='Dia 23', titulo='O que melhora de um dia pro&nbsp;outro', cima=True,
         visual=ficha('Faz na véspera', ['sobremesas de geladeira', 'molhos e o tempero da carne', 'legumes lavados e picados em pote', 'a mesa posta'], numero='71', rot=-1)),
    dict(tema='creme', olho='Dia 24 de manhã', titulo='O que aguenta<br><em>esperar.</em>',
         texto='Farofa, acompanhamentos que servem mornos e o arroz quase pronto. A cozinha fica livre pra tarde.'),
    dict(tema='escuro', olho='Dia 24 à tarde', titulo='Forno<br><em>e&nbsp;finalização.</em>',
         texto='O assado entra no horário certo pra sair na hora da ceia. Salada só é temperada quando for pra mesa.'),
    dict(tema='verde', olho='Cada receita no tempo certo', titulo='Cê fala o cardápio.<br><em>Ele te guia em&nbsp;cada&nbsp;uma.</em>',
         texto='O NuPrato adapta a quantidade e o tempo de cada receita pra sua cozinha.', nota='salva e manda pra quem divide a ceia'),
    FIM,
]),

# 72. Sex 18/12 18:40, sobremesa, capa foto
('72-pavlova', [
    dict(tema='foto', foto=rw('pavlova'), fy=50, t=86, titulo='Pavlova:<br><em>a sobremesa que&nbsp;impressiona.</em>'),
    dict(tema='creme', olho='O que é', titulo='Merengue crocante<br><em>por&nbsp;fora.</em>',
         texto='Por dentro fica macio, quase um marshmallow. Por cima, chantilly e frutas vermelhas.'),
    dict(tema='papel', olho='O merengue', titulo='Pra 8 pessoas', cima=True,
         visual=ficha('Base', ['4 claras em temperatura ambiente', '200 g de açúcar', '1 colher de chá de vinagre ou limão', '1 colher de sopa de amido de milho'], numero='72', rot=1, rodape='tigela sem nenhuma gordura')),
    dict(tema='escuro', olho='O forno', titulo='Baixo<br><em>e&nbsp;demorado.</em>',
         texto='Uns 120 °C por 1 hora a 1h15. Desliga e deixa esfriar lá dentro, com a porta fechada, pra não rachar.'),
    dict(tema='creme', olho='O detalhe', titulo='Monta só<br><em>na&nbsp;hora.</em>',
         texto='O merengue pode ser feito na véspera e guardado em pote fechado, fora da geladeira. Chantilly e fruta só antes de servir.'),
    dict(tema='verde', olho='Merengue pede cuidado', titulo='Cê fala o seu forno.<br><em>Ele ajusta o&nbsp;tempo.</em>',
         texto='O NuPrato adapta a receita pra sua cozinha e te guia no ponto das claras.', nota='comenta qual fruta vai na sua'),
    FIM,
]),

# 73. Sáb 19/12 10:40, ceia pequena, capa texto gigante + pílula (creme), oferta no card 6
('73-ceia-pequena', [
    dict(tema='creme', selo='Sábado antes do Natal', t=96, titulo='Ceia pequena<br><em>também é&nbsp;ceia.</em>'),
    dict(tema='escuro', olho='A conta', titulo='Um principal,<br><em>dois acompanhamentos.</em>',
         texto='E uma sobremesa. Pra 2 a 4 pessoas, isso já é uma ceia completa, sem sobra pra semana inteira.'),
    dict(tema='papel', olho='O principal', titulo='Peça do tamanho da&nbsp;mesa', cima=True,
         visual=ficha('Troca assim', ['um filé-mignon inteiro', 'ou um frango assado com ervas', 'carne sem osso: uns 200 g por pessoa'], numero='73', rot=-1)),
    dict(tema='creme', olho='O capricho', titulo='Menos prato,<br><em>mais&nbsp;cuidado.</em>',
         texto='Com menos coisa no fogo, sobra tempo pro molho bom, pra mesa posta e pra sentar junto.'),
    dict(tema='escuro', olho='A sobremesa', titulo='Em taça,<br><em>uma pra&nbsp;cada.</em>',
         texto='Tiramisù ou panna cotta em taças individuais: feitas na véspera, servidas direto da geladeira.'),
    dict(tema='verde', olho='Fim de semana', titulo='Escolhe o prato da sua ceia.<br><em>A 1ª receita guiada é&nbsp;grátis.</em>',
         texto='Cê fala pra quantos e o NuPrato ajusta a receita e te guia até servir.'),
    FIM,
]),

# 74. Dom 20/12 17:40, receita, capa foto
('74-lentilha-ano-novo', [
    dict(tema='foto', foto=rw('lentilha'), fy=55, t=86, titulo='Lentilha de Ano-Novo<br><em>que não vira&nbsp;papa.</em>'),
    dict(tema='creme', olho='O erro comum', titulo='Cozinhar demais<br><em>e&nbsp;mexer.</em>',
         texto='Lentilha não precisa ficar de molho. Passou do ponto, desmancha. Ela tem que ficar macia, mas inteira.'),
    dict(tema='papel', olho='O que vai', titulo='Pra 6 pessoas', cima=True,
         visual=ficha('Lentilha com linguiça', ['500 g de lentilha', '300 g de linguiça em rodelas', 'cebola, alho e cenoura', 'louro e salsinha'], numero='74', rot=1)),
    dict(tema='escuro', olho='Passo 1', titulo='Cozinha separada,<br><em>só com&nbsp;louro.</em>',
         texto='Lentilha lavada em água com louro, uns 20 a 25 minutos, provando. Macia e inteira, escorre e guarda um pouco do caldo.'),
    dict(tema='creme', olho='Passo 2', titulo='Linguiça dourada,<br><em>depois o&nbsp;resto.</em>',
         texto='Doura a linguiça e refoga cebola, alho e cenoura na mesma panela. Junta a lentilha, um pouco do caldo, sal e salsinha.'),
    dict(tema='verde', olho='Sem linguiça?', titulo='Cê conta o que tem.<br><em>Ele troca e&nbsp;explica.</em>',
         texto='Bacon ou cogumelo dourado no lugar: o NuPrato adapta a receita pra sua cozinha.', nota='salva pro dia 31'),
    FIM,
]),
]
