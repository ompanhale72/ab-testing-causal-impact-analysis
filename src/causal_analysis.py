import pandas as pd


def average_treatment_effect(df):
    """
    Calculate Average Treatment Effect (ATE)
    using conversion rates.
    """

    treatment = df[df["test group"] == "ad"]
    control = df[df["test group"] == "psa"]

    treatment_rate = treatment["converted"].mean()
    control_rate = control["converted"].mean()

    ate = treatment_rate - control_rate

    return ate


def relative_treatment_effect(df):
    """
    Calculate relative improvement (%).
    """

    treatment = df[df["test group"] == "ad"]
    control = df[df["test group"] == "psa"]

    treatment_rate = treatment["converted"].mean()
    control_rate = control["converted"].mean()

    relative_effect = (
        (treatment_rate - control_rate)
        / control_rate
    ) * 100

    return relative_effect


def business_recommendation(df):

    ate = average_treatment_effect(df)
    relative = relative_treatment_effect(df)

    if ate > 0:
        return (
            f"Deploy the ad campaign. "
            f"It increased conversions by "
            f"{relative:.2f}% relative to PSA."
        )

    return (
        "Do not deploy the treatment. "
        "No positive causal effect was observed."
    )