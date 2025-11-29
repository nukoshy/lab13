# Lab 13 - Task 5: Performance Comparison Table
# Goal: Analyze and compare all performance results

import threading
import multiprocessing
import time
import urllib.request
import ssl

# Create SSL context that doesn't verify certificates (for educational purposes)
ssl_context = ssl._create_unverified_context()

def download_url(url):
    """Download content from URL"""
    try:
        with urllib.request.urlopen(url, timeout=10, context=ssl_context) as response:
            return len(response.read())
    except:
        return 0

def download_worker(urls, results, index):
    """Worker for threading I/O"""
    for url in urls:
        results[index].append(download_url(url))

def fibonacci(n):
    """Calculate Fibonacci recursively"""
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def cpu_task(n):
    """CPU-intensive task"""
    return sum(fibonacci(i) for i in range(30, 30 + n))

def cpu_worker(work_size, results, index):
    """Worker for threading CPU"""
    results[index] = cpu_task(work_size)

def increment_unsafe(n):
    """Increment counter without lock"""
    global counter_unsafe
    for _ in range(n):
        temp = counter_unsafe
        counter_unsafe = temp + 1

def increment_safe(n):
    """Increment counter with lock"""
    global counter_safe
    for _ in range(n):
        with counter_lock:
            temp = counter_safe
            counter_safe = temp + 1

if __name__ == '__main__':
    print("=" * 60)
    print("TASK 5: Performance Comparison Laboratory")
    print("=" * 60)

    print("\nThis task runs all previous experiments and displays")
    print("comprehensive performance metrics in a comparison table.")

    # Store all results
    results = {}

    print("\n" + "=" * 60)
    print("EXPERIMENT 1: I/O-Bound Task (URL Downloads)")
    print("=" * 60)

    # Smaller test for quick results
    URLS = [
        f"https://jsonplaceholder.typicode.com/posts/{i}"
        for i in range(1, 11)  # 10 URLs for faster testing
    ]

    # Sequential I/O
    print("\nRunning sequential download...")
    start = time.perf_counter()
    seq_io_results = [download_url(url) for url in URLS]
    sequential_io_time = time.perf_counter() - start

    # Threading I/O
    print("Running threaded download...")
    NUM_THREADS = 5
    thread_results = [[] for _ in range(NUM_THREADS)]
    urls_per_thread = len(URLS) // NUM_THREADS

    start = time.perf_counter()
    threads = []

    for i in range(NUM_THREADS):
        start_idx = i * urls_per_thread
        end_idx = start_idx + urls_per_thread if i < NUM_THREADS - 1 else len(URLS)
        url_chunk = URLS[start_idx:end_idx]
        thread = threading.Thread(target=download_worker, args=(url_chunk, thread_results, i))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    threading_io_time = time.perf_counter() - start

    results['io_bound'] = {
        'sequential': sequential_io_time,
        'threading': threading_io_time,
        'multiprocessing': None  # N/A for I/O
    }

    print(f"Sequential: {sequential_io_time:.4f}s")
    print(f"Threading:  {threading_io_time:.4f}s")

    print("\n" + "=" * 60)
    print("EXPERIMENT 2: CPU-Bound Task (Fibonacci)")
    print("=" * 60)

    TASK_COUNT = 4
    WORK_SIZE = 5

    # Sequential CPU
    print("\nRunning sequential computation...")
    start = time.perf_counter()
    seq_cpu_results = [cpu_task(WORK_SIZE) for _ in range(TASK_COUNT)]
    sequential_cpu_time = time.perf_counter() - start

    # Threading CPU
    print("Running threaded computation...")
    thread_results = [0] * TASK_COUNT

    start = time.perf_counter()
    threads = []

    for i in range(TASK_COUNT):
        thread = threading.Thread(target=cpu_worker, args=(WORK_SIZE, thread_results, i))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    threading_cpu_time = time.perf_counter() - start

    # Multiprocessing CPU
    print("Running multiprocessing computation...")
    start = time.perf_counter()

    with multiprocessing.Pool(processes=TASK_COUNT) as pool:
        mp_cpu_results = pool.map(cpu_task, [WORK_SIZE] * TASK_COUNT)

    mp_cpu_time = time.perf_counter() - start

    results['cpu_bound'] = {
        'sequential': sequential_cpu_time,
        'threading': threading_cpu_time,
        'multiprocessing': mp_cpu_time
    }

    print(f"Sequential:      {sequential_cpu_time:.4f}s")
    print(f"Threading:       {threading_cpu_time:.4f}s")
    print(f"Multiprocessing: {mp_cpu_time:.4f}s")

    print("\n" + "=" * 60)
    print("EXPERIMENT 3: Race Condition Impact")
    print("=" * 60)

    counter_unsafe = 0
    counter_safe = 0
    counter_lock = threading.Lock()

    NUM_THREADS_RACE = 5
    INCREMENTS = 10000

    # Without lock
    print("\nRunning without lock...")
    counter_unsafe = 0
    start = time.perf_counter()

    threads = []
    for _ in range(NUM_THREADS_RACE):
        thread = threading.Thread(target=increment_unsafe, args=(INCREMENTS,))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    unsafe_time = time.perf_counter() - start
    expected = NUM_THREADS_RACE * INCREMENTS

    # With lock
    print("Running with lock...")
    counter_safe = 0
    start = time.perf_counter()

    threads = []
    for _ in range(NUM_THREADS_RACE):
        thread = threading.Thread(target=increment_safe, args=(INCREMENTS,))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    safe_time = time.perf_counter() - start

    results['race_condition'] = {
        'without_lock': {'time': unsafe_time, 'correct': counter_unsafe == expected},
        'with_lock': {'time': safe_time, 'correct': counter_safe == expected}
    }

    print(f"Without lock: {unsafe_time:.4f}s (Result: {counter_unsafe}/{expected})")
    print(f"With lock:    {safe_time:.4f}s (Result: {counter_safe}/{expected})")

    print("\n" + "=" * 80)
    print("COMPREHENSIVE PERFORMANCE COMPARISON TABLE")
    print("=" * 80)

    print("""
╔════════════════════════════╦════════════════╦════════════════╦════════════════╗
║ Task Type                  ║ Sequential     ║ Threading      ║ Multiprocessing║
╠════════════════════════════╬════════════════╬════════════════╬════════════════╣""")

    # I/O-bound results
    seq_io = results['io_bound']['sequential']
    thr_io = results['io_bound']['threading']
    print(f"║ I/O-Bound (Downloads)      ║ {seq_io:>10.4f}s   ║ {thr_io:>10.4f}s   ║ N/A            ║")
    print(f"║   Speedup vs Sequential    ║ 1.00x          ║ {seq_io/thr_io:>10.2f}x      ║ -              ║")
    print("╠════════════════════════════╬════════════════╬════════════════╬════════════════╣")

    # CPU-bound results
    seq_cpu = results['cpu_bound']['sequential']
    thr_cpu = results['cpu_bound']['threading']
    mp_cpu = results['cpu_bound']['multiprocessing']
    print(f"║ CPU-Bound (Fibonacci)      ║ {seq_cpu:>10.4f}s   ║ {thr_cpu:>10.4f}s   ║ {mp_cpu:>10.4f}s   ║")
    print(f"║   Speedup vs Sequential    ║ 1.00x          ║ {seq_cpu/thr_cpu:>10.2f}x      ║ {seq_cpu/mp_cpu:>10.2f}x      ║")
    print("╠════════════════════════════╬════════════════╬════════════════╬════════════════╣")

    # Race condition results
    unsafe_t = results['race_condition']['without_lock']['time']
    safe_t = results['race_condition']['with_lock']['time']
    unsafe_correct = "✓" if results['race_condition']['without_lock']['correct'] else "✗"
    safe_correct = "✓" if results['race_condition']['with_lock']['correct'] else "✗"

    print(f"║ Race Condition Test        ║ -              ║                ║                ║")
    print(f"║   Without Lock             ║ -              ║ {unsafe_t:>10.4f}s   ║ -              ║")
    print(f"║   Correctness              ║ -              ║ {unsafe_correct:>14}  ║ -              ║")
    print(f"║   With Lock                ║ -              ║ {safe_t:>10.4f}s   ║ -              ║")
    print(f"║   Correctness              ║ -              ║ {safe_correct:>14}  ║ -              ║")
    print("╚════════════════════════════╩════════════════╩════════════════╩════════════════╝")

    print("\n" + "=" * 80)
    print("KEY FINDINGS")
    print("=" * 80)

    print("\n1. I/O-Bound Tasks:")
    io_speedup = seq_io / thr_io
    if io_speedup > 1.5:
        print(f"   ✓ Threading provides {io_speedup:.2f}x speedup")
        print("   → GIL is released during I/O operations")
        print("   → Threads can wait for network responses concurrently")
    else:
        print(f"   ⚠ Threading speedup only {io_speedup:.2f}x (check network)")

    print("\n2. CPU-Bound Tasks:")
    threading_slowdown = thr_cpu / seq_cpu
    mp_speedup = seq_cpu / mp_cpu
    print(f"   ✗ Threading is {threading_slowdown:.2f}x vs sequential (GIL impact)")
    print("   → GIL prevents parallel execution")
    print("   → Threads compete for single interpreter lock")
    if mp_speedup > 1.5:
        print(f"   ✓ Multiprocessing provides {mp_speedup:.2f}x speedup")
        print("   → Each process has separate GIL")
        print("   → True parallelism on multiple cores")

    print("\n3. Race Conditions:")
    if not results['race_condition']['without_lock']['correct']:
        print("   ✗ Without lock: INCORRECT results (data corruption)")
    else:
        print("   ⚠ Without lock: Correct this time, but not guaranteed")
    if results['race_condition']['with_lock']['correct']:
        print("   ✓ With lock: CORRECT results (thread-safe)")
    overhead = ((safe_t - unsafe_t) / unsafe_t) * 100
    print(f"   → Lock overhead: {overhead:.1f}%")
    print("   → Correctness is more important than speed")

    print("\n" + "=" * 80)
    print("RECOMMENDATIONS")
    print("=" * 80)

    print("""
Based on these experiments:

✓ Use THREADING for:
  - I/O-bound tasks (network, disk, database)
  - Moderate concurrency needs (<100 threads)
  - Simple concurrent operations

✓ Use MULTIPROCESSING for:
  - CPU-bound tasks (computation, processing)
  - When you need true parallelism
  - When you have multiple CPU cores available

✓ Use LOCKS when:
  - Multiple threads access shared mutable state
  - Operations are not atomic
  - Data integrity is critical

✗ AVOID:
  - Threading for CPU-intensive tasks (GIL limitation)
  - Multiprocessing for simple I/O tasks (overhead)
  - Shared state without synchronization (race conditions)
""")

    print("=" * 80)
    print("EXPERIMENT COMPLETE")
    print("=" * 80)
