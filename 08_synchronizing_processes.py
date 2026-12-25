"""Barrier and Lock: announce only after all papers are checked."""
import multiprocessing

from students import STUDENTS, make_result


def check(student, barrier, lock):
    make_result(student)
    with lock:  # one process prints at a time
        print(f"Paper of {student['name']} checked, waiting for others", flush=True)
    if barrier.wait() == 0:  # exactly one process gets 0
        with lock:
            print("All papers checked. Result announced.", flush=True)


if __name__ == "__main__":
    group = STUDENTS[:3]
    barrier = multiprocessing.Barrier(len(group))
    lock = multiprocessing.Lock()
    processes = [multiprocessing.Process(target=check, args=(s, barrier, lock)) for s in group]
    for p in processes:
        p.start()
    for p in processes:
        p.join()
