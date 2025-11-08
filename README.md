# Assignment 4: Heap Data Structures — Implementation, Analysis, and Applications  

## Overview
This project demonstrates the implementation and analysis of **Heap Data Structures**, their use in the **Heapsort** algorithm, and their application in **Priority Queue scheduling**.  
It includes:
- An implementation of **Heapsort**, **Merge Sort**, and **Quicksort** for comparison.  
- A complete **Priority Queue** implementation using a **binary max-heap**.  
- Empirical performance analysis with theoretical complexity discussion.  

---

## Project Structure
```
heap_assignment/
├── heapsort_comparison.py     # Heapsort, Merge Sort, Quicksort implementation and timing comparison
├── priority_queue.py          # Priority Queue using binary max-heap (with Task class)
├── sorting_timings_summary.csv# Output timing summary (generated after running heapsort_comparison.py)
├── report.docx                  # Comprehensive report and analysis
└── README.md                  # Project documentation
```

---

## How to Run  

### 1. Requirements
Ensure you have Python 3.8+ installed and the required libraries:  

```bash
pip install pandas
```

### 2. Run the Sorting Comparison
To execute and compare **Heapsort**, **Quicksort**, and **Merge Sort** performance:

```bash
python heapsort_comparison.py
```

This will:
- Verify correctness of all sorting implementations.  
- Benchmark each algorithm under **random**, **sorted**, and **reverse-sorted** input distributions.  
- Save the results as `sorting_timings_summary.csv`.  

### 3. Run the Priority Queue Demonstration
To test the **Priority Queue** functionality:

```bash
python priority_queue.py
```

This will:
- Create a few sample `Task` objects with different priorities.  
- Dynamically update a task’s priority.  
- Extract tasks in **descending order of priority** (highest first).  

