# Day 7 – DSA Practice

## Topics Covered
- Stack
- Queue and Circular Queue
- Deque
- Singly Linked List
- Circular Linked List
- Doubly Linked List

## Problems Practiced


# Day 7 - DSA Problems

## 1. Next Greater Element in a Circular Array

**Problem:** Given a circular array, find the next greater element for every element. If no greater element exists, return -1.

File Name: `greater_element.py`

### Edge Cases
- Empty array.
- Array containing only one element.
- All elements are equal.
- Array containing elements in decreasing order.
- The next greater element is found only after wrapping around.
- No greater element exists for some or all elements.
- Array containing negative numbers.

### Examples

**Example 1:**
```text
Input:  [1, 2, 1]
Output: [2, -1, 2]
```

**Example 2:**
```text
Input:  [5, 4, 3, 2, 1]
Output: [-1, 5, 5, 5, 5]
```

## 2. Text Editor Undo and Redo Using Stacks

**Problem:** Implement a simple text editor that supports typing, undo, and redo operations using stacks.

File Name: `textEditor.py`

### Edge Cases
- Undo when there is no previous operation.
- Redo when there is no operation to redo.
- Typing after an undo clears the redo history.
- Multiple consecutive undo operations.
- Multiple consecutive redo operations.
- Undo and redo when the text is empty.
- Typing an empty string.

### Examples

**Example 1:**
```text
Operations:
Type("Hello")
Type(" World")
Undo()
Redo()

Output: "Hello World"
```

**Example 2:**
```text
Operations:
Type("Hello")
Undo()
Type("Hi")
Redo()

Output: "Hi"
```

## 3. Sliding Window Maximum Using Deque

**Problem:** Given an array and a window size k, find the maximum element in every contiguous window of size k using a deque.

File Name: `max_element.py`

### Edge Cases
- Empty array.
- Window size k = 1.
- Window size k = array length.
- Window size k = 0.
- Window size k greater than array length.
- Array containing duplicate elements.
- Array containing negative numbers.
- Array containing elements in increasing or decreasing order.

### Examples

**Example 1:**
```text
Input:
Array = [1, 3, -1, -3, 5, 3, 6, 7]
k = 3

Output: [3, 3, 5, 5, 6, 7]
```

**Example 2:**
```text
Input:
Array = [4, 4, 4, 4]
k = 2

Output: [4, 4, 4]
```

## 4. Round Robin CPU Scheduling Using Circular Queue

**Problem:** Given the burst time of processes and a time quantum, schedule the processes using Round Robin scheduling with a circular queue.

File Name: `round_robin.py`

### Edge Cases
- No processes available.
- Only one process.
- Time quantum = 1.
- Time quantum greater than or equal to the largest burst time.
- A process finishes exactly at the end of its time quantum.
- All processes have the same burst time.
- Processes have different burst times.
- A process has a burst time of 0.
- Processes require multiple rounds to complete.

### Examples

**Example 1:**
```text
Input:
Burst Times = [5, 3, 7]
Time Quantum = 2

Output:
Execution Order: P1 P2 P3 P1 P2 P3 P1 P3
Completion Times: [12, 9, 15]
```

**Example 2:**
```text
Input:
Burst Times = [4, 2]
Time Quantum = 5

Output:
Execution Order: P1 P2
Completion Times: [4, 6]
```

## 5. Merge Two Sorted Linked Lists

**Problem:** Given two sorted linked lists, merge them into one sorted linked list.

File Name: `sort_list.py`

### Edge Cases
- Both lists are empty.
- One list is empty.
- Both lists contain only one node.
- Lists contain duplicate elements.
- All elements in one list are smaller than the elements in the other.
- Lists contain negative numbers.
- Both lists contain the same elements.

### Examples

**Example 1:**
```text
Input:
List 1: 1 -> 3 -> 5
List 2: 2 -> 4 -> 6

Output:
1 -> 2 -> 3 -> 4 -> 5 -> 6
```

**Example 2:**
```text
Input:
List 1: 1 -> 2 -> 2
List 2: 2 -> 3

Output:
1 -> 2 -> 2 -> 2 -> 3
```

## 6. Split a Circular Linked List into Two Halves

**Problem:** Given a circular linked list, split it into two circular linked lists. If the number of nodes is odd, the first list should contain one extra node.

File Name: `split_list.py`

### Edge Cases
- Empty circular linked list.
- Circular linked list containing only one node.
- Circular linked list containing two nodes.
- Even number of nodes.
- Odd number of nodes.
- Circular linked list containing duplicate values.
- Circular linked list containing negative values.

### Examples

**Example 1:**
```text
Input:
1 -> 2 -> 3 -> 4 -> 5 -> 6 -> (back to 1)

Output:
First Half: 1 -> 2 -> 3 -> (back to 1)
Second Half: 4 -> 5 -> 6 -> (back to 4)
```

**Example 2:**
```text
Input:
1 -> 2 -> 3 -> 4 -> 5 -> (back to 1)

Output:
First Half: 1 -> 2 -> 3 -> (back to 1)
Second Half: 4 -> 5 -> (back to 4)
```
