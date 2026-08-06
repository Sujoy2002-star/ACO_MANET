"""
test_multiple_fant.py
"""

from multiple_fant import MultipleForwardAnts

manager = MultipleForwardAnts()

ants = manager.generate(
    0,
    19
)

print()

print("Generated Forward Ants")

print("------------------------")

for ant in ants:

    print(ant)

print()

print("Total =", len(manager))