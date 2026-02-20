# Static attributes 

class User:
    user_count = 0
    
    def __init__(self, username, email):
        self.username = username
        self.email = email
        User.user_count += 1
        
    def display_user(self):
        print(f"Username = {self.username}\nEmail = {self.email}")
        
user1 = User("kevin", "kevin@gmail.com")
user2 = User("doris", "doris@gmail.com")
user3 = User("james", "james@gmail.com")

print(User.user_count)

# current P-OOP video timestamp: 1:22:07