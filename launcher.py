from pathlib import Path
import subprocess
import sys

BASE_DIR = Path(__file__).resolve().parent

TASKS = {
    "1": ("Hangman Game", BASE_DIR / "Task1" / "hangman.py"),
    "2": ("Stock Portfolio Tracker", BASE_DIR / "Task2" / "portfolio.py"),
    "3": ("Automated File Organizer", BASE_DIR / "Task3" / "Automated file organizer & cleanup utility.py"),
    "4": ("Rule-Based FAQ Chatbot", BASE_DIR / "Task4" / "chatbot.py"),
}


def run_task(name: str, script_path: Path) -> None:
    if not script_path.is_file():
        print(f"\nError: Script not found at '{script_path}'.")
        return

    print(f"\n{'=' * 50}")
    print(f"Launching {name}...")
    print(f"{'=' * 50}\n")

    try:
        subprocess.run(
            [sys.executable, str(script_path)],
            cwd=script_path.parent,
            check=False,
        )
    except KeyboardInterrupt:
        print("\nTask interrupted.")
    except OSError as exc:
        print(f"\nFailed to run '{script_path.name}': {exc}")

    print(f"\n{'=' * 50}")
    print(f"Finished {name}.")
    print(f"{'=' * 50}")


def main() -> None:
    while True:
        print("\n=== Datheon Python Internship Tasks ===")
        for key, (name, _) in TASKS.items():
            print(f"  {key}. Task{key} - {name}")
        print("  0. Exit")

        try:
            choice = input("\nSelect a task to run (0-4): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting launcher.")
            break

        if choice == "0" or choice.lower() in {"q", "quit", "exit"}:
            print("Goodbye!")
            break

        task = TASKS.get(choice)
        if task is None:
            print("Invalid selection. Please enter a number from 0 to 4.")
            continue

        if choice == "3":
            confirm = input(
                "This will organize files inside '~/Downloads'. Continue? (y/n): "
            ).strip().lower()
            if confirm != "y":
                print("Cancelled.")
                continue

        run_task(*task)


if __name__ == "__main__":
    main()
