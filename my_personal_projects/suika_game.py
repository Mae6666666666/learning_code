import random

class Suika:
    def __init__(self):
        self.fruit_drop = ["blueberry", "strawberry", "banana", "orange"]

        self.columns = {
            "l": [],
            "m": [],
            "r": []
        }

        self.max_height = 5

    def up_next(self):
        while True:
            user_current_fruit = random.choice(self.fruit_drop)
            print(f"current fruit: {user_current_fruit}")
            where_to_place = input("Where do you want to place the fruit? left(l) middle(m) right(r) end(x): ")

            if where_to_place not in ["l", "m", "r"]:
                print("Oops! Not a valid choice.")

            if len(self.columns[where_to_place]) == self.max_height:
                print("This column is full!")

            else:
                self.columns[where_to_place].append(user_current_fruit)

            self.columns[where_to_place].append(user_current_fruit)
            print(f"Placed {user_current_fruit} in column {where_to_place}.")

    def display_board(self):
        print("\n--- Board ---")
        for level in range(self.max_height - 1, -1, -1):
            row = []
            for col in ["l", "m", "r"]:
                if level < len(self.columns[col]):
                    row.append(self.columns[col][level])
                else:
                    row.append("   -   ")
            print(row)
        print("-------------")


suika = Suika()
suika.up_next()
suika.display_board()



