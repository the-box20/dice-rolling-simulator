Dice Rolling Simulator 🎲

    A Python-based dice rolling simulator.
    Roll any number of dice with any number of sides, either interactively via CLI or programmatically using the engine. Perfect for tabletop games, RPGs, or testing probability.

Built with clean architecture:

    - Core engine is separate from CLI
    - Seeded randomness for deterministic testing
    - Fully testable and extendable

Features

    - Roll multiple dice at once (NdS notation, e.g., 3d6)
    - Seeded randomness for reproducible results
    - Provides individual rolls and total sum
    - Clear error messages for invalid input
    - Fully testable core engine

Extensible for:

    - Modifiers (2d6+3)
    - Advantage/disadvantage mechanics
    - Integration into tabletop RPG systems

Installation

Clone the repository:

git clone <repo-url>
cd Dice_Rolling_Simulator

Install dependencies (Pytest for testing):

pip install -r requirements.txt

How to Play (CLI)
    - python run_dice.py

The simulator itself has no external runtime dependencies.

File Structure
    Dice_Rolling_Simulator/
    ├─ dice.py                # Core dice engine
    ├─ run_dice.py            # CLI adapter
    ├─ tests/
    │  └─ test_dice.py        # Unit tests
    ├─ README.md