#!/usr/bin/env bash
# Instala o tema AmoledBlue para aplicativos GTK no KDE Plasma.
# Uso: ./install.sh
# Copia o tema para ~/.local/share/themes/AmoledBlue e aponta o GTK 3 e o
# GTK 4 para ele. Depois, reinicie os aplicativos GTK.
set -euo pipefail

DIR="$(cd "$(dirname "$0")" && pwd)"
THEMES_DIR="${XDG_DATA_HOME:-$HOME/.local/share}/themes"
DEST="$THEMES_DIR/AmoledBlue"

mkdir -p "$THEMES_DIR"
rm -rf "$DEST"
cp -r "$DIR/AmoledBlue" "$DEST"
chmod -R a+rX "$DEST"

write_settings() {
  local file="$1"
  mkdir -p "$(dirname "$file")"
  if [ -f "$file" ] && grep -q "^\[Settings\]" "$file"; then
    # atualiza a chave se já existir, senão adiciona no fim da seção
    if grep -q "^gtk-theme-name" "$file"; then
      sed -i 's|^gtk-theme-name.*|gtk-theme-name=AmoledBlue|' "$file"
    else
      sed -i '/^\[Settings\]/a gtk-theme-name=AmoledBlue' "$file"
    fi
    if grep -q "^gtk-application-prefer-dark-theme" "$file"; then
      sed -i 's|^gtk-application-prefer-dark-theme.*|gtk-application-prefer-dark-theme=true|' "$file"
    else
      sed -i '/^\[Settings\]/a gtk-application-prefer-dark-theme=true' "$file"
    fi
  else
    printf '[Settings]\ngtk-theme-name=AmoledBlue\ngtk-application-prefer-dark-theme=true\n' > "$file"
  fi
}

write_settings "$HOME/.config/gtk-3.0/settings.ini"
write_settings "$HOME/.config/gtk-4.0/settings.ini"

if command -v gsettings >/dev/null 2>&1; then
  gsettings set org.gnome.desktop.interface gtk-theme 'AmoledBlue' 2>/dev/null || true
  gsettings set org.gnome.desktop.interface color-scheme 'prefer-dark' 2>/dev/null || true
fi

echo "Tema instalado em $DEST"
echo "GTK 3 e GTK 4 apontando para AmoledBlue (modo escuro)."
echo
echo "Para aplicar: feche e reabra os aplicativos GTK."
echo "Também dá para escolher em Configurações do Sistema > Aparência >"
echo "Estilo de aplicativo > Estilo de aplicativo GNOME/GTK."
echo
echo "Observação: aplicativos GTK 4 com libadwaita (como o GNOME Text"
echo "Editor) ignoram o tema e usam o próprio estilo — eles seguem o"
echo "modo escuro do sistema."
