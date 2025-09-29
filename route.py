class Route:
    def __init__(self, route_id, in_stop, fin_stop, length):
        self.__route_id = route_id
        self.in_stop = in_stop
        self.fin_stop = fin_stop
        self.length = length

    def show_info(self):
        print(f" {self.in_stop.name} - {self.fin_stop.name}, довжина {self.length} км")
