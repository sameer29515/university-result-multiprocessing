"""Pool: a fixed team of 3 examiners checks all students."""
import multiprocessing
import time

from students import STUDENTS, make_result

if __name__ == "__main__":
    start = time.perf_counter()
    with multiprocessing.Pool(processes=3) as pool:
        results = pool.map(make_result, STUDENTS)
    for r in results:
        print(r["roll"], r["name"], r["percentage"], r["grade"])
    top = max(results, key=lambda r: r["percentage"])
    print("Topper:", top["name"])
    print(f"Time with pool: {time.perf_counter() - start:.2f} s")
