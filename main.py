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

    def drive(self):
        km = int(input("Nhap km: "))
        km_fuel = 0
        if self.engine_on == False: print("Engine didn't start")
        elif self.engine_on == True:
            for i in range(1,km+1):
                if self.car_type == "dien":
                    if self.battery_level < 10:
                        print("Battery low")
                        break
                    else:
                        self.battery_level -= 1
                        self.mileage += 1000
                else:
                    if self.fuel_level < 5:
                        print("Fuel low")
                        break
                    else:
                        self.mileage +=1000
                        km_fuel +=1
                        if km_fuel == 15:
                            self.fuel_level -= 1
                            km_fuel = 0

                        


    def paint(self):
        self.color = input("Nhap mau moi: ")

    def charge(self):
        self.battery_level = 100
    
    def refuel(self):
        fuel = int(input("Nhap luong xang muon doi: "))
        self.fuel_level = self.fuel_level + fuel

tesla = Car()
tesla.set_up()
tesla.start_engine()
tesla.drive()
tesla.hien_thi()