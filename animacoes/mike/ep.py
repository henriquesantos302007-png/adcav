"""Mike, o galo que viveu 18 meses sem cabeca (Fruita, Colorado, 1945-47). Conta a Kenia, pergunta a Lumi. Factos: Wikipedia EN. A cabeca nao saiu toda: ficaram uma orelha e quase todo o tronco cerebral."""
from falas import monta
FALAS=[('kenia','[excited] Este galo viveu dezoito meses sem cabeça!'),('lumi','[excited] Sem O QUÊ?!'),
('kenia','[playful] Sem cabeça! Estados Unidos, 1945. O fazendeiro foi buscar o jantar, deu a machadada... e o jantar saiu andando!'),('lumi','[excited] Eu nunca mais comia frango!'),
('kenia','[playful] E o Mike ainda tentava cantar!'),('lumi','[curious] Calma! Cantar com que boca?!'),
('kenia','[curious] Só saía um gorgolejo. É que o machado errou a veia principal, e sobrou uma orelha e quase todo o tronco do cérebro. Ele comia por um conta-gotas!'),('lumi','[softly] Tadinho! E o que fizeram com ele?'),
('kenia','[excited] Ficou famoso! Saiu em revista, fez turnê, e rendia quatro mil e quinhentos dólares por mês!'),
('lumi','[playful] Sem cabeça, e mais rico do que eu! Agora comenta: você jantava o Mike, ou adotava? E segue a gente, antes de perder a cabeça!')]
LN,TXT,PO,CLOSE,quando=monta(FALAS)
