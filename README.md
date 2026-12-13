# Enigma Project

This is my final project for Programming 1. It's a simulator of the Enigma I machine written in Python (Phase 1). In Phase 2 it gets used to build a simple Bombe for cracking messages.

## What you need

- Python 3.10 or newer
- No extra libraries


## Files

- `enigma.py` - my finished Enigma simulator (the main file)
- `enigma_starter_simplified.py` - the same code under the original starter name. I kept it because the public tests and Phase 2 use this name.
- `test_enigma_public_simplified.py` - the public tests from the course
- `test_enigma_student.py` - my own tests

## How to run it

```
python enigma.py
```

It asks for the starting rotor positions (press Enter for AAA), the plugboard pairs (like `AB CD`, or press Enter for none), and the message. Example:

```
Starting windows [AAA]: AAA
Plugboard pairs (e.g. AB CD):
Message: HELLOWORLD
Output: ILBDAAMTAZ
Final windows: AAK
```

To decrypt, run it again with the same starting positions and plugboard pairs, then type in the encrypted message.

## How to run the tests

```
python -m unittest -v test_enigma_public_simplified.py
python -m unittest -v test_enigma_student.py
```

## How it works

There are 4 classes:

- `Plugboard` - swaps pairs of letters
- `Rotor` - one rotor with its wiring, position and notch
- `Reflector` - sends the signal back through the rotors (reflector B)
- `EnigmaMachine` - puts everything together, moves the rotors (including the double step) and encrypts each letter

## Phase 2 - Breaking Enigma

In Phase 2 I used my Enigma simulator to crack two practice messages with a simple Bombe-style search.

Extra files:

- `bombe_starter_simplified.py` - the Bombe search (crib alignments, crib menu, brute force without a plugboard, plugboard constraint checking, and a checker for full keys)
- `test_bombe_public_simplified.py` - the public tests from the course
- `test_bombe_student.py` - my own tests for phase 2
- `phase2_intercepts_simplified.txt` - the two practice intercepts
- `PHASE2_REPORT.md` - my report with the results, timing and reflections

Run the tests:

```
python -m unittest -v test_bombe_public_simplified.py
python -m unittest -v test_bombe_student.py
python -m doctest -v bombe_starter_simplified.py
```

Results:

- Intercept A (no plugboard): starting windows MCK
- Intercept B (unknown plugboard): starting windows PRA with plugboard pairs AT, EN, RS
- Both decrypt to WETTERVORHERSAGEFOLGTAMMORGEN ("weather forecast follows tomorrow morning")

## Limitations

- Ring settings are always A and can't be changed
- Only rotors I, II, III and reflector B
- Only letters A-Z get encrypted. Spaces, numbers and punctuation are removed and don't move the rotors.
- No GUI, it only runs in the terminal
- It's not secure encryption, Enigma was already broken in WWII
