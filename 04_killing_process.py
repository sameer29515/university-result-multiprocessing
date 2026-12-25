"""Killing: stop result generation when a mistake is found."""
import multiprocessing
import time


def generate_report():
    for page in range(1, 11):
        print(f"Generating report page {page}/10", flush=True)
        time.sleep(0.3)


if __name__ == "__main__":
    p = multiprocessing.Process(target=generate_report)
    p.start()
    time.sleep(1)
    print("Error found in marks! Stopping report.")
    p.terminate()
    p.join()
    print("Process alive:", p.is_alive())
    print("Exit code:", p.exitcode)
