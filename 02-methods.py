from datetime import datetime

class Person:
    def __init__(self, name, age, favourite_colour):
        self.name = name
        self.age = age
        self.favourite_colour = favourite_colour
        
    def introduce(self):
        print(f"Hello, my name is {self.name} and I am {self.age} years old and my favourite colour is {self.favourite_colour}.")
        
person1 = Person("Kevin", 23, "yellow")
person1.introduce()

person2 = Person("Cindy", 19, "pink")
person2.introduce()

class User:
    def __init__(self, username, email, password):
        self.username = username
        self._email = email # protected attribute (starts with one underscore. Private attributes start with two.)
        self.password = password
        
    def log_in(self):
        ...
        print(f"{self.username} is logged in.") 
        
    def log_out(self):
        ...
        print(f"{self.username} is logged out.")
        
    def say_hi_to(self, other_user):
        print(f"Hello, {other_user.username}. I'm {self.username}")
    
# "Java-style" examples of getter and setter methods
    def get_email(self):
        print(f"Email accessed at {datetime.now()}")
        return self._email
        
    def set_email(self, new_email):
        if "@" not in new_email: # validation in a setter method
            print("Invalid Email.")
        else:
            self._email = new_email

        
user1 = User("kevinotah", "otahkevin@gmail.com", "kevinotah")
user1.log_in()

user2 = User("Kingsly", "kingsly@gmail.com", "kingsly")
user2.say_hi_to(user1)

print(user1.password)

print(user1._email)
print(user1.get_email())
user1.set_email("kevinotah@gmail.com")
print(user1.get_email())

