from __future__ import annotations

import sys
from typing import List, Optional

from .ballplayer import BallPlayer, BasketballPlayer, FootballPlayer
from .charts import (
    chart_counts_leaf,
    chart_counts_level1,
    chart_endorsements,
    chart_salary_leaf,
    chart_salary_level1,
)
from .search import find_by_name_exact, find_by_name_fuzzy
from .stats import counts, endorsements, football_touchdowns_sorted, hockey_goals_sorted
from .utils import load_athletes_from_file, save_athletes_to_file


def _prompt_int(prompt: str, lo: int, hi: int) -> int:
    while True:
        raw = input(prompt).strip()
        if raw.isdigit():
            val = int(raw)
            if lo <= val <= hi:
                return val
        print(f"Invalid input. Enter a number between {lo} and {hi}.")


def handle_load() -> tuple[list, str]:
    filename = input("Enter the filename to load (default: data/athletes.txt): ").strip() or "data/athletes.txt"
    athletes = load_athletes_from_file(filename)
    print(f"Loaded {len(athletes)} athletes from '{filename}'.")
    return athletes, filename


def handle_stats(athletes: list) -> None:
    c = counts(athletes)
    print("\nStatistics:")
    print("----------------")
    print(f"{c['Total']} athletes")
    print(f"{c['HockeyPlayer']} Hockey Players")
    print(f"{c['BallPlayer']} Ball Players ({c['BasketballPlayer']} Basketball and {c['FootballPlayer']} Football Players)")
    print(f"{c['Swimmer']} Swimmers")

    print("\nEndorsements:")
    print("----------------")
    e = endorsements(athletes)
    if not e:
        print("(none)")
    else:
        for brand in sorted(e):
            print(f"{brand} ({e[brand]})")

    print("\nGoals scored:")
    print("----------------")
    for goals, name in hockey_goals_sorted(athletes):
        print(f"{goals} {name}")

    print("\nTouchdowns:")
    print("----------------")
    tds = football_touchdowns_sorted(athletes)
    if not tds:
        print("(none)")
    else:
        for td, name in tds:
            print(f"{td} {name}")


def handle_delete(athletes: list) -> None:
    query = input("Enter the name of the athlete to delete: ").strip()

    # Use fuzzy search (case-insensitive + partial)
    matches = find_by_name_fuzzy(athletes, query)

    if not matches:
        print(f"No athlete found matching '{query}'.")
        return

    # If multiple matches, force a selection (safe)
    if len(matches) > 1:
        print("Multiple matches found:")
        for i, a in enumerate(matches, start=1):
            print(f"{i}. {a.name}")
        pick = _prompt_int("Pick a number to delete: ", 1, len(matches))
        target = matches[pick - 1]
    else:
        target = matches[0]

    confirm = input(f"Delete '{target.name}'? (yes/no): ").strip().lower()
    if confirm == "yes":
        athletes.remove(target)
        print(f"Deleted '{target.name}'.")
    else:
        print("Deletion cancelled.")


def handle_save(athletes: list, current_filename: Optional[str]) -> str:
    filename = current_filename or (input("Enter filename to save to (default: data/athletes.txt): ").strip() or "data/athletes.txt")
    confirm = input(f"Are you sure you want to overwrite '{filename}'? (yes/no): ").strip().lower()
    if confirm == "yes":
        save_athletes_to_file(athletes, filename)
        print(f"Saved {len(athletes)} athletes to '{filename}'.")
        return filename
    print("Save cancelled.")
    return filename


def handle_athlete_info(athletes: list) -> None:
    query = input("Enter the name of the athlete: ").strip()
    matches = find_by_name_fuzzy(athletes, query)

    if not matches:
        print(f"No athlete found matching '{query}'.")
        return

    if len(matches) == 1:
        a = matches[0]
        a.printStats()
        if isinstance(a, BallPlayer) and getattr(a, "endorsement", None):
            a.printEndorsement()
        return

    print("Multiple matches found:")
    for i, a in enumerate(matches, start=1):
        print(f"{i}. {a.name}")

    pick = _prompt_int("Pick a number: ", 1, len(matches))
    a = matches[pick - 1]
    a.printStats()
    if isinstance(a, BallPlayer) and getattr(a, "endorsement", None):
        a.printEndorsement()


def handle_charts(athletes: list) -> None:
    while True:
        print("\nDisplay Chart:")
        print(" 1. Number of Athletes (level 1)")
        print(" 2. Number of Athletes (leaf level)")
        print(" 3. Athletes Salaries (level 1)")
        print(" 4. Athletes Salaries (leaf level)")
        print(" 5. Endorsements")
        print(" 6. Back to Main Menu")

        choice = _prompt_int("Select an option (1–6): ", 1, 6)
        if choice == 1:
            chart_counts_level1(athletes)
        elif choice == 2:
            chart_counts_leaf(athletes)
        elif choice == 3:
            chart_salary_level1(athletes)
        elif choice == 4:
            chart_salary_leaf(athletes)
        elif choice == 5:
            chart_endorsements(athletes)
        elif choice == 6:
            return


def main() -> None:
    athletes: List[object] = []
    current_filename: Optional[str] = None

    print("==========================================")
    print("     Welcome to the Athlete Manager App    ")
    print("==========================================")
    print("This program allows you to manage and analyze")
    print("a database of athletes from various sports.")
    print("==========================================")

    while True:
        print("\n1. Load File")
        print("2. Print Stats")
        print("3. Delete Athlete")
        print("4. Save File")
        print("5. Athlete Info")
        print("6. Display Chart")
        print("7. Exit")

        choice = _prompt_int("Which option would you like to select: ", 1, 7)

        if choice == 1:
            athletes, current_filename = handle_load()
        elif choice == 2:
            if not athletes:
                print("No athletes loaded. Please load a file first.")
            else:
                handle_stats(athletes)
        elif choice == 3:
            if not athletes:
                print("No athletes loaded. Please load a file first.")
            else:
                handle_delete(athletes)
        elif choice == 4:
            if not athletes:
                print("No athletes loaded. Please load a file first.")
            else:
                current_filename = handle_save(athletes, current_filename)
        elif choice == 5:
            if not athletes:
                print("No athletes loaded. Please load a file first.")
            else:
                handle_athlete_info(athletes)
        elif choice == 6:
            if not athletes:
                print("No athletes loaded. Please load a file first.")
            else:
                handle_charts(athletes)
        elif choice == 7:
            print("Exiting program. Goodbye!")
            sys.exit(0)


if __name__ == "__main__":
    main()
