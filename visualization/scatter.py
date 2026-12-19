import plotly.express as px
import streamlit as st

def render_scatter(result):
    rows=[{"PID":m.pid,"Burst Time":m.burst_time,"Waiting Time":m.waiting_time,
           "Turnaround Time":m.turnaround_time} for m in result.metrics]
    fig=px.scatter(rows,x="Burst Time",y="Waiting Time",color="PID",
                   size="Turnaround Time",hover_name="PID",
                   title=f"{result.algorithm}: burst time vs waiting time")
    fig.update_layout(height=390,paper_bgcolor="rgba(0,0,0,0)",
                      plot_bgcolor="rgba(0,0,0,0)",font_color="#e8eef8")
    st.plotly_chart(fig,use_container_width=True)
