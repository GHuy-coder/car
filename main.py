class Car:
    color:str
    brand:str
    year:int
    mileage=0
    engine_on=False
    car_type:str
    battery_level=100
    fuel_level=50

    def set_up(self):
        self.color = input("Nhap mau: ")
        self.brand = input("Nhap hang xe: ")
        self.year = input("Nhap nam: ")
        self.car_type=input("Nhap loai xe (dien hay xang): ")
    
    def hien_thi(self):
        print("color:",self.color)
        print("brand:",self.brand)
        print("type:",self.car_type)
        print("year:",self.year)
        print("mil:",self.mileage)
        print("engine on:",self.engine_on)
        if self.car_type == "dien": print("battery:",self.battery_level)
        elif self.car_type == "xang":print("fuel:",self.fuel_level)

    def start_engine(self):
        self.engine_on = True
    def stop_engine(self):
        self.engine_on = False

tesla = Car()
tesla.set_up()
tesla.start_engine()
tesla.hien_thi()
tesla.stop_engine()
print(tesla.engine_on)