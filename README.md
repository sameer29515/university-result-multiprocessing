# University Result System (Python Multiprocessing)

Chapter 3 (process-based parallelism) concepts of *Python Parallel Programming Cookbook, 2nd Edition* (Packt), applied to a university result scenario.

## Theory
A **process** is a running program with its own memory. Python threads are usually limited by the GIL (Global Interpreter Lock); separate processes each have their own interpreter, so CPU work can run on several cores. Because memory is not shared by default, processes exchange data through queues or pipes.

## Use case
A university has to prepare results for many students. Processes act as examiners, the result office and the notice board. Paper checking is simulated with `sleep`, so this demonstrates concurrency, not CPU speed-up.

## Files

| File | Concept | Scenario |
|---|---|---|
| `students.py` | Shared data | Student marks and grading |
| `01_spawning_processes.py` | `Process`, `start`, `join` | One process per student |
| `02_naming_processes.py` | Process names | Identify the examiner |
| `03_background_processes.py` | Daemon process | Auto-save of marks |
| `04_killing_process.py` | `terminate` | Stop a wrong report |
| `05_process_subclass.py` | Subclassing `Process` | `Examiner` class |
| `06_queue_communication.py` | `Queue` | Teacher to result office |
| `07_pipe_communication.py` | `Pipe` | Examination to notice board |
| `08_synchronizing_processes.py` | `Barrier`, `Lock` | Announce after all are checked |
| `09_process_pool.py` | `Pool` | Team of 3 examiners |

## How to run
Requires Python 3.8 or newer.

```bash
python 01_spawning_processes.py
```

Run the other files the same way. The order of output lines can change between runs.
