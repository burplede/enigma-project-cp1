# Enigma Project

Final project for Programming 1.

- Phase 1: an Enigma I machine simulator in Python
- Phase 2: using it to break two practice messages with a simple Bombe-style search

Needs Python 3.10+, no extra libraries.

## Files

Phase 1:
- `enigma.py` - my Enigma simulator
- `enigma_starter_simplified.py` - same code with the starter file name (the tests and Phase 2 import this one)
- `test_enigma_public_simplified.py` - public tests
- `test_enigma_student.py` - my tests

Phase 2:
- `bombe_starter_simplified.py` - the Bombe code
- `test_bombe_public_simplified.py` - public tests
- `test_bombe_student.py` - my tests
- `phase2_intercepts_simplified.txt` - the two intercepts
- `PHASE2_REPORT.md` - my report

## Running it

```
python enigma.py
```

It asks for the starting positions (Enter = AAA), plugboard pairs (like `AB CD`, Enter = none) and the message. Example:

```
Starting windows [AAA]: AAA
Plugboard pairs (e.g. AB CD):
Message: HELLOWORLD
Output: ILBDAAMTAZ
Final windows: AAK
```

To decrypt, run it again with the same settings and type in the encrypted message.

## Tests

```
python -m unittest -v test_enigma_public_simplified.py
python -m unittest -v test_enigma_student.py
python -m unittest -v test_bombe_public_simplified.py
python -m unittest -v test_bombe_student.py
python -m doctest -v bombe_starter_simplified.py
```

## Phase 2 results

- Intercept A: windows MCK (no plugboard)
- Intercept B: windows PRA, plugboard pairs AT, EN, RS
- Both decrypt to WETTERVORHERSAGEFOLGTAMMORGEN ("weather forecast follows tomorrow morning")

## Limitations

- Ring settings are always A
- Only rotors I, II, III and reflector B
- Only A-Z gets encrypted, everything else is removed
- Terminal only, no GUI
