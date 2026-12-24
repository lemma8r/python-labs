class Driver:
    def __init__(self, id, surname, salary, motorpool_id):
        self.id = id
        self.surname = surname
        self.salary = salary
        self.motorpool_id = motorpool_id


class Motorpool:
    def __init__(self, id, name):
        self.id = id
        self.name = name


class DriverMotorpool:
    def __init__(self, driver_id, motorpool_id):
        self.driver_id = driver_id
        self.motorpool_id = motorpool_id


motorpools = [
    Motorpool(1, "Городской автопарк"),
    Motorpool(2, "Автопарк Север"),
    Motorpool(3, "Служба доставки"),
    Motorpool(4, "Резервный автопарк"),
]

drivers = [
    Driver(1, "Андреев", 61001, 1),
    Driver(2, "Борисов", 53002, 1),
    Driver(3, "Сидоров", 57001, 1),
    Driver(4, "Алексеев", 70001, 2),
    Driver(5, "Петров", 65003, 3),
]

links = [
    DriverMotorpool(1, 1),
    DriverMotorpool(1, 2),
    DriverMotorpool(2, 1),
    DriverMotorpool(3, 1),
    DriverMotorpool(4, 2),
    DriverMotorpool(4, 4),
    DriverMotorpool(5, 3),
]


def main():
    one_to_many = [
        (d.surname, d.salary, p.name)
        for d in drivers
        for p in motorpools
        if d.motorpool_id == p.id
    ]

    many_to_many = [
        (d.surname, p.name)
        for d in drivers
        for link in links
        for p in motorpools
        if d.id == link.driver_id and p.id == link.motorpool_id
    ]

    print("Задание Е1")
    result1 = {
        p.name: [surname for surname, _, name in one_to_many if name == p.name]
        for p in sorted(motorpools, key=lambda p: p.name)
        if "автопарк" in p.name.lower()
    }
    print(result1)

    print("\nЗадание Е2")
    result2 = []
    for p in motorpools:
        salaries = [salary for _, salary, name in one_to_many if name == p.name]
        if salaries:
            result2.append((p.name, round(sum(salaries) / len(salaries), 2)))
    result2.sort(key=lambda item: (item[1], item[0]))
    print(result2)

    print("\nЗадание Е3")
    result3 = {
        d.surname: sorted({name for surname, name in many_to_many if surname == d.surname})
        for d in sorted(drivers, key=lambda d: d.surname)
        if d.surname.startswith("А")
    }
    print(result3)


if __name__ == "__main__":
    main()
