from src.bkt import BKTParams, apply_forgetting, update_mastery


def test_correct_increases_and_forgetting_decays():
    params = BKTParams(p_init=0.2, p_learn=0.15, p_slip=0.1, p_guess=0.2, decay_rate=0.05)
    after_correct = update_mastery(params.p_init, correct=True, params=params)
    assert after_correct > params.p_init

    decayed = apply_forgetting(after_correct, days_elapsed=10.0, decay_rate=params.decay_rate)
    assert decayed < after_correct