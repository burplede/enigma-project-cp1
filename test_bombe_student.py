"""My own tests for phase 2 (the bombe part).

Run: python -m unittest -v test_bombe_student.py
"""
import unittest
from bombe_starter_simplified import (
    crib_alignments, CribMenu, BombeSimulator, CandidateChecker,
)
from enigma_starter_simplified import make_machine

ORDER = ('I', 'II', 'III')
INTERCEPT_A = 'CLLRHUOGSYSDBJNMEBPBEVSGHYBSB'
INTERCEPT_B = 'PBFOFEPATRCLANWUMDYLLECSCMBTU'
CRIB = 'WETTERVORHERSAGE'


class TestBombeStudent(unittest.TestCase):
    def test_invalid_cribs(self):
        # crib longer than the ciphertext can't fit anywhere
        self.assertEqual(crib_alignments('ABC', 'WETTER'), [])
        # crib with no letters isn't allowed
        with self.assertRaises(ValueError):
            BombeSimulator(INTERCEPT_A, '123 !')
        with self.assertRaises(ValueError):
            CribMenu(INTERCEPT_A, '', 0)
        # offset 1 puts a crib letter on top of the same ciphertext letter
        self.assertNotIn(1, crib_alignments(INTERCEPT_A, CRIB))
        with self.assertRaises(ValueError):
            CribMenu(INTERCEPT_A, CRIB, 1)

    def test_contradiction_is_rejected(self):
        attack = BombeSimulator(INTERCEPT_B, CRIB)
        menu = attack.menu(0)
        # wrong guesses for E at PRA lead to a contradiction
        for wrong in 'EA':
            with self.assertRaises(ValueError):
                attack.propagate(menu, ORDER, 'PRA', 'E', wrong)
        # the right guess works, but not if we only allow 2 pairs
        info = attack.propagate(menu, ORDER, 'PRA', 'E', 'N')
        self.assertEqual(info['pairs'], ('AT', 'EN', 'RS'))
        with self.assertRaises(ValueError):
            attack.propagate(menu, ORDER, 'PRA', 'E', 'N', max_pairs=2)

    def test_short_crib_gives_false_positives(self):
        # a 2 letter crib matches lots of settings, so a match isn't proof
        attack = BombeSimulator(INTERCEPT_A, 'WE')
        matches = attack.search_no_plugboard(orders=[ORDER], offsets=[0])
        windows = [w for _, w, _ in matches]
        self.assertGreater(len(windows), 1)
        self.assertIn('MCK', windows)
        # a wrong one still matches "WE" but the rest is garbage
        wrong = windows[0]
        self.assertNotEqual(wrong, 'MCK')
        checker = CandidateChecker(INTERCEPT_A, 'WE', 0)
        result = checker.check(ORDER, wrong)
        self.assertTrue(result['matches_crib'])
        self.assertNotEqual(result['plaintext'],
                            'WETTERVORHERSAGEFOLGTAMMORGEN')

    def test_intercept_a_has_one_answer(self):
        # with the full crib, every valid offset only gives MCK
        attack = BombeSimulator(INTERCEPT_A, CRIB)
        self.assertEqual(attack.search_no_plugboard(orders=[ORDER]),
                         [(ORDER, 'MCK', 0)])

    def test_intercept_b_full_key_decrypts(self):
        attack = BombeSimulator(INTERCEPT_B, CRIB)
        stops = attack.run_menu(attack.menu(0), ORDER, ['AAA', 'PRA', 'ZZZ'])
        self.assertEqual(len(stops), 1)
        self.assertEqual(stops[0]['positions'], 'PRA')
        checker = CandidateChecker(INTERCEPT_B, CRIB, 0)
        result = checker.check(ORDER, 'PRA', stops[0]['pairs'])
        self.assertTrue(result['matches_crib'])
        self.assertEqual(result['plaintext'], 'WETTERVORHERSAGEFOLGTAMMORGEN')

    def test_search_matches_a_known_encryption(self):
        # encrypt something myself, then check the search finds my settings
        ciphertext = make_machine(positions='QEV').process_text('ATTACKATDAWN')
        attack = BombeSimulator(ciphertext, 'ATTACK')
        matches = attack.search_no_plugboard(orders=[ORDER], offsets=[0])
        self.assertIn((ORDER, 'QEV', 0), matches)


if __name__ == '__main__':
    unittest.main()
