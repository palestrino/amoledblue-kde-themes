#!/bin/bash
# Instala o tema de cursores Windows 7 Aero no KDE Plasma 6.
# Copia o tema para as pastas do usuário e aplica ele.
# Não precisa de sudo e não mexe em nada do sistema.
#
# Por que duas pastas: o plasma-apply-cursortheme e as Configurações do
# Sistema só procuram temas de cursor em ~/.icons (caminho antigo) e nas
# pastas do sistema — ~/.local/share/icons, o caminho XDG, NÃO é varrido
# por eles. Já o libXcursor (que desenha o cursor de fato) aceita os dois.
# Instalar nos dois garante que o tema aparece na lista e funciona.
set -e
DIR="$(cd "$(dirname "$0")" && pwd)"

mkdir -p ~/.icons ~/.local/share/icons
rm -rf ~/.icons/Windows-7-Aero ~/.local/share/icons/Windows-7-Aero
cp -r "$DIR/Windows-7-Aero" ~/.icons/Windows-7-Aero
cp -r "$DIR/Windows-7-Aero" ~/.local/share/icons/Windows-7-Aero
echo "Tema copiado para ~/.icons/Windows-7-Aero e ~/.local/share/icons/Windows-7-Aero"

if command -v plasma-apply-cursortheme >/dev/null 2>&1; then
    plasma-apply-cursortheme Windows-7-Aero
    echo "Tema de cursor aplicado."
elif command -v kwriteconfig6 >/dev/null 2>&1; then
    kwriteconfig6 --file kdeglobals --group Icons --key Theme Windows-7-Aero
    echo "Tema marcado no kdeglobals. Saia e entre de novo na sessão (ou reinicie) para aplicar."
else
    echo "Ative à mão em:"
    echo "  Configurações do Sistema > Aparência > Cursores > Windows 7 Aero"
fi
