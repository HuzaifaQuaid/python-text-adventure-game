# Huzaifa
# CSS-225
# Module for combat and skill checks

import random

def stealth_attack():
    """Simulates a stealth attack. Returns True if successful."""
    success = random.random() > 0.3  # 70% success rate
    if success:
        print("You take down the guard silently.")
    else:
        print("You trip an alarm! Guards are coming!")
    return success