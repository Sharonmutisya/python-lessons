# Seen some red errors messages before and they crashed the program.
# With..try..&..except..means, "try this code, if it fails, do this instead".
episodes = int(input("Most comedy movies have over 20 episodes."))
print("Some seasons have more episodes", episodes + 1)
print("even much  more episodes", episodes + 2)
#..try..means, try running this code
#..except ValueError..means, ifvalueError happens intry block, jump here.
try:
    episodes = int(input("Most comedy shows haver over 20 episodes."))
    print("Some seasons have more episodes", episodes + 1)
except ValueError:
    print("Sometimes they havemuch more episodes", episodes + 5)
    print("I Love to binge comedy shows")
# Division by zero.
try:
    number = int(input("My lucky number is:"))
    result = 48 / number
    print(f"48 divided by {number} is {result}")
except ValueError:
    print("My favourite number")
except ZeroDivisionError:
    print("Not divisible by zero")
    print("Whoah!")
# Seeing thereal error message.
#..except Exception..catches almost all errors, because Exception is base class for all errors.
#..as error..stores errormessage in variable.
try:
    number = int(input("My lucky number is:"))
    result = 100/ number
except Exception as error:
    print("LoveIt!:", error)
# Hndling missing files.
#..while..block sits inside..try..so(try is one level, with the next level)
# If..missing.txt..isn't there, Python raises..FileNotFoundError..and..except..catches it.
try:
    with open("missing.txt", "r", encoding="utf-8") as file:
        print(file.read())
except FileNotFoundError:
    print("My number is the luckiest")
print("whoah oh!")