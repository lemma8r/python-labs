use lab_rust::{add, calc};

#[test]
fn test_integration_add_and_macro() {
    assert_eq!(add(3, 2), 5);
    assert_eq!(calc!(3 + 2), 5);
}
