import pandas as pd
from core.process import ProcessMetrics

def build_metrics(processes, first_starts, completion_times):
    output = []
    for p in processes:
        first, completion = first_starts[p.pid], completion_times[p.pid]
        tat = completion - p.arrival_time
        wt = tat - p.burst_time
        rt = first - p.arrival_time
        if min(tat, wt, rt) < 0: raise ValueError(f"Invalid metrics for {p.pid}")
        output.append(ProcessMetrics(p.pid, p.arrival_time, p.burst_time, first, completion, tat, wt, rt))
    return output

def results_to_dataframe(result):
    return pd.DataFrame([{
        "PID":m.pid, "Arrival Time":m.arrival_time, "Burst Time":m.burst_time,
        "First Start":m.first_start, "Completion Time":m.completion_time,
        "Turnaround Time":m.turnaround_time, "Waiting Time":m.waiting_time,
        "Response Time":m.response_time
    } for m in result.metrics])
