"""
File: test_count_four_legged_animals.py
Author: Keona Truitt
Course: Data Structures
Description:
Unit tests for counting animals with four legs.
"""

import unittest
from count_four_legged_animals import count_four_legged_animals

class TestCountFourLeggedAnimals(unittest.TestCase):

   # -------- Normal Cases --------
   def test_normal_case_1(self):
       animals = ['lion', 'monkey', 'deer', 'snake', 'elephant']
       self.assertEqual(count_four_legged_animals(animals), 3)

   def test_normal_case_2(self):
       animals = ['dog', 'cat', 'horse']
       self.assertEqual(count_four_legged_animals(animals), 3)

   def test_normal_case_3(self):
       animals = ['lion', 'parrot', 'dog']
       self.assertEqual(count_four_legged_animals(animals), 2)

   # -------- Edge Cases --------
   def test_empty_list(self):
       animals = []
       self.assertEqual(count_four_legged_animals(animals), 0)

   def test_no_four_legged(self):
       animals = ['snake', 'worm', 'spider']
       self.assertEqual(count_four_legged_animals(animals), 0)

   def test_all_four_legged(self):
       animals = ['lion', 'deer', 'dog', 'cat']
       self.assertEqual(count_four_legged_animals(animals), 4)

if __name__ == "__main__":
   unittest.main()



