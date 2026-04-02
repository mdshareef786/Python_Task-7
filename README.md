# 🎓 College Management System
### Python OOP + Functional Programming

## 📖 About

A **mini College Management System** that demonstrates real-world use of
**Object-Oriented Programming** and **Functional Programming** in Python —
built progressively across 7 tasks, ending in a complete working system.

---

## 🏗️ Class Hierarchy
```
AbstractUser (ABC)
├── Student        → name, id, dept, fees
├── Faculty        → name, id, salary
│   └── TempFaculty → name, id, salary, duration
```

Every class inherits from `AbstractUser` and is **forced** to implement
`get_details()` via `@abstractmethod`.

---

## ✅ Tasks Completed

| # | Task | Concept |
|---|------|---------|
| 1 | Reuse parent constructors | `super().__init__()` |
| 2 | Enforce method contracts | `ABC` + `@abstractmethod` |
| 3 | Sort students & faculty | `list.sort(key=lambda ...)` |
| 4 | Extract names & details | `map()` |
| 5 | Filter by fees / salary | `filter()` |
| 6 | Total fees & salary | `reduce()` |
| 7 | Reusable operations | Higher Order Functions |

---

## 🔑 Key Concepts

### 1 — super()
```python
class Student(AbstractUser):
    def __init__(self, name, id, dept, fees):
        super().__init__(name, id)   # reuses parent init
        self.dept = dept
        self.fees = fees
```

### 2 — Abstraction
```python
class AbstractUser(ABC):
    @abstractmethod
    def get_details(self):
        pass   # every child MUST implement this
```

### 3 — Sorting
```python
students.sort(key=lambda s: s.fees)              # ascending
faculty.sort(key=lambda f: f.salary, reverse=True)  # descending
```

### 4 — map()
```python
names = list(map(lambda s: s.name, students))
```

### 5 — filter()
```python
high_fee = list(filter(lambda s: s.fees > 50000, students))
```

### 6 — reduce()
```python
from functools import reduce
total_fees = reduce(lambda acc, s: acc + s.fees, students, 0)
```

### 7 — Higher Order Functions
```python
def process_users(users, func):       # accepts a function
    return list(map(func, users))

def filter_users(users, condition):   # accepts a condition
    return list(filter(condition, users))
```

---

## 🔗 Functional Chain (Final Challenge)
```
students
  └── filter()  →  high-fee students
        └── map()     →  names list
        └── reduce()  →  total fees
```
```python
high_fee       = filter_users(students, lambda s: s.fees > 50000)
high_fee_names = process_users(high_fee, lambda s: s.name)
high_fee_total = aggregate_users(high_fee, lambda acc, s: acc + s.fees, 0)
```

---

## 📦 Modules Used

| Module | Purpose |
|--------|---------|
| `abc` | Abstract base class & `@abstractmethod` |
| `functools` | `reduce()` for aggregation |

No third-party packages — **standard library only**.

---

## 🚀 How to Run
```bash
https://github.com/mdshareef786/Python_Task-7

```

**Requires Python 3.8+**

---

## 📊 Sample Output
```
══════════════════════════════════════════════════
  STUDENTS SORTED BY FEES (Low → High)
══════════════════════════════════════════════════
  Student | Sneha  | ID: 1004 | Dept: IT  | Fees: ₹30000
  Student | Priya  | ID: 1002 | Dept: ECE | Fees: ₹45000
  Student | Arjun  | ID: 1003 | Dept: ME  | Fees: ₹62000
  Student | Rahim  | ID: 1001 | Dept: CSE | Fees: ₹80000

  Total fees collected  : ₹217000
  Average student fees  : ₹54250.00
  Highest paying student: Rahim (₹80000)
```

---

## 📚 Learning Outcomes

- Designing class hierarchies with **inheritance** and **abstraction**
- Writing clean, reusable code with **higher order functions**
- Thinking in **functional pipelines** — filter → map → reduce
- Using `super()` correctly across **multi-level inheritance**

---

## 👨‍💻 Author

**Syed Mahammad Shareef** | 
**Python Developer**
