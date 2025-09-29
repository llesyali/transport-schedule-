from race import Race

class Ticket(Race):
    def __init__(self, ticket_id, price, place_number, race_id, dep_time, arr_time, regularity):
        super().__init__(race_id, dep_time, arr_time, regularity)
        self.__ticket_id = ticket_id
        self.price = price
        self.place_number = place_number

    def buy_ticket(self):
        amount = int(input("Скільки квитків потрібно? "))
        if self.place_number > 0 and self.place_number >= amount:
            self.place_number -= amount
            print("Дякую за купівлю")
        elif self.place_number > 0:
            print(f"Доступно тільки {self.place_number} квитків. Бажаєте придбати?")
            answer = input()
            if answer.lower() == 'так':
                self.place_number = 0
                print("Дякую за купівлю")
        else:
            print("Наразі немає квитків")

    def getter_ticket(self):
        return self.__ticket_id
