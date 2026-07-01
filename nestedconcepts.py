# Notes on Nested Data Structures in Python

## 1. Nested List

### Definition

A **nested list** is a list that contains one or more lists as its elements. It is used to store data in multiple dimensions, such as matrices or grouped information.

### Syntax

```python
nested_list = [[1, 2], [3, 4], [5, 6]]
```

### Example

```python
students = [
    ["Ram", 85],
    ["Sita", 90],
    ["John", 88]
]

print(students)
```

**Output**

```
[['Ram', 85], ['Sita', 90], ['John', 88]]
```

### Accessing Elements

```python
print(students[0])      # ['Ram', 85]
print(students[0][0])   # Ram
print(students[1][1])   # 90
```

### Updating Elements

```python
students[0][1] = 95
print(students)
```

### Advantages

* Stores multidimensional data.
* Easy to organize related information.
* Useful for matrices and tables.

---

# 2. Nested Tuple

### Definition

A **nested tuple** is a tuple that contains one or more tuples as its elements. Since tuples are immutable, their values cannot be changed after creation.

### Syntax

```python
nested_tuple = ((1, 2), (3, 4), (5, 6))
```

### Example

```python
marks = (
    ("Ram", 85),
    ("Sita", 90),
    ("John", 88)
)

print(marks)
```

**Output**

```
(('Ram', 85), ('Sita', 90), ('John', 88))
```

### Accessing Elements

```python
print(marks[0])
print(marks[0][0])
print(marks[2][1])
```

**Output**

```
('Ram', 85)
Ram
88
```

### Advantages

* Data cannot be modified accidentally.
* Faster than lists.
* Suitable for fixed data.

---

# 3. Nested Set

### Definition

A **nested set** means storing sets inside another collection because **a normal set cannot contain another mutable set**.

**Wrong**

```python
s = {{1, 2}, {3, 4}}
```

This gives an error because sets are mutable.

### Correct Method (Using frozenset)

```python
nested_set = {
    frozenset({1, 2}),
    frozenset({3, 4})
}

print(nested_set)
```

**Output**

```
{frozenset({1, 2}), frozenset({3, 4})}
```

### Accessing Elements

```python
for item in nested_set:
    print(item)
```

### Advantages

* Stores unique immutable sets.
* Useful in mathematical operations.
* Removes duplicate groups automatically.

> **Note:** Python does not allow a mutable set inside another set. Use `frozenset()` for nesting.

---

# 4. Nested Dictionary

### Definition

A **nested dictionary** is a dictionary that contains another dictionary as its value.

### Syntax

```python
nested_dict = {
    "key1": {
        "subkey1": value1,
        "subkey2": value2
    }
}
```

### Example

```python
students = {
    "101": {
        "name": "Ram",
        "age": 20
    },
    "102": {
        "name": "Sita",
        "age": 21
    }
}

print(students)
```

### Accessing Elements

```python
print(students["101"]["name"])
print(students["102"]["age"])
```

**Output**

```
Ram
21
```

### Updating Values

```python
students["101"]["age"] = 22
print(students)
```

### Adding a New Student

```python
students["103"] = {
    "name": "John",
    "age": 19
}

print(students)
```

### Advantages

* Stores hierarchical data.
* Easy to organize records.
* Widely used in JSON data and APIs.



