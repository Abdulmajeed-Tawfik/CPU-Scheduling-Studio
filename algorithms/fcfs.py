from algorithms._utils import append_segment, validate_processes
from core.metrics import build_metrics
from core.process import SimulationResult

def schedule_fcfs(processes):
    ordered = sorted(validate_processes(processes), key=lambda x:(x[1].arrival_time,x[0]))
    t, seg, first, done = 0, [], {}, {}
    for _, p in ordered:
        if t < p.arrival_time:
            append_segment(seg,"IDLE",t,p.arrival_time); t=p.arrival_time
        first[p.pid]=t; start=t; t+=p.burst_time; done[p.pid]=t
        append_segment(seg,p.pid,start,t)
    return SimulationResult("FCFS",seg,build_metrics(processes,first,done))
