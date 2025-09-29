class Stop:
    all_stop = []

    def __init__(self, stop_id, name, locality, street, house_number):
        self.__stop_id = stop_id
        self.name = name
        self.locality = locality
        self.street = street
        self.house_number = house_number

        Stop.all_stop.append(self)

    def show_info(self):
        print(f" {self.name}, {self.locality}, {self.street} {self.house_number};")
