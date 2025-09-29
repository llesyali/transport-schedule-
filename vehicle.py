from company import Company

class Vehicle(Company):
    def __init__(self, company_id, company_name, contact, vehicle_id, license_plate, type, place_amount):
        super().__init__(company_id, company_name, contact)
        self.__vehicle_id = vehicle_id
        self.license_plate = license_plate
        self.type = type
        self.place_amount = place_amount

    @staticmethod
    def right_plate(plate):
        return len(plate) == 8
    
    def show_info(self):
        super().show_info()
        print(f" {self.type}, номерний знак: {self.license_plate}, {self.place_amount} місць")
