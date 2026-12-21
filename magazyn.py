import pandas as pd
import random

def generuj_towary(seed=42) -> pd.DataFrame:
    """
    Generuje początkowy stan magazynu z 6-8 przykładowymi towarami.
    Używa random.Random(seed) dla powtarzalności wyników.
    """
    rng = random.Random(seed)
    przykladowe_nazwy = [
        "Matcha Latte", "Matcha Cherry", "Hojicha", 
        "Czarna Herbata", "Sencha", "Chasen (Motelek)", 
        "Syrop Cukrowy", "Mleko Owsiane"
    ]
    
    dane = []
    for towar in przykladowe_nazwy:
        # Losowa liczba sztuk od 5 do 50
        liczba = rng.randint(5, 50)
        dane.append({"nazwa": towar, "liczba": int(liczba)})
        
    return pd.DataFrame(dane)

def przyjecie(df: pd.DataFrame, nazwa: str, n: int) -> pd.DataFrame:
    """
    Przyjmuje towar do magazynu. Zwraca nowy DataFrame (kopia).
    """
    if n <= 0:
        raise ValueError("Ilość przyjmowanego towaru musi być większa od 0.")
    
    df_copy = df.copy()
    nazwa_szukana = nazwa.strip()
    
    # Sprawdzamy czy towar już istnieje w magazynie (ignorując wielkość liter)
    maska = df_copy["nazwa"].str.lower() == nazwa_szukana.lower()
    
    if maska.any():
        # Zwiększamy liczbę dla istniejącego towaru
        idx = df_copy[maska].index[0]
        df_copy.at[idx, "liczba"] += int(n)
    else:
        # Dopisujemy nowy towar za pomocą pd.concat zgodnie z wymogami
        nowy_row = pd.DataFrame([{"nazwa": nazwa_szukana, "liczba": int(n)}])
        df_copy = pd.concat([df_copy, nowy_row], ignore_index=True)
        
    return df_copy

def wydanie(df: pd.DataFrame, nazwa: str, n: int) -> pd.DataFrame:
    """
    Wydaje towar z magazynu. Zgłasza ValueError przy braku towaru lub zbyt małej ilości.
    Zwraca nowy DataFrame (kopia).
    """
    if n <= 0:
        raise ValueError("Ilość wydawanego towaru musi być większa od 0.")
        
    df_copy = df.copy()
    nazwa_szukana = nazwa.strip()
    
    maska = df_copy["nazwa"].str.lower() == nazwa_szukana.lower()
    
    if not maska.any():
        raise ValueError(f"Towar '{nazwa_szukana}' nie istnieje w magazynie!")
        
    idx = df_copy[maska].index[0]
    obecny_stan = df_copy.at[idx, "liczba"]
    
    if obecny_stan < n:
        raise ValueError(f"Za mało towaru '{df_copy.at[idx, 'nazwa']}'! Dostępne: {obecny_stan}, żądano: {n}.")
        
    df_copy.at[idx, "liczba"] -= int(n)
    return df_copy
        
    df_copy.at[idx, "liczba"] -= int(n)
    return df_copy
