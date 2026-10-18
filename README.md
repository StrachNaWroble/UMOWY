# LaTeX Contract Generator (LaTeX + Python)

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![LaTeX](https://img.shields.io/badge/LaTeX-pdflatex-green.svg)](https://www.latex-project.org/)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen.svg)]()

An automated utility for batch generation of print-and-sign ready mandate contracts (*umowa zlecenia*) in PDF format from tabular CSV data.

> **Note:** This generator is specifically tailored for **Polish contract data** (*umowa zlecenie*), adhering to Polish statutory standards (*Kodeks cywilny*), Polish typographic conventions (`babel-polish`), and Polish currency notation (`zł`).

The project pairs **Python (pandas)** for data extraction, LaTeX character escaping, and currency formatting with the **LaTeX (pdflatex)** typesetting engine to achieve consistent, professional legal document layouts.

---

## Key Features

- **Batch Generation**: Generates multiple personalized contracts from a single CSV file in a single run.
- **Typographic & Layout Optimization**: Formatted so that each contract fits cleanly on a single A4 page, preventing orphaned headings and eliminating unnecessary blank pages.
- **LaTeX Data Sanitization**: The Python preprocessing script automatically escapes reserved LaTeX characters (`&`, `%`, `$`, `#`, `_`, `~`, `^`) and avoids delimiter conflicts.
- **Currency & Legal Standards**: Formats hourly rates to two decimal places (`100,00 zł`) and includes standard statutory clauses complying with the Polish Civil Code (*Kodeks cywilny*).
- **Automated Pipeline**: A single shell script (`run.sh`) handles data preprocessing, LaTeX compilation, and error handling.

---

## Project Structure

```text
Contracts_generator/
├── dane.csv            # Primary input CSV with contractor and contract data
├── dane_latex.csv      # Generated intermediate CSV for LaTeX (semicolon-delimited)
├── generate.tex        # LaTeX document template (csvsimple)
├── prepare_data.py     # Python data preprocessing and sanitization script
├── run.sh              # Shell script automating the entire pipeline
├── requirements.txt    # Python dependencies (pandas)
├── .gitignore          # Rules ignoring LaTeX auxiliary build artifacts
└── README.md           # Project documentation
```

---

## CSV Data Schema (`dane.csv`)

The input file `dane.csv` contains headers and data rows for each contract to be generated:

| Column | Type | Description | Example |
| :--- | :--- | :--- | :--- |
| `Miasto` | Text | Town or city where the contract is concluded | `Warszawa` |
| `DataZawarcia` | Date | Contract execution date (`YYYY-MM-DD`) | `2025-12-01` |
| `Zleceniodawca` | Text | Client company name or individual full name | `Firma XYZ sp. z o.o.` |
| `ZleceniodawcaAdres` | Text | Client registered address | `ul. Prosta 1, 00-001 Warszawa` |
| `Imie` | Text | Contractor's first name | `Jan` |
| `Nazwisko` | Text | Contractor's last name | `Kowalski` |
| `Adres` | Text | Contractor's residential address | `ul. Długa 5, 02-345 Warszawa` |
| `DataOd` | Date | Contract start date (`YYYY-MM-DD`) | `2026-01-01` |
| `DataDo` | Date | Contract end date (`YYYY-MM-DD`) | `2026-12-31` |
| `Czynnosci` | Text | Scope of work / assigned tasks | `programowanie aplikacji webowych, testowanie kodu` |
| `Stawka` | Number | Gross hourly rate | `100.00` |
| `StawkaSlownie` | Text | Hourly rate spelled out in words | `sto złotych` |
| `DzienWyplaty` | Number | Day of the month for monthly payment | `10` |
| `DniWypowiedzenia` | Number | Termination notice period in days | `7` |

---

## Requirements

1. **Python 3.8+** with the `pandas` package:
   ```bash
   pip install -r requirements.txt
   ```

2. **LaTeX Distribution** with `pdflatex`, `csvsimple`, and Polish language support (`babel-polish`):
   - **Ubuntu / Debian**:
     ```bash
     sudo apt update && sudo apt install -y texlive-latex-base texlive-latex-extra texlive-lang-polish
     ```
   - **Fedora / RHEL**:
     ```bash
     sudo dnf install texlive-scheme-medium texlive-babel-polish
     ```
   - **macOS**: MacTeX (`brew install --cask mactex`)
   - **Windows**: MiKTeX or TeX Live

---

## Usage

### Option 1: Automated Script (Recommended)

Make `run.sh` executable (if not already set) and run it:

```bash
chmod +x run.sh
./run.sh
```

The script will:
1. Process `dane.csv` into a sanitized `dane_latex.csv`.
2. Compile `generate.tex` using `pdflatex`.
3. Produce the final PDF file **`generate.pdf`** containing all generated contracts.

### Option 2: Step-by-Step Manual Execution

1. Preprocess data:
   ```bash
   python3 prepare_data.py --input dane.csv --output dane_latex.csv
   ```
2. Compile the LaTeX document:
   ```bash
   pdflatex -interaction=nonstopmode generate.tex
   ```
