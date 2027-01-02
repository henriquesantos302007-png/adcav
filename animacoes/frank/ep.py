"""Noticia de 1/1/2027: o filme Frankenstein (1931) entrou em dominio publico nos EUA. Conta a Kenia, pergunta a Lumi. Factos: Wikipedia EN ("Frankenstein (1931 film)", "Frankenstein's monster", lidas em 02/01/2027) e Smithsonian Magazine. So nos EUA: dizer sempre."""
import numpy as np
from falas import monta
FALAS=[('kenia','[excited] Desde primeiro de janeiro de 2027, este monstro também é seu!'),('lumi','[curious] Meu?! Eu não quero, não!'),
('kenia','[playful] Calma! O filme do Frankenstein, de 1931, entrou em domínio público nos Estados Unidos. Noventa e cinco anos depois, lá qualquer um pode usar!'),('lumi','[excited] Então o Frankenstein tá solto?!'),
('kenia','[playful] Aí é que tá: esse não é o nome dele! Frankenstein é o cientista. O monstro não tem nome.'),('lumi','[curious] Nem no filme?'),
('kenia','[serious] Nem no filme. E na abertura, no lugar do nome do ator, colocaram... um ponto de interrogação!'),('lumi','[excited] Que medo! Quem era?'),
('kenia','[playful] Boris Karloff. O nome dele só aparece no final! E contam que a cabeça reta veio do sonho de uma menina: a filha do maquiador!'),
('lumi','[playful] Tadinho, tanto tempo sem nome! Comenta: que nome você dá pra ele? E segue a gente, antes que ele bata na sua porta!')]
LN,TXT,PO,CLOSE,quando=monta(FALAS)
