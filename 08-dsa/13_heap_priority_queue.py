# 13_heap_priority_queue.py
# Topic: DSA - Heap and Priority Queue (heapq)
# This program uses heapq: a min-heap always pops the smallest
# item first, which is how a priority queue works.

import heapq

heap = []
for value in [5, 1, 4, 2, 3]:  # change these values to try your own input
    heapq.heappush(heap, value)
print("Heap after pushes:", heap)

popped = [heapq.heappop(heap) for _ in range(len(heap))]
print("Popped in order (smallest first):", popped)

numbers = [9, 2, 7, 1, 8]
print("3 smallest of", numbers, ":", heapq.nsmallest(3, numbers))
print("2 largest of", numbers, ":", heapq.nlargest(2, numbers))

# Sample run:
#   $ python3 13_heap_priority_queue.py
#   Output:
#   Heap after pushes: [1, 2, 4, 5, 3]
#   Popped in order (smallest first): [1, 2, 3, 4, 5]
#   3 smallest of [9, 2, 7, 1, 8] : [1, 2, 7]
#   2 largest of [9, 2, 7, 1, 8] : [9, 8]
