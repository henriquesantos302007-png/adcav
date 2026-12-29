"""Rauls, a serie da Netflix (estreia 09/12/2026). Conta a Kenia, pergunta a Lumi. Factos vindos de resumos de pesquisa (as paginas nao abrem daqui): Netflix (giria, ficcao, 8 episodios), Forum Bras. de Seguranca Publica/Datafolha 2026 (26,3 milhoes de vitimas em 12 meses, 15,8% dos 16+), Alexandre De Maio (HQ-reportagem "Raul", 2018; origem da giria = hipotese dele). Sem imagens da serie, sem ensinar golpe."""
import numpy as np
from falas import monta
FALAS=[('kenia','[serious] A série Rauls é ficção, mas o golpe é real: foram vinte e seis milhões de vítimas em um ano, só no Brasil!'),('lumi','[curious] Meu Deus! E quem é Raul?'),
('kenia','[playful] Ninguém! Raul é gíria pra golpista digital. Na série, o Biel tá cheio de dívida, e entra pra um grupo que vive de golpe.'),('lumi','[curious] E por que justo Raul?'),
('kenia','[serious] Ninguém tem certeza! Um jornalista acha que era o apelido do chupa-cabra, o aparelho que copiava cartão no caixa eletrônico.'),('lumi','[excited] Então o Raul era uma máquina?'),
('kenia','[softly] Pode ser! E ele conheceu um Raul de verdade: um rapper, que cantava e dava golpe. Virou livro, anos antes da série!'),
('lumi','[playful] Calma, deixa eu ver o meu Pix! Já tentaram te enganar? Comenta: Raul! E segue a gente, que aqui não tem golpe!')]
LN,TXT,PO,CLOSE,quando=monta(FALAS)
