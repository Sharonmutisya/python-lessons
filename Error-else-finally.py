#..else.. runs onlyif no error happens in try.
#..finally.. runs always, whether there was an error or not.its useful for tidying up.
try:
    number = int(input("If luck was a number, it would be:?"))
except ValueError:
    print("That number would be 52")
else:
    print(f"Right, we typed {number}")
finally:
    print("That's so great")