import random

class Pet:
    def __init__(self, name):
        self.name = name
        self.happiness = 50
        self.gladness = 50
        self.food = 50
        self.alive = True

    def to_play(self):
        print("Time to play")
        self.happiness += 1
        self.gladness -= 2
        self.food -= 1

    def to_sleep(self):
        print("I will sleep")
        self.gladness += 3
        self.food -= 1

    def to_eat(self):
        print("Lunch time")
        self.food += 3
        self.happiness += 1
        self.gladness -= 1

    def check_alive(self):
        if self.gladness <= 0:
            print(f"{self.name} is too sad...")
            self.alive = False
        elif self.food <= 0:
            print(f"{self.name} starved...")
            self.alive = False

    def end_of_day(self):
        print(f"Gladness = {self.gladness}")
        print(f"Happiness = {self.happiness}")
        print(f"Food = {self.food}")
        print("-" * 35)

    def live(self, day):
        print(f"\nDay {day + 1} of {self.name}'s life")

        # Randomly choose 1 or 2 actions
        actions_today = random.randint(1, 2)

        for action_number in range(actions_today):
            if not self.alive:
                break

            action = random.choice(["play", "sleep", "eat"])

            if action == "play":
                self.to_play()
            elif action == "sleep":
                self.to_sleep()
            elif action == "eat":
                self.to_eat()

            self.check_alive()

        if self.alive:
            print(f"End of Day {day + 1}")
        self.end_of_day()


# Create pet
Murzik = Pet("Murzik")

print("Starting stats:")
print("Gladness:", Murzik.gladness)
print("Happiness:", Murzik.happiness)
print("Food:", Murzik.food)
print("=" * 35)

# 30 days simulation
for day in range(30):
    if not Murzik.alive:
        break
    Murzik.live(day)
