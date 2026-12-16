class pet:
    print("I am a pet! Im in your simple class!")

pet_object = pet()


class petprofile:
    category = "pet"

    def __init__(self, name, animal_type, age, favorite_food):
        self.name = name
        self.animal_type = animal_type
        self.age = age
        self.favorite_food = favorite_food


print(f"Category: {petprofile.category}")
pet1 = petprofile("Tony", "dog", 5, "treats")  
pet2 = petprofile("KitKat", "cat", 5, "cat food")

print(f"The category of pet 1 is: {pet1.category}")
print(f"The category of pet 2 is also the category of pet 1: {pet2.category}")

print(f"{pet1.name} is a {pet1.animal_type} and his favorite food is {pet1.favorite_food}")
print(f"{pet2.name} is a {pet2.animal_type} and his favorite food is {pet2.favorite_food}")



