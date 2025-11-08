"""
Description:
Implements a binary max-heap based Priority Queue using a Task dataclass.
Supports insertion, extraction, and dynamic priority updates.
"""

from dataclasses import dataclass, field
from typing import Any, List, Optional

# ==========================
#  TASK DATA STRUCTURE
# ==========================
@dataclass(order=True)
class Task:
    """Represents a task with priority and optional scheduling metadata."""
    priority: int
    task_id: int = field(compare=False)
    arrival_time: Optional[float] = field(default=None, compare=False)
    deadline: Optional[float] = field(default=None, compare=False)
    data: Any = field(default=None, compare=False)

# ==========================
#  PRIORITY QUEUE IMPLEMENTATION
# ==========================
class PriorityQueue:
    """Array-based binary max-heap Priority Queue."""

    def __init__(self):
        self.heap: List[Task] = []
        self.index_map = {}  # task_id → heap index for fast access

    # --- Utility functions ---
    def _swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]
        self.index_map[self.heap[i].task_id] = i
        self.index_map[self.heap[j].task_id] = j

    def _sift_up(self, idx):
        while idx > 0:
            parent = (idx - 1) // 2
            if self.heap[idx].priority > self.heap[parent].priority:
                self._swap(idx, parent)
                idx = parent
            else:
                break

    def _sift_down(self, idx):
        n = len(self.heap)
        while True:
            left = 2 * idx + 1
            right = 2 * idx + 2
            largest = idx
            if left < n and self.heap[left].priority > self.heap[largest].priority:
                largest = left
            if right < n and self.heap[right].priority > self.heap[largest].priority:
                largest = right
            if largest != idx:
                self._swap(idx, largest)
                idx = largest
            else:
                break

    # --- Public Operations ---
    def insert(self, task: Task):
        """Insert a new task."""
        if task.task_id in self.index_map:
            raise KeyError("Task with this ID already exists.")
        self.heap.append(task)
        idx = len(self.heap) - 1
        self.index_map[task.task_id] = idx
        self._sift_up(idx)

    def extract_max(self) -> Task:
        """Remove and return the highest-priority task."""
        if not self.heap:
            raise IndexError("extract from empty PriorityQueue")
        top = self.heap[0]
        last = self.heap.pop()
        del self.index_map[top.task_id]
        if self.heap:
            self.heap[0] = last
            self.index_map[last.task_id] = 0
            self._sift_down(0)
        return top

    def change_priority(self, task_id: int, new_priority: int):
        """Change the priority of an existing task."""
        if task_id not in self.index_map:
            raise KeyError("Task not found")
        idx = self.index_map[task_id]
        old_priority = self.heap[idx].priority
        self.heap[idx].priority = new_priority
        if new_priority > old_priority:
            self._sift_up(idx)
        else:
            self._sift_down(idx)

    def is_empty(self) -> bool:
        """Check if the queue is empty."""
        return len(self.heap) == 0

# ==========================
#  DEMONSTRATION
# ==========================
if __name__ == "__main__":
    pq = PriorityQueue()
    pq.insert(Task(priority=5, task_id=1, data="Email Processing"))
    pq.insert(Task(priority=8, task_id=2, data="Database Backup"))
    pq.insert(Task(priority=3, task_id=3, data="UI Refresh"))
    pq.change_priority(3, 9)

    print("Extracting tasks by priority:")
    while not pq.is_empty():
        task = pq.extract_max()
        print(f"Task {task.task_id} (priority={task.priority}): {task.data}")
