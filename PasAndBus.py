#Погнали
import random

class Passenger:
    def __init__(self, name, surname, patronymic, balance, start_stop, end_stop):
        self.name = name
        self.surname = surname
        self.patronymic = patronymic
        self.balance = balance
        self.bonus_points = random.randint(0, 100)
        self.start_stop = start_stop
        self.end_stop = end_stop

    def get_max_funds(self):
        return self.balance + self.bonus_points


class Bus:
    def __init__(self, number, ticket_price, route, interval):
        self.number = number
        self.ticket_price = ticket_price
        self.route = route
        self.interval = interval

    def calculate_travel_time(self, start, end):
        if start not in self.route or end not in self.route:
            return 1000

        start_idx = -1
        end_idx = -1
        
        for i in range(len(self.route)):
            if self.route[i] == start:
                start_idx = i
            if self.route[i] == end:
                end_idx = i

        segments_count = abs(end_idx - start_idx)
        return segments_count * self.interval


class Trip:
    def __init__(self):
        self.bus_number = 0
        self.full_name = ""
        self.trip_route = []
        self.trip_time = 0
        self.trip_cost = 0

    def check_possibility(self, passenger, bus, current_min_time=1000):
        time = bus.calculate_travel_time(passenger.start_stop, passenger.end_stop)
        
        if time == 1000:
            return False
            
        max_funds = passenger.get_max_funds()
        if max_funds < bus.ticket_price:
            return False
            
        if time >= current_min_time:
            return False
            
        return True

    def issue_ticket(self, passenger, bus):
        time = bus.calculate_travel_time(passenger.start_stop, passenger.end_stop)
        
        self.bus_number = bus.number
        self.full_name = passenger.surname + " " + passenger.name + " " + passenger.patronymic
        
        idx_start = bus.route.index(passenger.start_stop)
        idx_end = bus.route.index(passenger.end_stop)
        
        if idx_start < idx_end:
            self.trip_route = bus.route[idx_start : idx_end + 1]
        else:
            self.trip_route = bus.route[idx_end : idx_start + 1]
            self.trip_route.reverse()
        
        self.trip_time = time
        self.trip_cost = bus.ticket_price


print("=== Система покупки билетов на автобусе ===\n")

buses = [
    Bus(101, 50, ["Центр", "Парк", "Вокзал", "Аэропорт"], 5),
    Bus(102, 40, ["Центр", "Школа", "Площадь", "ТЦ"], 7),
    Bus(205, 60, ["Вокзал", "Центр", "Университет", "Стадион"], 4),
    Bus(310, 30, ["Аэропорт", "Набережная", "Рынок", "Центр"], 10),
    Bus(415, 55, ["Центр", "Парк", "Вокзал", "Больница", "Депо"], 6)
]

all_stops = set()
for bus in buses:
    for stop in bus.route:
        all_stops.add(stop)
all_stops_list = sorted(list(all_stops))

print("Доступные остановки в системе:")
print(", ".join(all_stops_list))
print()

print("Введите данные пассажира:")
surname = input("Фамилия: ")
name = input("Имя: ")
patronymic = input("Отчество: ")
balance = float(input("Баланс на счете: "))
start = input("Остановка отправления: ")
end = input("Остановка назначения: ")

passenger = Passenger(name, surname, patronymic, balance, start, end)

print("\nСлучайно начисленные бонусные баллы: " + str(passenger.bonus_points))
print("Доступно средств (баланс + бонусы): " + str(passenger.get_max_funds()) + " руб.\n")

trip = Trip()
best_bus = None
found_min_time = 1000

for bus in buses:
    if trip.check_possibility(passenger, bus, found_min_time):
        time = bus.calculate_travel_time(start, end)
        if time < found_min_time:
            found_min_time = time
            best_bus = bus

if best_bus != None:
    trip.issue_ticket(passenger, best_bus)
    
    passenger.balance = passenger.balance - trip.trip_cost
    
    print("=== Билет успешно оформлен! ===")
    print("Номер автобуса: " + str(trip.bus_number))
    print("Пассажир: " + trip.full_name)
    print("Проезжает остановки: " + str(trip.trip_route))
    print("Время в пути: " + str(trip.trip_time) + " мин")
    print("Стоимость: " + str(trip.trip_cost) + " руб")
    print("Остаток на счете пассажира: " + str(passenger.balance) + " руб")
else:
    print("Не удалось оформить билет.")
    print("Причина: нет подходящего маршрута или недостаточно средств (баланс + бонусы).")