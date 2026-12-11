"""
Wczytywanie danych i wizualizacja - OSOBA A.

Zadanie: zaimplementowac ponizsze funkcje przy pomocy agenta AI.
Nie zmieniaj nazw funkcji ani kolejnosci argumentow - main.py
zaklada dokladnie taki interfejs.
"""

import pandas as pd
import matplotlib

matplotlib.use("Agg")  # zapis do pliku bez okna graficznego
import matplotlib.pyplot as plt  # noqa: E402


def wczytaj_dane(sciezka):
    df = pd.read_csv(sciezka)

    df = df.dropna(subset=["HR (bpm)", "czas (s)"])

    df = df[df["HR (bpm)"].between(30, 220)]

    df = df.drop_duplicates(subset="czas (s)", keep="first")

    return df.reset_index(drop=True)


def rysuj_wykres(df, plik_wyjsciowy):
    plt.figure(figsize=(10,5))
    plt.scatter(df["czas (s)"], df["HR (bpm)"], s=15)
    plt.xlabel("Czas (s)")
    plt.ylabel("Tętno (bmp)")
    plt.title("Tętno w funkcji czasu")
    plt.grid(True)
    plt.savefig(plik_wyjsciowy)
    plt.close()
    """Rysuje przebieg HR w czasie i zapisuje wykres do pliku PNG.

    Wykres powinien miec opisane osie oraz tytul.

    Args:
        df (pandas.DataFrame): dane zwrocone przez wczytaj_dane().
        plik_wyjsciowy (str): nazwa pliku PNG do zapisania.

    Returns:
        str: sciezka zapisanego pliku (ta sama, co plik_wyjsciowy).
    """
    # TODO: zaimplementuj rysowanie i zapis wykresu
    print("   [!] rysuj_wykres() nic jeszcze nie rysuje - do zaimplementowania")
    return plik_wyjsciowy