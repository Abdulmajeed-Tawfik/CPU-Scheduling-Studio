import streamlit as st

def render_results(result):
    a=result.averages
    cols=st.columns(4)
    cols[0].metric("Processes",len(result.metrics))
    cols[1].metric("Avg. waiting",f"{a['waiting_time']:.2f}")
    cols[2].metric("Avg. turnaround",f"{a['turnaround_time']:.2f}")
    cols[3].metric("Avg. response",f"{a['response_time']:.2f}")
    if result.quantum is not None: st.caption(f"Round Robin quantum: {result.quantum}")
