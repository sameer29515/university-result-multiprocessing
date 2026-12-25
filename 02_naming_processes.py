"""Naming: identify which examiner (process) is working."""
import multiprocessing

from students import STUDENTS, make_result


def check(student):
    examiner = multiprocessing.current_process().name
    print(f"{examiner} started roll {student['roll']}", flush=True)
    make_result(student)
    print(f"{examiner} finished roll {student['roll']}", flush=True)


if __name__ == "__main__":
    named = multiprocessing.Process(name="Examiner-Sara", target=check, args=(STUDENTS[0],))
    default = multiprocessing.Process(target=check, args=(STUDENTS[1],))
    named.start()
    default.start()
    named.join()
    default.join()
