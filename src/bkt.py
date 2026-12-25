import math
from dataclasses import dataclass


@dataclass(frozen=True)
class BKTParams:
    p_init: float = 0.2
    p_learn: float = 0.15
    p_slip: float = 0.1
    p_guess: float = 0.2
    decay_rate: float = 0.05


def apply_forgetting(p_known: float, days_elapsed: float, decay_rate: float) -> float:
    if days_elapsed <= 0:
        return p_known
    return p_known * math.exp(-decay_rate * days_elapsed)


def update_mastery(
    p_known: float,
    correct: bool,
    params: BKTParams = BKTParams(),
    days_elapsed: float = 0.0,
) -> float:
    prior = apply_forgetting(p_known, days_elapsed, params.decay_rate)

    if correct:
        num = prior * (1.0 - params.p_slip)
        den = num + (1.0 - prior) * params.p_guess
    else:
        num = prior * params.p_slip
        den = num + (1.0 - prior) * (1.0 - params.p_guess)

    posterior = num / den if den > 0 else prior
    updated = posterior + (1.0 - posterior) * params.p_learn
    return max(0.0, min(1.0, updated))