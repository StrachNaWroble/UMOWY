# Generator Umów Zlecenie

Projekt służy do automatycznego generowania umów zlecenie w formacie PDF na podstawie danych z pliku CSV, wykorzystując Python i LaTeX.

## Struktura Plików

- **`dane.csv`**: Główny plik z danymi. Tutaj należy wpisywać informacje o umowach (imię, nazwisko, stawka, daty, itp.).
- **`prepare_data.py`**: Skrypt w języku Python, który przygotowuje dane z pliku `dane.csv` do formatu przyjaznego dla LaTeXa (tworzy plik pośredni `dane_latex.csv`).
- **`generate.tex`**: Szablon umowy w LaTeXu. Pobiera dane z `dane_latex.csv` i generuje gotowy dokument PDF.
- **`run.sh`**: Skrypt uruchomieniowy, który automatyzuje cały proces (uruchamia konwersję danych i kompilację LaTeXa).

## Wymagania

Aby uruchomić projekt, potrzebne są:
- **Python 3** z biblioteką `pandas`.
- **System LaTeX** (np. TeX Live) z poligonem `pdflatex` i obsługą języka polskiego (`babel-polish`).

## Uruchomienie

Aby wygenerować umowy, wystarczy uruchomić skrypt `run.sh` w terminalu:

```bash
./run.sh
```

W wyniku działania powstanie plik **`generate.pdf`** zawierający wygenerowane umowy.
