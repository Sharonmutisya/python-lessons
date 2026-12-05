# Story idea generator.
# GOAL:Each time you press Enter, the program mixes a character pair, place,problem and lesson into episode idea.
import random
characters = ["Zip", "Flick", "Baby", "ShepherdDog"]
places = ["at the Playhouse in the Backyard", "on a rainy Rooftop", "in a Jungle forest", "at the Beach"]
activities = ["Flying a kite", "bulding castles in the sand", "run Races", "Dancing in the rain", "Colouring", "playing Word games"]
def make_idea():
    hero, friend = random.sample(characters, 2)
    idea = {
        "hero": hero,
        "friend": friend,
        "places": random.choices(places),
        "activities": random.choices(activities),
    }
    return idea
def idea_to_text(idea):
    return (
        f"{idea['hero']} and {idea['friend']} are {idea['places']}."
        f"{idea['hero']} {idea['activities']}."
        f"Exiting activities: {idea['activities']}."
    )
def save_idea(text):
    with open("favourite_ideas.txt", "a", encoding="utf-8") as file:
        file.write(text + "\n")
        print("Saved!")
def main():
    print("Genius ideas")
    while True:
        idea = make_idea()
        text = idea_to_text(idea)
        print()
        print("Spotlight", text)
        choice = input("[Enter] new idea, [s] save, [q] quit:") .strip().lower()
        if choice == "s":
            save_idea(text)
        elif choice == "q":
            print("This is so creative.")
            break
        main()