n = 4
q = [0] * n

front = -1
rear = -1

bt = [5, 3, 7, 2]
tq = 2

# Insert processes
for i in range(n):
    if front == -1:
        front = rear = 0
    else:
        rear = (rear + 1) % n

    q[rear] = i

time = 0

while front != -1:

    p = q[front]

    # Delete process
    if front == rear:
        front = rear = -1
    else:
        front = (front + 1) % n

    x = min(tq, bt[p])
    bt[p] -= x
    time += x

    print("P", p + 1, "Remaining:", bt[p])

    # Insert unfinished process
    if bt[p] > 0:

        if front == -1:
            front = rear = 0
        else:
            rear = (rear + 1) % n

        q[rear] = p

    else:
        print("P", p + 1, "Completed at:", time)
