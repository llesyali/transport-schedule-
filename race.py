from route import Route
from vehicle import Vehicle

class Race(Route, Vehicle):
    def __init__(self, race_id, dep_time, arr_time, regularity):
        self.__race_id = race_id
        self.dep_time = dep_time
        self.arr_time = arr_time
        self.regularity = regularity
