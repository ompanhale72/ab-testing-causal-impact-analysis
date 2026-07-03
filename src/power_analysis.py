import numpy as np
from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import proportion_effectsize


def cohen_h(p1, p2):
    """
    Calculate Cohen's h effect size
    for two proportions.
    """
    return proportion_effectsize(p1, p2)


def interpret_effect_size(h):
    """
    Interpret Cohen's h.
    """

    h = abs(h)

    if h < 0.2:
        return "Negligible effect"
    elif h < 0.5:
        return "Small effect"
    elif h < 0.8:
        return "Medium effect"
    else:
        return "Large effect"


def calculate_power(p1, p2, nobs, alpha=0.05):
    """
    Calculate statistical power.
    """

    effect_size = cohen_h(p1, p2)

    power_analysis = NormalIndPower()

    power = power_analysis.power(
        effect_size=effect_size,
        nobs1=nobs,
        alpha=alpha,
        ratio=1
    )

    return power


def required_sample_size(p1, p2, power=0.80, alpha=0.05):
    """
    Estimate required sample size.
    """

    effect_size = cohen_h(p1, p2)

    power_analysis = NormalIndPower()

    sample_size = power_analysis.solve_power(
        effect_size=effect_size,
        power=power,
        alpha=alpha,
        ratio=1
    )

    return int(np.ceil(sample_size))