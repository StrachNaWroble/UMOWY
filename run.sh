#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "=================================================="
echo "      Generator Umów Zlecenia (Python + LaTeX)"
echo "=================================================="

# 1. Przetwarzanie i sanityzacja danych CSV
echo "[1/2] Przetwarzanie danych wejściowych z 'dane.csv'..."
python3 prepare_data.py --input dane.csv --output dane_latex.csv

# 2. Kompilacja szablonu LaTeX do pliku PDF
echo "[2/2] Kompilacja dokumentu PDF (pdflatex)..."
if pdflatex -interaction=nonstopmode -halt-on-error generate.tex > /dev/null 2>&1; then
    echo "=================================================="
    echo " Gotowe! Wygenerowano plik: generate.pdf"
    echo "=================================================="
else
    echo " Błąd podczas kompilacji LaTeX! Sprawdź plik 'generate.log'." >&2
    exit 1
fi
