# Lab 13 - Task 4: Race Condition Demonstration
# Goal: Understand the dangers of concurrent access to shared resources

import threading
import time

print("=" * 60)
print("TASK 4: Race Conditions - See Them, Fix Them")
print("=" * 60)

print("\nWhat is a Race Condition?")
print("When multiple threads access shared data simultaneously,")
print("and at least one modifies it, results become unpredictable.")

# Shared counter
counter_unsafe = 0
counter_safe = 0

# Lock for safe version
counter_lock = threading.Lock()

def increment_unsafe(iterations):
    """Increment counter WITHOUT thread safety"""
    global counter_unsafe
    for _ in range(iterations):
        # Read-Modify-Write operation (NOT atomic!)
        temp = counter_unsafe  # Read
        temp = temp + 1        # Modify
        counter_unsafe = temp  # Write

def increment_safe(iterations):
    """Increment counter WITH thread safety"""
    global counter_safe
    for _ in range(iterations):
        with counter_lock:  # Lock ensures only one thread at a time
            temp = counter_safe
            temp = temp + 1
            counter_safe = temp

# Test parameters
NUM_THREADS = 5
INCREMENTS_PER_THREAD = 100000
EXPECTED_RESULT = NUM_THREADS * INCREMENTS_PER_THREAD

print("\n" + "=" * 60)
print("TEST WITHOUT LOCK (Race Condition)")
print("=" * 60)

print(f"\nSetup:")
print(f"- Threads: {NUM_THREADS}")
print(f"- Increments per thread: {INCREMENTS_PER_THREAD}")
print(f"- Expected final value: {EXPECTED_RESULT}")

# Reset counter
counter_unsafe = 0

# Create and start threads
threads = []
start_time = time.perf_counter()

for _ in range(NUM_THREADS):
    thread = threading.Thread(target=increment_unsafe, args=(INCREMENTS_PER_THREAD,))
    threads.append(thread)
    thread.start()

# Wait for all threads
for thread in threads:
    thread.join()

unsafe_time = time.perf_counter() - start_time

print(f"\nResults:")
print(f"Expected value: {EXPECTED_RESULT}")
print(f"Actual value:   {counter_unsafe}")
print(f"Difference:     {EXPECTED_RESULT - counter_unsafe}")
print(f"Time taken:     {unsafe_time:.4f} seconds")

if counter_unsafe != EXPECTED_RESULT:
    print("\n⚠ RACE CONDITION DETECTED!")
    print("Multiple threads modified the counter simultaneously,")
    print("causing lost updates.")
else:
    print("\n(Sometimes you get lucky and don't see the race condition)")
    print("Run the program multiple times to observe different results")

print("\n" + "=" * 60)
print("WHY THIS HAPPENS")
print("=" * 60)

print("""
Thread 1 reads:    counter = 100
Thread 2 reads:    counter = 100  (also reads 100!)
Thread 1 writes:   counter = 101
Thread 2 writes:   counter = 101  (overwrites Thread 1's update!)

Expected: 102
Actual: 101
Result: Lost update!
""")

print("\n" + "=" * 60)
print("TEST WITH LOCK (Thread-Safe)")
print("=" * 60)

# Reset counter
counter_safe = 0

# Create and start threads
threads = []
start_time = time.perf_counter()

for _ in range(NUM_THREADS):
    thread = threading.Thread(target=increment_safe, args=(INCREMENTS_PER_THREAD,))
    threads.append(thread)
    thread.start()

# Wait for all threads
for thread in threads:
    thread.join()

safe_time = time.perf_counter() - start_time

print(f"\nResults:")
print(f"Expected value: {EXPECTED_RESULT}")
print(f"Actual value:   {counter_safe}")
print(f"Difference:     {EXPECTED_RESULT - counter_safe}")
print(f"Time taken:     {safe_time:.4f} seconds")

if counter_safe == EXPECTED_RESULT:
    print("\n✓ SUCCESS! Lock prevented race condition.")
    print("Only one thread could modify the counter at a time.")
else:
    print("\n⚠ Unexpected: Still incorrect. Check implementation.")

print("\n" + "=" * 60)
print("PERFORMANCE IMPACT")
print("=" * 60)

print(f"\nWithout lock: {unsafe_time:.4f} seconds (faster but WRONG)")
print(f"With lock:    {safe_time:.4f} seconds (slower but CORRECT)")
print(f"Overhead:     {((safe_time - unsafe_time) / unsafe_time * 100):.1f}%")

print("\nKey insight:")
print("Locks add overhead, but correctness > speed")

print("\n" + "=" * 60)
print("DEMONSTRATION: Visual Race Condition")
print("=" * 60)

# Visual demonstration with banking example
class BankAccount:
    def __init__(self, balance=1000):
        self.balance = balance
        self.lock = threading.Lock()

    def withdraw_unsafe(self, amount):
        """Withdraw without lock"""
        if self.balance >= amount:
            # Simulate some processing time
            time.sleep(0.001)
            self.balance -= amount
            return True
        return False

    def withdraw_safe(self, amount):
        """Withdraw with lock"""
        with self.lock:
            if self.balance >= amount:
                time.sleep(0.001)
                self.balance -= amount
                return True
            return False

print("\nBank Account Example:")
print("Initial balance: $1000")
print("5 threads each try to withdraw $300")
print("Expected: Only 3 withdrawals should succeed")

# Test unsafe version
account_unsafe = BankAccount(1000)
withdrawal_threads = []

for i in range(5):
    thread = threading.Thread(target=account_unsafe.withdraw_unsafe, args=(300,))
    withdrawal_threads.append(thread)
    thread.start()

for thread in withdrawal_threads:
    thread.join()

print(f"\nWithout lock:")
print(f"Final balance: ${account_unsafe.balance}")

if account_unsafe.balance < 0:
    print("⚠ OVERDRAFT! Race condition allowed invalid state.")
else:
    print("(May need to run multiple times to see the race condition)")

# Test safe version
account_safe = BankAccount(1000)
withdrawal_threads = []

for i in range(5):
    thread = threading.Thread(target=account_safe.withdraw_safe, args=(300,))
    withdrawal_threads.append(thread)
    thread.start()

for thread in withdrawal_threads:
    thread.join()

print(f"\nWith lock:")
print(f"Final balance: ${account_safe.balance}")

if account_safe.balance >= 0:
    print("✓ SAFE! Lock prevented overdraft.")

print("\n" + "=" * 60)
print("KEY LESSONS")
print("=" * 60)

print("""
1. Race conditions are REAL and DANGEROUS
   - They cause data corruption
   - Results are non-deterministic
   - Hard to debug (appear randomly)

2. Use locks when:
   - Multiple threads access shared data
   - At least one thread modifies the data
   - Operations are not atomic

3. Lock patterns:
   - Use 'with lock:' for automatic release
   - Keep locked sections small
   - Avoid nested locks (deadlock risk)

4. Always test concurrent code thoroughly
   - Race conditions may not appear in every run
   - Stress test with many threads
   - Use tools like ThreadSanitizer
""")

print("=" * 60)
