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