import pytest
from sequence import get_fibonacci, fibonacci_generator

def test_first_10_elements():
    expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    assert get_fibonacci(10) == expected

def test_lazy_evaluation():
    # Проверяем, что генератор ленивый: берем только первые 3 числа
    gen = fibonacci_generator()
    assert next(gen) == 0
    assert next(gen) == 1
    assert next(gen) == 1
    # Генератор не вычисляет весь список заранее, он выдает по одному числу

def test_zero_elements():
    assert get_fibonacci(0) == []

def test_negative_elements():
    with pytest.raises(ValueError):
        get_fibonacci(-5)
