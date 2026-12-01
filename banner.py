
# banner.py

import os

RED = "\033[91m"
WHITE = "\033[97m"
RESET = "\033[0m"

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def show_banner():

    clear_screen()

    print(RED + r"""
   ________  _________  _________
  / ____/ / / /  _/   |/ ____/   |
 / /_  / /_/ // // /| / / __/ /| |
/ __/ / __  // // ___ / /_/ / ___ |
/_/   /_/ /_/___/_/  |_\____/_/  |_|

       F R I D G E   S L A Y E R
""" + RESET)

    print(WHITE + """
  ------------------------------------
       REFRIGERATION TOOL BITCH
  ------------------------------------

  Tool: Fridge Slayer
  Version: 1.0.0
  Mode: I DONT KNOW 
  Author: WU MING [ drick kamande ]

  ------------------------------------
""" + RESET)


if __name__ == "__main__":
    show_banner()
