# Lab 13 - Task 1: I/O-bound Task - Threading vs Sequential
# Goal: Understand where threads provide real speedup

import threading
import time
import urllib.request
import ssl

print("=" * 60)
print("TASK 1: I/O-Bound Task - Threading vs Sequential")
print("=" * 60)

# List of ~20 URLs for testing (using placeholder images)
URLS = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/posts/2",
    "https://jsonplaceholder.typicode.com/posts/3",
    "https://jsonplaceholder.typicode.com/posts/4",
    "https://jsonplaceholder.typicode.com/posts/5",
    "https://jsonplaceholder.typicode.com/posts/6",
    "https://jsonplaceholder.typicode.com/posts/7",
    "https://jsonplaceholder.typicode.com/posts/8",
    "https://jsonplaceholder.typicode.com/posts/9",
    "https://jsonplaceholder.typicode.com/posts/10",
    "https://jsonplaceholder.typicode.com/posts/11",
    "https://jsonplaceholder.typicode.com/posts/12",
    "https://jsonplaceholder.typicode.com/posts/13",
    "https://jsonplaceholder.typicode.com/posts/14",
    "https://jsonplaceholder.typicode.com/posts/15",
    "https://jsonplaceholder.typicode.com/posts/16",
    "https://jsonplaceholder.typicode.com/posts/17",
    "https://jsonplaceholder.typicode.com/posts/18",
    "https://jsonplaceholder.typicode.com/posts/19",
    "https://jsonplaceholder.typicode.com/posts/20",
]

# Create SSL context that doesn't verify certificates (for educational purposes)
ssl_context = ssl._create_unverified_context()

def download_url(url):
    """Download content from URL"""
    try:
        with urllib.request.urlopen(url, timeout=10, context=ssl_context) as response:
            data = response.read()
            return len(data)
    except Exception as e:
        print(f"Error downloading {url}: {e}")
        return 0

print("\n" + "=" * 60)
print("SEQUENTIAL VERSION")
print("=" * 60)

# Sequential download
start_time = time.perf_counter()
sequential_results = []

for url in URLS:
    size = download_url(url)
    sequential_results.append(size)

sequential_time = time.perf_counter() - start_time

print(f"Downloaded {len(sequential_results)} URLs")
print(f"Total data: {sum(sequential_results)} bytes")
print(f"Time taken: {sequential_time:.4f} seconds")

print("\n" + "=" * 60)
print("THREADING VERSION (10 threads)")
print("=" * 60)

# Threading download
def download_worker(urls, results, index):
    """Worker function for threading"""
    for url in urls:
        size = download_url(url)
        results[index].append(size)

# Prepare threading
NUM_THREADS = 10
threads = []
thread_results = [[] for _ in range(NUM_THREADS)]

# Distribute URLs among threads
urls_per_thread = len(URLS) // NUM_THREADS
url_chunks = []
for i in range(NUM_THREADS):
    start_idx = i * urls_per_thread
    end_idx = start_idx + urls_per_thread if i < NUM_THREADS - 1 else len(URLS)
    url_chunks.append(URLS[start_idx:end_idx])

start_time = time.perf_counter()

# Create and start threads
for i in range(NUM_THREADS):
    thread = threading.Thread(target=download_worker, args=(url_chunks[i], thread_results, i))
    threads.append(thread)
    thread.start()

# Wait for all threads to complete
for thread in threads:
    thread.join()

threading_time = time.perf_counter() - start_time

# Collect all results
all_results = []
for result_list in thread_results:
    all_results.extend(result_list)

print(f"Downloaded {len(all_results)} URLs")
print(f"Total data: {sum(all_results)} bytes")
print(f"Time taken: {threading_time:.4f} seconds")

print("\n" + "=" * 60)
print("PERFORMANCE COMPARISON")
print("=" * 60)

speedup = sequential_time / threading_time
print(f"Sequential time:  {sequential_time:.4f} seconds")
print(f"Threading time:   {threading_time:.4f} seconds")
print(f"Speedup:          {speedup:.2f}x")

if speedup >= 2:
    print("\n✓ Threading provides significant speedup for I/O-bound tasks!")
else:
    print("\n⚠ Speedup is less than expected. Check network conditions.")

print("\nConclusion:")
print("Threading is beneficial for I/O-bound tasks because threads can")
print("wait for network responses concurrently while the GIL is released")
print("during I/O operations.")
print("=" * 60)
