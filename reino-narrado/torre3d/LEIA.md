# Código 3D da série "A Torre"

- `r.cpp`: desenha as cenas (`g++ -Ofast -march=native -fopenmp r.cpp -o r`; `./r t.txt 540 960 15 v <de> <até>` escreve rgb24). Os planos estão em `scene()`, um por frase.
- `capa.cpp`: o mesmo, com a pose da capa (`CAPA=1 ./capa t.txt 1080 1920 15 s 3`).
- `junta.py`: passa de 15 para 30 imagens por segundo e junta os planos. `over.js`: legendas e bilhete por cima.
- `t.txt`: duração e início de cada frase. `mix.py`: som.
- Os caminhos apontam para a pasta temporária da sessão: trocar ao reutilizar.
