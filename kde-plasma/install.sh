#!/bin/bash
# Instala o tema AmoledBlue no KDE Plasma 6 (Debian com KDE).
# Copia o esquema de cores e o tema do Plasma para a pasta do usuário.
# Não precisa de sudo e não mexe em nada do sistema.
set -e
DIR="$(cd "$(dirname "$0")" && pwd)"

mkdir -p ~/.local/share/color-schemes
mkdir -p ~/.local/share/plasma/desktoptheme
mkdir -p ~/Pictures/wallpapers

cp "$DIR/AmoledBlue.colors" ~/.local/share/color-schemes/AmoledBlue.colors
rm -rf ~/.local/share/plasma/desktoptheme/AmoledBlue
cp -r "$DIR/desktoptheme/AmoledBlue" ~/.local/share/plasma/desktoptheme/AmoledBlue
cp "$DIR/space-wallpaper.jpg" ~/Pictures/wallpapers/space-wallpaper.jpg

echo "Arquivos instalados."
echo

# Aplica o esquema de cores na hora, se a ferramenta existir.
if command -v plasma-apply-colorscheme >/dev/null 2>&1; then
    plasma-apply-colorscheme AmoledBlue
    echo "Esquema de cores AmoledBlue aplicado."
else
    echo "plasma-apply-colorscheme não encontrado — aplique as cores em:"
    echo "  Configurações do Sistema > Aparência > Cores > AmoledBlue"
fi

if command -v plasma-apply-wallpaperimage >/dev/null 2>&1; then
    plasma-apply-wallpaperimage ~/Pictures/wallpapers/space-wallpaper.jpg
    echo "Papel de parede de espaço aplicado."
else
    echo "Para o papel de parede: clique direito na área de trabalho >"
    echo "  Configurar área de trabalho > Papel de parede >"
    echo "  ~/Pictures/wallpapers/space-wallpaper.jpg"
fi

echo
echo "Falta só o estilo do Plasma (painel e janelas de diálogo):"
echo "  Configurações do Sistema > Aparência > Estilo do Plasma > AmoledBlue"
echo "Depois é só fechar e reabrir as Configurações para tudo pegar."
echo "A decoração das janelas continua o Breeze — as cores dela (barra de"
echo "título preta, texto branco) já vêm do esquema AmoledBlue."
