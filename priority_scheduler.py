"""Activity 6: Priority scheduler (stretch activity).

A larger priority number means a higher priority. Jobs with equal priorities
are released in the order they were added.
"""

import heapq


def schedule_jobs(jobs):
    # Each job is (job_name, priority).
    priority_queue = []
    for order, (job_name, priority) in enumerate(jobs):
        heapq.heappush(priority_queue, (-priority, order, job_name))

    release_order = []
    while priority_queue:
        negative_priority, order, job_name = heapq.heappop(priority_queue)
        release_order.append((job_name, -negative_priority))

    return release_order


def run_tests():
    jobs = [
        ("Job A", 2),
        ("Job B", 5),
        ("Job C", 1),
        ("Job D", 5),
        ("Job E", 3)
    ]
    print("Release order (highest priority first):", schedule_jobs(jobs))
    print("Empty scheduler:", schedule_jobs([]))
    print("Single job:", schedule_jobs([("Only job", 1)]))
    print("Duplicate priorities:", schedule_jobs([("A", 4), ("B", 4), ("C", 2)]))


if __name__ == "__main__":
    run_tests()
