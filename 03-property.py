class User:
    def __init__(self, username, email, password):
        self.username = username
        self._email = email
        self.password = password
        


# "Python-style": getters and setters using Python properties"

    @property
    def email(self):
        print("Email accessed.")
        return self._email
    
    @email.setter
    def email(self, new_email):
        if "@" in new_email: # example of adding validation
            self._email = new_email
            print("Email modified!")
        else:
            print("Invalid Email")
    
user1 = User("kevin", "kevin@gmail.com", "kevin")
        

print(user1._email)
user1.email = "vinke@ailgm.mco" # possible because setter exists
print(user1._email)