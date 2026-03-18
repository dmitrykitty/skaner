# Skaner wyrażenia — rozwiązanie

Implementujemy w **Python 3**.

Program skanuje (analizuje leksykalnie) wyrażenie arytmetyczne i wypisuje tokeny jako pary:

- `(KOD, WARTOŚĆ)` — jedna para na linię
- pomija spacje i inne białe znaki pomiędzy tokenami
- przy błędzie skanera zwraca token `ERROR` i raportuje **kolumnę** (1‑based), w której zaczyna się błędny token

## Zbiór tokenów

| Kod tokena | Opis | Wartość |
|---|---|---|
| `INT` | liczba całkowita bez znaku: `cyfra{cyfra}` | `int` (np. `76`) |
| `IDENT` | identyfikator: `litera{litera|cyfra}` | `str` (np. `abc2`) |
| `PLUS` | operator `+` | `'+'` |
| `MINUS` | operator `-` | `'-'` |
| `STAR` | operator `*` | `'*'` |
| `SLASH` | operator `/` | `'/'` |
| `LPAREN` | nawias `(` | `'('` |
| `RPAREN` | nawias `)` | `')'` |
| `EOF` | koniec wejścia | brak (`None`) |
| `ERROR` | nieznany znak / błędny token | znak, który spowodował błąd |

Uwagi:
- minus jest osobnym tokenem `MINUS`; liczby są skanowane jako nieujemne.
- identyfikatory nie zawierają `_` (zgodnie z prostą definicją: litera + litera/cyfra).

## Uruchomienie

Przykład z zadania:

```bash
echo '2+3*(76+8/3)+ 3*(9-3)' | python3 scaner/main.py
```

Przykład błędu:

```bash
echo '2+@3' | python3 scaner/main.py
```

- Na stdout pojawi się lista tokenów.
- Na stderr pojawi się komentarz z lokalizacją błędu: `lexical error at column ...`.
