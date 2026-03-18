import pytest
from src.task_03_geometry import Rectangle


def test_valid_init_stores_attributes():
    r = Rectangle(5.0, 3.0)
    assert r.width == 5.0
    assert r.height == 3.0


def test_init_zero_width_raises():
    with pytest.raises(ValueError, match="Width and height must be positive"):
        Rectangle(0, 3)


def test_init_negative_height_raises():
    with pytest.raises(ValueError, match="Width and height must be positive"):
        Rectangle(5, -1)


def test_area():
    r = Rectangle(5.0, 3.0)
    assert r.area() == 15.0


def test_perimeter():
    r = Rectangle(5.0, 3.0)
    assert r.perimeter() == 16.0


def test_is_square_true():
    r = Rectangle(4.0, 4.0)
    assert r.is_square() is True


def test_is_square_false():
    r = Rectangle(4.0, 5.0)
    assert r.is_square() is False


def test_validate_returns_true_for_valid():
    assert Rectangle.validate(5, 3) is True


def test_validate_returns_false_for_invalid():
    assert Rectangle.validate(-1, 3) is False
    assert Rectangle.validate(5, 0) is False


def test_validate_callable_without_object():
    assert Rectangle.validate(10, 2) is True


def test_from_area_and_ratio_correct_area():
    r = Rectangle.from_area_and_ratio(50, 2)
    assert abs(r.area() - 50) < 0.001


def test_str_format():
    r = Rectangle(5.0, 3.0)
    assert str(r) == "Rectangle(width=5.0, height=3.0)"


def test_eq_equal_areas():
    r1 = Rectangle(4.0, 3.0)
    r2 = Rectangle(6.0, 2.0)
    assert r1 == r2


def test_eq_different_areas():
    r1 = Rectangle(4.0, 3.0)
    r2 = Rectangle(5.0, 3.0)
    assert r1 != r2


def test_lt_smaller_area():
    small = Rectangle(2.0, 3.0)
    large = Rectangle(4.0, 5.0)
    assert small < large


def test_sorted_uses_lt():
    r1 = Rectangle(1.0, 2.0)
    r2 = Rectangle(3.0, 4.0)
    r3 = Rectangle(2.0, 3.0)
    assert sorted([r2, r3, r1]) == [r1, r3, r2]


def test_add_sums_dimensions():
    r1 = Rectangle(2.0, 3.0)
    r2 = Rectangle(4.0, 1.0)
    r3 = r1 + r2
    assert r3.width == 6.0
    assert r3.height == 4.0
