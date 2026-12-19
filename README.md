# CPU Scheduling Studio

Educational Streamlit simulator for FCFS, Round Robin, SPN, SRT, and HRRN.

## Windows setup
```powershell
py -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
streamlit run app.py
```

## Tests
```powershell
python -m pytest -v
```

## Assumptions
- One CPU; processes are CPU-bound and do not block for I/O.
- Arrival and burst times are integer units; arrival >= 0 and burst > 0.
- Context-switch overhead is not modelled.
- FCFS, SPN and HRRN are non-preemptive; RR and SRT are preemptive.
- SRT re-evaluates at every integer time boundary.
- RR enqueues processes arriving during a time slice before re-queuing the unfinished process.
- Ties in SPN/SRT/HRRN use earlier arrival then original input order.
- HRRN ratio = (waiting + service time) / service time.
- TAT = completion - arrival; WT = TAT - burst; RT = first start - arrival.

For the assignment report, execute every algorithm on at least five test cases (at least four processes each), and test RR with at least three quantum values.
