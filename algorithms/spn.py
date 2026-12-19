from algorithms._utils import append_segment, validate_processes
from core.metrics import build_metrics
from core.process import SimulationResult

def schedule_spn(processes):
    remaining=validate_processes(processes); t=0; seg=[]; first={}; done={}
    while remaining:
        ready=[x for x in remaining if x[1].arrival_time<=t]
        if not ready:
            nxt=min(p.arrival_time for _,p in remaining)
            append_segment(seg,"IDLE",t,nxt); t=nxt
            ready=[x for x in remaining if x[1].arrival_time<=t]
        item=min(ready,key=lambda x:(x[1].burst_time,x[1].arrival_time,x[0]))
        i,p=item; first[p.pid]=t; start=t; t+=p.burst_time; done[p.pid]=t
        append_segment(seg,p.pid,start,t); remaining.remove(item)
    return SimulationResult("SPN",seg,build_metrics(processes,first,done))
