import pyfiglet


def show_title_banner(mode):
    font = "standard" if mode == "normal" else "doom"
    print(pyfiglet.figlet_format("Expense Tracker", font=font))


def show_thank_you():
    print(pyfiglet.figlet_format("Thank You", font="larry3d"))
