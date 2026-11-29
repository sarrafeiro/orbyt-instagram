"""Semana 30/11 a 06/12/2026 (tarefa semanal de 29/11). Ordem = ordem de publicação.
Calendário: 2 posts seg/qua/sex (12:40 e 18:40), 1 post ter/qui (18:40), sáb 10:40, dom 17:40.
Sem carrossel com foto: Kairogen com 0 crédito em 29/11 e nenhuma cena inédita sobrando.
python3 carrossel.py posts/semana_2026_11_30.py
"""
import os as _os, sys; sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from carrossel import ficha, busca, numero, lista, par

FIM = dict(tipo='final', titulo='Bora fazer o seu?', texto='Fala o prato. O NuPrato adapta pra sua cozinha e te guia até o fim.')

POSTS = [
# 45. Seg 30/11 12:40, educação salvável, capa carimbo MITO (creme)
('45-sal-feijao', [
    dict(tema='creme', carimbo=('MITO', 'mito'), t=92, titulo='"Sal no começo <em>endurece o&nbsp;feijão."</em>'),
    dict(tema='escuro', olho='Por que é mito', titulo='O sal <em>não trava o&nbsp;caroço.</em>',
         texto='Feijão cozido com sal desde o começo amacia do mesmo jeito. E já pega gosto por dentro, não só no caldo.'),
    dict(tema='papel', olho='O que deixa duro de verdade', titulo='Os culpados', cima=True,
         visual=ficha('Atrasa o feijão', [('x', 'feijão velho, guardado há muito tempo'), ('x', 'tomate logo no começo')], numero='45', rot=1, rodape='tomate entra quando o caroço já tiver macio')),
    dict(tema='creme', olho='Faz assim', titulo='Molho, sal<br><em>e fogo&nbsp;certo.</em>',
         texto='Deixa de molho umas horas, troca a água, cozinha com sal na medida e põe o tomate só no fim.'),
    dict(tema='verde', olho='Pressão ou panela comum', titulo='Cê conta a panela. <em>Ele acerta o&nbsp;tempo.</em>',
         texto='O NuPrato adapta a receita e te guia até o caroço macio.', nota='salva pro próximo feijão'),
    FIM,
]),

# 46. Seg 30/11 18:40, dor e sobra, capa texto gigante (grafite)
('46-arroz-de-forno', [
    dict(tema='escuro', selo='Sobrou arroz', t=100, titulo='Arroz de ontem<br><em>vira arroz de&nbsp;forno.</em>'),
    dict(tema='creme', olho='O problema', titulo='Arroz requentado <em>ninguém&nbsp;quer.</em>',
         texto='Fica seco, empelotado e sobra de novo. Com o que tem na geladeira, ele vira janta.'),
    dict(tema='papel', olho='O que vai', titulo='Arroz de forno', cima=True,
         visual=ficha('Pra 3 pessoas', ['arroz pronto, de ontem', 'molho de tomate ou um pouco de leite', 'o que tiver: milho, presunto, frango', 'queijo por cima'], numero='46', rot=-1)),
    dict(tema='verde', olho='Faz assim', titulo='Mistura, cobre <em>e&nbsp;gratina.</em>',
         texto='Solta o arroz com o molho ou o leite, mistura o resto, cobre de queijo e leva ao forno quente até dourar, uns 20 minutos.'),
    dict(tema='creme', olho='Sem forno?', titulo='Frigideira <em>com&nbsp;tampa.</em>',
         texto='Mesma mistura na frigideira, queijo por cima, fogo baixo e tampa até derreter. O NuPrato faz essa troca pra sua cozinha.',
         nota='arroz de ontem, janta de hoje'),
    FIM,
]),

# 47. Ter 01/12 18:40, educação salvável, capa antes e depois (papel)
('47-pudim-pressao', [
    dict(tema='papel', titulo='Sem forno? <em>O pudim vai na&nbsp;pressão.</em>', t=80, cima=True,
         visual=par(ficha('Pudim', ['forno, banho-maria', '1h a 1h30', 'firma no meio'], rot=-2, fita=False),
                    ficha('Pudim', ['panela de pressão', '20 min na pressão', 'fogo baixo'], rot=1.5, fita=False),
                    rot_a='Como vem', rot_b='Sem forno')),
    dict(tema='escuro', olho='O problema', titulo='Toda receita <em>pede&nbsp;forno.</em>',
         texto='E quem não tem forno, ou não quer ligar o forno no calor, acha que pudim não é pra ele.'),
    dict(tema='creme', olho='Passo 1', titulo='Calda <em>e&nbsp;creme.</em>',
         texto='Faz a calda numa forma que caiba na panela. Bate 1 lata de leite condensado, a mesma medida de leite e 3 ovos, e despeja.'),
    dict(tema='papel', olho='Passo 2', titulo='Na pressão <em>com&nbsp;cuidado.</em>', cima=True,
         visual=ficha('Faz assim', ['forma tampada com papel-alumínio', 'água até a metade da forma', 'pegou pressão: fogo baixo, 20 min'], rot=-1, rodape='espera sair toda a pressão pra abrir')),
    dict(tema='creme', olho='Doce pede cuidado', titulo='Gela antes <em>de&nbsp;desenformar.</em>',
         texto='Pudim quente quebra. Geladeira por umas 4 horas. Doce não aceita chute: segue a medida.'),
    dict(tema='verde', olho='Pra sua cozinha', titulo='Cê conta o que tem. <em>Ele muda o&nbsp;caminho.</em>',
         texto='Sem forno, com pressão ou air fryer: o NuPrato adapta a receita e explica o que mudou.'),
    FIM,
]),

# 48. Qua 02/12 12:40, mecanismo, capa número (verde)
('48-tres-coisas', [
    dict(tema='verde', titulo='', centro=True,
         visual=numero('3', 'coisas que cê conta pro NuPrato antes de cozinhar', tam=440)),
    dict(tema='creme', olho='1. O prato', titulo='Fala o prato<br><em>do seu&nbsp;jeito.</em>',
         texto='"Frango com batata", "aquele macarrão de domingo". Sem termo de chef, sem receita na mão.'),
    dict(tema='papel', olho='2. O que tem', titulo='E pra&nbsp;quantos.', cima=True,
         visual=ficha('Por exemplo', ['frango, batata e cebola', ('x', 'creme de leite'), 'janta pra 3'], numero='48', rot=1)),
    dict(tema='escuro', olho='3. Sua cozinha', titulo='Fogão, forno,<br><em>air fryer ou&nbsp;pressão.</em>',
         texto='O tempo e o jeito de fazer mudam com a panela. A receita vem pro que cê tem em casa.'),
    dict(tema='creme', olho='Aí ele faz', titulo='Adapta e <em>explica o que&nbsp;mudou.</em>',
         texto='Troca o que falta, ajusta a quantidade e o tempo, e te guia passo a passo até o prato pronto.',
         nota='qual prato cê contaria hoje?'),
    FIM,
]),

# 49. Qua 02/12 18:40, dor e sobra, capa ficha (papel)
('49-farofa-de-sobra', [
    dict(tema='papel', selo='Sobrou?', titulo='Farofa <em>de&nbsp;sobra.</em>', t=96, cima=True,
         visual=ficha('O que tiver', ['cebola e alho', 'ovo', 'linguiça, bacon ou couve', 'farinha de mandioca'], numero='49', rot=-1.2)),
    dict(tema='escuro', olho='O problema', titulo='Sobrou um pouco <em>de cada&nbsp;trem.</em>',
         texto='Meia linguiça, um ovo, um resto de couve. Pouco pra um prato, muito pra jogar fora.'),
    dict(tema='creme', olho='Passo 1', titulo='Doura o que <em>tem&nbsp;gordura.</em>',
         texto='Linguiça ou bacon primeiro, na frigideira. Depois cebola e alho no mesmo fundo até dourar.'),
    dict(tema='verde', olho='Passo 2', titulo='Ovo mexido <em>no&nbsp;meio.</em>',
         texto='Abre um espaço, quebra o ovo e mexe. Couve picada fininha entra no fim, só pra murchar.'),
    dict(tema='papel', olho='Passo 3', titulo='Farinha <em>aos&nbsp;poucos.</em>', cima=True,
         visual=ficha('No ponto', ['fogo baixo', 'mexe sem parar', 'soltinha e dourada'], rot=1, rodape='sal só no fim, provando')),
    dict(tema='creme', olho='Sobrou outro trem?', titulo='Fala o que sobrou.<br><em>A receita&nbsp;vem.</em>',
         texto='O NuPrato monta o prato com o que tá na sua geladeira e te guia até o fim.', nota='com o que cê come farofa?'),
    FIM,
]),

# 50. Qui 03/12 18:40, educação salvável e sobra, capa busca (grafite)
('50-pao-amanhecido', [
    dict(tema='escuro', titulo='Pão de ontem <em>tem&nbsp;jeito.</em>', t=86,
         visual=busca('o que fazer com pão amanhecido', [('ruim', 'Jogar fora', 'pão duro ainda vira lanche e doce'), ('ruim', 'Comer duro mesmo', 'ninguém merece'), ('bom', 'Fala pro NuPrato o que tem', 'ele monta a receita com isso')])),
    dict(tema='creme', olho='Jeito 1', titulo='Rabanada <em>de&nbsp;dezembro.</em>',
         texto='Fatia o pão, molha no leite com açúcar, passa no ovo batido e frita. Açúcar e canela por cima.'),
    dict(tema='papel', olho='Jeito 2', titulo='Torrada', cima=True,
         visual=ficha('Faz assim', ['fatia fininho', 'fio de óleo ou manteiga', 'forno até dourar'], numero='50', rot=1, rodape='air fryer também dá conta')),
    dict(tema='verde', olho='Jeito 3', titulo='Farinha <em>de&nbsp;rosca.</em>',
         texto='Pão bem seco no liquidificador. Guarda em pote fechado e usa pra empanar.'),
    dict(tema='creme', olho='Sobrou outro trem?', titulo='Cê fala o que tem. <em>Ele acha o&nbsp;prato.</em>',
         texto='O NuPrato adapta a receita pra sobra da sua cozinha.', nota='qual cê faria primeiro?'),
    FIM,
]),

# 51. Sex 04/12 12:40, dor de quantidade, capa texto gigante (creme)
('51-ceia-pra-4', [
    dict(tema='creme', selo='Dezembro', t=96, titulo='Ceia pra 4<br><em>sem sobrar a semana&nbsp;inteira.</em>'),
    dict(tema='escuro', olho='O problema', titulo='Receita de ceia<br><em>é&nbsp;pra&nbsp;12.</em>',
         texto='Ave inteira, travessa gigante. Pra casa pequena, vira resto até o Ano-Novo.'),
    dict(tema='papel', olho='Troca esperta', titulo='Do tamanho da&nbsp;mesa', cima=True,
         visual=ficha('Pra 4 pessoas', ['coxa e sobrecoxa assadas', 'arroz com o que tiver', 'farofa e uma salada'], numero='51', rot=1, rodape='no lugar da ave inteira')),
    dict(tema='creme', olho='Dividiu a receita?', titulo='Ajusta <em>o&nbsp;resto.</em>',
         texto='Ingrediente divide. Sal e tempero vão provando. Pedaço menor assa mais rápido: confere o ponto antes do tempo.'),
    dict(tema='verde', olho='Como o NuPrato resolve', titulo='Cê fala a ceia<br>e pra quantos.<br><em>Ele ajusta&nbsp;tudo.</em>',
         texto='Quantidade, tempo e o que faltar, com o passo a passo até servir.'),
    FIM,
]),

# 52. Sex 04/12 18:40, comunidade, capa ficha (verde)
('52-ceia-nao-falta', [
    dict(tema='verde', selo='Comenta aí', titulo='Na sua ceia<br><em>não pode&nbsp;faltar...</em>', t=88, cima=True,
         visual=ficha('Marca o seu', [('o', 'farofa'), ('o', 'arroz à grega'), ('o', 'salpicão'), ('o', 'pavê')], numero='52', rot=-1.2)),
    dict(tema='creme', olho='Cada casa tem o seu', titulo='Tem prato<br><em>que é&nbsp;tradição.</em>',
         texto='Aquele que a mãe faz todo ano, do jeito dela, sem receita escrita.'),
    dict(tema='escuro', olho='E quando é sua vez', titulo='"Um tiquinho"<br><em>não é&nbsp;medida.</em>',
         texto='Chega a sua vez de fazer e ninguém lembra a quantidade certa.'),
    dict(tema='papel', olho='Como o NuPrato ajuda', titulo='Cê fala o prato<br><em>do jeito que chama&nbsp;aí.</em>',
         texto='Ele monta a receita pra sua cozinha e pra quantos vão comer, e te guia passo a passo.', nota='comenta o prato da sua ceia'),
    FIM,
]),

# 53. Sáb 05/12 10:40, receita de fim de semana, capa número (creme)
('53-galinhada', [
    dict(tema='creme', selo='Sábado', titulo='', centro=True,
         visual=numero('1', 'panela só: galinhada pro almoço de sábado', tam=400)),
    dict(tema='escuro', olho='Por que galinhada', titulo='Arroz e frango <em>juntos.</em>',
         texto='Uma panela, pouca louça e todo mundo come. Frango, arroz e o tempero que tiver.'),
    dict(tema='papel', olho='O que vai', titulo='Galinhada', cima=True,
         visual=ficha('Pra 4 pessoas', ['coxa e sobrecoxa', '2 xícaras de arroz', 'cebola, alho e tomate', 'cúrcuma ou colorau'], numero='53', rot=-1, rodape='milho ou ervilha, se tiver')),
    dict(tema='creme', olho='Passo 1', titulo='Doura <em>o&nbsp;frango.</em>',
         texto='Frango temperado dourando em levas. Volta tudo pra panela com cebola e tomate, um copo de água, e cozinha tampado uns 20 minutos.'),
    dict(tema='verde', olho='Passo 2', titulo='Arroz<br><em>e água&nbsp;quente.</em>',
         texto='Junta o arroz e a cúrcuma, mexe e põe água quente dois dedos acima. Tampa e fogo baixo até secar.'),
    dict(tema='creme', olho='Mais gente?', titulo='Cê fala pra quantos. <em>Ele ajusta a&nbsp;panela.</em>',
         texto='O NuPrato adapta a quantidade e o tempo e te guia até servir.', nota='comenta se cê põe milho'),
    FIM,
]),

# 54. Dom 06/12 17:40, dor e mecanismo, capa texto gigante (verde)
('54-marmita-semana', [
    dict(tema='verde', selo='Domingo', t=96, titulo='Cozinha no domingo. <em>Almoça a semana&nbsp;toda.</em>'),
    dict(tema='creme', olho='O problema', titulo='Segunda chega<br><em>e não tem&nbsp;almoço.</em>',
         texto='Aí é lanche, delivery ou miojo. Um tempo no domingo resolve a semana.'),
    dict(tema='papel', olho='Monta assim', titulo='Marmita da semana', cima=True,
         visual=ficha('Uma de cada', ['base: arroz', 'feijão', 'carne: frango ou carne moída', 'legume: cenoura ou abobrinha'], numero='54', rot=1, rodape='varia o tempero de cada dia')),
    dict(tema='escuro', olho='Guarda certo', titulo='Geladeira<br><em>até 3&nbsp;dias.</em>',
         texto='Esfriou, vai pra pote fechado. O que for comer depois de quarta vai pro congelador.'),
    dict(tema='creme', olho='Na hora de esquentar', titulo='Um fio <em>de&nbsp;água.</em>',
         texto='Arroz esquenta melhor com um pouquinho de água por cima. Tampa e esquenta até ficar quente por inteiro.'),
    dict(tema='papel', olho='Pra quantas marmitas', titulo='Cê fala quantas.<br><em>Ele faz a&nbsp;conta.</em>',
         texto='O NuPrato ajusta a receita pra quantidade de marmitas e te guia no preparo.', nota='marca quem leva marmita'),
    FIM,
]),
]
