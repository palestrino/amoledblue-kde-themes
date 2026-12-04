#!/bin/bash
# Instala o esquema de cores AmoledBlue e o perfil AmoledBlue no Konsole.
# Copia os arquivos para a pasta do usuário, sem sudo.
set -e
DIR="$(cd "$(dirname "$0")" && pwd)"

mkdir -p ~/.local/share/konsole
cp "$DIR/AmoledBlue.colorscheme" ~/.local/share/konsole/AmoledBlue.colorscheme
cp "$DIR/AmoledBlue.profile" ~/.local/share/konsole/AmoledBlue.profile
echo "Esquema e perfil copiados para ~/.local/share/konsole/"

# Deixa o perfil AmoledBlue como o padrão das próximas janelas do Konsole
if command -v kwriteconfig6 >/dev/null 2>&1; then
    kwriteconfig6 --file konsolerc --group "Desktop Entry" --key DefaultProfile AmoledBlue.profile
    echo "Perfil AmoledBlue marcado como padrão — abra um novo Konsole para ver."
else
    echo "Para usar, no Konsole: Configurações > Editar o perfil atual > Aparência >"
    echo "Esquema de cores > AmoledBlue — ou escolha o perfil AmoledBlue no menu."
fi
