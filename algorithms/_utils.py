from core.process import Segment

def append_segment(segments, pid, start, end):
    if end <= start: return
    if segments and segments[-1].pid == pid and segments[-1].end == start:
        old = segments[-1]
        segments[-1] = Segment(pid, old.start, end)
    else: segments.append(Segment(pid, start, end))

def validate_processes(processes):
    if not processes: raise ValueError("At least one process is required.")
    ids = [p.pid for p in processes]
    if len(ids) != len(set(ids)): raise ValueError("Process IDs must be unique.")
    return list(enumerate(processes))
