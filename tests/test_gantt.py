from core.process import Process
from core.scheduler import run_algorithm
from visualization.gantt import build_gantt_figure


def test_gantt_uses_one_trace_and_preserves_all_intervals():
    result = run_algorithm("RR", [
        Process("P1", 0, 5),
        Process("P2", 0, 3),
    ], quantum=2)
    fig = build_gantt_figure(result)
    assert len(fig.data) == 1
    assert len(fig.data[0].x) == len(result.segments)
    assert list(fig.data[0].base) == [s.start for s in result.segments]


def test_gantt_axis_does_not_force_tick_per_time_unit():
    result = run_algorithm("FCFS", [Process("P1", 0, 10000)])
    fig = build_gantt_figure(result)
    assert fig.layout.xaxis.tickmode == "auto"
    assert fig.layout.xaxis.nticks == 12
