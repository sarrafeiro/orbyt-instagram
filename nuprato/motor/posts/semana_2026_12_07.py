"""Semana 07/12 a 13/12/2026 (linha nova: cozinha organizada, receitas diferentes, ingrediente sofisticado).
Fotos: Runway (nano-banana-pro, 3:4, 1K, 20 créditos cada; Kairogen com 0 crédito), em nuprato/tiktok/cenas/runway__cena__*.
Calendário: 2 posts seg/qua/sex (12:40 e 18:40), 1 post ter/qui (18:40), sáb 10:40, dom 17:40.
Decisão dos números de 30/11: capa de foto nas 5 posições escuras, mecanismo com o que tem, antes e depois e mito ou verdade;
capa de número fica fora nesta semana (pior do feed duas semanas).
python3 carrossel.py posts/semana_2026_12_07.py
"""
import os as _os, sys; sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from carrossel import ficha, busca, par

CENAS = _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))), 'tiktok', 'cenas')
def rw(nome, v=1): return f'{CENAS}/runway__cena__{nome}__3x4__v{v}.jpg'

FIM = dict(tipo='final', titulo='Bora fazer o seu?', texto='Fala o prato. O NuPrato adapta pra sua cozinha e te guia até o fim.')

POSTS = [
# 55. Seg 07/12 12:40, educação, capa carimbo VERDADE (creme)
('55-cacio-e-pepe', [
    dict(tema='creme', carimbo=('VERDADE', 'verdade'), t=92, titulo='"Cacio e pepe leva<br><em>só 3&nbsp;ingredientes."</em>'),
    dict(tema='escuro', olho='Por que é verdade', titulo='Massa, pecorino<br><em>e&nbsp;pimenta.</em>',
         texto='Sem creme de leite, sem manteiga na versão clássica. O molho nasce do queijo com a água do cozimento.'),
    dict(tema='papel', olho='O que vai', titulo='Pra 2 pessoas', cima=True,
         visual=ficha('Cacio e pepe', ['200 g de espaguete ou tonnarelli', '80 g de pecorino ralado fino', 'pimenta-do-reino em grão', 'a água da massa'], numero='55', rot=1)),
    dict(tema='creme', olho='O truque', titulo='Pimenta tostada,<br><em>queijo em&nbsp;pasta.</em>',
         texto='Tosta a pimenta moída na frigideira seca. Mistura o pecorino com um pouco de água morna da massa até virar uma pasta lisa.'),
    dict(tema='escuro', olho='O ponto', titulo='Fora do fogo<br><em>pra não&nbsp;empelotar.</em>',
         texto='Massa al dente na frigideira com a pimenta e uma concha de água. Desliga, junta a pasta de queijo e mexe rápido até ficar cremoso.'),
    dict(tema='verde', olho='Sem pecorino?', titulo='Cê conta o que tem.<br><em>Ele adapta a&nbsp;receita.</em>',
         texto='Parmesão no lugar muda o sal e o sabor: o NuPrato ajusta e explica o que mudou.', nota='salva pro jantar de hoje'),
    FIM,
]),

# 56. Seg 07/12 18:40, organização, capa foto
('56-geladeira-de-chef', [
    dict(tema='foto', foto=rw('geladeira'), fy=40, baixo=True, t=88, titulo='Geladeira de chef<br><em>é organizada assim.</em>'),
    dict(tema='creme', olho='A lógica', titulo='Cada prateleira<br><em>tem&nbsp;função.</em>',
         texto='Em cozinha profissional ninguém procura nada. Pronto pra usar fica na frente, o que pede cuidado fica no lugar mais frio.'),
    dict(tema='papel', olho='Na prática', titulo='De cima pra baixo', cima=True,
         visual=ficha('Organiza assim', ['em cima: o que já está pronto', 'no meio: queijos, ovos e laticínios', 'embaixo: carne crua, em pote fechado', 'gaveta: legumes e verduras'], numero='56', rot=-1, rodape='carne crua nunca em cima')),
    dict(tema='escuro', olho='O segredo', titulo='Pote de vidro<br><em>e&nbsp;etiqueta.</em>',
         texto='Cê vê o que tem sem abrir nada e anota a data. Ervas lavadas em pote com água duram bem mais.'),
    dict(tema='creme', olho='O que muda no jantar', titulo='Abre a porta<br><em>e já vê o&nbsp;jantar.</em>',
         texto='Com tudo à vista, cê sabe na hora o que dá pra fazer hoje e o que precisa sair primeiro.'),
    dict(tema='verde', olho='Como o NuPrato ajuda', titulo='Fala o que tem.<br><em>Ele monta o&nbsp;jantar.</em>',
         texto='Conta o que tem na geladeira, pra quantos e o que tem na cozinha. Ele adapta a receita e te guia até servir.', nota='marca quem precisa ver isso'),
    FIM,
]),

# 57. Ter 08/12 18:40, receita, capa ficha (papel) + foto no card 2
('57-risoto-limao-camarao', [
    dict(tema='papel', selo='Jantar de terça', titulo='Risoto de<br>limão-siciliano<br><em>com&nbsp;camarão.</em>', t=80, cima=True,
         visual=ficha('Pra 2 pessoas', ['160 g de arroz arbóreo', '250 g de camarão limpo', '1 limão-siciliano', 'caldo quente, manteiga e parmesão'], numero='57', rot=-1.2)),
    dict(tema='foto', foto=rw('risotocamarao'), fy=55, baixo=True, olho='O resultado', t=84, titulo='Cremoso, cítrico<br><em>e&nbsp;leve.</em>'),
    dict(tema='creme', olho='Passo 1', titulo='Camarão primeiro,<br><em>e&nbsp;rápido.</em>',
         texto='Frigideira bem quente, um fio de azeite, 1 minuto de cada lado. Tira e reserva: ele volta só no fim pra não ficar borrachudo.'),
    dict(tema='escuro', olho='Passo 2', titulo='Arroz e caldo<br><em>concha a&nbsp;concha.</em>',
         texto='Cebola na manteiga, arroz até ficar translúcido, um pouco de vinho branco se tiver e o caldo quente aos poucos, uns 17 minutos.'),
    dict(tema='papel', olho='Finaliza', titulo='Fora do&nbsp;fogo', cima=True,
         visual=ficha('Mantecatura', ['manteiga gelada', 'parmesão ralado', 'raspas e um fio de suco de limão', 'camarão de volta por cima'], rot=1, rodape='limão só no fim, senão amarga')),
    dict(tema='verde', olho='Sem camarão?', titulo='Cê conta o que tem.<br><em>Ele troca e&nbsp;explica.</em>',
         texto='Aspargos, ervilha fresca ou só limão e parmesão: o NuPrato adapta a receita pra sua cozinha.', nota='salva pro próximo jantar'),
    FIM,
]),

# 58. Qua 09/12 12:40, mecanismo, capa foto
('58-tinha-cogumelo', [
    dict(tema='foto', foto=rw('cogumelo'), fy=55, t=86, titulo='Tinha cogumelo, massa<br><em>e meio&nbsp;limão.</em>'),
    dict(tema='papel', olho='Cê fala assim', titulo='Do jeito que&nbsp;tá.', cima=True,
         visual=ficha('O que cê contou', ['uma bandeja de cogumelos', 'meio pacote de talharim', 'meio limão e um pedaço de parmesão', 'jantar pra 2, só fogão'], numero='58', rot=1.2)),
    dict(tema='escuro', olho='O que ele faz', titulo='Monta o jantar<br><em>com o que&nbsp;tem.</em>',
         texto='Talharim com cogumelos dourados na manteiga, tomilho, raspas de limão e parmesão. E explica cada escolha.'),
    dict(tema='creme', olho='O ponto', titulo='Cogumelo dourado<br><em>não&nbsp;aguado.</em>',
         texto='Frigideira bem quente, sem amontoar e sal só depois de dourar. O NuPrato te guia no ponto de cada etapa.'),
    dict(tema='verde', olho='Como funciona', titulo='Fala o prato.<br><em>Conta o que&nbsp;tem.</em>',
         texto='Quantas pessoas, o que tem na geladeira e na cozinha. A receita vem pra sua casa.', nota='o que tem na sua geladeira hoje?'),
    FIM,
]),

# 59. Qua 09/12 18:40, educação, capa antes e depois (papel)
('59-polvo-na-pressao', [
    dict(tema='papel', titulo='Polvo macio<br><em>sem passar a tarde no&nbsp;fogo.</em>', t=78, cima=True,
         visual=par(ficha('Panela comum', [('x', '45 min a 1 hora'), ('x', 'fogo vigiado'), ('x', 'pode endurecer')], rot=-2, fita=False),
                    ficha('Panela de pressão', ['15 a 20 min', 'na própria água', 'macio por igual'], rot=1.5, fita=False),
                    rot_a='Do jeito longo', rot_b='Do jeito rápido')),
    dict(tema='escuro', olho='O segredo', titulo='Ele cozinha<br><em>na própria&nbsp;água.</em>',
         texto='Polvo solta bastante líquido. Na pressão, entra com cebola e louro, sem água nenhuma, e fica macio sem perder sabor.'),
    dict(tema='creme', olho='Antes de tudo', titulo='Congela<br><em>antes de&nbsp;cozinhar.</em>',
         texto='Polvo fresco congelado e descongelado na geladeira fica mais macio. O congelamento ajuda a quebrar as fibras.'),
    dict(tema='papel', olho='O tempo', titulo='Na pressão', cima=True,
         visual=ficha('Faz assim', ['polvo de 1,5 kg, cebola e louro', 'uns 15 a 20 min depois de pegar pressão', 'espera a pressão sair sozinha', 'testa com o garfo no tentáculo grosso'], rot=-1, rodape='polvo maior pede mais tempo')),
    dict(tema='escuro', olho='Pra servir', titulo='Grelhado<br><em>com&nbsp;batata.</em>',
         texto='Tentáculos na frigideira bem quente pra dourar, batata ao murro, azeite bom, alho e páprica.'),
    dict(tema='verde', olho='Polvo maior ou menor?', titulo='Cê conta o peso.<br><em>Ele ajusta o&nbsp;tempo.</em>',
         texto='O NuPrato adapta a receita pra sua panela e explica o que mudou.', nota='salva pra ceia'),
    FIM,
]),

# 60. Qui 10/12 18:40, receber, capa foto
('60-tabua-de-frios', [
    dict(tema='foto', foto=rw('tabua'), fy=50, t=86, titulo='Tábua de frios<br><em>que parece de&nbsp;festa.</em>'),
    dict(tema='creme', olho='A regra', titulo='Três queijos,<br><em>dois frios, muita&nbsp;cor.</em>',
         texto='Um macio, um curado e um diferente. Dois frios que contrastam. O resto é fruta, castanha e algo doce.'),
    dict(tema='papel', olho='O que vai', titulo='Pra 6 pessoas', cima=True,
         visual=ficha('Monta assim', ['brie, queijo curado e gorgonzola', 'presunto cru e salame', 'uva, figo e damasco', 'nozes, mel e torradinhas'], numero='60', rot=1)),
    dict(tema='escuro', olho='A montagem', titulo='Do maior<br><em>pro&nbsp;menor.</em>',
         texto='Primeiro os queijos e o pote de mel, espalhados. Depois os frios dobrados, as frutas nos vãos e as castanhas fechando os buracos.'),
    dict(tema='creme', olho='O detalhe', titulo='Queijo fora da geladeira<br><em>meia hora&nbsp;antes.</em>',
         texto='Gelado, o queijo não tem cheiro nem sabor. Na temperatura certa, cada um aparece.'),
    dict(tema='verde', olho='Vem mais gente?', titulo='Cê fala pra quantos.<br><em>Ele ajusta a&nbsp;tábua.</em>',
         texto='O NuPrato adapta a quantidade e sugere o que combina com o que cê já tem.', nota='marca quem leva o vinho'),
    FIM,
]),

# 61. Sex 11/12 12:40, dezembro, capa texto gigante + pílula (creme)
('61-drinks-sem-alcool', [
    dict(tema='creme', selo='Dezembro', t=96, titulo='Brinde sem álcool<br><em>também é&nbsp;bonito.</em>'),
    dict(tema='escuro', olho='Por que ter na mesa', titulo='Todo mundo<br><em>brinda&nbsp;junto.</em>',
         texto='Criança, quem dirige, quem não bebe. Um drink bonito na taça faz parte da festa tanto quanto o vinho.'),
    dict(tema='papel', olho='Drink 1', titulo='Siciliana com&nbsp;alecrim', cima=True,
         visual=ficha('Na taça', ['suco de limão-siciliano', 'xarope de açúcar com alecrim', 'água com gás bem gelada', 'gelo e um ramo de alecrim'], numero='61', rot=-1)),
    dict(tema='creme', olho='Drink 2', titulo='Hibisco<br><em>com&nbsp;laranja.</em>',
         texto='Chá de hibisco forte e gelado, suco de laranja, um pouco de mel e rodelas de laranja. A cor já faz o brinde.'),
    dict(tema='escuro', olho='Drink 3', titulo='Maracujá, hortelã<br><em>e&nbsp;tônica.</em>',
         texto='Polpa de maracujá, folhas de hortelã amassadas com açúcar, gelo e tônica por cima. Amargo, doce e azedo na mesma taça.'),
    dict(tema='verde', olho='Pra ceia', titulo='Cê fala pra quantos.<br><em>Ele calcula a&nbsp;jarra.</em>',
         texto='O NuPrato adapta a receita pra quantidade da sua mesa.', nota='qual vai pra sua ceia?'),
    FIM,
]),

# 62. Sex 11/12 18:40, ensaio da ceia, capa foto
('62-bacalhau-de-natal', [
    dict(tema='foto', foto=rw('bacalhau', 2), fy=55, t=86, titulo='Bacalhau de Natal<br><em>testa antes do&nbsp;dia 24.</em>'),
    dict(tema='escuro', olho='O passo que ninguém pula', titulo='Dessalga<br><em>com&nbsp;tempo.</em>',
         texto='Lombo em água fria na geladeira por 24 a 48 horas, trocando a água umas 4 vezes. Prova uma lasquinha antes de assar.'),
    dict(tema='papel', olho='O que vai', titulo='Pra 6 pessoas', cima=True,
         visual=ficha('Bacalhau no forno', ['1 kg de lombo dessalgado', '1 kg de batata pequena', 'cebola roxa, alho e azeitona', 'brócolis e muito azeite'], numero='62', rot=-1)),
    dict(tema='creme', olho='Passo 1', titulo='Batata<br><em>ao&nbsp;murro.</em>',
         texto='Batata cozida com casca, amassada com a mão de leve e assada com azeite e sal até dourar as bordas.'),
    dict(tema='escuro', olho='Passo 2', titulo='Tudo na travessa,<br><em>azeite sem&nbsp;dó.</em>',
         texto='Lombo, batata, cebola em rodelas, alho e azeitona. Cobre de azeite e forno a 200 °C por uns 20 a 25 minutos. Brócolis no fim.'),
    dict(tema='verde', olho='Ceia pra mais gente?', titulo='Cê fala pra quantos.<br><em>Ele ajusta a&nbsp;travessa.</em>',
         texto='O NuPrato adapta a quantidade, o tempo e o forno da sua casa.', nota='marca quem faz a ceia'),
    FIM,
]),

# 63. Sáb 12/12 10:40, sobremesa de fim de semana, capa busca (creme) + foto no card 2
('63-panna-cotta', [
    dict(tema='creme', titulo='Cê já pesquisou <em>isso&nbsp;aqui?</em>', t=86,
         visual=busca('panna cotta fácil de fazer em casa', [('ruim', 'Achar que é difícil', 'é creme, açúcar e gelatina'), ('ruim', 'Ferver o creme', 'só aquece, não ferve'), ('bom', 'Fala pro NuPrato quantas taças', 'ele ajusta e te guia')])),
    dict(tema='foto', foto=rw('pannacotta', 2), fy=55, baixo=True, olho='O resultado', t=84, titulo='De restaurante,<br><em>feita na&nbsp;véspera.</em>'),
    dict(tema='papel', olho='O que vai', titulo='Pra 6 taças', cima=True,
         visual=ficha('Panna cotta', ['500 ml de creme de leite fresco', '100 ml de leite', '80 g de açúcar e baunilha', '1 envelope de gelatina incolor'], numero='63', rot=1, rodape='hidrata a gelatina antes')),
    dict(tema='escuro', olho='Passo 1', titulo='Aquece,<br><em>não&nbsp;ferve.</em>',
         texto='Creme, leite, açúcar e baunilha no fogo baixo até soltar fumacinha. Desliga e junta a gelatina hidratada, mexendo até dissolver.'),
    dict(tema='creme', olho='Passo 2', titulo='Geladeira<br><em>e&nbsp;paciência.</em>',
         texto='Distribui nas taças e leva pra geladeira por umas 4 horas, até firmar. Por cima, calda de frutas vermelhas.'),
    dict(tema='verde', olho='Fim de semana', titulo='Escolhe a sobremesa.<br><em>A 1ª receita guiada é&nbsp;grátis.</em>',
         texto='O NuPrato adapta a receita pra sua cozinha e te guia até servir.'),
    FIM,
]),

# 64. Dom 13/12 17:40, técnica, capa foto
('64-faca-afiada', [
    dict(tema='foto', foto=rw('faca'), fy=50, baixo=True, t=86, titulo='Faca afiada:<br><em>a técnica&nbsp;esquecida.</em>'),
    dict(tema='creme', olho='Por que importa', titulo='Faca cega<br><em>é a mais&nbsp;perigosa.</em>',
         texto='Ela escorrega em vez de cortar e exige força. Faca afiada vai onde cê manda e esmaga menos o alimento.'),
    dict(tema='papel', olho='Afiar e assentar', titulo='Não é a mesma&nbsp;coisa', cima=True,
         visual=ficha('Na prática', ['chaira: assenta o fio, toda semana', 'pedra: afia de verdade, de tempos em tempos', 'ângulo baixo e constante', 'os dois lados por igual'], numero='64', rot=-1)),
    dict(tema='escuro', olho='O cuidado', titulo='Nada de<br><em>lava-louças.</em>',
         texto='Lava à mão, seca na hora e guarda em bloco ou barra magnética. Na gaveta solta, o fio estraga.'),
    dict(tema='creme', olho='A tábua também conta', titulo='Madeira<br><em>em vez de&nbsp;vidro.</em>',
         texto='Tábua de vidro ou mármore cega a faca em poucos cortes. Madeira ou polietileno preservam o fio.'),
    dict(tema='verde', olho='Semana nova', titulo='Cê fala o prato.<br><em>Ele te guia no&nbsp;corte.</em>',
         texto='O NuPrato te guia passo a passo, com o ponto de cada etapa.', nota='salva e confere a sua faca'),
    FIM,
]),
]
