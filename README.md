# Python OOP Homework

Welcome! This assignment will help you practice **Object-Oriented Programming** in Python.

You will implement classes from scratch using concepts you've just learned:
- Class definition and `__init__` constructors
- Instance attributes and class attributes
- Instance methods, `@classmethod`, and `@staticmethod`
- Magic (dunder) methods: `__str__`, `__eq__`, `__lt__`, `__add__`, `__len__`

---

## Structure

```
src/      ← your implementation files (edit these)
tests/    ← test files (do not modify)
```

## Tasks

| # | File to edit | Topic Focus |
|---|--------------|-------------|
| 1 | `src/task_01_bank_account.py` | `__init__`, instance attributes, instance methods, `__str__` |
| 2 | `src/task_02_library.py` | Class attributes, `@classmethod`, alternative constructors |
| 3 | `src/task_03_geometry.py` | `@staticmethod`, `__eq__`, `__lt__`, `__add__` |
| 4 | `src/task_04_student_registry.py` | Everything combined — two cooperating classes |

---

## Getting Started

**1. Fork this repository** on GitHub (click the "Fork" button in the top-right corner).

**2. Clone your fork:**
```bash
git clone https://github.com/<your-username>/python-oop-homework.git
cd python-oop-homework
```

**3. Install dependencies:**
```bash
pip install -r requirements.txt
```

**4. Make `run_tests.sh` executable** (macOS/Linux only, do this once):
```bash
chmod +x run_tests.sh
```

---

## How to Complete the Tasks

Open the file in `src/` and look for:

```python
# YOUR CODE HERE
pass
```

Replace `pass` and the comment with your implementation. **Do not modify anything in `tests/`.**

Each method has a full docstring explaining exactly what it should do.

---

## Running Tests

Run all tasks at once:
```bash
./run_tests.sh
# or
python -m pytest tests/ -v
```

Run a single task:
```bash
./run_tests.sh 1
# or
python -m pytest tests/test_task_01_bank_account.py -v
```

Run a single test function:
```bash
python -m pytest tests/test_task_01_bank_account.py::test_deposit -v
```

A passing test shows `PASSED`. Your goal is to get all tests green.

---

## Tips

- Read the docstrings carefully — they describe the exact expected behavior.
- Run the tests often as you work, not just at the end.
- If a test fails, read the error message — pytest tells you exactly what went wrong.
- Work through the tasks in order; later tasks build on similar concepts.

Good luck! 🐍
