
from collections import deque

def sliding_window_max(arr, k):

    dq = deque()
    result = []

    for i in range(len(arr)):

        # Remove indices outside the window
        while dq and dq[0] <= i - k:
            dq.popleft()

        # Remove smaller elements
        while dq and arr[dq[-1]] <= arr[i]:
            dq.pop()

        dq.append(i)

        # Store maximum after first window
        if i >= k - 1:
            result.append(arr[dq[0]])

    return result


arr = [1, 3, -1, -3, 5, 3, 6, 7]
k = 3

print(sliding_window_max(arr, k))
