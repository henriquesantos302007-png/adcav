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
# 29/12/2026, 8h. Curto (~30 s): o canal tem ~17 s por visualizacao; pergunta no meio e convite para seguir no fim
roanoke=[(L,'[serious] Mais de cem pessoas sumiram, e só deixaram uma palavra!'),(K,'[curious] Que palavra?'),
(L,'[softly] Em 1587, elas foram morar numa ilha, na América do Norte. O chefe viajou pra buscar ajuda. Quando voltou, três anos depois, não tinha ninguém!'),(K,'[nervous] Será que foram atacadas?'),
(L,'[serious] Não acharam nem corpos! Só uma palavra, gravada na madeira: Croatoan. Era o nome de uma ilha ali perto!'),(K,'[curious] Então era só ir lá procurar!'),
(L,'[sad] Uma tempestade não deixou. E elas nunca mais foram vistas!'),(K,'[serious] Fugiram, ou foram atacadas? Comenta! E segue a gente, que tem mais mistério real!')],
# 29/12/2026, 20h
colares=[(K,'[nervous] No Brasil, uma ilha inteira dizia que era atacada por uma luz do céu!'),(L,'[curious] Atacada como?'),
(K,'[serious] Foi em 1977, em Colares, no Pará. Diziam que a luz queimava a pele! O apelido dela era chupa-chupa.'),(L,'[nervous] Credo! Você dormiria lá?'),
(K,'[softly] Muita gente passava a noite acordada, com fogueira e fogos. Até que a Força Aérea foi investigar!'),(L,'[curious] E o que eles acharam?'),
(K,'[serious] Ficaram meses lá, e tiraram fotos das luzes. Mas no fim, disseram que não era nada de estranho!'),(L,'[playful] Nada? Você acredita neles, ou no povo? Comenta! E segue a gente, que tem mais mistério real!')],
# interativo: caso INVENTADO (dizer na tela "CASO INVENTADO"). Resposta: C, a cidade estava sem luz e ele diz que via televisao
detetive=[(L,'[serious] Um desses três é o ladrão. Descubra antes do vídeo acabar!'),(K,'[excited] Eu vou descobrir antes de você!'),
(L,'[softly] Uma coroa sumiu de uma mansão. Chovia forte, e a cidade ficou sem luz a noite toda.'),(K,'[curious] E onde eles estavam?'),
(L,'[serious] Letra A: o jardineiro, com uma lanterna, procurava o cachorro. Letra B: a cozinheira dormia. Letra C: o mordomo via o jogo na televisão.'),(K,'[playful] Já sei! Um deles mentiu!'),
(L,'[excited] Não conta! Você aí, comenta: A, B ou C?'),(K,'[playful] E diz qual foi a pista! Segue a gente, que amanhã tem a resposta!')],
# factos: Wikipedia (Dancing plague of 1518). Nao falar em mortes: os registos da cidade nao as mencionam
danca=[(L,'[serious] Em 1518, uma mulher começou a dançar na rua, e não conseguia parar!'),(K,'[curious] Era festa?'),
(L,'[softly] Não tinha nem música! Foi em Estrasburgo, na França de hoje. Em poucos dias, já eram mais de trinta!'),(K,'[nervous] E os médicos?'),
(L,'[excited] Mandaram dançar mais! Contam que teve até músicos.'),(K,'[curious] Dançar pra parar de dançar?'),
(L,'[serious] Deu errado! Podem ter sido quatrocentas pessoas, com os pés sangrando.'),(K,'[nervous] Tô arrepiada! E por quê?'),
(L,'[softly] Ninguém tem certeza. Talvez o desespero, numa época de fome.'),(K,'[playful] Se a Lumi dançar, eu corro! E você? Comenta! E segue a gente, antes que a música comece!')],
# serie "Uma de nos esta mentindo", 1. Factos: Wikipedia (Emu War). MENTIRA (da Lumi, desmentida no fim, com aviso na tela): os soldados vestidos de emu
emus=[(L,'[excited] O exército da Austrália foi à guerra contra aves, e levou a pior! Mas uma de nós vai mentir!'),(K,'[playful] Descobre quem!'),
(L,'[serious] Foi em 1932. Vinte mil emus invadiram as plantações, e mandaram soldados com metralhadoras!'),(K,'[excited] Eles botaram uma arma num caminhão, mas os emus correram mais!'),
(L,'[serious] E os soldados se vestiram de emu, pra chegar perto!'),(K,'[curious] Quem mentiu? Comenta: Kenia ou Lumi! Três, dois, um!'),
(L,'[playful] Fui eu! Ninguém se vestiu de emu!'),(K,'[excited] O caminhão foi verdade! E segue a gente, que a próxima mentira é minha!')],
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
