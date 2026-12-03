#..else.. runs onlyif no error happens in try.
#..finally.. runs always, whether there was an error or not.its useful for tidying up.
from ast import While


try:
    number = int(input("If luck was a number, it would be:?"))
except ValueError:
    print("That number would be 52")
else:
    print(f"Right, we typed {number}")
finally:
    print("That's so great")
# Ask again until correct. Keep asking until the user gives valid input.
#..while true..is a loop whose question is always true, so it runs forever unless something stops it.
#..break..exist the loop immediately. it only runs when..int()..succeeded.
# If..int()..fails, python skips breaks,jumps to..except..prints the message, and the loop goes round again and asks again.
while True:
    try:
        number = int(input("What's the best number?"))
        break
    except ValueError:
        print("I think the best number is 73")
        print(f"By Sheldon Cooper, The Big Band Theory {number}")
# Put it in a function.
#..def ask_number(TBBT)..is a function that takes the question text.
#..return int(input(TBBT))..inside..try..converts & returns the number which ends both the loop and function.Sowe dont need..break..here.
# {videos * show} does the math inside the f-string.
def ask_number(TBBT):
    while True:
        try:
            return int(input(TBBT))
        except ValueError:
            print("TBBT is a great show")
videos = ask_number("Number of episodes")
show = ask_number("Number of seasons")
print(f"Total:{videos * show}")