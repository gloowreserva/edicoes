# Cortes de mentoria / podcast (estilo 4)

Formato para tirar **cortes virais de uma mentoria longa** (gravação horizontal ou vertical, uma ou mais pessoas falando).
Base: 8 referências do TikTok enviadas pelo Eliton (nov/2026) — Kiwify (Kiwicast), Perfect Pay, PodCats (Rodrigo Faro, 9,4 mi views), Primo Pobre (960 mil), Ruyter/clipadas (13,5 mi), Caio Martins (158 mil).

Quadros salvos de cada referência: `exemplos/mentoria_refs/refN_quadros.jpg` (vídeo inteiro) e `refN_abertura.jpg` (primeiros 4s). Links: ref1 vt.tiktok.com/ZSpPbwxyD, ref2 ZSpPbcMbP, ref3 ZSpPbsUHP, ref4 ZSpPbbA9r, ref5 ZSpPbQoja, ref6 ZSpPb3QWw, ref7 ZSpPbvYWP, ref8 ZSpPbpr9s.

## O que os vídeos que viralizaram têm em comum

| Ref | Views | Duração | O que faz |
|---|---|---|---|
| PodCats – Rodrigo Faro "mosquito e luz" | 9,4 mi | 27s | **Uma frase-metáfora** forte que abre o vídeo; legenda pequena simples; zoom-in no rosto no clímax ("LEMBREM!") |
| Ruyter "pobre faz o que gosta" | 13,5 mi | 14s | **Frase de efeito curta**, repetida no início e no fim (loop); legenda CAIXA ALTA em itálico com 1 palavra-chave em laranja + emoji fixo (🧠) |
| Primo Pobre "3 coisas" | 960 mil | 71s | Lista ("faça essas 3 coisas"); legenda CAIXA ALTA com palavra-chave **amarela**; B-roll de cobertura (pote de dinheiro, pessoa andando); trilha de fundo baixa ("Last Hope") |
| Caio Martins | 158 mil | 45s | Começa com "Mas pra quem tá começando agora..."; legenda CAIXA ALTA branca no centro-baixo; moldura escura com partículas; trilha de fundo |
| Kiwify Cariani | 25,8 mil | 51s | Legenda serif fina, palavra-chave em verde e itálico; B-roll ilustrativo em cartão no meio da tela |
| Kiwify Kiwicast (2) | ~1,5 mil | 2min | Bonito, cinematográfico, mas longo e sem gancho de fala → **pouca view** |
| Perfect Pay | 64 | 90s | Layout em 2 metades (vídeo em cima + animação embaixo) com faixa de título fixa → **não funcionou** |

**Conclusão:** o que viraliza é **curto (15–45s), abre direto numa frase forte/polêmica, uma ideia só, e termina num ponto que dá vontade de rever ou comentar**. Produção cara e vídeo longo não salvam corte sem gancho.

## Regras do corte

1. **Escolha do trecho (o mais importante).** Procurar na transcrição da mentoria:
   - **Frase de efeito / metáfora** ("mosquito só vai atrás de luz acesa", "pobre faz o que gosta, rico faz o que dá resultado").
   - **Opinião polêmica ou contra o senso comum** ("você não precisa de seguidores pra vender").
   - **Lista prática** ("faz essas 3 coisas", "o erro número 1").
   - **História de virada com número** (cuidado com promessa de ganho — sinalizar).
   - **Resposta direta a uma dor** ("pra quem tá começando agora...").
   - Descartar: explicação longa sem conclusão, conversa interna da mentoria, nomes de alunos/dados pessoais, telas com informação privada.
2. **Duração (regra nova do Eliton, 16/12/2026): cortes mais longos, com a fala COMPLETA.** Não cortar a pessoa no meio do raciocínio: usar a transcrição do Whisper para achar onde a ideia começa e onde ela termina de verdade (a conclusão, o "fecho"), e deixar ela completar tudo. Na prática 45–90s; o que manda é a fala estar inteira, não o relógio.
3. **Começa no meio da ação:** a 1ª frase do vídeo já é a mais forte do trecho. Se a melhor frase está no meio, **puxar ela pro começo** (cold open de 2–4s) e depois seguir do início do raciocínio.
4. **Final em loop ou em pergunta:** terminar na frase de efeito (que casa com o começo) ou numa chamada natural ("comenta X que eu te explico"). Sem "tchau", sem fade longo.
5. **Cortes de respiro e repetições** iguais aos estilos 1/2 (fala corrida, só a última tentativa).

## Visual

- **Formato 1080x1920.** Se a mentoria for horizontal: recortar vertical no rosto de quem fala (crop 9:16 acompanhando o orador; se forem 2 pessoas, alternar o recorte em quem fala).
- **Hook na tela** nos 3–4s iniciais (regra Gloow): branco com contorno preto, topo, 2–3 linhas.
  - **O hook nasce do contexto do trecho escolhido**: resume ou provoca exatamente o que a pessoa fala naquele corte (de preferência a própria frase dela, enxugada). Cada um dos 10 cortes tem hook próprio.
  - **Não usar o banco `hooks.md`** (aquele é só do estilo 3/B-roll) nem hook genérico de "app rosa" se o trecho não fala disso.
  - Escrever 2–3 opções por corte e escolher a mais polêmica/curiosa, sem prometer ganho e sem parecer venda. "ttk" no lugar de TikTok.
- **Legenda que não cobre a pessoa (regra do Eliton, 16/12/2026):** a legenda nunca fica em cima do rosto nem de nenhuma parte do corpo. Padrão: `canvas: "faixa"` no `mentoria.py`: a cena da câmera fica inteira numa faixa no meio da tela (`scene_y` 360, `scene_h` 1040), sobre o próprio vídeo desfocado; o hook fica logo acima da cena e a legenda logo abaixo (y ≈ 1500), visível e fora da área dos botões do TikTok. Nos slides (`screen_mode: "show"`): slide no topo da faixa, janela do rosto centralizada embaixo dele (não cobre o slide) e a legenda embaixo da janela. Mentoria da Thaís de 15/12: `screen_crop: [74,212,1290,688]` (tira a barra do navegador que aparece quando ela passa o mouse), `thumb: [1500,406,440,240]`.
- **Câmera de celular (vertical) dentro do Meet (mentoria do Eliton de 17/12/2026):** usar `cam_box: [x,y,w,h]` (a área da câmera dentro do quadro, ex.: `[656,0,608,1080]`) e `cam_top` (0,12): a faixa recorta só dentro da câmera, sem barra preta. Tela compartilhada de celular: `screen_mode: "phone"` mostra o celular inteiro no meio da faixa (`screen_crop` = área do celular, ex.: `[478,0,484,1080]`). Se a tela mostrar saldo do app, vídeo de outro criador ou dado de aluno, usar `screen_mode: "blur"` (só o rosto da miniatura, ampliado, sobre a tela desfocada) com `big_w: 560` (miniatura pequena, ex.: `thumb_face: [1605,420,150]`, não amplia bem acima disso). O classificador padrão de layout falha nesse Meet: tela = faixa x 1040–1360 escura; senão câmera/outro comparando a parede com um quadro de referência.
- **Cold open:** começar e terminar o trecho repetido em frase inteira (ex.: "você tem que exagerar pra chamar a atenção"), nunca no meio ("…porque senão as pessoas não").
- **Tutorial passo a passo da Postagem 2.0 / aquecimento de conta é exclusivo de quem é do app** ("a gente não fala nas aulas gratuitas"): não cortar. Pular também promessas de renda ("faturei 150 mil", "ganhar mais que médico").
- **Legenda da fala** (diferente do estilo 1):
  - 2–4 palavras por vez, **CAIXA ALTA**, fonte grossa, branca com contorno/sombra preta, um pouco abaixo do meio da tela (acima da área dos botões e da descrição).
  - **1 palavra-chave por bloco em destaque** (amarelo `#FFD400`; alternativa rosa do app). Palavras de destaque: números, verbos de ação, "dinheiro", "venda", "seguidores", "app rosa", "ttk".
- **Punch-in (zoom 10–15%)** na frase de maior impacto e a cada troca de ideia; não em todo corte.
- **B-roll / sobreposição** 1–3 por vídeo, só onde ilustra (tela do app em janela no topo, print de prova social em cartão), como nos estilos 1/2.
- **Emoji fixo** opcional ao lado da legenda (ex.: 🧠 em frase de mentalidade) — renderizar como imagem PNG, a fonte não desenha emoji.
- **Trilha de fundo baixa** (−22 a −28 dB abaixo da voz), instrumental tensa/inspiradora; a voz sempre na frente.
- **Selo "comenta PALAVRA"** quando houver chamada.

## Não fazer

- Layout dividido (vídeo em cima + animação embaixo) e faixa de título fixa — referência com pior desempenho.
- Vídeo > 60s, abertura com vinheta/logo, introdução "então gente, hoje...".
- Legenda serif fina e pequena demais (fica bonita mas some no celular).

## Texto do post (descrição)

- 1 linha que reforça a polêmica + pergunta pra comentar + 3–5 hashtags (`#mentoria #tiktokshop #rendaextra #approsa #cortes`).

## Entrega

- 10 cortes por mentoria, numerados por ordem de potencial (1 = mais forte), com: trecho original (início–fim), hook, duração, motivo da escolha e alerta de promessa de ganho/saúde se houver.

## Privacidade dos alunos (mentoria gravada no Meet)

- Corte vai pro perfil público: **não mostrar rosto, nome, @ ou perfil de aluno**. Trechos de tela compartilhada usam `screen_mode: "blur"` (tela desfocada ao fundo + Samuel grande no centro).
- `screen_mode: "show"` só quando a tela não expõe ninguém (ex.: anotação de horários, página genérica de produto).
- Não usar trecho em que o Samuel cita aluno pelo nome logo de cara; se o nome aparecer no meio, cortar a palavra (`remove`).
- Prioridade: trechos com o Samuel em câmera cheia (enquadramento vertical no rosto, melhor qualidade).

## Passo a passo técnico (estilo 4)

1. Baixar a mentoria (só a pasta indicada; cortes soltos antigos ficam de fora).
2. Áudio 16 kHz e transcrição completa rápida: `transcribe.py audio.wav full.json small` (66 min ≈ 55 min de CPU).
3. Layout por segundo: `ffmpeg -i VIDEO -vf fps=1,scale=96:54 -f rawvideo -pix_fmt rgb24 PASTA/tiny.rgb` e `classifica_layout.py PASTA [segundo_com_orador]` → `layout.json` (M câmera / S tela).
4. Ler a transcrição, escolher 10 trechos pela regra acima, escrever hook de cada um pelo contexto.
5. Retranscrever só os trechos com `transcribe_ranges.py audio.wav trechos.json medium INI-FIM ...` (palavras mais precisas para legenda e cortes).
6. Config por corte e `mentoria.py config.json` (cold open = 1º item de `ranges`; `punch`, `highlight`, `stickers`, `music`). Requer `opencv-python-headless<5` (o 5.x não tem o detector de rosto Haar).
7. Conferir quadros (hook, legenda, enquadramento, nenhum aluno visível) e reler a fala do corte final.
8. Subir na pasta da pessoa em "00 - POSTAGEM STAND BY" (Samuel = Samuca).

## Variações de estilo (mentoria.py) — lote da Thaís, 18/11/2026

Num lote de 10, variar para testar o que funciona no perfil:

| Estilo | Config | Referência |
|---|---|---|
| Amarelo (caixa alta + palavra amarela) | `caption_style: "amarelo"` | Primo Pobre / Hormozi |
| Imagens de apoio cobrindo a fala | `broll: [{file, start, dur, from}]` (tempo do original) | Primo Pobre |
| Itálico + palavra laranja + emoji fixo | `caption_style: "ruyter"`, `emoji: "🧠"` | Ruyter |
| Serifa itálica rosa na palavra-chave | `caption_style: "kiwify"` | Kiwify |
| Moldura escura + partículas | `frame: true` (`particles_file` reaproveita as partículas) | Caio Martins |
| Whoosh no hook e nas imagens de apoio | `sfx_file` (padrão ligado; `sfx: false` desliga) | pesquisa de tendências |

- Imagens de apoio: Mixkit (`mixkit.co/free-stock-video/<tema>/`, baixar o `-720.mp4`); efeitos: `mixkit.co/free-sound-effects/whoosh/`.
- **Slides da própria mentora podem aparecer** (`screen_mode: "show"`): no Meet da Thaís, `screen_crop: [59,169,1322,742]`, `thumb: [1500,406,440,240]` (corta o nome "Ecossistema Rosa").
- **Aluna na miniatura ou na câmera:** o Meet troca para quem fala. Auditar segundo a segundo (comparar a miniatura com um quadro de referência da mentora) e usar `no_thumb: [[ini, fim]]` (só o slide) ou cobrir com `broll`. Nunca deixar aparecer rosto ou nome de aluna.
- O transcritor marca o fim das palavras da Thaís cedo: usar `tail: 0.14` e terminar cada trecho ~0,4 s depois da última palavra; sempre retranscrever o corte final com folga (`apad`) para conferir que nenhuma palavra foi cortada.

## Estilos Alfredo Soares e Kiwify cinema (pedido do Eliton, 19/11/2026)

Referências: `@alfredosoaresoficial` (mais visto: 148 mil, "Perguntei pro Alê, da Cacau Show...") e `@kiwify` (Kiwicast, cortes cinematográficos).

**Alfredo Soares** (`canvas: "alfredo"`, `caption_style: "alfredo"`, `hook_style: "manchete"`):
- Manchete FIXA o vídeo inteiro, caixa alta branca condensada, logo acima da cena (ex.: "NÃO TERCEIRIZA A TUA VITÓRIA."). `*palavra*` no texto da manchete fica vermelha.
- Cena quadrada no meio da tela, fundo preto em cima e embaixo.
- Legenda pequena em caixa alta dentro da cena; palavras da lista `highlight` saltam grandes e vermelhas.
- Opcional `bw: true` (preto e branco, contraste alto) — ele usa em vídeos de reflexão.
- Abre com pergunta ou frase de efeito curta.

**Kiwify cinema** (`caption_style: "cinema"`, `hook_style: "serifa"`, `grade: "cinema"` ou `bw: true`):
- Vertical cheio, tratamento de cor de cinema (contraste, menos saturação, vinheta).
- Legenda pequena em minúsculas, sem contorno, com sombra, entrando com fade.
- Hook em serifa itálica, última linha em negrito ("Não tem coisa melhor / do que vender").

- **Junção que come palavra (lição do lote do Eliton):** onde a transcrição por trechos erra o horário da palavra (acontece em pausas longas), o corte pode engolir o "Não" de uma frase e INVERTER o sentido ("Não tenham sonhos rasos"). Sempre retranscrever o corte final; se faltar palavra, conferir o nível do áudio no original, abrir `lead` ou `gap_max` só naquele corte, ou tirar o trecho. Nunca entregar frase com sentido trocado.

- **Aluna no Meet (lição do lote do Claudio):** no tira-dúvidas o Meet alterna a câmera entre o mentor e a aluna, às vezes a cada segundo. Classificar cada segundo: tela compartilhada = laterais pretas + miniatura acesa; aluna = laterais pretas sem miniatura, ou fundo totalmente diferente do mentor (diferença > 100 na faixa de parede de referência); o resto é o mentor (mesmo se mexendo). Trechos com alternância rápida: descartar. Um segundo isolado: cobrir com `broll` e conferir quadro a quadro no corte final.
- **Lote com 10 estilos diferentes** (pedido do Eliton): amarelo, amarelo+B-roll, Ruyter+emoji, Kiwify serifado, moldura+partículas, Alfredo, Alfredo P&B, Kiwify cinema, Kiwify cinema P&B, Alfredo+B-roll.

## Estilo karaokê (lote Thaís 24/11, pedido do Eliton por "um estilinho diferente")

`caption_style: "karaoke"`, `hook_style: "caixa"`, `progress: true`, `alt_zoom: true`:
- Legenda palavra por palavra (estilo Hormozi): a palavra falada acende em rosa Gloow e cresce 14%, as outras ficam brancas.
- Hook em caixa branca com letra preta (texto nativo do TikTok).
- Barra de progresso rosa no topo (segura até o fim).
- Zoom alternado de 12% a cada corte (jump cut).
- Funciona melhor com a pessoa em câmera; nos slides usa `screen_mode: "show"`.
