# Generator Umów Zlecenia (LaTeX + Python)

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![LaTeX](https://img.shields.io/badge/LaTeX-pdflatex-green.svg)](https://www.latex-project.org/)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen.svg)]()

Narzędzie do automatycznego, wsadowego generowania gotowych do druku i podpisu umów zlecenia w formacie PDF na podstawie danych z pliku CSV.

Projekt łączy bibliotekę **Python (pandas)** do ekstrakcji, sanityzacji znaków specjalnych i formatowania danych z systemem składu tekstu **LaTeX (pdflatex)** w celu uzyskania profesjonalnego, powtarzalnego układu dokumentów prawnych.

---

## Główne Funkcjonalności

- **Wsadowe generowanie umów**: automatyczne tworzenie wielu umów z jednego pliku danych w ramach jednego przebiegu.
- **Optymalizacja typograficzna**: każda wygenerowana umowa mieści się precyzyjnie na pojedynczej stronie A4 (brak wiszących nagłówków, brak zbędnych pustych stron).
- **Sanityzacja danych pod kątem LaTeX-a**: skrypt w Pythonie automatycznie zabezpiecza znaki specjalne (`&`, `%`, `$`, `#`, `_`, `~`, `^`) oraz eliminuje konflikty separatorów.
- **Formatowanie walutowe**: automatyczne formatowanie stawek godzinowych do 2 miejsc po przecinku (np. `100,00 zł`) zgodnie z polskimi normami.
- **Zgodność z Kodeksem cywilnym**: treść umowy zawiera wszystkie standardowe klauzule (przedmiot zlecenia, stawkę godzinową, termin wypłaty, ewidencję godzin, poufność, okres wypowiedzenia).

---

## Struktura Projektu

```text
Contracts_generator/
├── dane.csv            # Główny plik wejściowy z danymi umów
├── dane_latex.csv      # Wygenerowany plik pośredni dla LaTeX-a (separator ;)
├── generate.tex        # Szablon dokumentu umowy w LaTeX-u (csvsimple)
├── prepare_data.py     # Skrypt przetwarzający, formatujący i sanityzujący dane
├── run.sh              # Skrypt automatyzujący cały proces jednym poleceniem
├── requirements.txt    # Zależności środowiska Python (pandas)
├── .gitignore          # Reguły ignorowania plików tymczasowych kompilacji
└── README.md           # Dokumentacja projektu
```

---

## Struktura Pliku `dane.csv`

Plik `dane.csv` zawiera nagłówki kolumn oraz wiersze z parametrami poszczególnych umów:

| Kolumna | Typ | Opis | Przykład |
| :--- | :--- | :--- | :--- |
| `Miasto` | Tekst | Miejscowość zawarcia umowy | `Warszawa` |
| `DataZawarcia` | Data | Data zawarcia umowy (RRRR-MM-DD) | `2025-12-01` |
| `Zleceniodawca` | Tekst | Nazwa firmy lub imię i nazwisko Zleceniodawcy | `Firma XYZ sp. z o.o.` |
| `ZleceniodawcaAdres` | Tekst | Adres siedziby Zleceniodawcy | `ul. Prosta 1, 00-001 Warszawa` |
| `Imie` | Tekst | Imię Zleceniobiorcy | `Jan` |
| `Nazwisko` | Tekst | Nazwisko Zleceniobiorcy | `Kowalski` |
| `Adres` | Tekst | Adres zamieszkania Zleceniobiorcy | `ul. Długa 5, 02-345 Warszawa` |
| `DataOd` | Data | Data rozpoczęcia wykonywania zlecenia | `2026-01-01` |
| `DataDo` | Data | Data zakończenia wykonywania zlecenia | `2026-12-31` |
| `Czynnosci` | Tekst | Zakres i przedmiot zlecenia | `programowanie aplikacji webowych, testowanie kodu` |
| `Stawka` | Liczba | Stawka godzinowa brutto | `100.00` |
| `StawkaSlownie` | Tekst | Stawka zapisana słownie | `sto złotych` |
| `DzienWyplaty` | Liczba | Dzień miesiąca, do którego następuje wypłata | `10` |
| `DniWypowiedzenia` | Liczba | Długość okresu wypowiedzenia w dniach | `7` |

---

## Wymagania

1. **Python 3.8+** z zainstalowaną biblioteką `pandas`:
   ```bash
   pip install -r requirements.txt
   ```

2. **Dystrybucja LaTeX** z kompilatorem `pdflatex` i pakietami obsługi języka polskiego oraz `csvsimple`:
   - **Ubuntu / Debian**:
     ```bash
     sudo apt update && sudo apt install -y texlive-latex-base texlive-latex-extra texlive-lang-polish
     ```
   - **Fedora / RHEL**:
     ```bash
     sudo dnf install texlive-scheme-medium texlive-babel-polish
     ```
   - **macOS**: MacTeX (`brew install --cask mactex`)
   - **Windows**: MiKTeX lub TeX Live

---

## Uruchomienie

### Sposób 1: Skrypt automatyczny (zalecany)

Wystarczy nadać uprawnienia wykonawcze (jeśli nie zostały nadane) i uruchomić skrypt `run.sh`:

```bash
chmod +x run.sh
./run.sh
```

Skrypt automatycznie:
1. Przetworzy `dane.csv` na bezpieczny plik `dane_latex.csv`.
2. Skompiluje szablon `generate.tex` przy użyciu `pdflatex`.
3. Utworzy gotowy dokument **`generate.pdf`** zawierający wszystkie wygenerowane umowy.

### Sposób 2: Ręczne uruchomienie krok po kroku

1. Przetworzenie danych:
   ```bash
   python3 prepare_data.py --input dane.csv --output dane_latex.csv
   ```
2. Kompilacja dokumentu PDF:
   ```bash
   pdflatex -interaction=nonstopmode generate.tex
   ```

---

## English Summary

**LaTeX Contract Generator** is an automated utility for batch generation of Polish mandate contracts (*umowa zlecenia*) in PDF format based on tabular CSV data. 

- **Pipeline**: Reads CSV records using Python (`pandas`), sanitizes LaTeX-reserved characters, formats numeric currency fields, and injects data into a modular LaTeX template via `csvsimple`.
- **Layout**: Designed to produce clean, single-page legal contracts per record without awkward line wraps or orphaned sections.
- **Portability**: Fully automated with a shell entrypoint (`run.sh`).
