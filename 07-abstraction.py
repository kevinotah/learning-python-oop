# Abstraction - reducing complexity by hiding unnecessary details.

# example
class EmailService:
    
    def _connect(self): # protected method
        print("Connecting to server")
        
    def _authenticate(self): # protected method
        print("Authenticating...")
        
    def _disconnect(self): # protected method
        print("Disconnecting from email server")
        
        # the details of authenticating and connecting and disconnecting to a server are abstracted away as the user doesn't really have to know what they entail, thereby reducing complexity
        
    def send_email(self): # public method
        self._connect()
        self._authenticate()
        print("Sending email...")
        self._disconnect()

        # send_email() provides a simple interface for the user so they don't have to go through all the complex steps it entails
        
email1 = EmailService()
email1.send_email()

# current P-OOP video timestamp: 2:01:30