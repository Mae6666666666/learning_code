import json

class Zoo:
    one_animal = []

    def logging_in(self):
        give_email = input("Enter your email address: ")
        at_sign = 0
        for letter in give_email:
            if letter == "@":
                at_sign += 1
        if at_sign == 0:
            print("Please enter a valid email address.")
        else:
            print("Logging in")



    def booking_or_viewing(self):
        book_or_view = input("Booking (b) or viewing (v)?: ")
        if book_or_view == "b":
            with open("zoo.json", "a") as zoo_booking:
                give_animal_name = input("Enter animal's name: ")
                give_species = input("Enter animal's species: ")
                give_age = input("Enter animal's age: ")
                give_height = input("Enter animal's height: ")
                give_weight = input("Enter animal's weight: ")
                give_dietary = input("Enter animal's dietary: ")
                self.one_animal.append(give_animal_name)
                self.one_animal.append(give_species)
                self.one_animal.append(give_age)
                self.one_animal.append(give_height)
                self.one_animal.append(give_weight)
                self.one_animal.append(give_dietary)
                json.dump(self.one_animal, zoo_booking)
        elif book_or_view == "v":
            with open("zoo.json", "r") as zoo_booking:
                print(zoo_booking.read())
        else:
            print("Invalid booking option. Try again.")

zoo = Zoo()
zoo.logging_in()
zoo.booking_or_viewing()




