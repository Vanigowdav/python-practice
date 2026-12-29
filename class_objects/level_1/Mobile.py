class Mobile:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price
    def show_details(self):
        print(f'{self.brand} : {self.price}')


samsaung = Mobile("Samsaung 12", 24000)
vivo = Mobile("Vivoy15", 15000)

samsaung.show_details()
vivo.show_details()