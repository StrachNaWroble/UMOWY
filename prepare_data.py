#!/usr/bin/env python3
"""
prepare_data.py - Przetwarzanie danych CSV do szablonu LaTeX umowy zlecenia.

Skrypt wczytuje dane kontrahentów i parametrów umów z pliku CSV,
dokonuje sanityzacji znaków specjalnych pod kątem składni LaTeX-a,
formatuje wartości liczbowe stawek oraz zapisuje plik pośredni z separatorem
średnika (';') na potrzeby pakietu csvsimple.
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path
from typing import Any
import pandas as pd


def sanitize_for_latex(val: Any) -> str:
    """Sanityzuje tekst pod kątem znaków specjalnych w systemie LaTeX."""
    if pd.isna(val):
        return ""
    text = str(val).strip()

    # Zastąpienie znaków specjalnych LaTeX-a ich bezpiecznymi odpowiednikami
    replacements = [
        ("&", r"\&"),
        ("%", r"\%"),
        ("$", r"\$"),
        ("#", r"\#"),
        ("_", r"\_"),
        ("~", r"\textasciitilde{}"),
        ("^", r"\textasciicircum{}"),
    ]
    for char, escaped in replacements:
        text = text.replace(char, escaped)

    # Zamiana średników na przecinki, aby nie naruszać separatora kolumn w csvsimple
    text = text.replace(";", ",")
    return text


def format_rate(val: Any) -> str:
    """Formatuje stawkę godzinową do 2 miejsc po przecinku (np. 100,00)."""
    if pd.isna(val):
        return ""
    try:
        num = float(str(val).replace(",", ".").strip())
        return f"{num:.2f}".replace(".", ",")
    except ValueError:
        return sanitize_for_latex(val)


def prepare_data(input_path: Path, output_path: Path) -> int:
    """Wczytuje plik CSV, czyści dane i zapisuje plik wynikowy dla LaTeX-a.

    Zwraca liczbę przetworzonych wierszy.
    """
    if not input_path.exists():
        raise FileNotFoundError(f"Nie znaleziono pliku wejściowego: {input_path}")

    # Wczytanie pliku jako napisy (dtype=str), obsługa kodowania utf-8 i utf-8-sig
    df = pd.read_csv(
        input_path,
        dtype=str,
        encoding="utf-8-sig",
        skipinitialspace=True,
    )

    # Formatowanie stawki godzinowej
    if "Stawka" in df.columns:
        df["Stawka"] = df["Stawka"].apply(format_rate)

    # Sanityzacja pozostałych kolumn tekstowych
    for col in df.columns:
        if col != "Stawka":
            df[col] = df[col].apply(sanitize_for_latex)

    # Zapis z separatorem średnika bez dodatkowego cudzysłowu (bezpieczne dla csvsimple)
    df.to_csv(
        output_path,
        sep=";",
        index=False,
        encoding="utf-8",
        quoting=csv.QUOTE_NONE,
        escapechar="\\",
    )

    return len(df)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Przygotowanie danych CSV dla generatora umów LaTeX."
    )
    parser.add_argument(
        "-i", "--input",
        type=Path,
        default=Path("dane.csv"),
        help="Ścieżka do pliku wejściowego CSV (domyślnie: dane.csv)",
    )
    parser.add_argument(
        "-o", "--output",
        type=Path,
        default=Path("dane_latex.csv"),
        help="Ścieżka do pliku wyjściowego CSV (domyślnie: dane_latex.csv)",
    )
    args = parser.parse_args()

    try:
        count = prepare_data(args.input, args.output)
        print(f"Pomyślnie przetworzono {count} umów: '{args.input}' -> '{args.output}'")
    except Exception as exc:
        print(f"Błąd podczas przetwarzania danych: {exc}")
        raise SystemExit(1) from exc


if __name__ == "__main__":
    main()
