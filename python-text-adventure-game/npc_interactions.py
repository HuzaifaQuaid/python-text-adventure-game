# Huzaifa
# CSS-225
# Module for NPC interactions

from random import choice

def ripperdoc():
    """Interaction with the ripperdoc in the clinic."""
    responses = [
        "\nRipperdoc: 'The Corp Syndicate’s hunting you. Stay low, kid.'",
        "\nRipperdoc: 'That implant of yours... it’s not standard issue. Who are you?'",
        "\nRipperdoc: 'I patched you up, but you owe me credits. Don't forget it.'"
    ]
    print(choice(responses))

def syndicate_informant():
    """Interaction with a shady informant."""
    print("\nInformant: 'The Black Lattice is a myth. Walk away if you know what's good for you.'")