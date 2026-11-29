/// Макрос для вычисления простых арифметических выражений.
///
/// # Examples
///
/// ```
/// use lab_rust::calc;
/// assert_eq!(calc!(2 + 3), 5);
/// assert_eq!(calc!(4 * 5), 20);
/// ```
#[macro_export]
macro_rules! calc {
    ($a:tt + $b:tt) => { $a + $b };
    ($a:tt - $b:tt) => { $a - $b };
    ($a:tt * $b:tt) => { $a * $b };
    ($a:tt / $b:tt) => {{
        let b = $b;
        if b == 0 {
            panic!("Division by zero");
        }
        $a / b
    }};
}

pub fn add(a: i32, b: i32) -> i32 { a + b }
pub fn sub(a: i32, b: i32) -> i32 { a - b }
pub fn mul(a: i32, b: i32) -> i32 { a * b }
pub fn div(a: i32, b: i32) -> i32 {
    if b == 0 { panic!("Division by zero"); }
    a / b
}

#[cfg(test)]
mod tests {
    use super::*;
    use pretty_assertions::assert_eq;

    #[test]
    fn test_add() { assert_eq!(add(2, 3), 5); }

    #[test]
    fn test_sub() { assert_eq!(sub(10, 4), 6); }

    #[test]
    fn test_mul() { assert_eq!(mul(4, 5), 20); }

    #[test]
    fn test_div() { assert_eq!(div(10, 2), 5); }

    #[test]
    fn test_calc_macro() {
        assert_eq!(calc!(2 + 3), 5);
        assert_eq!(calc!(4 * 5), 20);
    }

    #[test]
    #[should_panic(expected = "Division by zero")]
    fn test_div_by_zero() { let _ = div(1, 0); }

    #[test]
    #[ignore]
    fn ignored_test() { assert_eq!(add(0, 0), 0); }
}
