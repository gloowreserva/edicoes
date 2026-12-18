---
name: edicao-video
description: Editar vídeos curtos verticais (TikTok) no padrão Gloow. Estilos falados: 1 (legenda, zoom), 2 (limpo, sem legenda) e 4 (gancho com o trecho mais impactante, hook em caixa rosa); 3 para B-roll sem fala (texto e música do início ao fim); estilos TZ1, TZ2 e TZ3 só para a marca TZ Pro (hook viral de 4–5 s, posicionamento de profissional, sobreposições de ingredientes); e o estilo de tráfego (vídeos já postados para anúncio: melhora a qualidade, CTA em vídeo e escrito, sobreposição do grupo e seta). Use quando o Vitor mandar vídeos no Google Drive para editar.
---

# Edição de vídeo — Estilos de edição 1, 2, 3, 4, TZ1, TZ2, TZ3 e tráfego

> **Quem conduz:** o Vitor conduz este chat. Ele pode adicionar novos estilos e/ou alterar qualquer um dos estilos daqui; a última instrução dele vale e deve ser registrada neste arquivo.

## Regras que valem para os dois estilos

1. **Hook obrigatório.** Nenhum vídeo sai sem hook. Topo, primeiros ~4s, texto branco com contorno preto grosso, 3 linhas curtas.
   - **Instantâneo**: o hook já aparece inteiro e no tamanho final no primeiro quadro (sem fade nem animação de entrada); só some com fade no fim.
   - **Sem exceção**: mesmo quando a pessoa abre o vídeo mostrando algo (app, celular, placa, produto), o hook entra no início. Antes de entregar, conferir o quadro 0 de cada vídeo: hook presente e legível (cuidado com fundo claro, ex. céu).
   - Polêmico, mas sem restrição: não promete ganho, não parece venda.
   - Usar algo que a pessoa fala no vídeo como gancho. Escrever "ttk" no lugar de "TikTok".
   - **Quando a pessoa já fala um hook no começo (geralmente apontando pra cima, pro lugar do texto), o hook na tela é essa frase**, resumida em até 3 linhas, e fica na tela enquanto ela fala (`dur` até o fim da frase). **Cada estilo tem um hook diferente** (nunca o mesmo texto nas 3 versões do mesmo bruto): o estilo 1 usa a frase falada; os estilos 2 e 4 ganham hooks novos (o 4 em formato de pergunta). Quando o vídeo não abre com frase de gancho, criar 3 hooks diferentes.
2. **Começa sempre na fala.** Nada de trecho parado no início (o script corta até a primeira palavra).
3. **Corta respiros e pausas**, e também frases repetidas, tentativas refeitas e tropeços (via `remove` no config).
   - **Fala corrida entre takes:** os cortes seguem as palavras da transcrição, não o silêncio. Entre um take e outro sobra só uma folga mínima (`tail` 0,06s depois da última palavra + `lead` 0,03s antes da próxima), então a emenda soa como a pessoa falando sem parar, sem respiro nem olhada pra baixo. Pausas dentro da frase maiores que `gap_max` (0,25s) também são cortadas. Além disso o `edit.py` mede os **silêncios no áudio na faixa da voz** (300–3400 Hz, tira ronco de carro/ar) e corta os que passam de `gap_max` + 0,12 s, porque o Whisper às vezes estica a palavra por cima da pausa (lote do Mat no carro, 02/12: sem isso nenhum respiro saía). Limite automático (`silence_db` no config pra forçar); desligado quando `gap_max` ≥ 10 (vídeo já editado). Conferir retranscrevendo o vídeo pronto e comparando com a transcrição original. Ajustáveis no config: `gap_max`, `lead`, `tail` (e `speech_db` para o nível de voz, se o áudio for muito baixo ou ruidoso).
   - O áudio é montado de uma vez, amostra por amostra, alinhado ao quadro, com micro-fade de 4 ms em cada emenda: sem soluço, sem estalo e sem dessincronizar.
   - **Repetição/travada (estilos 1 e 2):** quando a pessoa trava e repete a palavra ou a frase, fica **só a última tentativa** (a mais firme) e o corte liga direto nela. Margem mínima de erro.
   - A transcrição (`scripts/transcribe.py`) é literal, mantém repetições; rodar `python3 -I scripts/dedupe.py transcricao.json` para listar as repetições e colocar cada uma em `remove`.
   - O transcritor às vezes ainda junta duas tentativas numa só: onde houver vão estranho entre palavras, retranscrever o trecho com `python3 -I scripts/trecho.py audio.wav INICIO FIM` antes de decidir o corte.
   - Se o Whisper **pulou um trecho de fala** (vão grande sem texto) ou errou o tempo das primeiras palavras, corrigir a transcrição com `python3 -I scripts/retrecho.py transcricao.json audio.wav INICIO FIM` (retranscreve e substitui as palavras do intervalo). Sem isso, a fala do trecho é cortada do vídeo. Comum em gravação de teleprompter.
   - Depois de cortar, conferir o trecho no vídeo editado (retranscrever) para garantir que a frase sai uma vez só.
  - Se a última tentativa sair embolada (o transcritor não entende nem no bruto), manter a tentativa limpa.
  - Se a primeira sílaba de um take sair comida (ex.: "qualquer" virando "o que"), medir onde a voz começa e aumentar o `lead` (ex.: 0,10) no config desse vídeo.
4. **Selo rosa** "comenta PALAVRA" quando a pessoa pede o comentário.
5. **Sobreposições no momento da fala que combina** (quando fala do app, das marcas, da comunidade).
   - Vídeo de tela do app → **janela no topo** (`"type": "pip"`), nunca tela cheia. Gravação de tela que muda rápido vira quadro parado da tela certa.
   - **Regras do Vitor (17/12), valem para todos os estilos:**
     - **Duração:** cada sobreposição fica **3 a 4 s na tela** (nunca 1–2 s). Começa na palavra que combina e segue até completar ~3,5 s; se a próxima vier antes, encurtar só até encostar nela (mínimo 3 s).
     - **Nunca tampar o rosto:** janela no **topo, no canto esquerdo ou direito** (alternar o lado), acima/ao lado da cabeça. Conferir o quadro: se pegar olhos/boca, diminuir ou subir. Cartão de prova social também vai no canto de cima, menor, sem cobrir o rosto.
     - **Legenda:** no lugar de sempre (terço de baixo, peito), visível e sem tampar a boca nem o que a pessoa mostra. Conferir o quadro.
   - Janela: borda arredondada + sombra, no topo, no canto (sem pegar no rosto), bem visível, dentro da área segura do TikTok (abaixo de "Seguindo | Para você", longe dos botões da direita). Padrão: `"size": [560, 600], "y": 220`; com o Samuca (rosto mais alto no quadro) usar `"size": [520, 540], "y": 200` pra não pegar nos óculos. Pessoa muito perto da câmera: janela menor no canto (`"size": [420, 450], "x": 50, "y": 200`) — é o caso do Mat.
   - Cartão de imagem larga (ícones, print baixo): `"maxw": 760, "y": 130`, pra ficar acima dos olhos.
   - Se no vídeo bruto a pessoa já mostra o app no celular, deixar rodar sem cobrir.
   - **Quando a pessoa aponta/fala "esse resultado aqui" (ou mostra algo que não aparece no bruto)**, colocar sobreposição naquele momento, mesmo durante o hook, logo abaixo do texto do hook. Resultado/valor: usar `assets/print_saldo.png` (print do app com "Saldo disponível", sem o nome) numa janela larga só com o card do saldo: `"crop": [0, 0, 1, 0.3], "size": [700, 250], "x": 190, "y": 580`. Telas do app por dentro: quadros da gravação de tela.
   - Fora esse caso, nenhuma sobreposição durante o hook (primeiros ~4,5 s do vídeo editado): lembrar que o vídeo começa na 1ª palavra, então somar o início da fala ao tempo do original.
   - Não colocar print de prova social de outra pessoa logo depois de alguém falar do próprio faturamento (parece que é dele).
   - Perfil só da própria pessoa do vídeo (perfil "Samuca Sem Dores" só em vídeo do Samuca).
   - **Não misturar Nulle com vídeo que não é da Nulle** (regra do Vitor, 30/11). Antes de escolher sobreposição, ver se o vídeo é da Nulle: a pessoa fala "Nulle" ou o sachê azul aparece.
     - **Vídeo da Nulle** (falado ou B-roll): sobreposições da pasta `Sobreposições/Nulle/` no Drive **junto com as do app** (2 a 4 da Nulle + as do app, conforme o estilo).
     - **Vídeo sem Nulle**: só sobreposições do app **sem a marca**. Na gravação de tela do app (`copy_3AAD4AD4-...mov`) quase tudo é Nulle: **não usar** 6–12 s (página da Nulle, links de afiliação da Nulle), 12–45 s (site da Nulle), 54–62 s (Banco de Mídias com os vídeos do sachê), 66–90 s (vídeos do sachê). Do app sem marca: **6,5 s "Marcas Virais"**, ícones do app (`IMG_0598`, `IMG_0886`, `IMG_4361`, `9E2EDEDB…`), prints do grupo (`Provas Sociais/`), `assets/print_saldo.png`.
   - **Sobreposições da Nulle** (`Sobreposições/Nulle/`, 11 arquivos, 30/11): `IMG_6152` card da Nulle no app (logo + sachês, "Participar"); `IMG_6286` mesma mulher em 2 fotos (rosto inchado x desinchado); `IMG_6292` sachê sendo misturado no copo; `IMG_6298.HEIC` mão segurando os sachês (converter com pillow_heif); `IMG_6668` papada (pescoço); `IMG_6689` busca do Google "benefício de tomar magnésio todos os dias"; `IMG_6721` busca "cortisol alto… o que acontece no corpo"; `a8a845ef` rosto inchado; `a92333fc` barriga inchada; `d0a6c85a` ilustração "Apron Belly x FUPA" (pequena, 315 px); `ScreenRecording_09-22-2026` (59 s) vídeo de especialista falando de magnésio dimalato (sono, humor). Usar na fala que combina: produto/app → `IMG_6152`, sachê → `IMG_6298`/`IMG_6292`, inchaço/papada → `IMG_6286`/`IMG_6668`/`a8a845ef`/`a92333fc`, cortisol → `IMG_6721`, magnésio → `IMG_6689`/ScreenRecording. Imagens de antes/inchaço: **sinalizar risco de restrição** (saúde).
6. Sinalizar ao Vitor promessas de ganho ou de saúde que estejam na fala (ex.: "300 reais em 10 dias") — podem dar restrição.
7. Vídeo que não é de venda (conversa solta, sem chamada) fica de fora e é avisado.
8. **Duração livre**: o importante é não sobrar erro nem repetição. Se depois de todos os cortes o vídeo der 2 min, fica com 2 min (não cortar conteúdo só pra encurtar).

## Estilo de edição 1

- **Legenda da fala**: 2–3 palavras por vez, branca com contorno preto, terço de baixo, entrada com "pop".
  - Corrigir erros da transcrição via `replace` (ex.: "tiktok"→"ttk", "chat ept"→"ChatGPT", "de ar"→"de IA", "built"→"bio", "Nuri"/"Nulli"→"Nulle", "glow"→"GLOOW").
- **Zoom de 10% alternado** a cada corte.
- **Sobreposições**: 4 a 7. Prints de prova social como cartão inclinado subindo com quique (`"type": "card"`); telas do app em janela no topo (`"type": "pip"`).
- Exemplo: `exemplos/estilo1_IMG_7421.json`.

## Estilo de edição 2

- **Sem legenda da fala** (`"captions": false`).
- **Sem zoom** (`"zoom": 1.0`).
- **Menos informação**: 2 a 3 sobreposições, só as realmente necessárias, todas em janela no topo (`"type": "pip"`).
- Hook e selo de comentário iguais ao estilo 1.
- Exemplo: `exemplos/estilo2_IMG_7486.json`.

## Estilo de edição 4 (gancho com o trecho mais impactante)

Mesma base dos estilos 1 e 2 (começa na fala, cortes de respiro/repetição, selo de comentário). O que muda:

- **Gancho = o trecho mais impactante do próprio vídeo**: ler a transcrição, escolher a frase mais forte (a revelação, o número, a virada, a frase polêmica) e repetir esse trecho (vídeo + áudio, com zoom) nos **primeiros ~5 s**; depois o vídeo começa normalmente do início. Config: `"teaser": [ini, fim]` em tempo do original, ou vários trechos `[[ini, fim], [ini, fim]]` (frase forte + complemento curto).
  - **Aprovado pelo Vitor (26/11, Samuca 7607):** gancho de ~5–6 s com a ideia **inteira** ("Essas marcas me entregam vídeos prontos pra eu postar e eu não tomo restrição de postar esses vídeos"). Gancho curto de 3 s que corta no finalzinho foi reprovado.
  - Aprovados também (27/11, Mat 6960/6962): ganchos de ~5,2 s montados com 2 trechos (pergunta + resposta, ou frase cortada no meio de uma pausa).
  - Gancho não começa com conectivo solto ("Porque…", "E…"): começar na palavra forte (1680: "Em 15 minutos do seu dia…").
  - **Começo de cada trecho também:** o Whisper às vezes marca o início da 1ª palavra tarde (7015: "melhor" começava em 4,22 s, marcado 4,40 s, e o gancho comia o "me"). Medir o RMS no início de cada trecho do gancho e começar no ataque real da voz.
  - **Fim da palavra:** o Whisper às vezes marca o fim da última palavra 0,3–0,4 s antes do real. Medir o áudio (RMS em janelas de 50 ms) no fim do gancho e usar o fim real; se precisar, `"ext": 0.45` no config (quanto a borda pode avançar pelo áudio, padrão 0,2). Conferir retranscrevendo os primeiros 6 s do vídeo pronto.
- **Texto do hook** = essa frase, na **caixa rosa** com texto branco (`"hook": {"style": "box_rosa", "dur": 0}`; `dur` 0 = dura o gancho inteiro).
- Visual próprio: imagem mais viva (`"look": "vivo"`), **barra de progresso rosa** embaixo (`"progress": "0xFF14B4"`), **zoom só nas falas importantes** (`"zoom_at"`, `"zoom": 1.15`).
- **Sem legenda** (`"captions": false`). Sobreposições só o suficiente (1 a 3, janela no topo), nenhuma durante o gancho.
- Legenda (estilo 1): erro de palavra que o `replace` não pega (frase quebrada entre blocos) corrige com `"word_fix": {"inicio_da_palavra": "texto"}` ("" apaga).

## Estilos TZ1, TZ2 e TZ3 (só para a marca TZ Pro — Vitor, 11/12)

TZ Pro é uma marca nova do app (ajuda com gordura, lembra a Nulle mas com ideias totalmente diferentes). Os vídeos são feitos por pessoas que se posicionam como doutores/profissionais. **Estilos exclusivos**: não usar TZ1/TZ2 em vídeos que não são da TZ Pro, e não usar os estilos 1/2/3/4 nem material do app (prints de saldo, grupo, telas do app) nos vídeos da TZ Pro. Não misturar com Nulle.

**Base comum**
- **Hook = os 4–5 primeiros segundos**, com cara de viralizar (quebra de padrão, curiosidade, afirmação forte). Hook diferente em TZ1 e TZ2.
- Sobreposições da pasta da TZ Pro no Drive (ingredientes: cravo, canela, limão etc. e o produto), aparecendo na hora em que a pessoa fala do item.
- CTA: não precisa adicionar. Se a pessoa já fala/mostra um CTA no vídeo, manter.
- Sem promessa de quilos, prazos ou cura; frases de risco baixo ("ajuda", "pode contribuir"). Avisar o Vitor se o bruto tiver promessa forte.
- Antes de editar, ver os frames do vídeo (ffmpeg) para não cobrir o que já aparece no bruto.

**Padrão de sobreposição e legenda do TZ1 e TZ2 (Vitor, 17/12 — prioridade nos vídeos da TZ Pro):**
- Cada sobreposição fica **3 a 4 s** na tela (usar ~3,6 s a partir da palavra que combina).
- Janela no **canto de cima**, esquerdo ou direito (alternar), **sem tampar o rosto** (Eliton: `"size": [380, 380]`, `"x": 40` ou `"x": 660`, `"y": 190`).
- Legenda (TZ1) no lugar de sempre, no peito, visível e sem cobrir a boca.
- Referência aprovada: `Eliton_cravo_s1_TZ1_v2` / `Eliton_cravo_s2_TZ1_v2` (17/12).

**TZ1 — "Autoridade" (ritmo do estilo 1)
- Hook: a pessoa falando, corte seco no início, zoom de impacto e texto grande de afirmação (ex.: "Pare de tomar chá de canela do jeito errado").
- Legenda, zoom alternado, ingredientes em card.

**TZ2** (redefinido pelo Vitor, 12/12): **igual ao TZ1, só sem legenda** (`"captions": false`) **e com hook diferente**. Mantém as mesmas sobreposições, cortes e zoom alternado do TZ1 do mesmo bruto. Cada bruto da TZ Pro vira TZ1 + TZ2.

- **Hook sempre diferente em todos os vídeos** (TZ1 e TZ2, nunca repetir texto), ocupando os 4–5 primeiros segundos (`dur` 4,5–5).
- **Poucas sobreposições, só onde a fala pede** (Vitor: "não coloca sobreposição sem necessidade"). Desde 17/12: janela no **canto de cima** (esquerdo ou direito, alternando), **3–4 s** na tela, sem tampar o rosto: Eliton `"size": [380, 380], "x": 40` (esquerda) ou `"x": 660` (direita), `"y": 190`, `"align_top": false`. O `card` do edit.py sempre centraliza: para prova social no canto usar `pip` com a imagem.
- **Sobreposições** (`Sobreposições/Tz pro/` no Drive): `IMG_1760` gengibre; `IMG_1761` limões; `IMG_1762` panela com água fervendo; `IMG_1763` sal; `IMG_1781` chia no copo d'água; `IMG_1782` vinagre de maçã com maçãs. Fome/saciedade → chia; "o que ela tomou"/inibidor → gengibre ou limão.
- **Sobreposição sempre ligada ao contexto da fala** (Vitor, 12/12): achar na transcrição do Whisper o momento exato e colocar a imagem que mostra o que está sendo dito. Resultado/emagrecimento com a TZ Pro → prova social; "o que ela tomou"/"esse produto" → foto do pote; "golpe"/"falsificado"/"original" → pote mostrando rótulo e código de barras; ingrediente citado → foto do ingrediente. Sem fala que combine, não entra sobreposição.
- **Provas sociais e produto da TZ Pro** (`Sobreposições/Tz pro/`, 12/12; o Drive tem cópias duplicadas de 5782, 5792, 5794, 5800):
  - `IMG_8132.PNG` antes e depois da mesma mulher, 78 → 65 (selos vermelho/verde). Casa com a fala "saiu do 78… está com menos de 65" (esposa do Samuca). Card `"maxw": 520, "maxh": 950, "tilt": 0, "y": 150`. Sinalizar risco de restrição (antes/depois).
  - `IMG_8130.PNG` print de WhatsApp de cliente ("tô utilizando o remédio… vou ser a pessoa que mais vai perder peso"). **Mostra o telefone da pessoa: cobrir/cortar o número antes de usar.** Para fala de quem está usando/depoimentos.
  - Pote vermelho (cápsulas): `IMG_5471` (tabela nutricional, fundo claro), `IMG_5782`/`IMG_5784` (no sofá rosa, `5784` com código de barras de frente), `IMG_5786`/`IMG_5792`/`IMG_5794` (na mão de uma mulher), `IMG_5800` (na mão, frente ao espelho), `644cf145` (pote num galho de árvore). Janela no topo centralizada.
  - `IMG_1798.JPG` cravo-da-índia (pequena, 235 px; usar em janela pequena) com o texto "Poderoso Anti-Viral" (risco de alegação de saúde).
- **Nome e profissão na legenda:** o Whisper erra nomes ("Alito Marcos" = Eliton Marcos, "Químio do TikTok" = químico do ttk). O `replace` vale por pedaço de legenda (2–3 palavras), então corrigir **palavra por palavra** (`"\\bAlito\\b": "Eliton"`, `"\\bQuímio\\b": "químico"`), não a frase inteira.
- Eliton se apresenta como "químico do ttk, mais de 6 anos de experiência" (posicionamento de profissional da TZ Pro). Cravo: usar `IMG_1798` com `"crop": [0, 0.16, 1, 0.84]` (tira o texto "Poderoso Anti-Viral").
- Gravações de teleprompter vêm deitadas (1920x1080 com rotação −90): o ffmpeg gira sozinho; usar caminhos absolutos no config.

**TZ3 — "Sem sobreposição"** (Vitor, 11/12): igual ao TZ1 (hook de 4–5 s, legenda, zoom alternado, cortes), mas **sem nenhuma sobreposição**; só hook, legenda e selo de comentário quando a pessoa pede. Pensado para os vídeos do Samuca, que pedem pouca ou nenhuma sobreposição (o Vitor ainda vai confirmar quando usar TZ1 ou TZ3 com ele). Hook também diferente de todos os outros.

**Primeiro teste (11/12):** Teleprompter do Samuca (esposa Naia, inibidor de apetite) em TZ1, entregue no chat para o Vitor mostrar ao pessoal.

## Lotes com vários estilos do mesmo bruto

**Bruto que já vem editado** (legenda gravada na imagem, música de fundo): sai em **3 estilos** (2, 3 colorido e 4), sem a nossa legenda (o estilo 1 sai fora) e **sem cortes** (`"gap_max": 99, "tail": 0.3`), senão a música pula a cada corte. Só acrescenta hook, sobreposições, selo e gancho (o Vitor aprovou, 01/12).

**Recado de grupo/WhatsApp** ("envia esse grupo", "live finalizada"): perguntar ao Vitor antes; em 01/12 ele pediu pra editar normalmente.

**Pedido de "completar" brutos já editados** (Vitor, 09/12: "edita os 3 só com o estilo 1, 2 e 1, não é para repetir"): editar 1 versão por bruto no estilo pedido, salvando como `_v2`/`_v3`, com hook e sobreposições diferentes de todas as versões anteriores (baixar as antigas e olhar o quadro do hook). B-roll sem fala não tem estilo 1: sai no estilo 3 com texto e música novos.

**Bruto repetido não é editado** (regra do Vitor, 28/11): antes de editar, conferir `editados.md` pelo número do arquivo e pelo começo da fala; se já foi editado, não editar e avisar. Outra gravação do mesmo roteiro (mesmo começo, take diferente) não conta como repetido (o Vitor confirmou, 30/11): editar com hooks e gancho diferentes dos da versão anterior. Vídeo da Nulle pode não falar o nome: conferir os quadros pelo sachê azul **a 1 quadro por segundo** (ffmpeg `fps=1` + `tile`); em miniaturas de 3–4 s o sachê pode passar (1683: aparece só de 30 a 33 s). O resto do lote segue normal (4 estilos por bruto). Depois de entregar, registrar os brutos novos em `editados.md`.

**Vídeo da Nulle: foco maior na Nulle** (reforço do Vitor, 05/12): a maioria das sobreposições é da pasta Nulle (prints, imagens de antes, buscas do Google, vídeo do especialista), com 1 do app (o card da Nulle no app ou o vídeo do app). Quando a pessoa aponta "isso aqui é…" no começo, cada "isso aqui" ganha uma imagem logo abaixo do hook.

**Padrão ATUAL (04/12): cada bruto vira 2 vídeos** (menos repetição; 4 brutos → 8). Sem estilo definido: **estilos 1 e 4**. Se a transcrição de um trecho sair ruim (fala que o Whisper não entende), trocar o estilo 1 por um sem legenda (2 ou 3 colorido), pra não sair legenda errada (IMG_1714, 04/12). Quando a pessoa diz "vou deixar na tela pra vocês verem como funciona", é deixa pra pôr o vídeo do app.

(02/12, antes:) cada bruto vira 1 vídeo só**, no estilo que o Vitor pedir (no lote de 02/12: os 2 do Mat no estilo 1). Motivo: os vídeos estavam indo mal nos perfis e menos repetição é mais interessante. Hooks sempre diferentes entre os vídeos do lote.

**Sobreposição em vídeo do app** (atenção: de 0 a 2 s aparece "Olá Eliton", a conta do Eliton: não usar em vídeo de outra pessoa; em ~4 s passa o card da Nulle: em vídeo sem Nulle começar em 5 s) (`Sobreposições/exportVideo2026-09-28 21:28:16.mp4`, 16 s, 720x1280, sem a Nulle — mostra a marca Melly): quando a pessoa fala do app/das marcas, alternar entre trechos desse vídeo (janela `pip` com `"from"`; crop `[0, 0.03, 1, 0.55]`) e os prints (Marcas Virais, ícones, prova social; em vídeo da Nulle, os prints da Nulle). Trechos: 0–3 s tela inicial do app; 3–7 s Marcas Virais rolando; 8–11 s página da marca com "Vídeos Prontos"; 12–16 s links de afiliação com "Você ganha R$". **Cuidado com o zoom:** em 8,2 s, 9,8 s e 12,1 s o vídeo dá zoom e a janela mostra só um pedaço ("ME" gigante). Para a página da marca e os links, usar quadro parado: 10,9 s (página da Melly inteira, com "Vídeos Prontos") e 13,5 s ("Links de Afiliação", "Você ganha R$ 27,79") — `ffmpeg -ss 10.9 -i exportVideo.mp4 -frames:v 1 ex_marca.png`.

(Antigo, 26/11:) cada bruto falado vira 4 vídeos**: estilo 1, estilo 2, **"estilo 3" do Vitor = hook colorido** (caixa rosa com pergunta, `look` vivo, barra rosa, `zoom_at`, sem gancho repetido; arquivo `_estilo3`) e estilo 4 (gancho). Ex.: 2 brutos → 8 vídeos. Se os brutos forem B-roll (sem fala), os 4 viram 4 versões do B-roll (arquivo `_estilo3`, `_v2`…). Quando o Vitor pedir, cada bruto é editado nos estilos 1, 2 e 4 (3 versões do mesmo vídeo, com hooks diferentes). Lotes grandes vão em remessas de 6 brutos (18 vídeos). Se o Vitor pedir só 2 edições por vídeo sem dizer quais, usar estilos 1 e 4 (os mais diferentes entre si); B-roll sai em 2 versões do estilo 3 (texto e música diferentes, `_v2`).

## Estilo de edição 3 (B-roll)

Para vídeos **sem fala** (a pessoa só aparece fazendo algo, posando etc.). Não precisa transcrever nem analisar o áudio.
- Num lote misturado, B-roll sai no estilo 3 e não conta na alternância 1/2. Sinal de B-roll na transcrição: o Whisper devolve só o próprio prompt ("Transcreva literalmente...") ou "É, é, eu, eu".

- **Texto na tela do primeiro ao último quadro**, sem fade: variante nova a partir do banco `hooks.md` (não reutilizar os de referência; não mencionar "2 mil seguidores") (formato viral, 2–3 frases, terminando com chamada tipo "Entra no meu perfil"). **No topo, dentro da área segura do TikTok**: começa ~300px abaixo do topo (abaixo de "Seguindo | Para você"), margem esquerda 90px e direita 150px (longe da foto de perfil, curtir, comentar), branco com contorno preto, mesmo tamanho. Nem colado no topo, nem no meio da tela. Sem emoji (a fonte não desenha). "ttk" no lugar de TikTok quando aparecer.
- **Música embutida no arquivo, do primeiro ao último segundo**, já no volume cheio (pular silêncio/introdução da faixa). Os vídeos vão para uma pasta de postagem automática, então a música tem que estar no arquivo.
- **Música**: não só inglesa — priorizar música brasileira que combine com o contexto (sertanejo, sons virais do TikTok). Se o Vitor subir MP3s numa pasta `Músicas` no Drive, usar esses. Sem isso, usar faixa livre de direitos do Mixkit (`mixkit.co`, licença livre para redes sociais; hosts `mixkit.co` e `assets.mixkit.co` liberados no ambiente).
- **Reaproveitar B-roll:** o Vitor pode pedir nova versão do mesmo B-roll com texto novo + música nova (salvar como `_v2`). Não repetir faixa nem texto da versão anterior.
- **B-roll com a Nulle (sachê azul)**: quando o produto aparecer, o texto fala da Nulle, misturando os hooks de `hooks_nulle.md` com o app rosa (ver regras lá) e colocando 1 sobreposição da Nulle. Adaptar o gênero ao criador e sinalizar frases de saúde de risco alto. Vídeo falado sobre a Nulle também ganha sobreposição da marca.
- **Pelo menos 4 versões de cada B-roll**, cada uma com **texto diferente, música diferente e selo final diferente** (cor e frase), pra não parecer vídeo repetido no ttk: `_v2`, `_v3`, `_v4`… Cores do selo (7º argumento do `broll.py`): `rosa`, `verde`, `azul`, `amarelo`, `roxo`, `vermelho`. Frases do selo: "GRUPO GRÁTIS / NA BIO", "LINK DO GRUPO / NA BIO", "GRUPO GRATUITO / NA BIO", "ENTRA NO GRUPO / DA BIO". Não repetir faixa de música dentro do mesmo lote. Antes de usar uma faixa nova, medir onde ela fica alta (algumas começam em silêncio por 5–90 s) e passar esse tempo como `INICIO_MUSICA`; conferir que as versões saem com volume parecido (~-16 dB médio).
- **B-roll com pedido de corte** (a pessoa fala tipo "corta essa parte do começo"): cortar esse trecho e também pontas com chão/câmera balançando antes de montar o B-roll.
- **Clipe curto de "Saiba Mais"** (a pessoa só fala "clica em Saiba Mais / vai no grupo gratuito", ~8 s): é final de anúncio. Juntar com um B-roll do mesmo lote: B-roll com texto e música (sem o selo) + o clipe com legenda e selo "clica em SAIBA MAIS" → `Pessoa_NUM_anuncio_com_NUM.mp4`. Fotos do lote viram 2–3 s de B-roll (zoom lento) antes do clipe.
- **Selo final chamativo**: no último ~1 s o texto sai e entra "GRUPO GRÁTIS / NA BIO" grande, amarelo em caixa rosa, com pop e tremida (6º argumento do script).
- Clipes curtos de B-roll (5–10 s) que vierem no meio de um lote de vídeos falados também saem no estilo 3, com texto curto (1–2 frases).
- Cor: o `broll.py` detecta bruto HDR do iPhone (HLG) e faz a conversão de verdade pra BT.709 (tone mapping), senão a pele fica pálida.
- Faixas do Mixkit já usadas: 339, 284, 1086, 1165, 1140, 1077, 872, 989 (26/11); 1147, 1141 (05/12); 1161 (09/12) — escolher outras no próximo lote.
- Script: `python3 -I scripts/broll.py VIDEO MUSICA SAIDA "TEXTO" INICIO_MUSICA $'GRUPO GRÁTIS\nNA BIO'`.
- Exemplos de frases base do Vitor:
  - "Enquanto você tá aí só assistindo a vida dos outros, tem gente com menos de 100 seguidores fazendo venda todo dia no app rosa só de copiar e colar vídeos prontos com 1 clique e postar. Pra entender como, entra no meu perfil."
  - "Antes de ficar esperando o Shop pra começar de verdade no ttk, entra no meu perfil pra entender uma coisa: enquanto você tá aí parada achando que depende de 2000 seguidores pra vender, tem gente começando no app rosa com menos de 100 seguidores fazendo venda sem esperar liberar nada."

## Estilo de tráfego (antes chamado de estilo 4 de tráfego)

> **Padrão aprovado pelo Vitor (vídeo 2 + CTA IMG_7569, 14/11/2026) — seguir sempre:**
> 1. Baixar vídeo, `Cta Vídeos/` e `Sobreposição/`; transcrever o vídeo e os CTAs (`transcribe.py`, medium).
> 2. Vídeo principal: mexer **só** no pedido — travada de tomada repetida (`--corta`), CTA antigo do fim ("se você quer entender… comenta glow") cortado no silêncio antes dele, e quadros parados/escuros de emenda (`--desliza`). Achar com `freezedetect` e `signalstats` (YAVG < 60).
> 3. CTA: o **mais curto** da pasta, sem pausas, erros e repetições (vários pares `:INI:FIM`). Cor = só a conversão HDR→SDR, sem ajuste nenhum.
> 4. Texto do hook/CTA em 3 linhas, **6s na tela** (`6.5 6`), sobreposição em cartão abaixo do rosto + seta pulando (`--seta --y 1390 --maxh 250 --maxw 440` com CTA de rosto fechado). Conferir que o cartão não cobre boca/queixo.
> 4b. Lote: CTA mais curto em todos (IMG_7569), sobreposições alternadas 1-2-3; prints altos de conversa (IMG_7561/7562) **recortados no topo** (cabeçalho do grupo + mensagem) pra caber legível no cartão.
> 4c. Quadro parado/escuro **no meio da fala** (sem silêncio pro `--desliza`) em cena de tela: `--estica INI-FIM-ATE` cobrindo até o 1º quadro bom da cena seguinte (ex.: vídeo 3: `--estica 26.0-27.233-27.6`, `--estica 55.6-57.067-57.434`). Não usar `--troca` junto com `--estica`.
> 4d. **Pedido do Vitor (17/11): variar a seta e deixar a sobreposição maior.** Seta: alternar `--seta-estilo 1..4` (1 branca, 2 amarela, 3 vermelha, 4 dois chevrons) de um vídeo pro outro, com `--seta-tam 120`. Sobreposição maior: `--y 1350 --maxh 320 --maxw 580` (CTA do Samuca); prints recortados mais "deitados" (7558 topo 739x470, 7561 topo 739x365, 7562 topo 739x520) pra crescerem na largura. CTA do **Mat** (carro, rosto mais baixo): `--y 1470 --maxh 240 --maxw 520` pra não cobrir a barba.
> 4d2. **Sobreposição atemporal (Vitor, 17/11): usar SEMPRE a IMG_8236** (perfil "Grupo AULÃO Gratuito", sem data), recortada sem a borda escura de cima e sem os botões (`crop (0,22,1290,715)`). Não usar mais 7558/7561/7562: todas mostram "Aulão 15/11 – 19:00" (data vencida). A variação fica por conta da seta, do hook e do CTA.
> 4d3. **Sobreposição nova (Vitor, 08/12): foto do grupo "Aulão T 13/12 - 19:00"** (avatar rosa do G com gorro de Natal), no lugar da IMG_8236 em todos os vídeos de tráfego. Recorte: avatar + título, sem os botões do topo (voltar, QR, menu) e sem "Adicionar descrição"; fundo cinza (244,244,244) uniformizado para os botões sumirem. Arquivo de trabalho: `grupo_1312.png` (1050x455). Quando a data do aulão vencer, pedir a foto nova ao Vitor.
> 4d4. **Refazer só a sobreposição** de vídeos já editados: refazer do bruto com os mesmos parâmetros (mesmo CTA, mesmo texto, mesmos cortes). Vídeos 2, 4 e 5 (lote de 14/11): todos com o CTA 7569 `0.92:6.40:6.60:9.17`; 2: `55.95 --corta 32.30-33.40 --desliza 23.867-24.034:23.67 --desliza 50.567-50.767:50.40`; 4: `57.12 --desliza 34.767-34.967:34.95` (tela de carregamento); 5: `67.62`. Textos: 2 "Toca em “saiba mais” para entender\nde graça o que muitos te\ncobrariam caro pra ensinar!"; 4 "Toca em “saiba mais” e entra\nno grupo gratuito onde eu ensino\no que muitos cobram caro!"; 5 "O que muitos cobram caro pra\nensinar, eu te mostro de graça.\nToca em “saiba mais”!".
> 4e. **CTA certo pra pessoa certa E variado (feedback do Vitor 17/11: "9 vídeos iguais é foda")**: vídeo do Mat → pasta `Cta vídeos Mat` (8184, 8185); Samuca → `Cta Vídeos Samuca` (7569, 7567, 7566, 7570…). **Revezar os CTAs da pessoa entre os vídeos do lote** (não repetir o mesmo CTA em sequência), sempre preferindo os mais curtos e tirando pausas/repetições. Cortes usados: 7569 `0.92:6.40:6.60:9.17`; 7567 `2.62:4.78:4.90:5.98:6.08:10.97`; 7566 `1.22:11.31`; 8184 `0.0:2.32:2.42:3.98:4.14:6.34:6.48:7.62`; 8185 `0.0:4.16:4.26:5.30:5.38:6.06:6.14:7.98` (a pausa depois de "casa" é curta e colada no "dá": não cortar). Hooks: alternar as variações aprovadas (todas menos a 1ª da lista) entre os vídeos do lote.
> 4e2. CTAs do Mat que pedem "comenta aplicativo/marcas" (IMG_6774, 6775, 6776 — este com palavrão —, 6778) **não servem pro anúncio** (o botão é "saiba mais"): só 8184 e 8185, revezando. Samuca 7570: `1.62:6.70:9.74:13.28` (tira a pausa de 3s).
> 4e3. Erros do vídeo principal que valem corrigir sem pedir: frase repetida/gaguejada (`--corta` da 1ª tomada, ex.: Mat d903ijno "Pode criar uma conta do zero mesmo, né, você pode criar…" `--corta 18.70-20.98`), travadas e quadros escuros. O CTA antigo pode começar antes do "comenta": cortar no começo do convite (ex.: "inclusive eu tô em live…", "se você quiser fazer parte…").
> 4f. Vídeo principal bruto do iPhone (HDR, ex.: 7.mov 1440x2560): o script converte pra SDR igual ao CTA. Travada longa sem silêncio com a cena boa DEPOIS: `--estica-antes A-B-C` (vídeo 10: `4.733-5.9-10.3`).
> 5. Conferência final (inclui **sincronia da boca**: `python3 -I scripts/sync.py ORIGINAL SAIDA t_saida:t_original_esperado ...` → 0 ms em todos os pontos depois de cada emenda; os cortes são alinhados na grade de 1/30 s pelo script): 0 congelamentos, 0 quadros escuros, áudio = vídeo em duração, retranscrever as emendas, pele do CTA ≈ pele do principal (SATAVG/YAVG no centro do rosto).
> 6. Comando de referência:
>    `python3 -I scripts/cta_video.py 2.mp4 55.95 out cta_IMG_7569.MOV:0.92:6.40:6.60:9.17 --corta 32.30-33.40 --desliza 23.867-24.034:23.67 --desliza 50.567-50.767:50.40`
>    `python3 -I scripts/trafego.py out/2_cta_cta_IMG_7569.mp4 IMG_7558.jpg final.mp4 "Toca em “saiba mais” para entender\nde graça o que muitos te\ncobrariam caro pra ensinar!" 6.5 6 --sem-qualidade --seta --y 1390 --maxh 250 --maxw 440`


Para vídeos **que já foram postados e já estão editados** (geralmente salvos do TikTok), usados em tráfego pago. Não seguem os padrões dos estilos 1, 2 e 3.

- **Não mexer em nada do vídeo**: sem cortes, sem hook, sem legenda, sem zoom, sem selo, sem música. Só o que está listado aqui.
- **Melhora de qualidade**: vídeo salvo do TikTok vem em baixa resolução (ex.: 576x1024). Ampliar para 1080x1920 com limpeza de ruído leve, nitidez e leve ajuste de contraste e cor, exportando com qualidade alta. Não recupera o que já está borrado no original.
- **CTA perto do fim, direcionando para o grupo** (texto exato, em 3 linhas):
  > Toca em “saiba mais” para entender de graça o que muitos te cobrariam caro pra ensinar!
  - **Não esticar o vídeo.** O CTA entra **6s antes do fim** e fica **5s na tela** (ex.: vídeo de 58,5s → 52,5s a 57,5s).
  - Posição: **em cima da cabeça, centralizado**, dentro da área segura do TikTok (abaixo de "Seguindo | Para você"), branco com contorno preto.
- **Uma sobreposição só, junto com o CTA** (mesmo tempo), tirada da pasta `Sobreposição/` do Drive, em cartão com borda branca, abaixo do rosto. Nunca as três no mesmo vídeo: **ordem 1, 2, 3** pela ordem dos vídeos (1º vídeo → 1ª sobreposição, 2º → 2ª, 3º → 3ª, depois recomeça).
  - Sobreposições atuais: 1) perfil do grupo "Aulão 15/11 - 19:00" (IMG_7558); 2) conversa do grupo com print de vendas (IMG_7561); 3) conversa do grupo com print da B4you (IMG_7562).
- Script: `python3 -I scripts/trafego.py VIDEO SOBREPOSICAO SAIDA "LINHA1\nLINHA2\nLINHA3"` (~3,5 min por vídeo de 1 min).
- **CTA em vídeo (novo CTA gravado)**: quando houver a pasta `Cta Vídeos/` no Drive, cada CTA vira **uma versão nova** do vídeo.
  - **Corrigir falhas** do vídeo (quadros pretos/escuros de outra gravação, piscadas): tirar os quadros com defeito sem perder contexto nem fala (`--falha INI-FIM`; o quadro anterior segura o lugar e o áudio fica intacto). Se o corte tirar contexto demais, avisar o Vitor antes.
  - **Cortar o CTA antigo do fim** (ex.: "se você quer entender como eu faço isso, comenta...") e emendar o CTA novo, aparado do começo ao fim da fala. O CTA fica no mesmo volume do vídeo original.
  - **Mesma paleta de cor do começo ao fim**: CTA gravado no iPhone vem em HDR e fica com cor lavada ("fantasma") se não for convertido. O script converte para cor normal (tone mapping) e aplica o mesmo ajuste de cor do vídeo principal.
  - Sinalizar CTA com promessa de ganho (ex.: "300 reais em menos de 10 dias").
  - Script: `python3 -I scripts/cta_video.py VIDEO CORTE_FIM PASTA_SAIDA CTA1.mov:INI:FIM CTA2.mov:INI:FIM ... --falha INI-FIM`.
  - **Pausas e repetições do CTA**: vários pares no mesmo CTA (`CTA.mov:0.92:6.40:6.60:9.17`) emendam só a fala boa. Usar o CTA mais curto que tiver (pedido do Vitor: nada de CTA grande).
  - **Travada de tomada repetida** (ex.: vídeo 2, 32–33s: ele diz que vai mostrar o app, a tela aparece muda e depois aparece de novo com ele falando): `--corta INI-FIM` do fim da fala até a 2ª tomada, pra já cair nele falando e mostrando.
  - **Zero travada (regra do Vitor: "fluxo de água")**: o vídeo salvo do TikTok pode ter 5 quadros parados + quadro escuro numa emenda. Usar `--desliza VINI-VFIM:AINI`: tira os quadros parados/escuros do vídeo e o mesmo tempo de um silêncio logo antes no áudio, então a fala segue sincronizada. Conferir no final: `freezedetect=n=0.002:d=0.15` = 0 e nenhum quadro com YAVG < 60 (`signalstats`).
  - **CTA igual ao arquivo do Drive (feedback do Vitor)**: só a conversão HDR→SDR, **nenhum ajuste de cor por cima**. O "fantasma" vinha de um bug: o `ffprobe` devolve `arib-std-b67,` (com vírgula) e o script pulava a conversão — corrigido com `.rstrip(",")`. Com a conversão funcionando, a pele do CTA já bate com o vídeo principal (SATAVG 27 x 26). Corrigir "no olho" com `--cor-cta` deixou a pele avermelhada: não usar, salvo pedido.
  - Sobreposição no CTA com enquadramento fechado no rosto: `--y 1390 --maxh 250 --maxw 440` (o cartão de 1290 cobria boca e queixo).
- **Seta para baixo** (branca com contorno preto, pulando) abaixo da sobreposição, junto com o CTA: os vídeos de tráfego rodam em **anúncio do Facebook**, e o botão "Saiba mais" fica embaixo.
- **Vídeo com CTA em vídeo + CTA escrito**: depois do `cta_video.py`, aplicar o CTA escrito + sobreposição + seta por cima, sem refazer a qualidade:
  `python3 -I scripts/trafego.py VIDEO_CTA.mp4 SOBREPOSICAO SAIDA "LINHA1\nLINHA2\nLINHA3" --sem-qualidade --seta --y 1290 --maxh 360 --maxw 520`
  (cartão menor e mais baixo para não cobrir o rosto e deixar espaço para a seta).

## Alternância nos lotes

Num lote, alternar na ordem dos arquivos do Drive: 1º estilo 1, 2º estilo 2, 3º estilo 1, 4º estilo 2...
Continuar a alternância de onde o lote anterior parou.

**Lote dobrado (pedido do Vitor):** quando ele pedir que "3 vídeos virem 6", cada vídeo bruto com fala sai em **duas versões**: uma no estilo 1 e outra no estilo 2 (hooks diferentes em cada uma). Vídeo de **marca** (não do app) sem fala segue o estilo 3.

## Pessoas

- **Eliton**: barbudo, de óculos (às vezes sem), cabelo raspado (subpasta "Eliton" no Stand By). Rosto alto no quadro: janela pequena no canto (`"size": [380, 400], "x": 40, "y": 160`) e selo de comentário mais baixo (`"y": 1100` no sticker), senão cobrem os óculos.
- **Mat (Matheus)**: o "alemão", barbudo, olhos claros, sem óculos (subpasta "Matheus" no Stand By). Brutos em 4K HDR; ele costuma andar pela casa mostrando as coisas (não cobrir). Sobreposição em janela pequena no canto.
- **Samuca (Samuel)**: cara limpa, cabelo grande (subpasta "Samuel" no Stand By).
- **Ant**: barba curta, cabelo raspado, sem óculos, tatuagem no pescoço (vídeos da TZ Pro; brutos de iPhone HDR deitados). Subpasta no Stand By: confirmar com o Vitor.

## Nome dos arquivos

Salvar cada vídeo editado com o nome da pessoa na frente, pra facilitar subir no Drive: `Pessoa_NUMERO_estiloN.mp4` (ex.: `Eliton_1628_estilo1.mp4`, `Samuca_7617_estilo3_v2.mp4`).

## Passo a passo

1. **Rede**: o ambiente precisa liberar `drive.google.com`, `drive.usercontent.google.com`, `docs.google.com`, `www.googleapis.com` e os hosts do Hugging Face (`huggingface.co`, `cdn-lfs.huggingface.co`, `cdn-lfs.hf.co`, `cdn-lfs-us-1.hf.co`, `cas-bridge.xethub.hf.co`, `us.aws.cdn.hf.co`, `cas-server.xethub.hf.co`).
2. **Instalar**: `pip install gdown faster-whisper pillow-heif`.
3. **Listar a pasta do Drive** (gdown só para listar; o download via gdown falha no proxy):
   ```python
   import gdown
   for f in gdown.download_folder(URL_DA_PASTA, skip_download=True, quiet=True): print(f.id, f.path)
   ```
4. **Baixar cada arquivo com curl** (se vier um HTML de erro 503, baixar de novo):
   `curl -sSL -o ARQUIVO "https://drive.usercontent.google.com/download?id=ID&export=download&confirm=t"`
   - Imagens `.PNG` do iPhone às vezes são HEIC: converter com `pillow_heif` antes de usar.
5. **Transcrever**: `ffmpeg -i VIDEO -vn -ac 1 -ar 16000 audio.wav` e depois
   `HF_HUB_DISABLE_XET=1 python3 -I scripts/transcribe.py audio.wav transcricao.json medium`.
6. **Escrever o config** (ver `exemplos/`): vídeo, transcrição, `remove`, `replace`, `hook`, `stickers`, `overlays`, e no estilo 2 `captions`/`zoom`. Tempos sempre do vídeo **original**; o script remapeia.
   - `pip`: `file` (imagem ou vídeo), `crop` [x, y, largura, altura] em frações, `size`, `y`, `x` opcional, `from` para vídeo.
7. **Editar**: `python3 -I scripts/edit.py config.json` (corta trecho por trecho para não estourar memória; ~2–5 min por vídeo; rodar um vídeo por vez).
8. **Conferir quadros** — inclusive o 1º meio segundo: em gravação de teleprompter a pessoa às vezes ainda está ajeitando o celular quando começa a falar (fora do quadro). Aí segurar o 1º quadro bem enquadrado por ~0,6 s com o áudio correndo (ffmpeg `trim` + `loop` + `concat`, mesma duração).
   - Conferir também hook legível, janela com a tela certa e sem cobrir os olhos, e legenda, antes de mandar ao Vitor.

## Material de apoio no Drive (pasta do Vitor)

- Link da pasta (compartilhada por link): https://drive.google.com/drive/folders/1F5pPZWobbu1MBXVk02zgwwoMP2AhnKVS — os brutos novos também chegam aqui.

- `Provas Sociais/`: prints do Telegram ("primeira venda").
- `Sobreposições/`: ícones com o Gloow App circulado, perfil "Samuca Sem Dores", vídeo do perfil, gravação de tela do app.
- Gravação de tela do app (`copy_3AAD4AD4-...mov`, 94s) — quadros parados: 6,5s "Marcas Virais" (sem marca, serve pra qualquer vídeo); **só em vídeo da Nulle**: 9s página da Nulle (com "Vídeos Prontos"), 11s links de afiliação da Nulle com comissão, 23s site da Nulle ("regular seu cortisol"), 54s Banco de Mídias (vídeos do sachê).
- `Sobreposições/Nulle/`: sobreposições da Nulle (ver regra 5).

## Entrega no Google Drive

- ⚠️ Upload pelo conector Google Drive (`create_file`, `base64Content` = `sha256:<hash>:<caminho>`, `video/mp4`, `disableConversionToGoogleType: true`): **limite de ~3,1 MB por arquivo** (cada chamada ao conector tem teto de 4,2 MB; antes era 10 MB). Quase nenhum vídeo cabe: entregar na conversa (B-roll de 10 s fica com ~7–8 MB a 6 Mbps) para o Vitor arrastar na pasta do Drive do PC. Vídeos falados (40–150 MB) também não sobem por aqui: entregar na conversa para o Vitor arrastar na pasta do Drive do PC. B-rolls curtos (< 10 MB) podem subir direto.
- **Regra do Vitor: não mexer em nada no Drive** (não mover, renomear, apagar nem editar). Só **subir** os vídeos editados na pasta certa.
- Se o conector recusar o envio por tamanho (aconteceu na parte 3, até com 18 MB), não piorar a qualidade: entregar os vídeos pelo chat (SendUserFile) e avisar o Vitor para subir na pasta da pessoa.
- Nome do arquivo: `Pessoa_NUMERO_estiloN.mp4` (ex.: `Eliton_1686_estilo1.mp4`).
- Destino: pasta **"00 - ⏯️ POSTAGEM STAND BY (AGUARDANDO)"** (id `1Cx4WfPwmhR2UsuNGzEoPPcBaroDLofm4`, dentro da pasta raiz `1BEtIt9SzaappmPbInoOwEcDdHEVJ568n`), na subpasta da pessoa do vídeo:
  - Matheus (Mat): `14uHGLQTCvyS5E96B3aqG3u_zRXVVDabt`
  - Samuel (Samuca): `1fAuehTadroP1ovpUnmM9PaVB5a9fDvf8`
  - Claudio: `1Rv8F_dwkssWDNYMhzY2aL9DiYNGHHxh8`
  - Eliton: `1_vve7NIW_zznkj_r__lf6UgkVlZrU4v_`
  - Universo.glow: `1BhfIYAN-fU8NSddeFWwwYT7Z54_Oh75d`
- As outras pastas da raiz ("00 - Gravação Bruta", "00 - ▶️ POSTAGEM ON", "00 - Frases prontas", "Referências App rosa") não são tocadas.
