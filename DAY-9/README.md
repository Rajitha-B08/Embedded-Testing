
# Day 8 – Python Problem Solving

## Search in a Rotated Sorted Array

### Problem Statement

Given a sorted array rotated at an unknown position, search for a target element and return its index. Return `-1` if the element is not found.

### Approach 

- Find the middle element.
- Identify which half is sorted.
- Check whether the target belongs to that half.
- Continue searching in the appropriate half.

### Python Code

```python
def search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid

        if arr[low] <= arr[mid]:
            if arr[low] <= target < arr[mid]:
                high = mid - 1
            else:
                low = mid + 1
        else:
            if arr[mid] < target <= arr[high]:
                low = mid + 1
            else:
                high = mid - 1

    return -1


arr = [3, 4, 5, 6, 7, 1, 2]
target = 1

print(search(arr, target))
```

### Example

**Input:**

```text
arr = [3, 4, 5, 6, 7, 1, 2]
target = 1
```

**Output:**

```text
5
```

## Sort Strings Based on Their Length

### Problem Statement

Given a list of strings, sort them in ascending order based on their length without using built-in sorting functions.

### Approach – Insertion Sort

- Start from the second element.
- Compare its length with previous elements.
- Shift longer strings to the right.
- Insert the current string in its correct position.

### Python Code

```python
def sort_by_length(arr):
    n = len(arr)

    for i in range(1, n):
        key = arr[i]
        j = i - 1

        while j >= 0 and len(arr[j]) > len(key):
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


arr = ["apple", "hi", "banana", "cat", "a"]

print(sort_by_length(arr))
```

### Example

**Input:**

```text
["apple", "hi", "banana", "cat", "a"]
```

**Output:**

```text
["a", "hi", "cat", "apple", "banana"]
```

## String Compression

### Problem Statement

Given a string, compress consecutive repeating characters by replacing each group with the character followed by its count.

### Approach 

- Traverse the string.
- Count consecutive occurrences of each character.
- Append the character and its count to the result.
- Repeat until the entire string is processed.

### Python Code

```python
def compress(s):
    result = ""
    i = 0

    while i < len(s):
        char = s[i]
        count = 1

        while i + 1 < len(s) and s[i + 1] == char:
            count += 1
            i += 1

        result += char + str(count)
        i += 1

    return result


s = "aaabb"

print(compress(s))
```

### Examples

**Example 1**

Input:
```text
aaabb
```

Output:
```text
a3b2
```

**Example 2**

Input:
```text
aabbaa
```

Output:
```text
a2b2a2
```

## Regular Expressions and Pattern Matching

### Email Validation

#### Problem Statement

Validate email addresses using regular expressions based on a simplified enterprise email format.

#### Approach

- Define a regular expression for the email format.
- Use `re.fullmatch()` to check the complete email.
- Return valid or invalid based on the match.

#### Python Code

```python
import re

def validate_email(email):
    pattern = r'^[a-zA-Z0-9]+([._%+-][a-zA-Z0-9]+)*@[a-zA-Z0-9-]+(\.[a-zA-Z]{2,})+$'

    if re.fullmatch(pattern, email):
        return "Valid Email"

    return "Invalid Email"


print(validate_email("student123@gmail.com"))
print(validate_email("student@gmail"))
```

#### Example

**Input:**

```text
student123@gmail.com
student@gmail
```

**Output:**

```text
Valid Email
Invalid Email
```

### Extract Phone Numbers from Natural Text

#### Problem Statement

Extract phone numbers from a given text containing different phone number formats.

#### Approach

- Define a regular expression supporting multiple phone number formats.
- Use `re.findall()` to find all matching phone numbers.
- Return the extracted numbers.

#### Python Code

```python
import re

def extract_phone_numbers(text):
    pattern = r'(?<!\d)(?:\+\d{1,3}[\s.-]?)?(?:\(\d{2,4}\)|\d{2,4})[\s.-]?\d{3,4}[\s.-]?\d{4}(?!\d)|(?<!\d)(?:\+\d{1,3}[\s.-]?)?\d{5}[\s.-]\d{5}(?!\d)'

    return re.findall(pattern, text)


text = "Contact: 98765 43210 or +91-9876543210"

print(extract_phone_numbers(text))
```

#### Example

**Input:**

```text
Contact: 98765 43210 or +91-9876543210
```

**Output:**

```text
['98765 43210', '+91-9876543210']
```

### Invoice Number Validation with Checksum Stub

#### Problem Statement

Validate invoice numbers following the format `INV-YYYYMM-SSSSSS`.

- `YYYY` – Year
- `MM` – Month
- `SSSSSS` – Serial Number

Include a placeholder checksum validation function.

#### Approach

- Define a regular expression for the invoice format.
- Extract the year, month, and serial number.
- Validate the month between 01 and 12.
- Call the checksum function.

#### Python Code

```python
import re

def checksum_valid(invoice):
    # Checksum logic to be implemented later
    return True


def validate_invoice(invoice):
    pattern = r'^INV-(\d{4})(\d{2})-(\d{6})$'

    match = re.fullmatch(pattern, invoice)

    if not match:
        return False

    year = match.group(1)
    month = int(match.group(2))
    serial = match.group(3)

    if month < 1 or month > 12:
        return False

    if not checksum_valid(invoice):
        return False

    return True


invoice = "INV-202511-000123"

if validate_invoice(invoice):
    print("Valid Invoice")
else:
    print("Invalid Invoice")
```

#### Example

**Input:**

```text
INV-202511-000123
```

**Output:**

```text
Valid Invoice
```

## Unicode-Aware Anagram Grouping

### Problem Statement

Given a list of product names containing different languages, uppercase/lowercase characters, and Unicode accents, group the anagrams together.

Names should be compared after case folding and accent normalization.

### Approach 

- Convert each name using `casefold()`.
- Normalize Unicode characters using `NFKD`.
- Remove combining marks to handle accents.
- Count the frequency of each character.
- Use the frequency count as a dictionary key.
- Group names having the same key.

### Python Code

```python
import unicodedata

def normalize_name(name):
    name = name.casefold()
    name = unicodedata.normalize('NFKD', name)

    result = ""

    for ch in name:
        if not unicodedata.category(ch).startswith('M'):
            result += ch

    return result


def get_signature(name):
    frequency = {}

    for ch in name:
        frequency[ch] = frequency.get(ch, 0) + 1

    return frozenset(frequency.items())


def group_anagrams(products):
    groups = {}

    for product in products:
        normalized = normalize_name(product)
        key = get_signature(normalized)

        if key not in groups:
            groups[key] = []

        groups[key].append(product)

    return list(groups.values())


products = [
    "listen", "silent", "enlist",
    "Café", "Cafe", "face",
    "race", "care"
]

print(group_anagrams(products))
```

### Example

**Input:**

```python
[
    "listen", "silent", "enlist",
    "Café", "Cafe", "face",
    "race", "care"
]
```

**Output:**

```python
[
    ['listen', 'silent', 'enlist'],
    ['Café', 'Cafe', 'face'],
    ['race', 'care']
]
```

## Edge Cases

| Problem | Edge Cases |
|---|---|
| Rotated Array Search | Empty array, single element, target not found, unrotated array, duplicate elements |
| Sort Strings by Length | Empty list, single string, equal-length strings, empty strings, already sorted list |
| String Compression | Empty string, single character, no repeating characters, all characters repeating, count greater than 9 |
| Email Validation | Missing `@`, missing domain, invalid characters, empty email, multiple `@` symbols |
| Phone Extraction | No phone number, multiple numbers, short number, long number, different separators |
| Invoice Validation | Invalid prefix, incorrect length, invalid month, missing hyphens, invalid serial number |
| Unicode Anagrams | Empty list, single product, uppercase/lowercase, accented characters, empty strings, different character frequencies |
