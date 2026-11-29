use lab_rust::{add, sub, mul, div, calc};

fn main() {
    println!(" Демонстрация работы ");

    println!("Сложение: add(2, 3) = {}", add(2, 3));
    println!("Вычитание: sub(10, 4) = {}", sub(10, 4));
    println!("Умножение: mul(4, 5) = {}", mul(4, 5));
    println!("Деление: div(10, 2) = {}", div(10, 2));

    println!("\n Демонстрация макроса calc! ");
    println!("calc!(2 + 3) = {}", calc!(2 + 3));
    println!("calc!((2 + 3) * 4) = {}", calc!((2 + 3) * 4));
    println!("calc!(10 / 2) = {}", calc!(10 / 2));


    // Пример с паникой (раскомментируйте, чтобы проверить)
    // println!("calc!(1 / 0) = {}", calc!(1 / 0));
}
