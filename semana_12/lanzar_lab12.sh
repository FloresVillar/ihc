#!/bin/bash
# Lanza la app del Lab12 y abre una ventana de Chromium (WSLg). Cierra todo con Ctrl+C.
set -e
cd /home/esau/ihc
source semana_10/HCI-Lab-10/.venv/bin/activate
export GROQ_API_KEY=$(grep -oE 'gsk_[A-Za-z0-9]+' semana_10/HCI-Lab-10/LAB10/.streamlit/secrets.toml | head -1)
export SSL_CERT_FILE=/etc/ssl/certs/ca-certificates.crt
# pyttsx3 falla en WSL sin eSpeak: sustituto vacio solo para este proceso (no toca los scripts)
STUB=$(mktemp -d)
printf 'class _E:\n    def getProperty(self, n): return []\n    def __getattr__(self, n): return lambda *a, **k: None\ndef init(*a, **k): return _E()\n' > "$STUB/pyttsx3.py"
cd semana_12/CC451_Lab12_Esau_Flores/Scripts
PYTHONPATH=$STUB streamlit run app_streamlit.py --server.port 8600 --server.headless true >/dev/null 2>&1 &
APP=$!
trap 'kill $APP' EXIT
sleep 6
/usr/bin/python3 -c '
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(headless=False)
    pg = b.new_page(viewport={"width":1100,"height":850})
    pg.goto("http://localhost:8600")
    pg.wait_for_timeout(3600000)
'
