from algorithms.fcfs import schedule_fcfs
from algorithms.round_robin import schedule_round_robin
from algorithms.spn import schedule_spn
from algorithms.srt import schedule_srt
from algorithms.hrrn import schedule_hrrn
from algorithms._utils import validate_processes

def run_algorithm(name, processes, quantum=2):
    validate_processes(processes)
    key=name.strip().upper()
    if key=="FCFS": return schedule_fcfs(processes)
    if key in ("RR","ROUND ROBIN","ROUND_ROBIN"): return schedule_round_robin(processes,quantum)
    if key=="SPN": return schedule_spn(processes)
    if key=="SRT": return schedule_srt(processes)
    if key=="HRRN": return schedule_hrrn(processes)
    raise ValueError(f"Unknown scheduling algorithm: {name}")

def compare_algorithms(processes, rr_quantums=(1,2,4)):
    output=[(name,run_algorithm(name,processes)) for name in ("FCFS","SPN","SRT","HRRN")]
    for q in rr_quantums: output.append((f"RR (q={q})",run_algorithm("RR",processes,q)))
    return output
