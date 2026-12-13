# Phase 2 Report - Breaking Enigma with a simple Bombe

## What I did

I used my Phase 1 Enigma simulator to crack two practice intercepts without knowing the settings. The code is in `bombe_starter_simplified.py`. All rings are fixed at A and the rotor order is I-II-III for both intercepts.

## Intercept A (no plugboard)

Ciphertext: `CLLRHUOGSYSDBJNMEBPBEVSGHYBSB`, crib: `WETTERVORHERSAGE`

- **Crib alignments:** after the no-self-encryption filter, the crib could only start at offsets 0, 2, 3, 4, 7, 8, 11 and 13.
- **Search at offset 0:** I tried all 17,576 starting windows. Only one matched: **MCK**.
- **Search at every valid offset:** still only **MCK at offset 0**, so there were no extra candidates.
- **Result:** with MCK the whole message decrypts to **WETTERVORHERSAGEFOLGTAMMORGEN** ("weather forecast follows tomorrow morning").

## Intercept B (unknown plugboard)

Ciphertext: `PBFOFEPATRCLANWUMDYLLECSCMBTU`, crib at offset 0, windows to try: AAA, PRA, ZZZ

- **Test letter:** the menu has 16 edges. E has the highest degree (5), so I used it as the test letter.
- **Partial stops:** I tried all 26 partners for E at each window, which is 78 tries. Only one survived, at **PRA with E↔N**.
  - **Pairs found:** AT, EN, RS
  - **Letters found unplugged:** B, C, F, H, L, O, U
  - **Menu edges:** 13 were checked and 3 weren't (W–P, V–P, G–W). Those letters aren't connected to E in the menu, so this is only a partial key.
- **Result:** using AT, EN, RS as the full plugboard at PRA decrypts it to **WETTERVORHERSAGEFOLGTAMMORGEN**, the same message as A.

## How I checked the answers

- **Readable text:** I decrypted the full message, not just the crib part, and made sure all of it was real German.
- **Re-encrypting:** encrypting the plaintext again with the found settings gives back the exact original ciphertext for both intercepts.
- **CandidateChecker:** it returns `matches_crib=True` for both.
- **Tests:** all 8 public tests pass, and so do my 6 tests in `test_bombe_student.py`.

## Timing

| Search | Time |
|---|---|
| Intercept A, offset 0, 17,576 windows | about 0.4 s |
| Intercept A, all 8 offsets (140,608 window/offset combos) | about 0.5 s |
| Same search, new machine for every offset instead | about 3.7 s |
| Intercept A, all 6 rotor orders | about 3 s |
| Intercept B, 3 windows × 26 partners | about 0.01 s |

Searching every offset is barely slower than just offset 0, because I decrypt once per window and then check all the offsets against that. Building a new machine for each offset was about 7 times slower.

## Reflections

- **Short cribs:** a short crib isn't enough to trust. With just "WE" as the crib, 25 different windows matched Intercept A, and most of them give garbage for the rest of the message.
- **Plugboard:** the plugboard makes brute force basically impossible (about 1.5 × 10¹⁴ boards with 10 cables). The menu trick works because one guess for one letter forces lots of other letters, and a wrong guess quickly hits a contradiction.
- **Partial stops:** a partial stop isn't a full key. Our method can't say anything about letters that aren't connected to the test letter in the menu, so you always have to check the full settings at the end.
- **Simplifications:** this is only a simplified, Bombe-inspired program. The real Bombe used electrical circuits and also had to deal with ring settings and many more rotor choices.
