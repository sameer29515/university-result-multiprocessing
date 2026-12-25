"""Queue: teacher (producer) sends marks to result office (consumer)."""
import multiprocessing

from students import STUDENTS, make_result


def teacher(queue):
    for student in STUDENTS:
        queue.put(student)
        print(f"Submitted marks of roll {student['roll']}", flush=True)
    queue.put(None)  # signal: no more students


def result_office(queue):
    passed = 0
    while (student := queue.get()) is not None:
        r = make_result(student)
        passed += r["grade"] != "F"
        print(f"Result of roll {r['roll']}: grade {r['grade']}", flush=True)
    print(f"Passed students: {passed}", flush=True)


if __name__ == "__main__":
    queue = multiprocessing.Queue()
    producer = multiprocessing.Process(target=teacher, args=(queue,))
    consumer = multiprocessing.Process(target=result_office, args=(queue,))
    producer.start()
    consumer.start()
    producer.join()
    consumer.join()
