import pandas as pd
import plotly.express as px
import streamlit as st

def render_comparison(comparisons):
    rows=[{"Algorithm":label,"Average Waiting":r.averages["waiting_time"],
           "Average Turnaround":r.averages["turnaround_time"],
           "Average Response":r.averages["response_time"]} for label,r in comparisons]
    df=pd.DataFrame(rows)
    st.dataframe(df.round(3),use_container_width=True,hide_index=True)
    metric=st.selectbox("Metric to visualize",["Average Waiting","Average Turnaround","Average Response"])
    fig=px.bar(df,x="Algorithm",y=metric,color="Algorithm",text_auto=".2f",title=metric)
    fig.update_layout(height=420,showlegend=False,paper_bgcolor="rgba(0,0,0,0)",
                      plot_bgcolor="rgba(0,0,0,0)",font_color="#e8eef8")
    st.plotly_chart(fig,use_container_width=True)
    st.download_button("Download comparison CSV",df.to_csv(index=False).encode(),
                       "algorithm_comparison.csv","text/csv")
