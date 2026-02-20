# Static Attributes OR Class Attributes
# Attributes that belong to a class and are consequentially shared by all the objects/instances of that class

class User:
    user_count = 0 # static attribute
    
    def __init__(self, username, email): # object/instance attribute
        self.username = username
        self.email = email
        User.user_count += 1
        
    def display_user(self):
        print(f"Username = {self.username}\nEmail = {self.email}")
        
user1 = User("kevin", "kevin@gmail.com")
user2 = User("doris", "doris@gmail.com")
user3 = User("james", "james@gmail.com")

# each instantiation increments user_count by 1

print(User.user_count) # user_count = 3
print(user1.user_count) # same thing but it's standard practice to access static attributes via the class, not the objects
