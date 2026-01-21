#Sets - Exercise

#1. Check if ‘Eric’ and ‘John’ exist in friends
#2. combine or add the two sets
#3. Find names that are in both sets
#4. find names that are only in friends
#5. Show only the names who only appear in one of the lists
#6. Create a new cars-list without duplicates

friends = {'John','Michael','Terry','Eric','Graham'}
my_friends = {'Reg','Loretta','Colin','John','Graham'}
cars =['900','420','V70','911','996','V90','911','911','S','328','900']

def first_question():
    print('Eric' in friends)
    print('John' in friends)

def second_question():
    # this union combines these two lists together but also gets rid of the extra names in them like if there is a John in
    # both lists already. How coollll
    big_friends = friends.union(my_friends)
    print(big_friends)

def third_question():
    for name in friends:
        if name in my_friends:
            print(name)


def fourth_question():
    big_friends = friends.union(my_friends)
    for name in big_friends:
        if name in friends:
            print(name)

def fifth_question():
    big_friends = friends.union(my_friends)
    print(big_friends)

def sixth_question():
    new_cars = cars.copy()
    new_cars.sort()
    for car in new_cars:
        if car == car:
            new_cars.remove(car)
    print(new_cars)

# instead of doing allat on question 6, set is used so it goes thru the cars list and only keeps the non
# duplicated items.
cars_no_dupl =set(cars)


# this shows the unique names in both of these lists
print(my_friends ^ friends)



