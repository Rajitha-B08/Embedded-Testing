# DAY 8 – PYTHON LEARNING

## Topics Learned

### 1. Python Fundamentals
- Features of Python, such as readability, portability, and interpreted execution.
- Different Python implementations and their use cases.

### 2. Python Program Execution
- How Python code is executed by the interpreter.
- Introduction to bytecode and the `dis` module for viewing bytecode.
- Understanding `.pyc` files and their purpose.

### 3. Frozen Binaries
- Introduction to packaging Python programs as executable files.
- Basic idea of running Python applications without a separate Python installation.

### 4. Python Memory Management
- How Python manages memory for objects.
- Introduction to reference counting and garbage collection.

### 5. PyCharm and Environment Setup
- Introduction to PyCharm as a Python IDE.
- Understanding `PATH` and `PYTHONPATH`.
- Using the Python Shell (REPL), `help()`, and `pydoc`.

### 6. File Handling

File handling is used to create, read, write, and update files.

#### Opening a File

```python
file = open("file.txt", "r")
```

**Syntax:** `open(filename, mode)`

- `filename` – Name or path of the file.
- `mode` – Specifies how the file is opened.

#### File Modes

| Mode | Description |
|---|---|
| `"r"` | Opens a file for reading. File must exist. |
| `"w"` | Opens for writing. Creates a file or overwrites existing content. |
| `"a"` | Opens for appending. Adds content at the end. |
| `"x"` | Creates a new file. Gives an error if it already exists. |
| `"t"` | Text mode (default). |
| `"b"` | Binary mode. |
| `"r+"` | Opens for both reading and writing. |
| `"w+"` | Opens for reading and writing; overwrites existing content. |
| `"a+"` | Opens for reading and appending. |

#### Closing a File

```python
file.close()
```

Closes the file and releases resources.

#### Using `with`

```python
with open("file.txt", "r") as file:
    content = file.read()
```

The `with` statement automatically closes the file after the block finishes.

#### Reading from a File

```python
file.read()          # Reads the entire file
file.read(5)         # Reads 5 characters
file.readline()      # Reads one line
file.readlines()     # Reads all lines and returns a list
```

#### Writing to a File

```python
file.write("Hello, Python!")
```

Writes a string to the file.

```python
file.writelines(["First line\n", "Second line\n"])
```

Writes multiple strings to the file. Newline characters must be included when needed.

#### File Position

```python
file.tell()          # Returns the current file position
file.seek(0)         # Moves the file position to the beginning
```

#### Checking and Removing Files

```python
import os

os.path.exists("file.txt")  # Checks whether the file exists
os.remove("file.txt")       # Deletes the file
```

#### Simple Read Example

```python
with open("file.txt", "r") as file:
    print(file.read())
```

#### Simple Write Example

```python
with open("file.txt", "w") as file:
    file.write("Hello, Python!")
```

### 7. Regular Expressions (RegEx)
- Introduction to pattern matching in strings.
- Using basic RegEx functions to search, match, and find patterns.

## Summary

Explored Python execution, bytecode, memory management, development tools, file handling, and regular expressions.
  
