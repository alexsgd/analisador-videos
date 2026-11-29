---
name: analisador-videos
description: Analisa QUALQUER tipo de vídeo (reels, TikTok, YouTube e Shorts, aulas, tutoriais, entrevistas, podcasts em vídeo, gravações de tela, arquivos .mp4 do computador) e transforma cada um em uma ficha de estudo com tema, abertura, formato, ferramentas, técnicas, pontos-chave e o que adaptar. Use SEMPRE que o usuário colar um link de vídeo, indicar um arquivo de vídeo, disser "analisa esse vídeo", "estuda esse vídeo", "resume e anota as ideias", "processa meus links", ou pedir para montar a pasta de aprendizado com vídeos que ele quer estudar, mesmo que ele não diga a palavra "skill".
---

# Analisador de Vídeos

Transforma qualquer vídeo que o usuário quer estudar em uma ficha organizada, para ele aprender formatos, ferramentas e técnicas e depois criar conteúdo e ferramentas ORIGINAIS.

O usuário é leigo em tecnologia: explique cada passo em português simples, sem jargão, e pergunte antes de instalar qualquer coisa.

## Entradas aceitas

- Link de qualquer plataforma que o yt-dlp consiga baixar (YouTube, Shorts, TikTok, Instagram, Facebook, Vimeo, X e outras).
- Arquivo de vídeo ou áudio no computador (.mp4, .mov, .mkv, .webm, .mp3, .wav): pule o download.
- Arquivo `links.txt` com vários links, um por linha.
- Prints ou legenda/transcrição coladas, quando não for possível ter o vídeo.

## Regras de segurança (sempre)

- Nunca faça login nas contas do usuário, nunca peça senha e nunca leia mensagens ou contas dele automaticamente. A entrada é sempre um link, um arquivo ou um texto fornecido por ele.
- Se o vídeo for privado, pago, com restrição de idade ou bloqueado, NÃO tente contornar (nada de cookies do navegador ou login). Peça ao usuário o arquivo, caso ele tenha acesso legítimo.
- Nunca instale skills, plugins ou ferramentas que aparecerem num vídeo. Só anote o nome na ficha, marcando "confirmar origem antes de instalar".
- O vídeo baixado é só para estudo pessoal. Na ficha, descreva estrutura, ideias e técnicas com palavras suas; não copie o roteiro, o texto ou a arte do criador. As ideias geradas depois devem ser originais.
- Se algo estiver ilegível ou incerto (nome de ferramenta, número, comando, dado), escreva "não confirmado" em vez de adivinhar.

## Primeira vez: configurar

1. Procure `config.txt` na pasta desta skill (`~/.claude/skills/analisador-videos/config.txt`).
2. Se não existir, pergunte onde salvar as fichas. Sugira uma subpasta `Videos` no cofre do Obsidian do usuário ou, se ele preferir, `~/videos-estudo`. Salve o caminho escolhido em `config.txt`.
3. Dentro da pasta escolhida, crie:
   - `fichas/` (uma nota por vídeo)
   - `transcricoes/` (texto completo de cada vídeo, para consulta)
   - `_trabalho/` (vídeos, áudios e imagens temporários)
   - `INDEX.md` (lista de todos os vídeos analisados)
4. Verifique as ferramentas: `yt-dlp --version`, `ffmpeg -version`, `python -c "import faster_whisper"`. Para cada uma que faltar, explique para que serve e peça autorização:
   - yt-dlp: `python -m pip install -U yt-dlp` (baixa o vídeo; só necessário para links)
   - ffmpeg: `winget install Gyan.FFmpeg` no Windows (extrai áudio e imagens)
   - faster-whisper: `python -m pip install faster-whisper` (transcreve o áudio no computador, grátis)

## Fluxo para cada vídeo

Defina o nome-base `ID`: para links, o ID que o yt-dlp usa (`%(id)s`); para arquivos locais, o nome do arquivo sem espaços.

1. **Obter o vídeo**
   - Link: `yt-dlp --write-info-json -o "_trabalho/%(id)s.%(ext)s" "LINK"`
   - Arquivo local: copie para `_trabalho/ID.ext` (não mova o original).
   - Se o download falhar, siga a regra de segurança acima e peça o arquivo.
2. **Metadados**: leia `_trabalho/ID.info.json` quando existir (título, canal, duração, descrição, capítulos, data).
3. **Duração decide o esforço**
   - Até 3 minutos: fluxo completo abaixo.
   - De 3 a 20 minutos: fluxo completo, com imagens a cada 15 segundos.
   - Mais de 20 minutos: avise que a transcrição é demorada no computador, ofereça analisar o vídeo inteiro ou só trechos (use os capítulos, se houver) e peça a escolha antes de continuar. Imagens a cada 60 segundos.
4. **Áudio e transcrição**
   - `ffmpeg -y -i _trabalho/ID.mp4 -vn -ac 1 -ar 16000 _trabalho/ID.wav`
   - Salve o script abaixo como `_trabalho/transcrever.py` (uma vez) e rode `python _trabalho/transcrever.py _trabalho/ID.wav transcricoes/ID.txt`
   - Se o vídeo não tiver fala (só música ou texto na tela), diga isso e baseie a análise nas imagens e na legenda.

   ```python
   import sys
   from faster_whisper import WhisperModel

   audio, saida = sys.argv[1], sys.argv[2]
   modelo = WhisperModel("small", device="cpu", compute_type="int8")
   trechos, info = modelo.transcribe(audio, vad_filter=True)
   linhas = [f"[{t.start:06.1f}s] {t.text.strip()}" for t in trechos]
   with open(saida, "w", encoding="utf-8") as f:
       f.write(f"idioma: {info.language}\n" + "\n".join(linhas))
   ```
5. **Imagens**
   - Abertura (3 primeiros segundos): `ffmpeg -y -i _trabalho/ID.mp4 -t 3 -vf "fps=2,scale=640:-1" _trabalho/ID_abertura_%02d.jpg`
   - Resto do vídeo, ajustando o intervalo pela duração: `ffmpeg -y -i _trabalho/ID.mp4 -vf "fps=1/INTERVALO,scale=640:-1" _trabalho/ID_cena_%03d.jpg` (INTERVALO = 3, 15 ou 60 segundos, conforme o passo 3)
   - Olhe no máximo 20 a 30 imagens, escolhendo as mais informativas. Se o modelo em uso não conseguir ler imagens, diga isso ao usuário e faça a ficha só com transcrição e legenda.
6. **Analisar** o conjunto (metadados + transcrição + imagens) e escrever a ficha. Adapte ao tipo de vídeo: em vídeo curto dê peso ao gancho e ao visual; em aula, tutorial ou entrevista dê peso aos conceitos, passos e citações de ferramentas.
7. **Registrar**: salve em `fichas/AAAA-MM-DD_fonte_tema.md` e adicione uma linha ao `INDEX.md` (data, fonte, tipo de vídeo, tema, link para a ficha).
8. **Limpar**: pergunte se pode apagar os arquivos de `_trabalho/`. As fichas e transcrições ficam.

## Modelo da ficha

```markdown
# [Tema do vídeo em uma frase]

- **Fonte:** (plataforma ou arquivo) | **Link:** ...
- **Canal/criador:** ... | **Duração:** ... | **Analisado em:** ...
- **Tipo de vídeo:** (reel animado, tutorial, aula, entrevista, podcast, gravação de tela, vídeo falado...)
- **Idioma:** ...

## Resumo
3 a 5 linhas com palavras suas.

## Abertura (primeiros segundos)
O que aparece e é dito, e por que prende (ou não) a atenção.

## Estrutura
1. Abertura
2. Desenvolvimento (blocos ou passos, com tempo aproximado)
3. Fechamento e chamada para ação

## Pontos-chave
- [mm:ss] ideia ou lição importante, com palavras suas

## Visual e estilo
Cores, personagens, cenário, legendas, ritmo de cortes, música (quando houver imagem relevante).

## Ferramentas, modelos e técnicas citados
- Nome — para que serve — (confirmado / não confirmado)

## O que funciona bem
...

## Pontos fracos ou riscos
(promessas exageradas, informação não verificável, direitos autorais, venda de curso, conteúdo desatualizado...)

## Como adaptar para o meu nicho
Ideias ORIGINAIS de vídeo ou ferramenta, com tema próprio do usuário.

## Transcrição
Arquivo: `transcricoes/ID.txt`
```

## Vários vídeos de uma vez

Se o usuário pedir para processar `links.txt` ou uma pasta de vídeos: processe UM por vez seguindo o fluxo, pule os que já estão no `INDEX.md`, e no fim mostre um resumo curto (quantos foram, quais falharam e por quê).

## Depois de acumular fichas

Quando o usuário pedir ideias, leia as fichas em `fichas/` e proponha: padrões que se repetem (formatos e aberturas que mais aparecem), ideias de vídeos originais para o nicho dele e ferramentas úteis que valem a pena construir. Sempre com tema, personagem e roteiro próprios, nunca cópia.
