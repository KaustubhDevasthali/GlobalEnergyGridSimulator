from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from math import isfinite

from .clock import VirtualClock


@dataclass(frozen=True, slots=True)
class BusInput:
    """Available generation and requested demand held constant for one interval."""

    available_generation_mw: float
    demand_mw: float

    def __post_init__(self) -> None:
        if not isfinite(self.available_generation_mw) or self.available_generation_mw < 0:
            raise ValueError("available_generation_mw must be finite and nonnegative")
        if not isfinite(self.demand_mw) or self.demand_mw < 0:
            raise ValueError("demand_mw must be finite and nonnegative")


@dataclass(frozen=True, slots=True)
class BusBalance:
    start_minute: int
    end_minute: int
    available_generation_mwh: float
    demand_mwh: float
    served_mwh: float
    curtailed_mwh: float
    unserved_mwh: float


def simulate(steps: Iterable[BusInput], *, step_minutes: int) -> Iterator[BusBalance]:
    """Yield the energy balance of each interval in input order, starting at zero."""
    clock = VirtualClock(step_minutes)
    duration_hours = clock.step_minutes / 60
    for step in steps:
        next_clock = clock.advance()
        available_mwh = step.available_generation_mw * duration_hours
        demand_mwh = step.demand_mw * duration_hours
        if not isfinite(available_mwh) or not isfinite(demand_mwh):
            raise ValueError("interval energy must be finite")

        served_mwh = min(available_mwh, demand_mwh)
        yield BusBalance(
            start_minute=clock.elapsed_minutes,
            end_minute=next_clock.elapsed_minutes,
            available_generation_mwh=available_mwh,
            demand_mwh=demand_mwh,
            served_mwh=served_mwh,
            curtailed_mwh=available_mwh - served_mwh,
            unserved_mwh=demand_mwh - served_mwh,
        )
        clock = next_clock
