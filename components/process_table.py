import pandas as pd
import streamlit as st

def render_process_input(rows,key="process_editor"):
    frame=pd.DataFrame(rows,columns=["PID","Arrival Time","Burst Time"])
    edited=st.data_editor(frame,key=key,num_rows="dynamic",use_container_width=True,hide_index=True,
        column_config={
            "PID":st.column_config.TextColumn("Process ID",required=True),
            "Arrival Time":st.column_config.NumberColumn("Arrival time",min_value=0,step=1,required=True),
            "Burst Time":st.column_config.NumberColumn("CPU burst time",min_value=1,step=1,required=True),
        })
    return edited.to_dict("records")
