import pytest
from src.task_04_student_registry import Student, StudentRegistry


@pytest.fixture(autouse=True)
def reset_student_count():
    Student.student_count = 0


def test_student_name_and_empty_grades():
    s = Student("Olena")
    assert s.name == "Olena"
    assert s.grades == []


def test_grades_list_is_fresh_per_instance():
    s1 = Student("Olena")
    s2 = Student("Ivan")
    s1.grades.append(90)
    assert s2.grades == []


def test_student_count_increments():
    assert Student.get_count() == 0
    Student("Olena")
    assert Student.get_count() == 1
    Student("Ivan")
    assert Student.get_count() == 2


def test_add_grade_stores_grade():
    s = Student("Olena")
    s.add_grade(85)
    assert 85 in s.grades


def test_add_grade_above_100_raises():
    s = Student("Olena")
    with pytest.raises(ValueError, match="Grade must be between 0 and 100"):
        s.add_grade(101)


def test_add_grade_below_0_raises():
    s = Student("Olena")
    with pytest.raises(ValueError, match="Grade must be between 0 and 100"):
        s.add_grade(-1)


def test_average_calculated_correctly():
    s = Student("Olena")
    s.add_grade(80)
    s.add_grade(90)
    assert s.average() == 85.0


def test_average_empty_grades_returns_zero():
    s = Student("Olena")
    assert s.average() == 0.0


def test_is_passing_true():
    s = Student("Olena")
    s.add_grade(60)
    assert s.is_passing() is True


def test_is_passing_false():
    s = Student("Olena")
    s.add_grade(50)
    assert s.is_passing() is False


def test_letter_grade_ranges():
    assert Student.letter_grade(95) == "A"
    assert Student.letter_grade(80) == "B"
    assert Student.letter_grade(65) == "C"
    assert Student.letter_grade(40) == "F"


def test_letter_grade_callable_without_object():
    assert Student.letter_grade(90) == "A"


def test_str_format():
    s = Student("Olena")
    s.add_grade(85)
    s.add_grade(86)
    assert str(s) == "Student[Olena, avg=85.5, passing=True]"


def test_eq_equal_averages():
    s1 = Student("Olena")
    s1.add_grade(80)
    s2 = Student("Ivan")
    s2.add_grade(80)
    assert s1 == s2


def test_lt_smaller_average():
    s1 = Student("Olena")
    s1.add_grade(70)
    s2 = Student("Ivan")
    s2.add_grade(90)
    assert s1 < s2


def test_registry_add_and_len():
    reg = StudentRegistry()
    reg.add_student(Student("Olena"))
    reg.add_student(Student("Ivan"))
    assert len(reg) == 2


def test_get_top_student():
    reg = StudentRegistry()
    s1 = Student("Olena")
    s1.add_grade(90)
    s2 = Student("Ivan")
    s2.add_grade(70)
    reg.add_student(s1)
    reg.add_student(s2)
    assert reg.get_top_student() == s1


def test_get_top_student_empty_registry():
    reg = StudentRegistry()
    assert reg.get_top_student() is None


def test_get_passing_students():
    reg = StudentRegistry()
    s1 = Student("Olena")
    s1.add_grade(80)
    s2 = Student("Ivan")
    s2.add_grade(40)
    reg.add_student(s1)
    reg.add_student(s2)
    passing = reg.get_passing_students()
    assert s1 in passing
    assert s2 not in passing


def test_get_sorted_students():
    reg = StudentRegistry()
    s1 = Student("Olena")
    s1.add_grade(70)
    s2 = Student("Ivan")
    s2.add_grade(90)
    s3 = Student("Maria")
    s3.add_grade(80)
    reg.add_student(s1)
    reg.add_student(s2)
    reg.add_student(s3)
    assert reg.get_sorted_students() == [s2, s3, s1]


def test_from_names_creates_correct_count():
    reg = StudentRegistry.from_names(["Olena", "Ivan", "Maria"])
    assert len(reg) == 3


def test_from_names_students_have_no_grades():
    reg = StudentRegistry.from_names(["Olena", "Ivan"])
    for student in reg.students:
        assert student.grades == []
        assert student.is_passing() is False
