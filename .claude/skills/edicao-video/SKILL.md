---
name: edicao-video
description: Editar vídeos curtos verticais (TikTok) no padrão Gloow, nos estilos de edição 1, 2 e 3 (1 e 2 para vídeos falados: hook na tela, cortes de respiro, sobreposições em janela, selo de comentário; 1 com legenda e zoom, 2 limpo e sem legenda; 3 para B-roll sem fala: texto na tela e música do início ao fim). Use quando o Vitor mandar vídeos brutos no Google Drive para editar.
---

# Edição de vídeo — Estilos de edição 1, 2 e 3

## Regras que valem para os dois estilos

1. **Hook obrigatório.** Nenhum vídeo sai sem hook. Topo, primeiros ~4s, texto branco com contorno preto grosso, 3 linhas curtas.
   - Polêmico, mas sem restrição: não promete ganho, não parece venda.
   - Usar algo que a pessoa fala no vídeo como gancho. Escrever "ttk" no lugar de "TikTok".
2. **Começa sempre na fala.** Nada de trecho parado no início (o script corta até a primeira palavra).
3. **Corta respiros e pausas**, e também frases repetidas, tentativas refeitas e tropeços (via `remove` no config).
   - **Fala corrida entre takes:** os cortes seguem as palavras da transcrição, não o silêncio. Entre um take e outro sobra só uma folga mínima (`tail` 0,06s depois da última palavra + `lead` 0,03s antes da próxima), então a emenda soa como a pessoa falando sem parar, sem respiro nem olhada pra baixo. Pausas dentro da frase maiores que `gap_max` (0,25s) também são cortadas. Ajustáveis no config: `gap_max`, `lead`, `tail` (e `speech_db` para o nível de voz, se o áudio for muito baixo ou ruidoso).
   - O áudio é montado de uma vez, amostra por amostra, alinhado ao quadro, com micro-fade de 4 ms em cada emenda: sem soluço, sem estalo e sem dessincronizar.
   - **Repetição/travada (estilos 1 e 2):** quando a pessoa trava e repete a palavra ou a frase, fica **só a última tentativa** (a mais firme) e o corte liga direto nela. Margem mínima de erro.
   - A transcrição (`scripts/transcribe.py`) é literal, mantém repetições; rodar `python3 -I scripts/dedupe.py transcricao.json` para listar as repetições e colocar cada uma em `remove`.
   - O transcritor às vezes ainda junta duas tentativas numa só: onde houver vão estranho entre palavras, retranscrever o trecho com `python3 -I scripts/trecho.py audio.wav INICIO FIM` antes de decidir o corte.
   - Depois de cortar, conferir o trecho no vídeo editado (retranscrever) para garantir que a frase sai uma vez só.
4. **Selo rosa** "comenta PALAVRA" quando a pessoa pede o comentário.
5. **Sobreposições no momento da fala que combina** (quando fala do app, das marcas, da comunidade).
   - Vídeo de tela do app → **janela no topo** (`"type": "pip"`), nunca tela cheia. Gravação de tela que muda rápido vira quadro parado da tela certa.
   - Janela: borda arredondada + sombra, no topo, do lado da cabeça (pode pegar no rosto), bem visível, dentro da área segura do TikTok (abaixo de "Seguindo | Para você", longe dos botões da direita). Padrão: `"size": [560, 600], "y": 220`. Pessoa muito perto da câmera: janela menor no canto (`"size": [420, 450], "x": 50, "y": 200`).
   - Se no vídeo bruto a pessoa já mostra o app no celular, deixar rodar sem cobrir.
   - Não colocar print de prova social de outra pessoa logo depois de alguém falar do próprio faturamento (parece que é dele).
   - Perfil só da própria pessoa do vídeo (perfil "Samuca Sem Dores" só em vídeo do Samuca).
6. Sinalizar ao Vitor promessas de ganho ou de saúde que estejam na fala (ex.: "300 reais em 10 dias") — podem dar restrição.
7. Vídeo que não é de venda (conversa solta, sem chamada) fica de fora e é avisado.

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

## Estilo de edição 3 (B-roll)

Para vídeos **sem fala** (a pessoa só aparece fazendo algo, posando etc.). Não precisa transcrever nem analisar o áudio.

- **Texto na tela do primeiro ao último quadro**, sem fade: variante nova a partir do banco `hooks.md` (não reutilizar os de referência; não mencionar "2 mil seguidores") (formato viral, 2–3 frases, terminando com chamada tipo "Entra no meu perfil"). **No topo, dentro da área segura do TikTok**: começa ~300px abaixo do topo (abaixo de "Seguindo | Para você"), margem esquerda 90px e direita 150px (longe da foto de perfil, curtir, comentar), branco com contorno preto, mesmo tamanho. Nem colado no topo, nem no meio da tela. Sem emoji (a fonte não desenha). "ttk" no lugar de TikTok quando aparecer.
- **Música embutida no arquivo, do primeiro ao último segundo**, já no volume cheio (pular silêncio/introdução da faixa). Os vídeos vão para uma pasta de postagem automática, então a música tem que estar no arquivo.
- **Música**: não só inglesa — priorizar música brasileira que combine com o contexto (sertanejo, sons virais do TikTok). Se o Vitor subir MP3s numa pasta `Músicas` no Drive, usar esses. Sem isso, usar faixa livre de direitos do Mixkit (`mixkit.co`, licença livre para redes sociais; hosts `mixkit.co` e `assets.mixkit.co` liberados no ambiente).
- Script: `python3 -I scripts/broll.py VIDEO MUSICA SAIDA "TEXTO" INICIO_MUSICA`.
- Exemplos de frases base do Vitor:
  - "Enquanto você tá aí só assistindo a vida dos outros, tem gente com menos de 100 seguidores fazendo venda todo dia no app rosa só de copiar e colar vídeos prontos com 1 clique e postar. Pra entender como, entra no meu perfil."
  - "Antes de ficar esperando o Shop pra começar de verdade no ttk, entra no meu perfil pra entender uma coisa: enquanto você tá aí parada achando que depende de 2000 seguidores pra vender, tem gente começando no app rosa com menos de 100 seguidores fazendo venda sem esperar liberar nada."

## Estilo de edição 4 (cortes de mentoria / podcast)

Para tirar **10 cortes virais de uma mentoria longa**. Regras completas, análise das referências e checklist em `cortes-mentoria.md`.
Resumo: fala completa (45–90s, sem cortar a pessoa no meio da ideia), legenda fora do corpo (`canvas: "faixa"`), abre na frase mais forte (cold open), uma ideia só, legenda CAIXA ALTA com 1 palavra-chave em amarelo, punch-in na frase de impacto, trilha de fundo baixa, final em loop ou chamada.

## Alternância nos lotes

Num lote, alternar na ordem dos arquivos do Drive: 1º estilo 1, 2º estilo 2, 3º estilo 1, 4º estilo 2...
Continuar a alternância de onde o lote anterior parou.

## Pessoas

- **Mat (Matheus)**: barbudo, olhos claros. Mentoria de 08/12/2026 (`1_3kWyps5E2jxVWKIch8qRmvKppivm0jE`): câmera + celular espelhado com análise de perfil de aluna (tela desfocada); miniatura `thumb_face: [1610,410,220]`. Ele mexe a câmera no meio da aula: o classificador marca como 'A' mas é ele (conferir quadro).
- **Samuca**: cara limpa, cabelo grande.
- **Claudio (Cláudio Vargas)**: cuida da estrutura do app; mentoria de 26/11/2026 (`1uM6C32uEl585oDfalwV-zVuq_mZB3ert`): câmera + celular espelhado com o app Gloow; miniatura `thumb_face: [1545,408,225]`. Lote 1 feito com os 10 estilos, um por corte.
- **Eliton (Prof Eliton)**: o próprio Eliton também dá mentoria ("Modelagem de conteúdo", 18/11/2026, `1O6jilpf8y96lxO7NL1igoZGJJIY-E1-0`). Meet: câmera cheia + celular espelhado; miniatura `thumb_face: [1555,408,230]`. Cortes no estilo Alfredo Soares / Kiwify cinema. Mentoria "Como usar a postagem 2.0 a seu favor" de 17/12/2026 (`12t2V4LFczzDYx5lwH29iptBB2fioz4xa`, 58 min, câmera de celular vertical `cam_box: [656,0,608,1080]`; tela de celular de 524 a 2807 s, com saldo do app por volta de 2000 s: usar `screen_mode: "blur"`). Alunos citados por nome no tira-dúvidas (Erika, Maria, Mário, Moisés): tirar o nome.
- **Thaís (Thais Souza)**: fundadora (Ecossistema Rosa). Mentoria "Mentoria com a Fundadora" de 15/12/2026 (`1SA6UTolQsbWqEO4ozI2OaNgMYPtqvoDZ`, 86 min, slides + câmera; a aluna Marcia aparece em câmera de ~3313 a ~3530 s: não usar). Dá a "Mentoria Mastermind". Mentoria gravada de 13/11/2026 na pasta `Vídeo mentoria` (id do arquivo `1ra0GIS4i824_loBIeIxGSF3YigE73dM_`, 1,46 GB). Cortes dela sobem soltos na raiz da pasta das mentorias (ver "Mentorias").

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
8. **Conferir quadros** (hook legível, janela com a tela certa e sem cobrir os olhos, legenda) antes de mandar ao Vitor.

## Mentorias (estilo 4)

- Pasta das mentorias: `1a7MhpnudoBzknesDUhDrQrUtO44QB9c2` → subpasta **`Vídeo mentoria`** (`1lk-ZJxMWpdbJotmvJy87rmFiIIB_dY_A`). Só usar o que está nessa subpasta; os cortes soltos (c1–c8 etc.) na raiz não entram.
- Samuel: mentoria de 16/11/2026 já cortada (10 cortes, lote 1).
- Thaís: mentoria Mastermind de 13/11/2026. Cortes da Thaís sobem **soltos na raiz da pasta das mentorias** (`1a7MhpnudoBzknesDUhDrQrUtO44QB9c2`, onde ficam os "cortes mentoria"), não numa subpasta (confirmado pelo Eliton em 18/11).

## Material de apoio no Drive (pasta do Vitor)

- `Provas Sociais/`: prints do Telegram ("primeira venda").
- `Sobreposições/`: ícones com o Gloow App circulado, perfil "Samuca Sem Dores", vídeo do perfil, gravação de tela do app.
- Gravação de tela do app (`copy_3AAD4AD4-...mov`, 94s) — bons quadros parados: 6,5s "Marcas Virais"; 9s página da Nulle (com "Vídeos Prontos"); 11s links de afiliação com comissão; 23s site da Nulle ("regular seu cortisol").

## Entrega no Google Drive

- Subir os vídeos editados com a ferramenta `create_file` do conector Google Drive (`contentMimeType` `video/mp4`, `disableConversionToGoogleType: true`).
  - **Atenção (18/11/2026):** neste conector a referência `sha256:<hash>:<caminho>` foi recusada ("File references can't be used here"); só aceita o base64 inteiro na chamada, o que não dá para vídeos de vários MB. Quando isso acontecer: avisar o Eliton que não subiu e mandar os vídeos pela conversa.
  - Com a referência `sha256:<hash>:<caminho>` funcionando, o limite é ~3,1 MB por arquivo (4,2 MB por chamada). Vídeo maior que isso não sobe: avisar o Eliton e perguntar se ele sobe à mão ou se quer uma versão comprimida (perde qualidade).
  - Compressão aprovada pelo Eliton (18/11/2026): x264 em 2 passes, `-preset slow`, áudio AAC 64k, bitrate de vídeo = `(2,85 MB × 8 / duração − 64k) × 0,97` → ~2,8–2,9 MB por vídeo. Teste: slide ~99,8% igual ao original; câmera de webcam em vídeo de 49 s ~97,5% (um pouco mais liso, legenda intacta).
- **REGRA GERAL (Eliton, 18/11/2026): nada no Drive sem confirmação.** Antes de subir qualquer arquivo ou criar/mexer em qualquer coisa no Drive, pedir a confirmação do Eliton na conversa e esperar o "pode". Sem confirmação, só o padrão: listar e baixar (ler). Isso vale para toda sessão, mesmo que a pasta de destino já seja conhecida.
- **Regra do Vitor: não mexer em nada no Drive** (não mover, renomear, apagar nem editar). Só **subir** os vídeos editados na pasta certa, e só depois da confirmação acima.
- Destino: pasta **"00 - ⏯️ POSTAGEM STAND BY (AGUARDANDO)"** (id `1Cx4WfPwmhR2UsuNGzEoPPcBaroDLofm4`, dentro da pasta raiz `1BEtIt9SzaappmPbInoOwEcDdHEVJ568n`), na subpasta da pessoa do vídeo:
  - Matheus (Mat): `14uHGLQTCvyS5E96B3aqG3u_zRXVVDabt`
  - Samuel (Samuca): `1fAuehTadroP1ovpUnmM9PaVB5a9fDvf8`
  - Claudio: `1Rv8F_dwkssWDNYMhzY2aL9DiYNGHHxh8`
  - Eliton: `1_vve7NIW_zznkj_r__lf6UgkVlZrU4v_`
  - Universo.glow: `1BhfIYAN-fU8NSddeFWwwYT7Z54_Oh75d`
- As outras pastas da raiz ("00 - Gravação Bruta", "00 - ▶️ POSTAGEM ON", "00 - Frases prontas", "Referências App rosa") não são tocadas.
