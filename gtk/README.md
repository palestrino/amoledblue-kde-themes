# AmoledBlue — tema GTK para o KDE Plasma

Tema AMOLED para aplicativos GTK no KDE Plasma, parte do repositório
[amoledblue-kde-themes](https://github.com/palestrino/amoledblue-kde-themes):
fundo preto puro `#000000`, todas as letras brancas `#ffffff` e acento
azul `#0a84ff` — a mesma paleta dos outros temas AmoledBlue. Versão 1.0,
de 05/12/2026.

## Arquivos

| Pasta / arquivo | O quê |
|---|---|
| `AmoledBlue/` | O tema: `index.theme` + `gtk-3.0/`, `gtk-4.0/` e `gtk-2.0/` |
| `install.sh` | Instala o tema e aponta o GTK 3 e o GTK 4 para ele |
| `preview.png` | Prévia: print real do tema aplicado no `gtk3-widget-factory` |

## Como instalar

```bash
./install.sh
```

Ele copia o tema para `~/.local/share/themes/AmoledBlue` e escreve
`gtk-theme-name=AmoledBlue` em `~/.config/gtk-3.0/settings.ini` e
`~/.config/gtk-4.0/settings.ini` (com `prefer-dark-theme=true`), além
de ajustar o `gsettings` quando disponível. Depois feche e reabra os
aplicativos GTK.

Também dá para escolher o tema em **Configurações do Sistema >
Aparência > Estilo de aplicativo > Estilo de aplicativo GNOME/GTK**.

## Paleta

- fundo `#000000`, painel `#111111`, superfícies `#141414` / `#1a1a1a` / `#1f1f1f`, borda `#262626`
- texto `#ffffff`, cinza `#999999`, esmaecido `#555555`
- acento `#0a84ff`, acento claro `#5eb2ff`, azul escuro `#084a8a`
- verde `#30d158`, vermelho `#ff453a`, laranja `#ff9f0a`

## Observações

- O GTK 3 usa `AmoledBlue/gtk-3.0/gtk.css` (seletores conferidos contra o
  Adwaita do GTK 3.24) e foi **testado de verdade** com o
  `gtk3-widget-factory`: zero erros de parse e todos os widgets
  renderizados (botões, abas, entradas, checkboxes, sliders, barras de
  progresso, treeview e o interruptor ligado em azul).
- O GTK 4 usa `gtk-4.0/gtk.css` (nós do GTK 4: `listview`, `gridview`,
  `dropdown` — sem `treeview`/`menu`/`menubar`).
- O GTK 2 (`gtk-2.0/gtkrc`) cobre aplicativos antigos como o GIMP 2.
- **Apps GTK 4 com libadwaita ignoram o tema do sistema** e usam o
  próprio estilo — eles só seguem o modo escuro. Isso é limitação do
  libadwaita, não do tema.
- O tema é escuro por inteiro: `gtk-dark.css` importa o `gtk.css`.

## Licença e créditos

- Este tema está sob a GPLv3 (ver `LICENSE` na raiz do repositório).
- Seletores e estrutura conferidos contra o tema Adwaita do GTK 3.24
  (GNOME, LGPL).
