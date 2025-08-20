# Huzaifa
# CSS-225
# Main game file for Neon Ghost

from npc_interactions import ripperdoc, syndicate_informant
from combat import stealth_attack

def main():
    print("\n=== NEON GHOST ===")
    print("You wake up in a dimly lit clinic, your mind a haze of static and fragmented memories.")
    print("A message flashes on your neural implant: 'FIND THE BLACK LATTICE.'\n")

    # Chapter 1: The Clinic
    ripperdoc()

    choice = input("\nDo you try to hack the terminal? (y/n): ").lower()
    if choice == 'y':
        print("\nYou access the terminal. A bounty alert flashes: 'WANTED: NEON GHOST'")
    else:
        print("\nYou decide to lay low and avoid the terminal.")

    print("\nYour journey begins...")
    # The rest of your game story would go here

if __name__ == "__main__":
    main()