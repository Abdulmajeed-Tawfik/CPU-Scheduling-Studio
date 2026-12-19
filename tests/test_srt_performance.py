from core.process import Process
from algorithms.srt import schedule_srt


def test_srt_preempts_at_new_arrival():
    result = schedule_srt([
        Process("P1", 0, 8),
        Process("P2", 1, 3),
    ])
    assert [(s.pid, s.start, s.end) for s in result.segments] == [
        ("P1", 0, 1), ("P2", 1, 4), ("P1", 4, 11)
    ]


def test_srt_does_not_preempt_on_equal_remaining_time():
    result = schedule_srt([
        Process("P1", 0, 4),
        Process("P2", 2, 2),
    ])
    assert [(s.pid, s.start, s.end) for s in result.segments] == [
        ("P1", 0, 4), ("P2", 4, 6)
    ]


def test_srt_records_idle_gap():
    result = schedule_srt([
        Process("P1", 5, 3),
        Process("P2", 12, 2),
    ])
    assert [(s.pid, s.start, s.end) for s in result.segments] == [
        ("IDLE", 0, 5), ("P1", 5, 8), ("IDLE", 8, 12), ("P2", 12, 14)
    ]


def test_srt_handles_very_large_burst_without_unit_steps():
    result = schedule_srt([Process("P1", 0, 1_000_000)])
    assert len(result.segments) == 1
    assert result.segments[0].start == 0
    assert result.segments[0].end == 1_000_000
    assert result.metrics[0].completion_time == 1_000_000
