
from collections import deque

def round_robin(processes, burst_times, quantum):

    queue = deque()

    # Insert processes into queue
    for i in range(len(processes)):
        queue.append([processes[i], burst_times[i]])

    while queue:

        process, remaining = queue.popleft()

        execution = min(remaining, quantum)

        print(process, "executed for", execution, "units")

        remaining -= execution

        if remaining > 0:
            queue.append([process, remaining])
        else:
            print(process, "completed")


processes = ["P1", "P2", "P3"]
burst_times = [5, 3, 1]
quantum = 2

round_robin(processes, burst_times, quantum)
