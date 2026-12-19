import streamlit as st

def render_sidebar():
    with st.sidebar:
        st.markdown("## ⚙️ CPU Studio")
        st.caption("Operating Systems • Scheduling lab")
        page=st.radio("WORKSPACE",["Simulator","Compare algorithms","Algorithm guide"])
        st.divider()
        algorithm=st.selectbox("Scheduling algorithm",["FCFS","RR","SPN","SRT","HRRN"])
        quantum=2
        if algorithm=="RR":
            quantum=st.number_input("Time quantum",min_value=1,value=2,step=1)
        st.divider()
        st.caption("Single CPU · CPU-bound processes · Integer time units")
        st.caption("Context-switch overhead is not modelled.")
    return page,algorithm,quantum
