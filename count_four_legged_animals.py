"""
File: count_four_legged_animals.py
Author: Keona Truitt
Course: AD 325
Description:
This program counts how many animals in a list have exactly four legs.
"""

def count_four_legged_animals(animals):
    four_legged = {'lion', 'deer', 'elephant', 'horse', 'dog', 'cat'}

    count = 0

    for animal in animals:
        if animal in four_legged:
            count += 1

    return count

# Examples

# Example 1
animals = ['lion', 'monkey', 'deer', 'snake', 'elephant']
print("Example 1 Output:", count_four_legged_animals(animals))
# Expected: 3

# Example 2
animals = ['frog', 'horse', 'spider', 'ant']
print("Example 2 Output:", count_four_legged_animals(animals))
# Expected: 1



