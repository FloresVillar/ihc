#!/bin/bash
# Uso: ./usar_tema.sh material-design|healthcare  (luego reiniciar streamlit)
set -e
cd "$(dirname "$0")"
[ -f "temas/$1.toml" ] || { echo "Temas: $(ls temas | sed 's/.toml//' | tr '\n' ' ')"; exit 1; }
mkdir -p .streamlit && cp "temas/$1.toml" .streamlit/config.toml && echo "Tema activo: $1"
