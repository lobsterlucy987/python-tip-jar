from __future__ import annotations


def money(x: float) -> str:
    return f"${x:,.2f}"


def get_float(prompt: str) -> float:
    while True:
        raw = input(prompt).strip().replace(",", "")
        try:
            value = float(raw)
            if value < 0:
                raise ValueError
            return value
        except ValueError:
            print("Please enter a valid non-negative number.")


def get_int(prompt: str) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
            if value <= 0:
                raise ValueError
            return value
        except ValueError:
            print("Please enter a valid positive integer.")


def main() -> None:
    bill = get_float("Bill amount: ")
    tip_percent = get_float("Tip percent (e.g., 18): ")
    people = get_int("Number of people to split: ")

    tip = bill * (tip_percent / 100.0)
    total = bill + tip
    per_person = total / people

    print("\n--- Summary ---")
    print(f"Bill:       {money(bill)}")
    print(f"Tip ({tip_percent:g}%): {money(tip)}")
    print(f"Total:      {money(total)}")
    print(f"Per person: {money(per_person)}")


if __name__ == "__main__":
    main()
