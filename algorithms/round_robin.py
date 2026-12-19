from collections import deque
from algorithms._utils import append_segment, validate_processes
from core.metrics import build_metrics
from core.process import SimulationResult

def schedule_round_robin(processes, quantum):
    if isinstance(quantum,bool) or not isinstance(quantum,int) or quantum<=0:
        raise ValueError("Round Robin quantum must be a positive integer.")
    ordered=sorted(validate_processes(processes),key=lambda x:(x[1].arrival_time,x[0]))
    rem={p.pid:p.burst_time for _,p in ordered}; t=0; idx=0; q=deque()
    seg=[]; first={}; done={}
    while len(done)<len(ordered):
        while idx<len(ordered) and ordered[idx][1].arrival_time<=t:
            q.append(ordered[idx][1]); idx+=1
        if not q:
            nxt=ordered[idx][1].arrival_time
            append_segment(seg,"IDLE",t,nxt); t=nxt
            continue
        p=q.popleft()
        first.setdefault(p.pid,t)
        start=t; duration=min(quantum,rem[p.pid]); t+=duration; rem[p.pid]-=duration
        append_segment(seg,p.pid,start,t)
        # Arrivals during the slice join before the unfinished process is requeued.
        while idx<len(ordered) and ordered[idx][1].arrival_time<=t:
            q.append(ordered[idx][1]); idx+=1
        if rem[p.pid]==0: done[p.pid]=t
        else: q.append(p)
    return SimulationResult("RR",seg,build_metrics(processes,first,done),quantum)
