from dice import DiceRoller, DiceError

def main():
    print("🎲 Dice Rolling Simulator")
    print("Enter dice in NdS format (e.g., 2d6 for two 6-sided dice)")
    roller = DiceRoller()

    while True:
        user_input = input("\nEnter dice (or 'quit' to exit): ").strip()

        if user_input.lower() in {"quit", "exit"}:
            print("Goodbye!")
            break

        try:
            result = roller.parse_and_roll(user_input)
            rolls_str = ", ".join(str(r) for r in result.rolls)
            print(f"Rolls: {rolls_str}")
            print(f"Total: {result.total}")
        except DiceError as exc:
            print(f"❌ {exc}")

if __name__ == "__main__":
    main()
