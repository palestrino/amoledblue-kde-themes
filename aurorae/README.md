# AmoledBlue — Decoração de Janela (Aurorae) para KDE Plasma 6

Decoração de janela no estilo do print: **barra de título preta pura
`#000000`** com cantos arredondados, título branco centralizado e os três
botões semáforo à direita — amarelo (minimizar), verde (maximizar) e
vermelho (fechar). Para casar com o tema AmoledBlue do KDE e do Telegram.

## O que vem no pacote

- **`AmoledBlue/`** — o tema Aurorae (`~/.local/share/aurorae/themes/`):
  - `decoration.svg` — a moldura da janela (ativa e inativa), em preto puro,
    com cantos superiores arredondados. Base: o tema Circle Clean
    (Adrium, CC BY), recolorido.
  - `close.svg`, `minimize.svg`, `maximize.svg`, `restore.svg` — os botões
    semáforo, nas cores do macOS como no print (`#ff5f57`, `#febc2e`,
    `#28c840`), com símbolo só ao passar o mouse, como no macOS. Janela
    inativa mostra os botões em cinza claro.
  - `AmoledBluerc` — título centralizado, texto branco, botões à direita
    (`IAX`: minimizar, maximizar, fechar).
  - `metadata.desktop` — identificação do tema.
- **`install.sh`** — instala e ativa tudo, sem sudo.
- **`preview.png`** — prévia de como fica.

## Como instalar

```bash
./install.sh
```

O script copia o tema, marca ele como decoração ativa no `kwinrc`
(`library=org.kde.kwin.aurorae`, `theme=__aurorae__svg__AmoledBlue`),
coloca os botões à direita e recarrega o KWin. Também dá para ativar à
mão em **Configurações do Sistema > Aparência > Decorações de Janela >
AmoledBlue**, e arrumar os botões em "Configurar botões da barra de
título".

## Observações

- A moldura usa as cores do esquema ativo (`HeaderBackground`/`Background`
  do AmoledBlue, que são `#000000`), mas o padrão embutido já é preto puro,
  então fica certo mesmo com outro esquema de cores.
- Os botões semáforo têm cor fixa (a do print), não seguem o esquema de
  cores — é o que faz eles parecerem com os do print.
- O tema foi montado e conferido estruturalmente (SVGs válidos, grupos de
  moldura e estados dos botões conferidos, `install.sh` testado com
  comandos falsos), mas não foi aplicado num Plasma de verdade aqui — se
  alguma coisa ficar fora do lugar, me diz que eu ajusto.
- Base: Circle Clean de Adrium (CC BY) para os SVGs.
