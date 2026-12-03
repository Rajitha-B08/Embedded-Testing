# Day 5 – Selenium Locators: XPath and CSS Selectors

## Topics Covered

- XPath introduction and syntax
- Absolute XPath and Relative XPath
- XPath functions
- XPath axes
- XPath shortcuts
- CSS selectors and their syntax
- CSS attribute selectors
- CSS combinators
- CSS pseudo-classes
- Locating elements using XPath and CSS selectors in Selenium Python

---

## 1. XPath

XPath (XML Path Language) is used to locate elements in an HTML or XML document based on their attributes, text, position, and relationships with other elements.

### Types of XPath

| Type | Syntax | Description |
|---|---|---|
| Absolute XPath | `/html/body/div/input` | Starts from the root and follows the complete path |
| Relative XPath | `//input[@id='username']` | Locates an element using conditions |

### XPath Functions – Syntax

| Function | Syntax | Description |
|---|---|---|
| `text()` | `//tag[text()='value']` | Matches exact direct text |
| `contains()` | `//tag[contains(@attr,'value')]` | Matches partial text or attribute value |
| `starts-with()` | `//tag[starts-with(@attr,'value')]` | Matches an attribute or text starting with a value |
| `normalize-space()` | `//tag[normalize-space()='value']` | Removes extra whitespace |
| `position()` | `//tag[position()=2]` | Selects an element based on position |
| `last()` | `//tag[last()]` | Selects the last element |
| `count()` | `count(//tag)` | Counts matching elements |
| `not()` | `//tag[not(@attr)]` | Selects elements without the specified attribute |
| `boolean()` | `//tag[boolean(@attr)]` | Evaluates an attribute as true or false |
| `string()` | `string(@attr)` | Converts a value to a string |
| `concat()` | `concat('A','B')` | Joins strings |
| `string-length()` | `string-length('Hello')` | Returns the string length |
| `substring()` | `substring('Hello',2,3)` | Extracts part of a string |
| `substring-before()` | `substring-before('abc-def','-')` | Returns the part before a value |
| `substring-after()` | `substring-after('abc-def','-')` | Returns the part after a value |
| `translate()` | `translate('abc','abc','ABC')` | Replaces characters |
| `name()` | `name()` | Returns the node name |
| `local-name()` | `local-name()` | Returns the node name without its namespace prefix |
| `namespace-uri()` | `namespace-uri()` | Returns the namespace URI |
| `lang()` | `lang('en')` | Checks the language |
| `true()` | `true()` | Returns true |
| `false()` | `false()` | Returns false |
| `id()` | `id('element-id')` | Selects an element by its XML ID |

### XPath Conditions and Operators

| Syntax | Description |
|---|---|
| `[@id='value']` | Attribute equality |
| `[@id]` | Attribute existence |
| `[text()='value']` | Exact direct text |
| `[condition1 and condition2]` | Both conditions must be true |
| `[condition1 or condition2]` | Either condition can be true |
| `[not(condition)]` | Negates a condition |
| `[1]` | Selects the first matching element in the relevant context |
| `[last()]` | Selects the last matching element in the relevant context |

### XPath Axes – Syntax

| Axis | Syntax | Description |
|---|---|---|
| `ancestor` | `//element/ancestor::tag` | Selects all ancestors |
| `ancestor-or-self` | `//element/ancestor-or-self::*` | Selects the element and its ancestors |
| `parent` | `//element/parent::tag` | Selects the direct parent |
| `child` | `//element/child::tag` | Selects direct children |
| `descendant` | `//element/descendant::tag` | Selects all descendants |
| `descendant-or-self` | `//element/descendant-or-self::*` | Selects the element and its descendants |
| `following-sibling` | `//element/following-sibling::tag` | Selects later siblings |
| `preceding-sibling` | `//element/preceding-sibling::tag` | Selects earlier siblings |
| `following` | `//element/following::tag` | Selects elements appearing after the current element in document order, excluding descendants |
| `preceding` | `//element/preceding::tag` | Selects elements appearing before the current element in document order, excluding ancestors |
| `self` | `//element/self::tag` | Selects the current element if it matches |

### XPath Shortcuts

| Shortcut | Syntax | Description |
|---|---|---|
| `//` | `//tag` | Searches for elements anywhere below the current context |
| `/` | `parent/child` | Selects direct children |
| `..` | `//tag/..` | Selects the parent |
| `.` | `.` or `.//tag` | Refers to the current element |
| `@` | `//tag[@id='value']` | Selects an attribute |
| `*` | `//*` | Selects any element |
| `[]` | `//tag[condition]` | Applies a condition or position |

### XPath Example

```python
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.sreenidhirajakrishnan.com/practice")

# Locate the leaf node using its ID
leaf = driver.find_element(
    By.XPATH,
    "//div[@id='grandparent']/div[@id='parent']/div[@id='child']/span[@id='leaf']"
)

print(leaf.text)
```

**Explanation:**

- `//div[@id='grandparent']` – Locates the grandparent.
- `/div[@id='parent']` – Moves to its direct child.
- `/div[@id='child']` – Moves to the next direct child.
- `/span[@id='leaf']` – Locates the leaf node.

---

## 2. CSS Selectors

CSS selectors are used to locate HTML elements using their tag names, IDs, classes, attributes, and relationships.

### Basic CSS Selectors – Syntax

| Selector | Syntax | Description |
|---|---|---|
| Tag | `input` | Selects elements by tag name |
| ID | `#element-id` | Selects an element by ID |
| Class | `.class-name` | Selects elements by class |
| Tag + ID | `input#username` | Selects an input with a specific ID |
| Tag + Class | `input.form-control` | Selects inputs with a specific class |
| Multiple classes | `.class1.class2` | Selects elements having both classes |
| Universal | `*` | Selects any element |

### CSS Attribute Selectors – Syntax

| Selector | Syntax | Description |
|---|---|---|
| Attribute existence | `[attribute]` | Attribute exists |
| Exact match | `[attribute='value']` | Exact attribute value |
| Starts with | `[attribute^='value']` | Attribute starts with a value |
| Ends with | `[attribute$='value']` | Attribute ends with a value |
| Contains | `[attribute*='value']` | Attribute contains a value |
| Whole word | `[attribute~='value']` | Attribute contains a complete whitespace-separated word |
| Hyphen prefix | `[attribute\|='value']` | Attribute equals the value or starts with it followed by a hyphen |

### CSS Combinators – Syntax

| Combinator | Syntax | Description |
|---|---|---|
| Descendant | `parent child` | Selects descendants at any depth |
| Child | `parent > child` | Selects direct children |
| Adjacent sibling | `element1 + element2` | Selects the immediately following sibling |
| General sibling | `element1 ~ element2` | Selects all matching later siblings |

### CSS Pseudo-Classes – Syntax

| Pseudo-class | Syntax | Description |
|---|---|---|
| First child | `tag:first-child` | Selects the first child |
| Last child | `tag:last-child` | Selects the last child |
| Nth child | `tag:nth-child(n)` | Selects a child by position |
| Nth of type | `tag:nth-of-type(n)` | Selects an element by position among same-tag siblings |
| First of type | `tag:first-of-type` | Selects the first element of its type |
| Last of type | `tag:last-of-type` | Selects the last element of its type |
| Not | `tag:not(selector)` | Excludes matching elements |
| Checked | `input:checked` | Selects checked inputs |
| Disabled | `button:disabled` | Selects disabled buttons |
| Enabled | `button:enabled` | Selects enabled buttons |
| Required | `input:required` | Selects required inputs |
| Empty | `tag:empty` | Selects elements without children or text |
| Focus | `input:focus` | Selects the focused input |
| Only child | `tag:only-child` | Selects an element that is its parent's only child |

### CSS Position Patterns

| Syntax | Description |
|---|---|
| `:nth-child(1)` | First child |
| `:nth-child(2)` | Second child |
| `:nth-child(odd)` | Odd-numbered children |
| `:nth-child(even)` | Even-numbered children |
| `:nth-child(3n)` | Every third child |
| `:nth-child(3n+1)` | First, fourth, seventh, etc. |

### CSS Selector Example

```python
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.sreenidhirajakrishnan.com/practice")

# Locate the CSS-only target using its data-css attribute
element = driver.find_element(
    By.CSS_SELECTOR,
    "[data-css='css-only-target']"
)

print(element.text)
```

**Explanation:**

- `[data-css='css-only-target']` – Selects the element whose `data-css` attribute exactly matches the given value.
- `By.CSS_SELECTOR` – Tells Selenium to use a CSS selector.
- `find_element()` – Returns the first matching element.

---

## 3. XPath vs CSS Selectors

| Feature | XPath | CSS Selector |
|---|---|---|
| Locate by ID | `//*[@id='username']` | `#username` |
| Locate by class | `//*[contains(@class,'form-control')]` | `.form-control` |
| Locate by tag | `//input` | `input` |
| Locate by attribute | `//input[@type='password']` | `input[type='password']` |
| Locate by text | `//button[text()='Login']` | No standard text-matching selector |
| Locate parent | `//input/..` | No standard parent selector |
| Locate direct child | `//div/input` | `div > input` |
| Locate descendant | `//div//input` | `div input` |
| Locate following sibling | `//label/following-sibling::input` | `label ~ input` |
| Locate immediate sibling | `//label/following-sibling::input[1]` | `label + input` |
| Attribute starts with | `//input[starts-with(@id,'user')]` | `input[id^='user']` |
| Attribute contains | `//input[contains(@id,'user')]` | `input[id*='user']` |
