from termcolor import cprint
from termcolor import colored

# Test regular colored text
print(colored("This is red text", "red"))
print(colored("This is green text", "green"))
print(colored("This is yellow text", "yellow"))

# Test highlighted text
print(colored("Yellow text on blue background", "yellow", "on_blue"))

# Test bold and underline
print(colored("Bold text", "cyan", attrs=['bold']))
print(colored("Underlined text", "magenta", attrs=['underline']))

# Test cprint (prints directly)
cprint("This is printed in red using cprint!", "red")
cprint("Everything is working!", "green")
