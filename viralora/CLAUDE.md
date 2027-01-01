# VIRALORA

Catálogo de afiliados em HTML, CSS e JavaScript simples, sem frameworks nem passo de compilação. O dono é iniciante e trabalha só no telemóvel: explicar em português de Portugal, sem jargão. As regras do canal do Tonho (pasta acima) não se aplicam aqui.

- Nunca inventar links de afiliado, preços, vendedores ou autorizações de imagem. Se faltar um dado, perguntar.
- Produtos reais: `site/dados/produtos.json`. Exemplos: só em `site/dados/exemplos.json`, visíveis com `?demo=1`. Nunca misturar.
- As regras de quem aparece estão em `site/js/nucleo.js`. Não as contornar.
- Sem carrinho, pagamentos, cookies, rastreadores nem recursos de outros sites. Se isto mudar, rever a política de privacidade e pedir consentimento.
- Não publicar sem autorização do dono. Um link de pré-visualização na internet também conta.
- Depois de cada alteração: `node --test testes/regras.test.mjs` e `node testes/navegador.mjs`. Antes de publicar: `node testes/verificar.mjs`.
