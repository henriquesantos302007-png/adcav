# Guia da VIRALORA

Para quem nunca programou. Tudo se faz no telemóvel.

## O que é cada coisa

```
viralora/
├── GUIA.md            este guia
├── CLAUDE.md          regras que o Claude segue neste projeto
├── netlify.toml       instruções para o Netlify
├── SEGURANCA.md       relatório e regras de segurança
├── seguranca/         inspetor, vigia, verificador de links e cópias
├── testes/            testes automáticos (não vão para a internet)
├── gestao/            a tua gestão de produtos (não vai para a internet)
├── arquivo/           peças de versões antigas, fora do site
├── CREDITOS.md        de onde vêm as fotografias e a letra
└── site/              tudo o que vai para a internet
    ├── *.html         uma página por ficheiro
    ├── css/           cores, tamanhos e animações
    ├── js/nucleo.js   as regras: quem aparece, pesquisa, filtros
    ├── js/site.js     desenha o ecrã
    ├── js/guardados.js os produtos que o visitante guarda no dispositivo dele
    ├── js/modelos.js   a forma das esculturas 3D
    ├── js/cena.js      a luz, as sombras e a rotação
    ├── dados/produtos.json   os produtos reais
    ├── dados/vendedores.json os domínios autorizados
    ├── dados/exemplos.json   os produtos inventados da demonstração
    ├── dados/config.json     o teu nome e o email de contacto
    ├── idiomas/pt.json       textos dos botões e avisos
    └── imagens/       fotografias e desenhos
```

Quando alguém abre o site, a página lê `produtos.json`, esconde o que não cumpre as regras e desenha um cartão para cada produto que sobra. Não há base de dados nem servidor para pagar.

## Quando é que um produto aparece

Só quando tem **tudo** isto:

- nome, descrição, categoria, vendedor e pelo menos um país;
- imagem guardada no site, autorizada, com indicação de quem autorizou;
- link completo (`https://`) com estado **Aprovado**;
- link de um domínio da lista `dados/vendedores.json`;
- data da última verificação.

O preço pode ficar vazio. Alguns programas de afiliados limitam a forma de mostrar preços e imagens, por isso lê as regras do teu. Sem preço, o site escreve "Preço no vendedor".

Passados 30 dias da verificação, a página do produto avisa o visitante para confirmar o preço.

O repositório é público: qualquer pessoa pode ler `produtos.json`, incluindo os produtos escondidos. Não escrevas lá nada privado.

## Adicionar um produto

Na primeira vez que usas um vendedor ou rede de afiliados, diz ao Claude qual é o domínio do link e em que programa estás inscrito. Ele junta-o a `vendedores.json`, assim:

```
[
  { "dominio": "endereco-do-link", "nome": "Nome do vendedor", "programa": "Nome do programa", "autorizadoEm": "AAAA-MM-DD" }
]
```

1. Inscreve-te num programa de afiliados e espera pela aprovação.
2. Copia o link que o programa te deu.
3. Confirma que podes usar a imagem.
4. Pede ao Claude: "manda-me a gestão de produtos". Ele envia-te um ficheiro. Abre-o no navegador do telemóvel.
5. Em **Preparar fotografia**, escolhe a imagem e guarda-a.
6. Preenche a ficha e toca em **Criar ficha**.
7. Toca em **Copiar texto**, cola no Claude Code e junta a fotografia.

Podes fazer várias alterações seguidas e enviá-las todas de uma vez. Se fechares o ficheiro antes de copiar, perdem-se.

Se preferires, envia os mesmos dados ao Claude numa mensagem normal.

A gestão **não está no site**. Ninguém a encontra na internet, porque só existe no ficheiro que recebes. Não tem palavra-passe nem consegue alterar o site: só prepara o texto. Pede um ficheiro novo depois de cada publicação, para trazer a lista atual.

O campo **Marca** é opcional. Se ficar vazio, o cartão mostra o vendedor.

## Gerir os produtos que já tens

No mesmo ficheiro, cada produto tem quatro botões:

- **Editar:** abre a ficha preenchida.
- **Confirmei hoje:** atualiza a data. Usa só depois de abrires o link e veres o preço.
- **Esconder:** o produto deixa de aparecer, mas a ficha fica guardada.
- **Retirar:** sai da lista. As versões antigas continuam no GitHub.

## Etiquetas

| Etiqueta | Quando aparece | Quando sai |
|---|---|---|
| Novo | Sozinha, a partir da data de entrada | Ao fim de 30 dias |
| Popular | Com motivo, fonte e data da prova | Ao fim de 90 dias |
| Recomendado | Com o teu motivo e a data em que avaliaste | Ao fim de um ano |

O motivo aparece na página do produto. Não inventes: uma popularidade falsa engana os visitantes e pode ser ilegal. As secções Populares, Novidades e Recomendados só aparecem na página inicial quando há produtos com essas etiquetas.

## Fotografias

Usa fotografias quadradas, com o produto bem visível. A ferramenta trata do tamanho e apaga a localização GPS. Cada produto pode ter uma fotografia principal e mais cinco, todas abrangidas pela mesma autorização.

## Ver a demonstração

Acrescenta `?demo=1` ao endereço do site. Aparece uma faixa preta, e todos os produtos dizem "Exemplo" e não têm link. Sem isso, os visitantes nunca veem os exemplos.

## Publicar (só quando quiseres)

1. Preenche `dados/config.json` com o teu nome e um email de contacto. Ficam visíveis para toda a gente.
2. Pede ao Claude: "corre a verificação antes de publicar".
3. No Netlify: **Add new project**, **Import an existing project**, GitHub, este repositório.
4. Em **Base directory** escreve `viralora`. É importante: sem isto, o Netlify não encontra o site.
5. Escolhe o ramo (branch) onde está a VIRALORA e publica.

O plano gratuito do Netlify tem limites de utilização. Confirma-os no site deles e não adiciones um cartão.

A política de privacidade e a página de transparência são um bom ponto de partida, mas não substituem um jurista. Os impostos sobre comissões dependem do teu país.

## Inglês e espanhol, mais tarde

1. Copiar `idiomas/pt.json` para `en.json` e traduzir.
2. Criar a pasta `site/en/` com as páginas traduzidas, `<html lang="en">` e os links internos a começar por `/en/`.
3. Em cada produto, juntar o texto: `"nome": { "pt": "...", "en": "..." }`.

O código já escolhe o idioma pela página. Se faltar a tradução de um produto, mostra o português. Falta criar o botão para mudar de idioma.
