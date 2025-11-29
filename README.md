# Laboratory Work №13 — Concurrency & Parallelism in Python

## Overview

This laboratory work helps you understand the differences between concurrency and parallelism in Python, learn when to use different approaches (threading, multiprocessing, asyncio), and practice measuring performance.

## Learning Objectives

By completing this lab, you will:
- Distinguish concurrency from parallelism
- Understand how Python's GIL (Global Interpreter Lock) works
- Choose between threading, multiprocessing, or asyncio based on task type
- Measure and compare performance
- Parallelize CPU-bound and I/O-bound tasks
- Identify and fix race conditions

## Lab Structure

### Task 1: I/O-Bound Task - Threading vs Sequential
**File:** `task1.py`
**Time:** 20-25 minutes

Demonstrates the benefits of threading for I/O-bound tasks (network downloads).

**What you'll learn:**
- Threading provides significant speedup for I/O operations
- GIL doesn't prevent I/O concurrency
- How to measure performance improvements

**Expected results:**
- Threading version should be 2-5x faster than sequential
- Understanding that threads help when waiting for I/O

---

### Task 2: CPU-Bound Task - Multiprocessing vs Threading
**File:** `task2.py`
**Time:** 25-30 minutes

Demonstrates the impact of GIL on CPU-intensive tasks.

**What you'll learn:**
- Threading doesn't help CPU-bound tasks (due to GIL)
- Multiprocessing bypasses GIL and enables true parallelism
- How to choose the right approach for computational tasks

**Expected results:**
- Threading ≈ Sequential (no speedup due to GIL)
- Multiprocessing >> Sequential (significant speedup)

---

### Task 3: When to Use What - Decision Making
**File:** `task3.py`
**Time:** 15 minutes

Analyzes 6 real-world scenarios and explains which approach to use.

**What you'll learn:**
- Decision-making framework for choosing concurrency approach
- Real-world application scenarios
- Common mistakes to avoid

**Topics covered:**
- I/O-bound tasks → threading or asyncio
- CPU-bound tasks → multiprocessing
- High concurrency → asyncio
- Simple tasks → sequential

---

### Task 4: Race Conditions - See Them, Fix Them
**File:** `task4.py`
**Time:** 20 minutes

Demonstrates race conditions and how to fix them with locks.

**What you'll learn:**
- What race conditions are and why they're dangerous
- How to identify race conditions
- How to use `threading.Lock` for thread safety
- The overhead of synchronization

**Expected results:**
- Without lock → incorrect results (data corruption)
- With lock → correct results (thread-safe)

---

### Task 5: Performance Comparison Table
**File:** `task5.py`
**Time:** 20 minutes

Comprehensive performance analysis of all approaches.

**What you'll learn:**
- How to aggregate and analyze performance data
- Side-by-side comparison of different approaches
- Data-driven decision making

**Provides:**
- Complete performance comparison table
- Key findings and insights
- Practical recommendations

---

### Final Task: Reflection
**File:** `reflection.txt`
**Time:** 5-10 minutes

Write a brief reflection on your learning experience.

**Questions to answer:**
- What did threading accelerate?
- What did multiprocessing accelerate?
- When would asyncio be better?
- What mistakes did you make?
- What became clear about the GIL?

---

## How to Complete This Lab

### Step 1: Run Each Task in Order
```bash
cd Lab13

# Task 1: I/O-bound comparison
python3 task1.py

# Task 2: CPU-bound comparison
python3 task2.py

# Task 3: Decision making guide
python3 task3.py

# Task 4: Race conditions
python3 task4.py

# Task 5: Performance table
python3 task5.py
```

### Step 2: Observe and Record Results
- Pay attention to the execution times
- Note the speedup factors
- Observe the race condition behavior

### Step 3: Complete the Reflection
- Open `reflection.txt`
- Answer all questions thoughtfully
- Record your performance data
- List your key takeaways

## Key Concepts

### Concurrency vs Parallelism
- **Concurrency:** Multiple tasks making progress (not necessarily simultaneously)
- **Parallelism:** Multiple tasks executing simultaneously

### The GIL (Global Interpreter Lock)
- Only one thread can execute Python bytecode at a time
- Released during I/O operations
- Prevents true parallelism in CPU-bound tasks
- Doesn't affect multiprocessing (separate processes = separate GILs)

### When to Use What

| Approach         | Best For                | Why                              |
|------------------|-------------------------|----------------------------------|
| Sequential       | Simple tasks            | Simplest, no overhead            |
| Threading        | I/O-bound tasks         | GIL released during I/O          |
| Multiprocessing  | CPU-bound tasks         | Bypasses GIL, true parallelism   |
| Asyncio          | High I/O concurrency    | Minimal overhead, event loop     |

### Race Conditions
- Occur when multiple threads access shared data
- At least one thread modifies the data
- Results become unpredictable
- Fix with locks, but be aware of overhead

## Common Mistakes to Avoid

1. **Using threading for CPU-bound tasks** → No speedup due to GIL
2. **Using multiprocessing for I/O-bound tasks** → Unnecessary overhead
3. **Forgetting to use locks** → Race conditions and data corruption
4. **Not measuring performance** → Guessing instead of knowing
5. **Over-optimizing simple code** → Complexity without benefit

## Performance Tips

1. **Profile first, optimize later**
   - Measure to find bottlenecks
   - Don't guess what's slow

2. **Choose based on task type**
   - I/O-bound → threading/asyncio
   - CPU-bound → multiprocessing

3. **Keep it simple**
   - Start sequential
   - Add concurrency only when needed

4. **Test thoroughly**
   - Race conditions are subtle
   - Stress test concurrent code

## Additional Resources

- Python `threading` documentation
- Python `multiprocessing` documentation
- Understanding the GIL
- asyncio for asynchronous I/O

## Expected Time to Complete

- Task 1: 20-25 minutes
- Task 2: 25-30 minutes
- Task 3: 15 minutes
- Task 4: 20 minutes
- Task 5: 20 minutes
- Reflection: 5-10 minutes

**Total: ~2 hours**

## Success Criteria

You've successfully completed this lab if you can:
- ✓ Explain the difference between concurrency and parallelism
- ✓ Describe how the GIL affects Python programs
- ✓ Choose the right approach for different task types
- ✓ Measure and compare performance
- ✓ Identify and fix race conditions
- ✓ Make data-driven decisions about optimization

## Questions?

If you have questions or encounter issues:
1. Review the code comments
2. Re-read the task descriptions
3. Check your understanding of key concepts
4. Ask your instructor for clarification

---

**Good luck with your lab work!** 🚀
