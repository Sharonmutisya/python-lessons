# Python comes with a huge tool-box of ready-made code. Modules or library is a file of that code.
# You don't write it yourself, you just import it anduse it, like borrowing a tool.
#..import random..bringsin the random module, Pythondoesn't know what random means until you imort it.
#..random.randint..means from random module, usethe function randint, the dotmeans reach inside module.
#..randint(1,12)..picks a random number from 1 to 12,and both ends are included.
import random
show = random.randint(1,12)
print("Have watched", show, "episodes.")
tvs = ["Mobland", "Expendables", "Blacklist", "SafeHouse"]
pick = random.choice(tvs)
print("what to binge-watch next:", pick)
# More random tools.
#..random.shuffle(tvs)..mixes up thelist in place, so theoriginal order is lost.
#..random.sample(tvs,3)..picks 3 different items without repeats, it gives back a new list, and leaves ideas alone.
#..random.random()..gives a decimal number beteen 0 and 1.
import random
tvs = ["Mobland","Expendables", "Blacklist","Safe House","Money Heist", "Breaking Bad"]
random.shuffle(tvs)
print("Shuffled order:", tvs)
shows = random.sample(tvs, 3)
print("Some tvs are more excited than others:", shows)
print("Action with thrill are goated:", random.random())