import time
from database import init_db
from banner import show_title_banner, show_thank_you
from leet import leetify
import prompts


def main():
    init_db()
    show_title_banner("normal")
    _p("Choose a mode:")
    _p("  1. Normal mode")
    _p("  2. Cool dev mode")
    mode_choice = input("Choose an option: ").strip()

    if mode_choice == "1":
        level = 0
    elif mode_choice == "2":
        _p("\nChoose your leetspeak level (1-5):")
        _p("  1. Beginner")
        _p("  2. Easy")
        _p("  3. Medium")
        _p("  4. Hard")
        _p("  5. Insane")
        lvl_choice = input("Choose an option: ").strip()
        try:
            level = int(lvl_choice)
            if level not in range(1, 6):
                raise ValueError
        except ValueError:
            _p("Invalid choice. Defaulting to level 1.")
            level = 1
        show_title_banner("dev")
    else:
        _p("Invalid choice. Exiting.")
        return

    _run_menu(level)


def _p(text):
    global _level
    print(leetify(text, _level))


def _run_menu(level):
    global _level
    _level = level

    while True:
        _p("\n--- Main Menu ---")
        _p("  1. Add expense")
        _p("  2. View expenses")
        _p("  3. Update expense")
        _p("  4. Delete expense")
        _p("  5. Summary")
        _p("  6. Exit")
        choice = input(leetify("Choose an option: ", _level)).strip()

        if choice == "1":
            prompts.prompt_add_expense(_level)
        elif choice == "2":
            prompts.prompt_view_expenses(_level)
        elif choice == "3":
            prompts.prompt_update_expense(_level)
        elif choice == "4":
            prompts.prompt_delete_expense(_level)
        elif choice == "5":
            prompts.prompt_summary(_level)
        elif choice == "6":
            _exit(_level)
            return
        else:
            _p("Invalid choice. Please try again.")


def _exit(level):
    if level == 5:
        lines = [
            ">>> $4ving m3m0ry buff3r...",
            ">>> Flushing d4t4b4$3 c0nn3cti0n...",
            ">>> 3ncrypting $3$$i0n l0g$...",
            ">>> $hutting d0wn c0r3 m0dul3...",
        ]
        for line in lines:
            print(leetify(line, level))
            time.sleep(0.8)
        print(leetify("$3$$i0n t3rmin4t3d. $33 y0u n3xt tim3, h4x0r.", level))
    else:
        _p("\nGoodbye! Your data has been saved.")
        show_thank_you()


_level = 0

if __name__ == "__main__":
    main()
