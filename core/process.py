from dataclasses import dataclass
from typing import Optional

@dataclass(frozen=True)
class Process:
    pid: str
    arrival_time: int
    burst_time: int
    def __post_init__(self):
        if not self.pid or not self.pid.strip():
            raise ValueError("PID cannot be empty.")
        if isinstance(self.arrival_time, bool) or not isinstance(self.arrival_time, int) or self.arrival_time < 0:
            raise ValueError(f"{self.pid}: arrival time must be a non-negative integer.")
        if isinstance(self.burst_time, bool) or not isinstance(self.burst_time, int) or self.burst_time <= 0:
            raise ValueError(f"{self.pid}: burst time must be a positive integer.")

@dataclass(frozen=True)
class Segment:
    pid: str
    start: int
    end: int
    @property
    def duration(self): return self.end - self.start

@dataclass(frozen=True)
class ProcessMetrics:
    pid: str
    arrival_time: int
    burst_time: int
    first_start: int
    completion_time: int
    turnaround_time: int
    waiting_time: int
    response_time: int

@dataclass
class SimulationResult:
    algorithm: str
    segments: list
    metrics: list
    quantum: Optional[int] = None
    @property
    def averages(self):
        n = len(self.metrics)
        if not n: return {"waiting_time": 0.0, "turnaround_time": 0.0, "response_time": 0.0}
        return {k: sum(getattr(m, k) for m in self.metrics)/n
                for k in ("waiting_time", "turnaround_time", "response_time")}
