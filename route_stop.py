from route import Route
from stop import Stop

class Route_stop(Route, Stop):
    def __init__(self, route_id, in_stop, fin_stop, length):
        Route.__init__(self, route_id, in_stop, fin_stop, length)

    def listofpoint(self):
        stops_list = Stop.all_stop
        if self.in_stop not in stops_list or self.fin_stop not in stops_list:
            return []

        start_index = stops_list.index(self.in_stop)
        end_index = stops_list.index(self.fin_stop)
        if start_index > end_index:
            start_index, end_index = end_index, start_index

        return stops_list[start_index + 1:end_index]

    def show_info(self):
        super().show_info()
        print("Проміжні зупинки на маршруті:")
        for stop in self.listofpoint():
            print(f"- {stop.name}")
