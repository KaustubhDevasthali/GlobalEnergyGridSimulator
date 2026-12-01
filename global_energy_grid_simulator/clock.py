from dataclasses import dataclass, replace


@dataclass(frozen=True, slots=True)
class VirtualClock:
    """A fixed-step simulation clock measured in whole minutes from zero."""

    step_minutes: int
    tick: int = 0

    def __post_init__(self) -> None:
        if type(self.step_minutes) is not int or self.step_minutes <= 0:
            raise ValueError("step_minutes must be a positive integer")
        if type(self.tick) is not int or self.tick < 0:
            raise ValueError("tick must be a nonnegative integer")

    @property
    def elapsed_minutes(self) -> int:
        return self.tick * self.step_minutes

    def advance(self) -> "VirtualClock":
        return replace(self, tick=self.tick + 1)
