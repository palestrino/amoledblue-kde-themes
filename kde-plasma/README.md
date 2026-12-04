# AmoledBlue para KDE Plasma 6

Tema AMOLED nas mesmas cores do AmoledBlue do Telegram: **preto puro `#000000`**,
letras brancas `#ffffff`, acento azul `#0a84ff` (o mesmo do AmoledMac) e
seleção em azul `#0a84ff`.

## O que vem no pacote

- **`AmoledBlue.colors`** — esquema de cores do KDE (janelas, botões, listas,
  seleção, tooltips, barra de título). Base: Breeze Dark, recolorido.
- **`desktoptheme/AmoledBlue/`** — estilo do Plasma: painel, fundo dos
  widgets, fundo das janelas de diálogo e tooltips, todos em preto puro com
  borda cinza `#262626`. O resto dos elementos (ícones, menus) continua
  herdando do Breeze, então nada fica faltando.
- **`space-wallpaper.jpg`** — a nebulosa NGC 1333 (Hubble/NASA), a mesma do
  tema do Telegram, para usar como papel de parede da área de trabalho.
- **`install.sh`** — instala tudo na pasta do usuário, sem sudo.

## Como instalar

```bash
./install.sh
```

O script copia os arquivos, aplica o esquema de cores e o papel de parede
na hora (se as ferramentas do Plasma estiverem disponíveis) e mostra o
passo que falta: escolher o estilo do Plasma em
**Configurações do Sistema > Aparência > Estilo do Plasma > AmoledBlue**.

Também dá para instalar à mão:

```bash
cp AmoledBlue.colors ~/.local/share/color-schemes/
cp -r desktoptheme/AmoledBlue ~/.local/share/plasma/desktoptheme/
cp space-wallpaper.jpg ~/Pictures/wallpapers/
```

Depois escolha em Configurações do Sistema: **Aparência > Cores >
AmoledBlue** e **Aparência > Estilo do Plasma > AmoledBlue**.

## Observações

- A decoração das janelas (barra de título e botões) continua a do Breeze:
  ela já segue as cores do esquema, então fica preta com texto branco sem
  precisar instalar mais nada.
- O tema foi montado e conferido estruturalmente (esquema de cores, SVGs e
  metadados validados), mas não foi aplicado num Plasma de verdade aqui —
  se algum elemento ficar com cor estranha, me avisa qual que eu ajusto.
- Base: Breeze Dark (KDE) e o tema Breeze Dark Opaque (GPLv3) para os SVGs.
