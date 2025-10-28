import itertools
import math

def base_validation(threshold: int, sides: int = 100) -> bool:
    if not 0 <= threshold <= sides:
        raise ValueError(f"Threshold must be between 0 and {sides}.")
    return threshold != 0  # Return False if threshold == 0

def prob_pass_skill_d100(threshold: int) -> float:
    if not base_validation(threshold):
        return 0

    return threshold / 100

def prob_pass_skill_disadvantage_2d100(threshold: int) -> float:
    if not base_validation(threshold):
        return 0

    total = 0
    successes = 0
    for hundreds1, hundreds2 in itertools.product(range(100), repeat=2):
        roll = max(hundreds1, hundreds2)

        if hundreds1 == 0 or hundreds2 == 0:
            roll = 100

        total += 1
        if roll <= threshold:
            successes += 1

    print("disadvantage (2d100)", threshold, successes / total)
    return successes / total


def prob_pass_skill_disadvantage_3d10(threshold: int) -> float:
    if not base_validation(threshold):
        return 0

    total = 0
    successes = 0
    for tens1, tens2, units in itertools.product(range(10), repeat=3):
        roll = 10 * max(tens1, tens2) + units

        # Handle 100 separately
        if (tens1 == 0 or tens2 == 0) and units == 0:
            roll = 100

        total += 1
        if roll <= threshold:
            successes += 1

    print("disadvantage (coc)", threshold, successes / total)
    return successes / total

def prob_pass_skill_advantage_2d100(threshold: int) -> float:
    if not base_validation(threshold):
        return 0

    total = 0
    successes = 0
    for hundreds1, hundreds2 in itertools.product(range(100), repeat=2):
        roll = min(hundreds1, hundreds2)

        if hundreds1 == 0:
            roll = hundreds2

        if hundreds2 == 0:
            roll = hundreds1

        if roll == 0:
            roll = 100


        total += 1
        if roll <= threshold:
            successes += 1

    print("advantage (2d100)", threshold, successes / total)
    return successes / total

def prob_pass_skill_advantage_3d10(threshold: int) -> float:
    if not base_validation(threshold):
        return 0

    total = 0
    successes = 0
    for tens1, tens2, units in itertools.product(range(10), repeat=3):
        roll = 10 * min(tens1, tens2) + units

        # Handle 100 separately
        if tens1 == 0 and units == 0:
            roll = 10 * tens2

        if tens2 == 00 and units == 0:
            roll = 10 * tens1

        if roll == 0:
            roll = 100

        total += 1
        if roll <= threshold:
            successes += 1

    print("advantage (coc)", threshold, successes / total)
    return successes / total

def prob_pass_skill_hard(threshold: int) -> float:
    if not base_validation(threshold):
        return 0
    half = math.floor(threshold / 2);

    return max(half, 1) / 100