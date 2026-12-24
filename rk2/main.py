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


def get_data():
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
    return motorpools, drivers, links


def task1(motorpools, drivers):
    return {
        p.name: [d.surname for d in drivers if d.motorpool_id == p.id]
        for p in sorted(motorpools, key=lambda p: p.name)
        if "автопарк" in p.name.lower()
    }


def task2(motorpools, drivers):
    result = []
    for p in motorpools:
        salaries = [d.salary for d in drivers if d.motorpool_id == p.id]
        if salaries:
            result.append((p.name, round(sum(salaries) / len(salaries), 2)))
    return sorted(result, key=lambda item: (item[1], item[0]))


def task3(motorpools, drivers, links):
    result = {}
    for d in sorted(drivers, key=lambda d: d.surname):
        if d.surname.startswith("А"):
            pool_ids = {link.motorpool_id for link in links if link.driver_id == d.id}
            result[d.surname] = sorted(p.name for p in motorpools if p.id in pool_ids)
    return result


def main():
    motorpools, drivers, links = get_data()
    print("Задание Е1")
    print(task1(motorpools, drivers))
    print("\nЗадание Е2")
    print(task2(motorpools, drivers))
    print("\nЗадание Е3")
    print(task3(motorpools, drivers, links))


if __name__ == "__main__":
    main()
