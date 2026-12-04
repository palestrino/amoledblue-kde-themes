# Windows 7 Aero — Tema de Cursores para KDE Plasma 6

Os cursores originais do Windows 7 (tema Aero), convertidos para o formato
Xcursor que o KDE usa. Seta branca com sombra, mão de link, círculo girando
de ocupado, seta com o círculo de "trabalhando em segundo plano" — tudo
como no Windows 7.

## O que vem no pacote

- **`Windows-7-Aero/`** — o tema (instalado em `~/.icons/` **e**
  `~/.local/share/icons/` — o Plasma só lista temas de cursor do
  `~/.icons`, o caminho XDG sozinho não aparece na lista):
  - `cursors/` — 16 cursores em Xcursor, cada um em 32 px e 48 px (o 48 px
    serve para telas HiDPI), com os hotspots originais do Windows:
    - `left_ptr` (seta), `pointer` (mão), `help` (seta com ?), `move`,
      `size_ver`, `size_hor`, `size_fdiag`, `size_bdiag` (redimensionar),
      `not-allowed` (proibido), `up_arrow`, `pencil`, `text` (I-beam),
      `crosshair` (mira), `vertical-text`
    - `watch` (círculo girando, 18 quadros, 50 ms) e `left_ptr_watch`
      (seta + círculo girando, 18 quadros, 33 ms) — animações com os
      tempos originais dos `.ani` do Windows 7
    - apelidos (`arrow`, `default`, `hand2`, `wait`, `xterm`, `progress`,
      `dnd-move` etc.) apontando para os principais (no repositório, como
      arquivos com o mesmo conteúdo; no zip, como links simbólicos)
  - `index.theme` — nome "Windows 7 Aero", com `Inherits=Adwaita` para os
    cursores que o Windows 7 não tem (ex.: agarrar) caírem para o Adwaita
    em vez de sumir.
- **`install.sh`** — instala e aplica tudo, sem sudo.
- **`preview.png`** — prévia dos cursores.
- **`build_cursors.py`** + **`win/`** — o conversor (Python puro + PIL +
  `xcursorgen`) e os arquivos `.cur`/`.ani` originais, para reconstruir o
  tema se quiser.

## Como instalar

```bash
./install.sh
```

O script copia o tema e aplica com `plasma-apply-cursortheme`. Se o
comando não existir, ative à mão em **Configurações do Sistema >
Aparência > Cursores > Windows 7 Aero** (pode precisar sair e entrar de
novo na sessão).

## Observações

- Os arquivos `.cur`/`.ani` são os originais do Windows 7 (arte da
  Microsoft), baixados da coleção
  [bartekl1/windows-ui-assets](https://github.com/bartekl1/windows-ui-assets).
  Uso pessoal; não é uma recriação.
- O I-beam de texto e a mira eram pretos puros no Windows 7, porque lá
  eles são desenhados com XOR (invertendo contra qualquer fundo) — coisa
  que o Xcursor não faz. Para não ficarem invisíveis no fundo preto do
  tema AmoledBlue, eles ganharam um contorno branco de 1 px. Todo o resto
  é pixel a pixel o original.
- O tema foi montado e conferido aqui (arquivos Xcursor lidos de volta:
  tamanhos 32/48, hotspots e atrasos da animação conferidos contra os
  originais), mas não foi aplicado num Plasma de verdade — se algum cursor
  não aparecer ou ficar com o tamanho errado, me diz que eu ajusto.
