import threading
import time

def worker(num):
    start = time.time()
    print(f"Worker {num} is starting.")
    for i in range(10):
        print(f"Worker {num}: Iteration {i}")
    end = time.time()
    print(f"Worker {num} has completed. Time taken: {end - start:.5f} seconds.")

# Create multiple threads
threads = []
for i in range(3):
    t = threading.Thread(target=worker, args=(i, ))
    threads.append(t)
    t.start()

# Wait for all threads to complete
for t in threads:
    t.join()

print("All threads have completed.")