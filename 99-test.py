class Phone:
    def __init__(self, model, brand, year):
        self.model = model
        self.brand = brand
        self.year = year
        
    def ring(self):
        return "Phone is ringing"
    
    def about(self):
        return f"{self.model} by {self.brand} released in {self.year}"
        
phone1 = Phone("Galaxy S5", "Samsung", "2015")

print(phone1.about())