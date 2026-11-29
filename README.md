# analisador-videos

Skill para o Claude Code que analisa **qualquer vídeo** (reels, TikTok, YouTube, aulas, tutoriais, entrevistas ou arquivos do seu computador) e transforma cada um em uma **ficha de estudo**: tema, abertura, formato, ferramentas, técnicas, pontos-chave e ideias de como adaptar para o seu nicho.

## O que ela faz

1. Baixa o vídeo (ou usa um arquivo seu).
2. Transcreve o áudio no seu computador, de graça.
3. Extrai imagens do vídeo e lê a legenda.
4. Escreve uma ficha organizada e atualiza um índice com todos os vídeos analisados.
5. Depois de acumular fichas, propõe padrões e ideias **originais** de vídeos e ferramentas.

## Requisitos

- Claude Code (ou compatível, como o Free Claude Code)
- Python 3
- yt-dlp, ffmpeg e faster-whisper (a skill pergunta antes de instalar cada um)

## Instalação

No Claude Code, escreva:

```
Instala esta skill para mim, clonando em ~/.claude/skills/analisador-videos: https://github.com/alexsgd/analisador-videos
```

Ou, pelo terminal:

```
git clone https://github.com/alexsgd/analisador-videos ~/.claude/skills/analisador-videos
```

## Como usar

- `Analisa este vídeo: [link]`
- `Analisa o arquivo C:\Users\...\video.mp4`
- `Processa meus links` (lê um arquivo `links.txt` com um link por linha)

Na primeira vez, ela pergunta onde salvar as fichas (por exemplo, dentro do seu cofre do Obsidian).

## Estrutura do repositório

```
SKILL.md                    instruções da skill
scripts/transcrever.py      transcrição de áudio
exemplos/ficha-exemplo.md   exemplo (fictício) de ficha
```

## Limites e cuidados

- Ela **não entra em contas**, não pede senhas e não contorna vídeos privados, pagos ou bloqueados.
- Ela **não instala** nada que apareça nos vídeos; só anota o nome para você conferir a origem.
- O vídeo baixado é só para **estudo pessoal**. A ficha descreve ideias e técnicas com palavras próprias; o objetivo é criar conteúdo **original**, nunca copiar o de outras pessoas.
- Informações incertas aparecem marcadas como "não confirmado".

## Licença

MIT. Veja o arquivo `LICENSE`.
