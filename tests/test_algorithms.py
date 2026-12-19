import pytest
from core.process import Process
from core.scheduler import run_algorithm,compare_algorithms

def sample():
    return [Process("P1",0,5),Process("P2",1,3),Process("P3",2,1),Process("P4",4,2)]

def test_fcfs_order_metrics():
    r=run_algorithm("FCFS",sample())
    assert [(s.pid,s.start,s.end) for s in r.segments]==[("P1",0,5),("P2",5,8),("P3",8,9),("P4",9,11)]
    p=next(m for m in r.metrics if m.pid=="P1")
    assert (p.completion_time,p.turnaround_time,p.waiting_time,p.response_time)==(5,5,0,0)

def test_spn_nonpreemptive():
    r=run_algorithm("SPN",sample())
    assert r.segments[0].pid=="P1" and r.segments[1].pid=="P3"

def test_hrrn_selection():
    ps=[Process("A",0,8),Process("B",1,2),Process("C",1,1)]
    r=run_algorithm("HRRN",ps)
    assert r.segments[1].pid=="C"

def test_srt_preempts():
    r=run_algorithm("SRT",[Process("P1",0,8),Process("P2",1,3)])
    assert [(s.pid,s.start,s.end) for s in r.segments[:2]]==[("P1",0,1),("P2",1,4)]

def test_round_robin():
    r=run_algorithm("RR",[Process("P1",0,5),Process("P2",0,3)],2)
    assert [(s.pid,s.start,s.end) for s in r.segments]==[
        ("P1",0,2),("P2",2,4),("P1",4,6),("P2",6,7),("P1",7,8)]

def test_idle_interval():
    r=run_algorithm("FCFS",[Process("P1",3,2)])
    assert [(s.pid,s.start,s.end) for s in r.segments]==[("IDLE",0,3),("P1",3,5)]

def test_invalid_inputs():
    with pytest.raises(ValueError): Process("P1",-1,2)
    with pytest.raises(ValueError): run_algorithm("RR",sample(),0)
    with pytest.raises(ValueError): run_algorithm("FCFS",[Process("P1",0,1),Process("P1",1,2)])

def test_compare_all():
    r=compare_algorithms(sample(),(1,2,4))
    assert [x[0] for x in r]==["FCFS","SPN","SRT","HRRN","RR (q=1)","RR (q=2)","RR (q=4)"]
