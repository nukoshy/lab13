# Lab 13 - Task 2: CPU-bound Task - Multiprocessing vs Threading
# Goal: Experience the impact of GIL on CPU-bound tasks

import threading
import multiprocessing
import time

def fibonacci(n):
    """Calculate Fibonacci number recursively (CPU-intensive)"""
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def cpu_intensive_task(n):
    """Heavy CPU task: calculate multiple Fibonacci numbers"""
    result = 0
    for i in range(35, 35 + n):
        result += fibonacci(i)
    return result

def threading_worker(task_count, results, index):
    """Worker function for threading"""
    result = cpu_intensive_task(task_count)
    results[index] = result

def multiprocessing_worker(task_count):
    """Worker function for multiprocessing"""
    return cpu_intensive_task(task_count)

if __name__ == '__main__':
    print("=" * 60)
    print("TASK 2: CPU-Bound Task - Understanding GIL Impact")
    print("=" * 60)

    # Test parameters
    NUM_WORKERS = 4
    TASKS_PER_WORKER = 3

    print(f"\nTest setup:")
    print(f"- Workers: {NUM_WORKERS}")
    print(f"- Tasks per worker: {TASKS_PER_WORKER}")
    print(f"- Total calculations: {NUM_WORKERS * TASKS_PER_WORKER}")

    print("\n" + "=" * 60)
    print("SEQUENTIAL VERSION")
    print("=" * 60)

    start_time = time.perf_counter()
    sequential_results = []

    for i in range(NUM_WORKERS):
        result = cpu_intensive_task(TASKS_PER_WORKER)
        sequential_results.append(result)

    sequential_time = time.perf_counter() - start_time

    print(f"Completed {len(sequential_results)} tasks")
    print(f"Time taken: {sequential_time:.4f} seconds")

    print("\n" + "=" * 60)
    print("THREADING VERSION (4 threads)")
    print("=" * 60)

    # Threading approach
    threads = []
    thread_results = [0] * NUM_WORKERS

    start_time = time.perf_counter()

    for i in range(NUM_WORKERS):
        thread = threading.Thread(target=threading_worker, args=(TASKS_PER_WORKER, thread_results, i))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    threading_time = time.perf_counter() - start_time

    print(f"Completed {len(thread_results)} tasks")
    print(f"Time taken: {threading_time:.4f} seconds")

    print("\n" + "=" * 60)
    print("MULTIPROCESSING VERSION (4 processes)")
    print("=" * 60)

    # Multiprocessing approach
    start_time = time.perf_counter()

    with multiprocessing.Pool(processes=NUM_WORKERS) as pool:
        mp_results = pool.map(cpu_intensive_task, [TASKS_PER_WORKER] * NUM_WORKERS)

    mp_time = time.perf_counter() - start_time

    print(f"Completed {len(mp_results)} tasks")
    print(f"Time taken: {mp_time:.4f} seconds")

    print("\n" + "=" * 60)
    print("PERFORMANCE COMPARISON")
    print("=" * 60)

    print(f"\nSequential time:      {sequential_time:.4f} seconds (baseline)")
    print(f"Threading time:       {threading_time:.4f} seconds ({threading_time/sequential_time:.2f}x)")
    print(f"Multiprocessing time: {mp_time:.4f} seconds ({mp_time/sequential_time:.2f}x)")

    print("\nSpeedup factors:")
    print(f"Threading speedup:       {sequential_time/threading_time:.2f}x")
    print(f"Multiprocessing speedup: {sequential_time/mp_time:.2f}x")

    print("\n" + "=" * 60)
    print("KEY OBSERVATIONS")
    print("=" * 60)

    print("\n1. GIL Impact:")
    if threading_time >= sequential_time * 0.9:
        print("   ✓ Threading shows NO significant speedup (GIL prevents parallelism)")
    else:
        print("   ⚠ Unexpected: Threading showed speedup (check results)")

    print("\n2. Multiprocessing:")
    if mp_time < sequential_time * 0.7:
        print("   ✓ Multiprocessing provides significant speedup!")
        print("   - Each process has its own GIL")
        print("   - True parallelism achieved")
    else:
        print("   ⚠ Speedup less than expected (overhead or CPU limitations)")

    print("\n3. Conclusion:")
    print("   For CPU-bound tasks:")
    print("   - Threading ≈ Sequential (due to GIL)")
    print("   - Multiprocessing >> Sequential (bypasses GIL)")

    print("\n" + "=" * 60)
    print("WHY THIS HAPPENS")
    print("=" * 60)
    print("GIL (Global Interpreter Lock):")
    print("- Python's GIL allows only ONE thread to execute Python code at a time")
    print("- Threading helps with I/O (waiting), not CPU (computing)")
    print("- Multiprocessing creates separate Python interpreters (separate GILs)")
    print("- Each process can use a different CPU core")
    print("=" * 60)
