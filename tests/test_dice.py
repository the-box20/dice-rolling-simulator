import pytest
from dice import DiceRoller, DiceError

def test_single_die():
    roller = DiceRoller(seed=42)
    result = roller.roll(1, 6)
    assert 1 <= result.rolls[0] <= 6

def test_multiple_dice_sum():
    roller = DiceRoller(seed=1)
    result = roller.roll(3, 6)
    assert result.total == sum(result.rolls)

def test_parse_and_roll_valid():
    roller = DiceRoller(seed=5)
    result = roller.parse_and_roll("2d6")
    assert len(result.rolls) == 2
    assert all(1 <= r <= 6 for r in result.rolls)

def test_parse_and_roll_invalid():
    roller = DiceRoller()
    with pytest.raises(DiceError):
        roller.parse_and_roll("abc")
    with pytest.raises(DiceError):
        roller.parse_and_roll("2d0")
    with pytest.raises(DiceError):
        roller.parse_and_roll("0d6")
