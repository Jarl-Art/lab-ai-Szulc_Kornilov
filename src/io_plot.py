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
    return pd.read_csv(C:\Users\student\Desktop\lab-ai-szablon\lab-ai-Szulc_Kornilov\data\hr_signal.csv)
    """Wczytuje dane z pliku CSV i zwraca ramke danych (pandas.DataFrame).

    Plik ma dwie kolumny: 'czas (s)' oraz 'HR (bpm)'.

    Args:
        sciezka (str): sciezka do pliku CSV.

    Returns:
        pandas.DataFrame: wczytane dane.
    """
    # TODO: zastap ponizsze faktycznym wczytaniem pliku CSV
    print("   [!] wczytaj_dane() zwraca dane przykladowe - do zaimplementowania")
    return pd.DataFrame({"czas (s)": [0, 1, 2], "HR (bpm)": [72, 74, 73]})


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
