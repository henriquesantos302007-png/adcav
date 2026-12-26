"""Textos dos proximos videos, por ordem. Ao fazer cada um: copiar a lista para <episodio>/ep.py. python proximos.py mostra os blocos por voz."""
K,L='kenia','lumi'
T=dict(
monalisa=[(L,'Sabia que a Mona Lisa já foi roubada? E o ladrão já tinha trabalhado no museu!'),(K,'Mentira! Como ele fez isso?'),
(L,'Foi em Paris, em 1911. Ele entrou com a roupa dos funcionários, tirou o quadro da parede, e foi embora!'),(K,'E ninguém percebeu?'),
(L,'Só no dia seguinte! A polícia desconfiou até do Pablo Picasso!'),(K,'O pintor? E onde tava o quadro?'),
(L,'Escondido na casa do ladrão, por dois anos! A polícia foi lá, e não achou nada.'),(K,'E como pegaram ele?'),
(L,'Ele levou o quadro pra Itália, e esperava uma recompensa. Acabou preso!'),(K,'E o roubo deixou ela ainda mais famosa! Se você não sabia, comenta a palavra: quadro!')],
cooper=[(K,'Um homem sequestrou um avião, pegou o dinheiro, e pulou de paraquedas. Nunca mais foi visto!'),(L,'Isso é filme, né?'),
(K,'É real! Foi nos Estados Unidos, em 1971. Ele usou o nome de Dan Cooper, e disse que tinha uma bomba na mala.'),(L,'Que medo! E o que ele queria?'),
(K,'Duzentos mil dólares, e quatro paraquedas! Ele soltou os passageiros, e mandou o avião decolar de novo.'),(L,'E aí, ele pulou?'),
(K,'Pulou! De noite, com o dinheiro, em cima de uma floresta.'),(L,'E acharam alguma coisa?'),
(K,'Em 1980, um menino achou um pouco do dinheiro, na beira de um rio. Mas do homem, nada!'),(L,'Eu queria saber quem era ele! Se você também quer, comenta a palavra: paraquedas!')],
roanoke=[(L,'Mais de cem pessoas sumiram de uma vila. E só deixaram uma palavra!'),(K,'Que palavra?'),
(L,'Calma! Foi em 1587, na América do Norte. O chefe da vila foi buscar comida na Inglaterra.'),(K,'E demorou muito?'),
(L,'Três anos, por causa da guerra! Quando ele voltou, a vila tava vazia.'),(K,'Vazia? Sem ninguém?'),
(L,'Ninguém! Nem corpos, nem sinal de luta. Só uma palavra, gravada na madeira: Croatoan!'),(K,'E o que isso quer dizer?'),
(L,'Era o nome de uma ilha ali perto. Mas o mar ficou bravo, e ele não conseguiu ir lá procurar!'),(K,'E até hoje, ninguém tem certeza do que aconteceu! Se você ficou com medo, comenta a palavra: ilha!')],
colares=[(K,'Luzes no céu assustaram uma ilha inteira no Brasil. E até a Força Aérea foi investigar!'),(L,'Aqui no Brasil? Onde?'),
(K,'Em Colares, no Pará, em 1977. Os moradores diziam que as luzes deixavam marcas na pele!'),(L,'Credo! E o que eles fizeram?'),
(K,'Passavam a noite acordados, com fogueira e fogos, pra espantar a luz. E deram um apelido pra ela: chupa-chupa!'),(L,'Que nome é esse? E a Força Aérea?'),
(K,'Os militares investigaram por uns quatro meses, e tiraram fotos das luzes. O nome da missão era Operação Prato!'),(L,'E o que eles descobriram?'),
(K,'No fim, disseram que não acharam nada de estranho. Mas tem gente que não acredita até hoje!'),(L,'E você, acredita? Comenta a palavra: luz!')],
# estes dois sao mais curtos de proposito (~35 s)
cacareco=[(L,'Um rinoceronte ganhou uma eleição em São Paulo!'),(K,'Quê? Um bicho?'),
(L,'Sério! Em 1959, o povo tava cansado dos políticos. E um jornalista teve a ideia de votar na Cacareco, a rinoceronte do zoológico!'),(K,'Mas dava pra votar nela?'),
(L,'Dava! O voto era no papel, era só escrever o nome. Ela teve quase cem mil votos, mais do que qualquer partido!'),(K,'E ela virou vereadora?'),
(L,'Não! Anularam tudo. E ela já tinha até voltado pro Rio!'),(K,'Eu votava nela! Se você também votava, comenta: Cacareco!')],
pepsi=[(K,'A Pepsi errou um número, e milhares de pessoas acharam que tinham ficado ricas!'),(L,'Como assim?'),
(K,'Foi nas Filipinas, em 1992. Quem achasse o número certo na tampinha, ganhava um milhão! E o número foi 349.'),(L,'E quantas tampinhas tinham esse número?'),
(K,'Era pra ter só duas. Mas fizeram oitocentas mil!'),(L,'Meu Deus! E pagaram todo mundo?'),
(K,'Não! Deram só um valor bem pequeno. O povo ficou furioso, teve protesto, caminhão queimado, e até mortes.'),(L,'Que triste! Você ia aceitar? Comenta a palavra: tampinha!')])
if __name__=='__main__':
    tot=0
    for ep,F in T.items():
        assert all(a[0]!=b[0] for a,b in zip(F,F[1:]))
        for n in(F[0][0],F[1][0]):b='\n\n'.join(t for w,t in F if w==n);tot+=len(b);print(f'== {ep} {n} {len(b)}\n{b}\n')
    print('creditos:',tot)
