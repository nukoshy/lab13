# Lab 13 - Task 3: Mini-Research - When to Use What
# Goal: Make architectural decisions for concurrency/parallelism

print("=" * 60)
print("TASK 3: Choosing the Right Tool for the Job")
print("=" * 60)

print("\nThis task helps you understand when to use:")
print("- threading: I/O-bound tasks with concurrent waiting")
print("- multiprocessing: CPU-bound tasks requiring parallel computation")
print("- asyncio: Many concurrent I/O operations (single-threaded)")
print("- sequential: Simple tasks or when overhead isn't worth it")

# Scenario Analysis
scenarios = [
    {
        "number": 1,
        "task": "Download 1000 images from different URLs",
        "correct_answer": "threading or asyncio",
        "explanation": """
        Reasoning: This is an I/O-bound task (network operations).
        - threading: Good choice - simple API, works well for I/O
        - asyncio: Better choice - can handle more concurrent connections
        - multiprocessing: Overkill - too much overhead for I/O tasks
        - GIL doesn't matter: Released during I/O operations
        """
    },
    {
        "number": 2,
        "task": "Process video frames with heavy image transformations",
        "correct_answer": "multiprocessing",
        "explanation": """
        Reasoning: This is a CPU-bound task (image processing).
        - multiprocessing: Best choice - bypasses GIL, uses multiple cores
        - threading: Poor choice - GIL prevents parallel computation
        - asyncio: Wrong tool - not designed for CPU tasks
        - Need true parallelism for CPU-intensive work
        """
    },
    {
        "number": 3,
        "task": "Web scraping 50 pages with parsing and data extraction",
        "correct_answer": "threading or asyncio",
        "explanation": """
        Reasoning: Mixed I/O-bound (network) and light CPU (parsing).
        - threading: Good choice - handles I/O well, parsing isn't too heavy
        - asyncio: Great choice - efficient for many concurrent requests
        - multiprocessing: Unnecessary - overhead not worth it
        - I/O time dominates, so GIL impact is minimal
        """
    },
    {
        "number": 4,
        "task": "Calculate prime factorization for millions of large numbers",
        "correct_answer": "multiprocessing",
        "explanation": """
        Reasoning: Pure CPU-bound task (mathematical computation).
        - multiprocessing: Only viable choice - needs parallel processing
        - threading: Useless - GIL makes it sequential anyway
        - asyncio: Wrong tool - no I/O involved
        - Must bypass GIL to utilize multiple cores
        """
    },
    {
        "number": 5,
        "task": "Build a real-time chat server handling 10,000 concurrent websocket connections",
        "correct_answer": "asyncio",
        "explanation": """
        Reasoning: High concurrency I/O-bound task.
        - asyncio: Perfect choice - designed for this exact scenario
        - threading: Problematic - 10,000 threads = too much overhead
        - multiprocessing: Wrong - can't share state easily across processes
        - asyncio handles massive concurrency with minimal overhead
        """
    },
    {
        "number": 6,
        "task": "Train a machine learning model with parallel data processing",
        "correct_answer": "multiprocessing",
        "explanation": """
        Reasoning: CPU-intensive computation on different data chunks.
        - multiprocessing: Best choice - parallel processing of data
        - threading: Ineffective - GIL blocks parallel computation
        - asyncio: Not applicable - no I/O operations
        - Need true parallelism for ML computations
        """
    }
]

print("\n" + "=" * 60)
print("SCENARIO ANALYSIS")
print("=" * 60)

for scenario in scenarios:
    print(f"\nScenario {scenario['number']}:")
    print(f"Task: {scenario['task']}")
    print(f"\nRecommended approach: {scenario['correct_answer']}")
    print(scenario['explanation'])
    print("-" * 60)

print("\n" + "=" * 60)
print("DECISION MAKING FLOWCHART")
print("=" * 60)

print("""
START: What type of task do you have?
    |
    ├─> CPU-bound (computation, processing, calculations)?
    |   └─> Use MULTIPROCESSING
    |       - Bypasses GIL
    |       - Uses multiple CPU cores
    |       - Example: image processing, data analysis, ML
    |
    ├─> I/O-bound (network, disk, database)?
    |   |
    |   ├─> Need simple implementation, moderate concurrency (<100)?
    |   |   └─> Use THREADING
    |   |       - Easy to implement
    |   |       - Good for network requests, file I/O
    |   |       - Example: web scraping, file downloads
    |   |
    |   └─> Need high concurrency (>1000 connections)?
    |       └─> Use ASYNCIO
    |           - Minimal overhead
    |           - Perfect for servers, websockets
    |           - Example: web servers, chat apps
    |
    └─> Simple task, no performance issues?
        └─> Use SEQUENTIAL execution
            - Simplest approach
            - No overhead
            - Easier to debug
""")

print("\n" + "=" * 60)
print("COMMON MISTAKES TO AVOID")
print("=" * 60)

mistakes = [
    ("Using threading for CPU-bound tasks",
     "GIL will prevent speedup. Use multiprocessing instead."),
    ("Using multiprocessing for I/O-bound tasks",
     "Unnecessary overhead. Threading or asyncio is better."),
    ("Ignoring the overhead of parallelization",
     "For small tasks, overhead > benefit. Stay sequential."),
    ("Mixing threading and multiprocessing without understanding",
     "Each has different use cases. Choose based on task type."),
    ("Not considering the GIL",
     "Python's GIL is crucial for choosing the right approach."),
]

for i, (mistake, solution) in enumerate(mistakes, 1):
    print(f"\n{i}. {mistake}")
    print(f"   → {solution}")

print("\n" + "=" * 60)
print("SUMMARY TABLE")
print("=" * 60)

print("""
╔════════════════╦═══════════════╦═══════════════╦════════════════╗
║ Approach       ║ Best For      ║ GIL Impact    ║ Complexity     ║
╠════════════════╬═══════════════╬═══════════════╬════════════════╣
║ Sequential     ║ Simple tasks  ║ N/A           ║ Low            ║
║ Threading      ║ I/O-bound     ║ Low (waits)   ║ Medium         ║
║ Multiprocessing║ CPU-bound     ║ None (bypass) ║ High           ║
║ Asyncio        ║ High I/O      ║ N/A (single)  ║ Medium-High    ║
╚════════════════╩═══════════════╩═══════════════╩════════════════╝
""")

print("\nKey Takeaway:")
print("Always profile first, then optimize. Choose based on:")
print("1. Task type (CPU vs I/O)")
print("2. Scale (how many operations)")
print("3. Complexity tolerance (simple vs complex code)")
print("=" * 60)
