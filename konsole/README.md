# AmoledBlue — Esquema de cores para o Konsole

O esquema de cores AmoledBlue para o Konsole, nas mesmas cores do tema
AmoledBlue do KDE, do Telegram e da decoração de janela: **fundo preto
puro `#000000`**, letras brancas `#ffffff` e acento azul `#0a84ff`.

## O que vem no pacote

- **`AmoledBlue.colorscheme`** — o esquema de cores (`~/.local/share/konsole/`):
  fundo 0,0,0, texto branco, e as 16 cores ANSI derivadas da paleta
  AmoledBlue (vermelho `#ff453a`, verde `#30d158`, laranja `#ff9f0a`,
  azul `#0a84ff`, roxo `#bf5af2`, ciano `#64d2ff`, com as versões
  brilhantes e esmaecidas). O preto ANSI é cinza `#555555` para o texto
  preto continuar legível no fundo preto.
- **`AmoledBlue.profile`** — perfil do Konsole que já usa o esquema.
- **`install.sh`** — instala e marca o perfil como padrão, sem sudo.
- **`preview.png`** — prévia de como fica.

## Como instalar

```bash
./install.sh
```

O script copia os dois arquivos e marca o AmoledBlue como perfil padrão
nas próximas janelas do Konsole. Para aplicar numa janela já aberta:
**Configurações > Editar o perfil atual > Aparência > Esquema de cores >
AmoledBlue** — ou troque o perfil no menu do Konsole.

## Observações

- O formato do `.colorscheme` foi conferido contra o `Breeze.colorscheme`
  oficial do Konsole (mesmas seções, cores em `R,G,B`, variantes
  `Intense` e `Faint` incluídas).
- O tema foi montado e conferido estruturalmente aqui (arquivo válido,
  todas as seções presentes, `install.sh` testado com comandos falsos),
  mas não foi aplicado num Konsole de verdade — se alguma cor ficar
  estranha, me diz que eu ajusto.
