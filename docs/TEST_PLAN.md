# Plan testów

**Nazwa projektu:** Kalkulator Python  
**Cel testów:** Sprawdzenie poprawności działania funkcji mnożenia i dzielenia.  
**Zakres testów:** Moduł `kalkulator.py`.  
**Środowisko:** Python 3.10+, PyTest.  

## Scenariusze testowe

| ID | Nazwa testu | Warunki początkowe | Kroki testowe | Oczekiwany rezultat | Status |
|----|-------------|--------------------|---------------|---------------------|--------|
| TC-01 | Mnożenie liczb | Program uruchomiony | Wywołanie `multiply(4, 5)` | Zwraca wartość 20 | PASS |
| TC-02 | Dzielenie liczb | Program uruchomiony | Wywołanie `divide(10, 2)` | Zwraca wartość 5 | PASS |
| TC-03 | Dzielenie przez zero | Program uruchomiony | Wywołanie `divide(10, 0)` | Zgłasza błąd ValueError | PASS |
