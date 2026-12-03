
# Day 6 – Selenium Python

## Dropdown Handling Using Select Class

### Import
```python
from selenium.webdriver.support.ui import Select
```

### Select Class Methods
```python
dropdown = Select(element)

dropdown.select_by_visible_text("Python")
dropdown.select_by_index(1)
dropdown.select_by_value("python")

dropdown.is_multiple
dropdown.options
dropdown.all_selected_options
dropdown.first_selected_option

dropdown.deselect_all()
dropdown.deselect_by_visible_text("Python")
dropdown.deselect_by_index(1)
dropdown.deselect_by_value("python")
```

### Generic Dropdown Method
```python
def select_dropdown(element, value, method):
    dropdown = Select(element)

    if method == "text":
        dropdown.select_by_visible_text(value)
    elif method == "index":
        dropdown.select_by_index(int(value))
    elif method == "value":
        dropdown.select_by_value(value)
```

### Dropdown Without Select Class
```python
driver.find_element(By.ID, "dropdown").click()

options = driver.find_elements(By.XPATH, "//ul[@role='listbox']/li")

for option in options:
    if option.text == "Python":
        option.click()
        break
```

## Implicit Wait

### Syntax
```python
driver.implicitly_wait(10)
```

### Overwriting Implicit Wait
```python
driver.implicitly_wait(5)
```

### Nullifying Implicit Wait
```python
driver.implicitly_wait(0)
```

## Explicit Wait – WebDriverWait

### Import Statements
```python
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
```

### Basic Syntax
```python
wait = WebDriverWait(driver, 10)

element = wait.until(
    EC.visibility_of_element_located((By.ID, "username"))
)
```

### Expected Conditions

**Title Conditions**
```python
EC.title_is("Home")
EC.title_contains("Home")
```

**URL Conditions**
```python
EC.url_contains("dashboard")
EC.url_to_be("https://example.com/home")
```

**Element Conditions**
```python
EC.presence_of_element_located((By.ID, "username"))
EC.visibility_of_element_located((By.ID, "username"))
EC.visibility_of(element)
EC.presence_of_all_elements_located((By.CLASS_NAME, "items"))
EC.invisibility_of_element_located((By.ID, "loader"))
EC.element_to_be_clickable((By.ID, "submit"))
EC.staleness_of(element)
```

**Text Conditions**
```python
EC.text_to_be_present_in_element((By.ID, "message"), "Success")
EC.text_to_be_present_in_element_value((By.ID, "username"), "admin")
```

**Frame Condition**
```python
EC.frame_to_be_available_and_switch_to_it((By.ID, "frame1"))
```

**Element Selection Conditions**
```python
EC.element_to_be_selected(element)
EC.element_located_to_be_selected((By.ID, "checkbox"))
EC.element_selection_state_to_be(element, True)
EC.element_located_selection_state_to_be((By.ID, "checkbox"), True)
```

**Alert Condition**
```python
EC.alert_is_present()
```

### WebDriverWait Methods
```python
wait.until(condition)
wait.until_not(condition)
```

## Implicit Wait vs Explicit Wait

| Implicit Wait | Explicit Wait |
|---|---|
| Global wait | Condition-based wait |
| Applied to element location | Applied to specific conditions |
| `implicitly_wait()` | `WebDriverWait()` |
