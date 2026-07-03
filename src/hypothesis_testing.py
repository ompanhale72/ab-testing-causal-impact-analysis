from statsmodels.stats.proportion import (
    proportions_ztest,
    confint_proportions_2indep
)


def run_z_test(df):
    conversions = df.groupby("test group")["converted"].sum()
    users = df.groupby("test group")["converted"].count()

    z_stat, p_value = proportions_ztest(
        count=conversions,
        nobs=users
    )

    return z_stat, p_value


def interpret_result(p_value, alpha=0.05):

    if p_value < alpha:
        return "Reject H0: The ad campaign significantly affects conversions."
    else:
        return "Fail to reject H0: No significant difference detected."


def confidence_interval(df):

    ad = df[df["test group"] == "ad"]
    psa = df[df["test group"] == "psa"]

    low, high = confint_proportions_2indep(
        ad["converted"].sum(),
        len(ad),
        psa["converted"].sum(),
        len(psa),
        method="wald"
    )

    return low, high


def calculate_lift(df):

    rates = df.groupby("test group")["converted"].mean()

    ad_rate = rates["ad"]
    psa_rate = rates["psa"]

    lift = ((ad_rate - psa_rate) / psa_rate) * 100

    return lift