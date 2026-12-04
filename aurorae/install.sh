#!/bin/bash
# Instala a decoração de janela AmoledBlue (Aurorae) no KDE Plasma 6.
# Copia o tema para a pasta do usuário e ativa ele no KWin.
# Não precisa de sudo e não mexe em nada do sistema.
set -e
DIR="$(cd "$(dirname "$0")" && pwd)"

mkdir -p ~/.local/share/aurorae/themes
rm -rf ~/.local/share/aurorae/themes/AmoledBlue
cp -r "$DIR/AmoledBlue" ~/.local/share/aurorae/themes/AmoledBlue
echo "Tema copiado para ~/.local/share/aurorae/themes/AmoledBlue"

if command -v kwriteconfig6 >/dev/null 2>&1; then
    kwriteconfig6 --file kwinrc --group org.kde.kdecoration2 --key library org.kde.kwin.aurorae
    kwriteconfig6 --file kwinrc --group org.kde.kdecoration2 --key theme __aurorae__svg__AmoledBlue
    kwriteconfig6 --file kwinrc --group org.kde.kdecoration2 --key ButtonsOnLeft ""
    kwriteconfig6 --file kwinrc --group org.kde.kdecoration2 --key ButtonsOnRight IAX
    echo "Decoração AmoledBlue ativada (botões à direita: minimizar, maximizar, fechar)."
    if command -v qdbus6 >/dev/null 2>&1; then
        qdbus6 org.kde.KWin /KWin org.kde.KWin.reloadConfig 2>/dev/null || true
        echo "KWin recarregado — abra uma janela para ver."
    else
        echo "Para aplicar agora, rode:"
        echo "  qdbus6 org.kde.KWin /KWin org.kde.KWin.reloadConfig"
        echo "ou saia e entre de novo na sessão."
    fi
else
    echo "kwriteconfig6 não encontrado — ative à mão:"
    echo "  Configurações do Sistema > Aparência > Decorações de Janela > AmoledBlue"
    echo "  e em 'Configurar botões da barra de título' coloque à direita,"
    echo "  nesta ordem: minimizar, maximizar, fechar."
fi
