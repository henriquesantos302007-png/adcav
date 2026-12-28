"""O dragao de Klagenfurt (conta a Lumi). Fontes: Wikipedia (Woolly rhinoceros, Klagenfurt), austria.org, Atlas Obscura. A data exata da estatua varia (1583 a 1593): dizer so 'seculo 16'."""
from falas import monta
FALAS=[('lumi','[excited] Acharam a cabeça de um dragão! E ela existe até hoje!'),('kenia','[curious] Para tudo! Um dragão de verdade?'),
('lumi','[playful] Calma! Em Klagenfurt, na Áustria, existe uma lenda. Um monstro vivia no pântano, e devorava quem passava. Até que homens corajosos pegaram ele, usando um touro como isca!'),('kenia','[curious] Tá, mas isso é só lenda, né?'),
('lumi','[serious] Era. Até que, em 1335, acharam um crânio gigante perto da cidade. E todo mundo teve certeza: era o dragão!'),('kenia','[nervous] Que medo! E o que fizeram com ele?'),
('lumi','[excited] Mostraram na prefeitura! E no século 16, fizeram uma estátua enorme do dragão. A cabeça dela foi copiada do crânio!'),('kenia','[curious] Então, de quem era aquele crânio?'),
('lumi','[softly] De um rinoceronte peludo, da Era do Gelo! O bicho foi extinto há milhares de anos.'),('kenia','[warmly] Então o dragão era um rinoceronte! E a estátua está lá até hoje. Você teria acreditado? Comenta a palavra: dragão!')]
LN,TXT,PO,CLOSE,quando=monta(FALAS)
