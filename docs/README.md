# Testowanie aplikacji - Kalkulator

Prosta aplikacja w Pythonie wykonująca mnożenie i dzielenie oraz zestaw testów jednostkowych.

## Instrukcja uruchomienia
1. Zainstaluj bibliotekę PyTest: `pip install -r requirements.txt`
2. Uruchom program: `python src/kalkulator.py`
3. Uruchom testy: `pytest src/test_kalkulator.py`

## Przeprowadzone testy
- Test poprawnego mnożenia dwóch liczb (`test_multiply`)
- Test poprawnego dzielenia dwóch liczb (`test_divide`)
- Test obsługi błędu przy dzieleniu przez zero (`test_divide_by_zero`)
