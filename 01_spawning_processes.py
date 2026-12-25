"""Spawning: one process per student."""
import multiprocessing

from students import STUDENTS, make_result


def check(student):
    r = make_result(student)
    print(f"{r['roll']} {r['name']}: {r['percentage']}% grade {r['grade']}", flush=True)


if __name__ == "__main__":
    processes = [multiprocessing.Process(target=check, args=(s,)) for s in STUDENTS]
    for p in processes:
        p.start()
    for p in processes:
        p.join()
    print("All results are ready.")
