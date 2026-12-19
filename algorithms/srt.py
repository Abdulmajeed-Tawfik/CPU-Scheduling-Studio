"""Shortest Remaining Time — event-driven preemptive SRTF.

The scheduler only needs to reconsider its choice when a process arrives or
the currently selected process completes. This avoids one Python iteration
per simulated time unit while preserving integer-time scheduling semantics.
"""
from algorithms._utils import append_segment, validate_processes
from core.metrics import build_metrics
from core.process import SimulationResult


def schedule_srt(processes):
    indexed = validate_processes(processes)
    remaining = {p.pid: p.burst_time for _, p in indexed}
    time = 0
    completed = set()
    segments = []
    first_start = {}
    completion = {}

    while len(completed) < len(indexed):
        ready = [
            (index, process)
            for index, process in indexed
            if process.arrival_time <= time
            and process.pid not in completed
            and remaining[process.pid] > 0
        ]

        if not ready:
            next_arrival = min(
                p.arrival_time for _, p in indexed
                if p.pid not in completed and p.arrival_time > time
            )
            append_segment(segments, "IDLE", time, next_arrival)
            time = next_arrival
            continue

        _, selected = min(
            ready,
            key=lambda item: (
                remaining[item[1].pid],
                item[1].arrival_time,
                item[0],
            ),
        )

        pid = selected.pid
        first_start.setdefault(pid, time)

        # Run only until this process completes or another process arrives.
        future_arrivals = [
            p.arrival_time for _, p in indexed
            if p.pid not in completed and p.arrival_time > time
        ]
        next_arrival = min(future_arrivals) if future_arrivals else None
        run_duration = remaining[pid]
        if next_arrival is not None:
            run_duration = min(run_duration, next_arrival - time)

        start = time
        time += run_duration
        remaining[pid] -= run_duration
        append_segment(segments, pid, start, time)

        if remaining[pid] == 0:
            completed.add(pid)
            completion[pid] = time

    return SimulationResult(
        "SRT",
        segments,
        build_metrics(processes, first_start, completion),
    )
