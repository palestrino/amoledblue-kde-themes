# AmoledBlue — temas para KDE Plasma

A família de temas AmoledBlue para o KDE Plasma 6: preto puro `#000000`,
letras brancas `#ffffff` e acento azul `#0a84ff` (o mesmo do AmoledMac).
Os mesmos tons do tema AmoledBlue do Telegram, levados para o desktop.

## Os temas

| Pasta | O quê |
|---|---|
| `kde-plasma/` | Esquema de cores + estilo do Plasma + papel de parede de espaço (nebulosa NGC 1333) |
| `aurorae/` | Decoração de janela Aurorae: barra de título preta, título centralizado, botões semáforo à direita |
| `cursors/` | Cursores originais do Windows 7 Aero, convertidos para Xcursor |
| `konsole/` | Esquema de cores + perfil para o Konsole |
| `gtk/` | Tema GTK para aplicativos GTK no Plasma (GTK 3, GTK 4 e GTK 2) |

Cada pasta tem seu próprio `install.sh` (sem sudo), seu `README.md` com os
detalhes e uma prévia em `preview.png`.

## Como instalar

```bash
git clone https://github.com/palestrino/amoledblue-kde-themes.git
cd amoledblue-kde-themes/kde-plasma && ./install.sh
```

Para instalar outro tema, entre na pasta dele e rode o `install.sh` de lá.
Dá para instalar só um tema ou todos — eles são independentes.

## Paleta

- fundo `#000000`, painel `#111111`, superfícies `#141414` / `#1a1a1a` / `#1f1f1f`, borda `#262626`
- texto `#ffffff`, cinza `#999999`, esmaecido `#555555`
- acento `#0a84ff`, acento claro `#5eb2ff`, bolha de saída `#0b5cab`
- verde `#30d158`, vermelho `#ff453a`, laranja `#ff9f0a`

## Licença e créditos

- As partes originais deste repositório estão sob a GPLv3 (ver `LICENSE`).
- `kde-plasma/`: esquema recolorido do Breeze Dark (KDE) e SVGs da base
  Breeze Dark Opaque (GPLv3). Papel de parede: nebulosa NGC 1333,
  Hubble/NASA (domínio público).
- `aurorae/`: moldura baseada no tema Circle Clean, de Adrium (CC BY).
- `cursors/`: os arquivos `.cur`/`.ani` e os cursores compilados são a
  arte original do tema Aero do Windows 7 (Microsoft), incluídos aqui
  como estavam no Windows 7. O conversor `build_cursors.py` é código
  original (GPLv3).
- `konsole/`: esquema original (GPLv3).
- `gtk/`: tema original (GPLv3); seletores conferidos contra o Adwaita
  do GTK 3.24 (GNOME, LGPL).
