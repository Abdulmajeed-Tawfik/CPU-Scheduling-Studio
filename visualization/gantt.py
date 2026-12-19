"""Efficient Plotly Gantt chart rendering for CPU scheduling results."""
import plotly.graph_objects as go
import plotly.express as px
import streamlit as st

MAX_GANTT_SEGMENTS = 5000


def build_gantt_figure(result):
    segments = result.segments
    if not segments:
        raise ValueError("There are no CPU execution segments to display.")

    process_ids = list(dict.fromkeys(s.pid for s in segments))
    palette = px.colors.qualitative.Bold
    color_by_pid = {
        pid: ("#64748b" if pid == "IDLE" else palette[i % len(palette)])
        for i, pid in enumerate(pid for pid in process_ids if pid != "IDLE")
    }
    color_by_pid["IDLE"] = "#64748b"

    fig = go.Figure(data=[go.Bar(
        x=[s.duration for s in segments],
        base=[s.start for s in segments],
        y=["CPU"] * len(segments),
        orientation="h",
        marker=dict(
            color=[color_by_pid[s.pid] for s in segments],
            line=dict(color="rgba(255,255,255,0.22)", width=0.5),
        ),
        text=[s.pid for s in segments],
        textposition="inside",
        insidetextanchor="middle",
        textfont=dict(color="#ffffff", size=11),
        customdata=[[s.pid, s.start, s.end, s.duration] for s in segments],
        hovertemplate=(
            "<b>%{customdata[0]}</b><br>"
            "Start: %{customdata[1]}<br>"
            "Finish: %{customdata[2]}<br>"
            "Duration: %{customdata[3]}<extra></extra>"
        ),
        showlegend=False,
    )])

    end_time = max(s.end for s in segments)
    fig.update_layout(
        title=dict(text="CPU execution timeline", x=0.01, xanchor="left"),
        height=220,
        margin=dict(l=20, r=20, t=48, b=45),
        bargap=0.45,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#e8eef8"),
        xaxis=dict(
            title="Simulation time",
            range=[0, max(end_time, 1)],
            showgrid=True,
            gridcolor="#26364d",
            tickmode="auto",
            nticks=12,
            automargin=True,
        ),
        yaxis=dict(visible=False, showgrid=False, fixedrange=True),
        showlegend=False,
    )
    return fig


def render_gantt(result):
    st.subheader("CPU execution timeline")
    count = len(result.segments)
    if count > MAX_GANTT_SEGMENTS:
        st.warning(
            f"This schedule contains {count:,} execution intervals. "
            "The Gantt chart is not rendered to protect browser responsiveness. "
            "The full metrics remain available. For Round Robin, try a larger quantum."
        )
        return
    st.plotly_chart(
        build_gantt_figure(result),
        use_container_width=True,
        config={"responsive": True, "displayModeBar": False, "scrollZoom": False},
    )
