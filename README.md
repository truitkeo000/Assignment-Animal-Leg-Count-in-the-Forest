# Count Four-Legged Animals

## Overview

In this project, I wrote a Python function that counts how many animals in a list have exactly four legs.

The function goes through the list and returns the total number of animals that match.

---

## Problem

We are given:

animals → a list of animal names

The goal is to count how many of these animals have exactly four legs.

## Approach

I created a set of animals that have four legs.

Then I loop through the list of animals and check if each animal is in that set.

If it is, I increase the count.

This keeps the solution simple and efficient.

## Clarifying Questions

Before solving, I thought about:

Are animal names always lowercase? (assumed yes)
Can there be duplicate animals? (yes)
Can the list be empty? (yes)
Are all animals from the given categories? (assumed yes)

## Test Cases

I used Python’s unittest to test my code.

## Normal Cases

- List with a mix of animals
- List with only four-legged animals
- List with some matching and some not

## Edge Cases

- Empty list
- No four-legged animals
- All animals are four-legged

## Time and Space Complexity

Time Complexity: O(n)
Space Complexity: O(1)

## Files

- count_four_legged_animals.py → main solution
- test_count_four_legged_animals.py → unit tests
- flowchart.md → simple diagram of how the algorithm works

## Notes

This problem helped me practice:

- using loops and conditionals
- working with sets
- writing unit tests
- thinking about edge cases



