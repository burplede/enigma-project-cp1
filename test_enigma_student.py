"""Student tests for the Phase 1 Enigma simulator.

These tests import enigma.py, the submitted copy of the completed starter.
Each test builds its own fresh objects, so the tests are independent and can
run in any order.

Run with:

    python -m unittest -v test_enigma_student.py
"""

import unittest

from enigma import (
    ALPHABET,
    REFLECTOR_B,
    ROTOR_SPECS,
    EnigmaMachine,
    Plugboard,
    Reflector,
    Rotor,
    make_machine,
)


class TestEnigmaStudent(unittest.TestCase):
    """Tests for validation, rotor behaviour, stepping and encryption."""

    def test_invalid_plugboard_pairs_are_rejected(self):
        """Invalid input: malformed or overlapping plugboard pairs raise ValueError."""
        bad_configurations = [
            ("AB", "BC"),  # B is used twice (first letter of a later pair)
            ("AB", "CA"),  # A is used twice (second letter of a later pair)
            ("AA",),       # a letter cannot be paired with itself
            ("A1",),       # digits are not letters
            ("ABC",),      # a pair must have exactly two letters
            ("A",),
            tuple("AB CD EF GH IJ KL MN OP QR ST UV".split()),  # 11 pairs
        ]
        for pairs in bad_configurations:
            with self.subTest(pairs=pairs):
                with self.assertRaises(ValueError):
                    Plugboard(pairs)
        # Exactly ten pairs is the limit, so this must still be accepted.
        board = Plugboard(tuple("AB CD EF GH IJ KL MN OP QR ST".split()))
        self.assertEqual(len(board.pairs), 10)

    def test_rotor_position_validation(self):
        """Lowercase positions work; invalid ones are rejected and change nothing."""
        rotor = Rotor("I", *ROTOR_SPECS["I"], position="d")
        self.assertEqual(rotor.position, "D")
        for bad in ("?", "AB", "", 5, None):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    rotor.position = bad
                self.assertEqual(rotor.position, "D")

    def test_backward_undoes_forward_for_every_rotor_and_position(self):
        """backward(forward(x)) == x for rotors I-III at all 26 positions."""
        for name, (wiring, notch) in ROTOR_SPECS.items():
            rotor = Rotor(name, wiring, notch)
            for position in ALPHABET:
                rotor.position = position
                for signal in range(26):
                    with self.subTest(rotor=name, position=position, signal=signal):
                        self.assertEqual(rotor.backward(rotor.forward(signal)), signal)

    def test_rotor_stepping_rules_and_double_step(self):
        """Windows after one keypress, for rotors I-II-III (notches Q, E, V)."""
        cases = [
            ("AAA", "AAB"),  # normally only the right rotor moves
            ("AAZ", "AAA"),  # the right rotor wraps from Z to A
            ("AAV", "ABW"),  # right rotor at its notch V: the middle moves too
            ("ZEA", "AFB"),  # middle at its own notch E: middle AND left move
            ("AEV", "BFW"),  # both notches engaged: all three rotors move
            ("QAA", "QAB"),  # the left rotor's own notch never triggers a step
        ]
        for start, expected in cases:
            with self.subTest(start=start):
                machine = make_machine(positions=start)
                machine.encipher_letter("A")
                self.assertEqual(machine.positions, expected)

    def test_nonletters_are_dropped_and_do_not_step_rotors(self):
        """Matches the handout's sample run: HELLOWORLD -> ILBDAAMTAZ, windows AAK."""
        machine = make_machine()
        self.assertEqual(machine.process_text("Hello, World! 123"), "ILBDAAMTAZ")
        # Only the 10 letters stepped the right rotor: A + 10 = K.
        self.assertEqual(machine.positions, "AAK")

    def test_round_trip_with_plugboard_needs_a_fresh_machine(self):
        """The same starting settings decrypt; reusing the advanced machine does not."""
        settings = dict(positions="MCK", pairs=("AB", "CD", "EF"))
        plaintext = "ATTACKATDAWN"

        ciphertext = make_machine(**settings).process_text(plaintext)
        self.assertNotEqual(ciphertext, plaintext)
        self.assertEqual(make_machine(**settings).process_text(ciphertext), plaintext)

        machine = make_machine(**settings)
        reused_ciphertext = machine.process_text(plaintext)
        self.assertNotEqual(machine.process_text(reused_ciphertext), plaintext)

    def test_no_letter_ever_encrypts_to_itself(self):
        """The reflector never wires a letter to itself, so C[i] != P[i] always."""
        machine = make_machine(positions="QEV", pairs=("AZ", "BY", "CX"))
        plaintext = ALPHABET * 20  # 520 letters through many rotor states
        ciphertext = machine.process_text(plaintext)
        self.assertEqual(len(ciphertext), len(plaintext))
        for i, (plain, cipher) in enumerate(zip(plaintext, ciphertext)):
            self.assertNotEqual(plain, cipher, f"position {i}: {plain} -> {cipher}")

    def test_set_positions_is_all_or_nothing(self):
        """Invalid input leaves all three windows unchanged; lowercase is accepted."""
        machine = make_machine(positions="BCD")
        with self.assertRaises(ValueError):
            machine.set_positions("A?Z")
        self.assertEqual(machine.positions, "BCD")
        machine.set_positions("xyz")
        self.assertEqual(machine.positions, "XYZ")

    def test_same_rotor_type_cannot_be_installed_twice(self):
        """Invalid input: EnigmaMachine rejects two copies of rotor I."""
        first = Rotor("I", *ROTOR_SPECS["I"])
        second = Rotor("I", *ROTOR_SPECS["I"])
        right = Rotor("III", *ROTOR_SPECS["III"])
        with self.assertRaises(ValueError):
            EnigmaMachine(first, second, right, Reflector(REFLECTOR_B), Plugboard())


if __name__ == "__main__":
    unittest.main()
