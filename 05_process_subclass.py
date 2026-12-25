"""Subclass: define our own Process type."""
import multiprocessing

from students import STUDENTS, make_result


class Examiner(multiprocessing.Process):
    def __init__(self, student):
        super().__init__()
        self.student = student

    def run(self):
        r = make_result(self.student)
        print(f"{self.name}: {r['name']} got grade {r['grade']}", flush=True)


if __name__ == "__main__":
    examiners = [Examiner(s) for s in STUDENTS[:3]]
    for e in examiners:
        e.start()
    for e in examiners:
        e.join()
