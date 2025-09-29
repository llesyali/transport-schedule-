from stop import Stop
from route import Route
from route_stop import Route_stop
from company import Company
from vehicle import Vehicle
from race import Race
from ticket import Ticket

s1 = Stop(1, "Чайка", "Рівне", "Головна", "10")
s2 = Stop(2, "Зупинка центр", "Дубровиця", "Шевченка", "47")
s3 = Stop(3, "Центр", "Зарічне", "Кафедральна", "1")

r = Route_stop(1, s1, s3, 7)
r.show_info()

v = Vehicle(1, "АТП-1", "+380987654321", 101, "AB1234CD", "Bus", 50)
v.show_info()

race = Race(1, "10:00", "11:00", "щодня")
ticket = Ticket(1, 50, 5, 1, "10:00", "11:00", "щодня")

ticket.buy_ticket()
