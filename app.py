import streamlit as st
from pathlib import Path
from components.sidebar import render_sidebar
from components.process_table import render_process_input
from components.dashboard import render_results
from core.process import Process
from core.scheduler import run_algorithm, compare_algorithms
from core.metrics import results_to_dataframe
from visualization.gantt import render_gantt
from visualization.comparison import render_comparison
from visualization.scatter import render_scatter

st.set_page_config(page_title="CPU Scheduling Studio",page_icon="⚙️",layout="wide")
css=Path(__file__).parent/"assets"/"style.css"
if css.exists(): st.markdown(f"<style>{css.read_text(encoding='utf-8')}</style>",unsafe_allow_html=True)

page,algorithm,quantum=render_sidebar()
st.markdown('<div class="hero"><div class="eyebrow">OPERATING SYSTEMS • PROCESSOR SCHEDULING</div><h1>CPU Scheduling <span>Studio</span></h1><p>Explore, simulate, and compare CPU scheduling policies with reproducible results.</p></div>',unsafe_allow_html=True)

if "process_rows" not in st.session_state:
    st.session_state.process_rows=[
        {"PID":"P1","Arrival Time":0,"Burst Time":7},
        {"PID":"P2","Arrival Time":2,"Burst Time":4},
        {"PID":"P3","Arrival Time":4,"Burst Time":1},
        {"PID":"P4","Arrival Time":5,"Burst Time":4},
    ]

def convert(rows):
    if not rows: raise ValueError("Add at least one process.")
    output=[]
    for row in rows:
        pid=str(row.get("PID","")).strip()
        at=row.get("Arrival Time")
        bt=row.get("Burst Time")
        if not pid or pd_is_missing(at) or pd_is_missing(bt): raise ValueError("Every row needs a PID, arrival time, and burst time.")
        if isinstance(at,bool) or int(at)!=float(at) or isinstance(bt,bool) or int(bt)!=float(bt):
            raise ValueError("Arrival and burst times must be whole numbers.")
        output.append(Process(pid,int(at),int(bt)))
    return output

def pd_is_missing(value):
    return value is None or (isinstance(value,float) and value!=value)

if page=="Simulator":
    st.subheader("1. Configure processes")
    rows=render_process_input(st.session_state.process_rows)
    st.session_state.process_rows=rows
    if st.button("▶ Run simulation",type="primary",use_container_width=False):
        try:
            with st.spinner(f"Calculating {algorithm} schedule..."):
                result=run_algorithm(algorithm,convert(rows),quantum)
            st.session_state.last_result=result
            st.session_state.last_algorithm=algorithm
        except (ValueError,TypeError,OverflowError) as exc: st.error(str(exc))
    if "last_result" in st.session_state:
        result=st.session_state.last_result
        st.divider()
        st.subheader(f"2. Results — {st.session_state.last_algorithm}")
        render_results(result)
        render_gantt(result)
        df=results_to_dataframe(result)
        st.subheader("Per-process performance")
        st.dataframe(df,use_container_width=True,hide_index=True)
        st.download_button("Download results CSV",df.to_csv(index=False).encode("utf-8"),
                           f"{result.algorithm.lower()}_results.csv","text/csv")

elif page=="Compare algorithms":
    st.subheader("Compare scheduling policies")
    rows=render_process_input(st.session_state.process_rows,key="compare_process_editor")
    st.session_state.process_rows=rows
    qs=st.multiselect("Round Robin quantum values",[1,2,3,4,5,8],default=[1,2,4])
    if st.button("Compare all algorithms",type="primary"):
        try: st.session_state.comparisons=compare_algorithms(convert(rows),qs)
        except (ValueError,TypeError,OverflowError) as exc: st.error(str(exc))
    if "comparisons" in st.session_state:
        render_comparison(st.session_state.comparisons)
        st.subheader("Process-level relationship")
        # Show the first comparison workload's process metrics, clearly labelled.
        render_scatter(st.session_state.comparisons[0][1])

else:
    st.subheader("Scheduling policy guide")
    guide=[
        ("FCFS","Non-preemptive","Selects the ready process that arrived earliest."),
        ("Round Robin","Preemptive","FIFO ready queue; each process receives at most one time quantum per turn."),
        ("SPN","Non-preemptive","Selects the ready process with the shortest total CPU burst."),
        ("SRT","Preemptive","Selects the ready process with the shortest remaining CPU time."),
        ("HRRN","Non-preemptive","Selects the largest response ratio: (waiting + service time) / service time."),
    ]
    for name,kind,desc in guide:
        with st.expander(f"{name} — {kind}"): st.write(desc)
    st.info("Tie-breaking: earlier arrival, then original input order. RR arrivals during a time slice enter the queue before the unfinished process is re-queued.")

st.markdown('<div class="footer">CPU Scheduling Studio · Educational simulator · Integer-time uniprocessor model</div>',unsafe_allow_html=True)
