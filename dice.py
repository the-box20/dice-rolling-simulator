import random
import re
from dataclasses import dataclass
from typing import List, Optional, Tuple

class DiceError(ValueError):
    """Raised when dice notation or parameters are invalid."""


@dataclass
class RollResult:
    rolls: List[int]
    total: int


class DiceRoller:
    """
    Dice rolling engine.
    Supports rolling multiple dice of arbitrary sides.
    """

    DICE_NOTATION_RE = re.compile(r"^(\d+)d(\d+)$")

    def __init__(self, seed: Optional[int] = None):
        self._rng = random.Random(seed)

    def roll(self, num_dice: int, sides: int) -> RollResult:
        if num_dice <= 0:
            raise DiceError("Number of dice must be positive")
        if sides <= 0:
            raise DiceError("Number of sides must be positive")

        rolls = [self._rng.randint(1, sides) for _ in range(num_dice)]
        return RollResult(rolls=rolls, total=sum(rolls))

    def parse_and_roll(self, notation: str) -> RollResult:
        """
        Parse dice notation like '2d6' and roll.
        """
        match = self.DICE_NOTATION_RE.fullmatch(notation.strip())
        if not match:
            raise DiceError("Invalid dice notation. Use format NdS, e.g., 2d6")

        num_dice, sides = map(int, match.groups())
        return self.roll(num_dice, sides)
