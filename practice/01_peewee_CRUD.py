from helper_functions import clear_screen
clear_screen()

# ===========
# PEEWEE CRUD
# ===========
from peewee import *

# 1. CREATE A PEEWEE MODEL AND SQLITE DATABASE
# Create a SQLite Database called cats.db through peewee

# 3. OVERRIDE THE CREATE FUNCTION
# Override the create function to make sure that every cat_name and
# owner_name gets stored as a capitalized version. (e.g. "max" or "MAX" should
# be stored as "Max") Don't stop anything from being created, just make it so
# the first letter is capitalized and that it is stored without leading or
# trailing spaces.
'''
It should have the following columns:
    - cat_id (the primary key)
    - cat_name
    - cat_age
    - owner_name
'''
db= SqliteDatabase("cats.db")
class Cats(Model):
    cat_id = AutoField(primary_key = True)
    cat_name = CharField()
    cat_age = IntegerField()
    owner_name = CharField()

    class Meta:
        database = db
    
    @classmethod
    def create(cls, **innerdata):

        catName = innerdata["cat_name"].capitalize()
        ownerName = innerdata["owner_name"].capitalize()

        fixed_item = super().create(**innerdata)

        print(f"Cat's name is {fixed_item.cat_name}")
        print(f"Owner's name is {fixed_item.owner_name}")
        print()
        return fixed_item

    def get_info(self):
        return f"Cat's Name: {self.cat_name} | Cat's Age: {self.cat_age} | Owner's Name: {self.owner_name}"



db.connect()
db.create_tables([Cats])

# 2. CREATE A ROW USING INPUTS
# Ask the user for inputs for the cat_name, owner_name, and age to create new rows
# in the database
def add_cat():
    name_input = input("What is the cat name: ")
    print()
    owner_name_input = input("What is the owner's name: ")
    print()
    age_input = int(input("What is the cat's age: "))
    print()

    Cats.create(cat_name = name_input, cat_age = age_input, owner_name =owner_name_input)



# 4. ADD A GET_INFO METHOD TO THE CAT CLASS
# In your Cat class, add a method called "get_info" that returns the
# cat's name, owner name and age in a nicely formatted string.



# 5. MAKE A MENU AND ADD A READ OPTION
# Make a menu. Option 1 is to add a new cat (for what you did in #1)
# Option 2 is to see all cats. When option 2 is selected, make it so that the
# cats print out in reverse alphabetical order by cat_name. The menu should
# repeat until the user enters "exit"
while True:
    print("Main Menu")
    print("1. Add a new cat")
    print("2. See all cats")
    print("3")
    print("4")
    print("5")
    print()

    user_input = input("Choose a number: ")

    if user_input == "1":
        add_cat()
        print()
        continue
    elif user_input == "2":
        for cats in Cats.select().order_by(Cats.cat_name):
            print(cats.get_info())
        continue
    elif user_input == "3":
        search_name = input("Please enter the name of the owner: ").strip().capitalize()
        cats = Cats.select().where(Cats.owner_name == search_name)
        if cats:
            print(f"{search_name}'s cat")
            for cat in cats:
                print(cat.get_info())
        else:
            print("The name is cannot be found.")
    elif user_input == "4":
        youngest_cat = Cats.select().order_by(Cats.cat_age).first()
        print(youngest_cat.get_info())
        print()
    elif user_input == "5":
        userinput_id = input("Enter the cat's id: ")
        new_name = input("Enter a new name for the cat: ")
        target_cat = Cats.get(Cats.cat_id == userinput_id) # get is used for one value
        target_cat.cat_name = new_name
        target_cat.save()
    elif user_input =="6":
        delete_id = input("Enter the cat's id: ")
        delete_cat = Cats.get(Cats.cat_id == delete_id)
        deleted_name = delete_cat.cat_name
        delete_cat.delete_instance()
        print(f"{deleted_name} was deleted")

    else:
        print("invalid input, try again.")
        continue
        


# 6. READ A SPECIFIC SUBSET (OPTION 3)
# Add option 3. Option 3 should ask for an owner's name. If the owner name
# exists, make it show all the cats with that owner_name. If the owner_name
# doesn't exist in the database, display a message that that owner couldn't be
# found, and go back to the menu.



# 6. FIND THE YOUNGEST CAT (OPTION 4)
# Add option 4. Option 4 should display the the get_info of the youngest cat 
# in the database. For simplicity, if there is a tie for the youngest, you 
# can just display one. (If you want a little extra challenge, feel free to
# try and write code that accounts for a tie for youngest age)


# 7. UPDATE A ROW  (OPTION 5)
# Add option 5. Enter a cat's id to get it, then enter a new name, and save
# that name. For time's sake you can assume the Id entered will always be valid


# 8. DELETE A ROW (OPTION 6)
# Add option 6. Enter a cat's id to get it, then delete it. Print out a
# message that it was deleted.
