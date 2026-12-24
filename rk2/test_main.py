import unittest

from main import Driver, Motorpool, DriverMotorpool, task1, task2, task3


class TestTasks(unittest.TestCase):
    def test_task1(self):
        motorpools = [Motorpool(1, "Городской автопарк"), Motorpool(2, "Гараж")]
        drivers = [Driver(1, "Иванов", 40000, 1), Driver(2, "Петров", 50000, 2)]
        self.assertEqual(task1(motorpools, drivers), {"Городской автопарк": ["Иванов"]})

    def test_task2(self):
        motorpools = [Motorpool(1, "Первый"), Motorpool(2, "Второй"), Motorpool(3, "Пустой")]
        drivers = [
            Driver(1, "Иванов", 100, 1),
            Driver(2, "Петров", 101, 1),
            Driver(3, "Сидоров", 101, 1),
            Driver(4, "Смирнов", 200, 2),
        ]
        self.assertEqual(task2(motorpools, drivers), [("Первый", 100.67), ("Второй", 200.0)])

    def test_task3(self):
        motorpools = [Motorpool(1, "Север"), Motorpool(2, "Юг")]
        drivers = [Driver(1, "Андреев", 30000, 1), Driver(2, "Борисов", 40000, 2)]
        links = [DriverMotorpool(1, 1), DriverMotorpool(1, 2), DriverMotorpool(2, 2)]
        self.assertEqual(task3(motorpools, drivers, links), {"Андреев": ["Север", "Юг"]})


if __name__ == "__main__":
    unittest.main()
