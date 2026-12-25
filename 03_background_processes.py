"""Background (daemon) process: auto-save stops when the main program ends."""
import multiprocessing
import time


def auto_save():
    while True:
        print("Auto-saving marks...", flush=True)
        time.sleep(0.3)


if __name__ == "__main__":
    saver = multiprocessing.Process(target=auto_save, daemon=True)
    saver.start()
    time.sleep(1)  # teacher is entering marks
    print("Marks entry complete. Main program exits, auto-save stops with it.")
