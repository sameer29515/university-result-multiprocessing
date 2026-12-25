"""Pipe: channel between examination and notice board."""
import multiprocessing

from students import STUDENTS, make_result


def examination(conn):
    for student in STUDENTS:
        conn.send(make_result(student))
    conn.send(None)
    conn.close()


def notice_board(conn):
    while (r := conn.recv()) is not None:
        print(f"Notice: {r['name']} - {r['percentage']}% ({r['grade']})", flush=True)
    conn.close()


if __name__ == "__main__":
    receive_end, send_end = multiprocessing.Pipe(duplex=False)
    sender = multiprocessing.Process(target=examination, args=(send_end,))
    receiver = multiprocessing.Process(target=notice_board, args=(receive_end,))
    sender.start()
    receiver.start()
    sender.join()
    receiver.join()
