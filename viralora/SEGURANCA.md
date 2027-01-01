# Segurança da VIRALORA

Relatório de 1 de janeiro de 2027. Nenhum site é 100% seguro. Estas proteções reduzem o risco e tornam os problemas mais fáceis de notar.

## O que foi encontrado e corrigido

| Gravidade | Problema | Correção |
|---|---|---|
| Alta (loja) | Um produto "aprovado" aceitava qualquer link `https`: encurtadores, números de IP, letras disfarçadas e destinos escondidos | Só são aceites domínios escritos em `site/dados/vendedores.json` |
| Média | Um endereço manipulado fazia o link "Sair da demonstração" levar a outro site | O link aponta sempre para a nossa página inicial |
| Média | Nada travava a publicação de segredos ou código perigoso | O inspetor corre no Netlify antes de publicar e cancela se encontrar problemas |
| Média | Não havia cópia fora do GitHub nem forma simples de ver alterações suspeitas | `copia.mjs` e `alteracoes.mjs` |
| Média | A página de gestão de produtos estava no site, à vista de quem soubesse o endereço | Saiu do site. É um ficheiro privado, e o inspetor cancela a publicação se voltar a entrar |
| Média | O código da gestão estava no repositório público | Passou a privado. O inspetor cancela a publicação se voltar |
| Média | A loja mostrava preços sem saber se o programa de afiliados o permite | Sem um "sim" na ficha do vendedor, a loja escreve "Preço no vendedor" |
| Baixa | Faltavam cabeçalhos de segurança | HSTS, X-Frame-Options, COOP, CORP e Trusted Types |
| Baixa | SVG aceite como fotografia de produto (pode conter código) | Só JPG, PNG, WEBP e AVIF |
| Baixa | Fotografias podiam revelar a localização GPS | O inspetor recusa fotos com dados escondidos |
| Baixa | Fichas aceitavam campos desconhecidos e caracteres invisíveis | Validação campo a campo, com tamanhos máximos |

Não foram encontrados segredos no ramo atual do repositório. A VIRALORA não tem dependências instaladas, por isso não há dependências vulneráveis a corrigir.

## As proteções, em linguagem simples

- **Texto é só texto (XSS e injeção).** Mesmo que alguém escreva código no nome de um produto, o site mostra as letras e não o executa.
- **CSP.** É uma lista que o navegador obedece: só correm os nossos ficheiros. Scripts, imagens, janelas e envios para outros sites são bloqueados.
- **HTTPS.** O Netlify fornece o certificado. O cabeçalho HSTS diz ao navegador para voltar sempre por ligação segura.
- **Links de vendedores.** Abrem noutra janela, sem poder controlar a nossa. O vendedor vê que a visita veio do site, mas não a página exata nem a pesquisa. Os programas de afiliados podem precisar dessa origem.
- **Entradas.** O site não recebe dados de visitantes: não há contas, comentários nem base de dados. A gestão de produtos é um painel privado, fora do site e do GitHub: um ficheiro que abres no telemóvel e que está proibido de comunicar com a internet. Esconder uma página com JavaScript não é segurança, por isso não o fizemos. Um painel com palavra-passe precisaria de um servidor. Quem decide o que entra é quem controla o teu GitHub.

## Ferramentas

| Comando | Para que serve |
|---|---|
| `node seguranca/inspecionar.mjs` | Procura segredos, código perigoso, dependências novas e cabeçalhos enfraquecidos |
| `node seguranca/alteracoes.mjs` | Mostra o que mudou e destaca links, preços e domínios |
| `node seguranca/ligacoes.mjs produto` | Segue o link e confirma onde termina. Conta como visita no programa: usa pouco e confirma as regras dele |
| `node seguranca/copia.mjs` | Cria uma cópia de segurança em ZIP |

Não precisas de os escrever: pede ao Claude "faz a inspeção de segurança da VIRALORA".

## Cópias de segurança

1. **GitHub:** guarda todas as versões.
2. **ZIP no telemóvel ou na nuvem:** pede uma cópia uma vez por mês e antes de mudanças grandes. Guarda pelo menos as três últimas.
3. **Restaurar:** envia o ZIP ao Claude e pede para repor a versão. Ele deve mostrar o que vai mudar antes de o fazer.

## O que só tu podes fazer

1. Ativar a verificação em dois passos no GitHub, no Netlify e no email. É a proteção mais importante: quem entrar no teu GitHub pode mudar tudo, incluindo estas regras.
2. No GitHub, nas definições de segurança do repositório, confirmar que "Secret scanning" e "Push protection" estão ativos.
3. Usar palavras-passe diferentes e nunca as escrever numa conversa ou ficheiro.
4. Nunca partilhar o ecrã com códigos de acesso.

## Se algo correr mal

- **Link ou preço estranho:** muda o estado do produto para "expirado" e publica. Ele desaparece.
- **Chave exposta:** cancela-a no serviço que a criou. Apagá-la do GitHub não chega.
- **Conta invadida:** muda a palavra-passe, termina todas as sessões e, no Netlify, volta a publicar uma versão antiga.

## Limites conhecidos

- O inspetor procura padrões conhecidos. Código malicioso bem disfarçado pode escapar.
- A lista de domínios confirma para onde o link aponta, não se o vendedor é honesto. Um domínio de confiança também pode redirecionar o visitante depois.
- Os cabeçalhos foram testados num servidor local que lê o `netlify.toml`. Falta confirmá-los, e ao HTTPS, no Netlify depois de publicar.
- A lista de produtos enviada para a loja pode ser vista por qualquer pessoa. Por isso o painel só exporta os aprovados. O painel atual não está no GitHub; versões antigas do código, sem dados nem segredos, continuam no histórico público.
- Os produtos guardados ficam no navegador do visitante. Quem usar o mesmo telemóvel pode vê-los.
- Só foi analisado o ramo atual do repositório. Os outros projetos e o histórico antigo não foram auditados.
- Estes testes foram feitos pelo próprio Claude, que também escreveu o código. Não substituem uma auditoria independente.

## Resultado dos testes

- 123 de 123 testes de regras e ataques, incluindo 17 cópias infetadas de propósito, todas detetadas.
- 42 de 42 testes num navegador real, incluindo os de ataque e todos os que já existiam para a loja.

Números atualizados depois da reformulação visual. As etiquetas, galerias e filtros novos também foram atacados com código, e a ferramenta de fotografias foi testada com uma imagem com GPS: a localização desapareceu.

Para repetir: `node --test testes/regras.test.mjs testes/seguranca.test.mjs` e `node testes/navegador.mjs`.
