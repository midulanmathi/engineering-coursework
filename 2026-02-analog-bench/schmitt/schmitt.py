"""Dependency-free Schmitt comparator model with asymmetric output rails."""

from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class SchmittTrigger:
    """Non-inverting Schmitt trigger with feedback fraction beta.

    The comparator's positive-input node is modeled as
    v_plus = (1 - beta) * vin + beta * vout. It switches high when
    v_plus > v_reference and low when v_plus < v_reference.
    """

    beta: float
    v_reference: float
    v_low: float
    v_high: float

    def __post_init__(self) -> None:
        if not 0.0 < self.beta < 1.0:
            raise ValueError("beta must be strictly between 0 and 1")
        if self.v_low >= self.v_high:
            raise ValueError("v_low must be less than v_high")

    @property
    def rising_threshold(self) -> float:
        """Input threshold for switching low-to-high."""
        return (self.v_reference - self.beta * self.v_low) / (1.0 - self.beta)

    @property
    def falling_threshold(self) -> float:
        """Input threshold for switching high-to-low."""
        return (self.v_reference - self.beta * self.v_high) / (1.0 - self.beta)

    @property
    def hysteresis_width(self) -> float:
        """Difference between rising and falling input thresholds."""
        return self.rising_threshold - self.falling_threshold

    def sweep(self, inputs: Iterable[float], initial_high: bool = False) -> list[float]:
        """Return output levels for a sequence of input samples.

        Equality retains the existing state. The initial state defaults low;
        choose it explicitly when the first sample lies inside the hysteresis band.
        """
        high = initial_high
        outputs: list[float] = []
        for vin in inputs:
            if high and vin < self.falling_threshold:
                high = False
            elif not high and vin > self.rising_threshold:
                high = True
            outputs.append(self.v_high if high else self.v_low)
        return outputs


def demo() -> None:
    trigger = SchmittTrigger(beta=0.2, v_reference=0.0, v_low=-12.0, v_high=10.0)
    samples = [-5.0, -3.0, 0.0, 2.0, 3.5, 2.0, 0.0, -3.0, -5.0]
    outputs = trigger.sweep(samples)
    print(f"rising threshold: {trigger.rising_threshold:.3f} V")
    print(f"falling threshold: {trigger.falling_threshold:.3f} V")
    print(f"hysteresis width:  {trigger.hysteresis_width:.3f} V")
    print("vin (V): " + ", ".join(f"{value:.1f}" for value in samples))
    print("vout(V): " + ", ".join(f"{value:.1f}" for value in outputs))


if __name__ == "__main__":
    demo()
