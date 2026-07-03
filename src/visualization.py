import matplotlib.pyplot as plt


def plot_conversion_rates(df):

    rates = df.groupby("test group")["converted"].mean()

    fig, ax = plt.subplots()

    rates.plot(kind="bar", ax=ax)

    ax.set_title("Conversion Rate: Ad vs PSA")
    ax.set_xlabel("Group")
    ax.set_ylabel("Conversion Rate")

    plt.tight_layout()

    return fig


def plot_conversion_by_day(df):

    day_conversion = (
        df.groupby("most ads day")["converted"]
        .mean()
        .sort_values(ascending=False)
    )

    fig, ax = plt.subplots()

    day_conversion.plot(kind="bar", ax=ax)

    ax.set_title("Conversion Rate by Day")
    ax.set_xlabel("Day")
    ax.set_ylabel("Conversion Rate")

    plt.tight_layout()

    return fig


def plot_conversion_by_hour(df):

    hour_conversion = (
        df.groupby("most ads hour")["converted"]
        .mean()
    )

    fig, ax = plt.subplots()

    hour_conversion.plot(ax=ax)

    ax.set_title("Conversion Rate by Hour")
    ax.set_xlabel("Hour")
    ax.set_ylabel("Conversion Rate")

    plt.tight_layout()

    return fig


def plot_ads_distribution(df):

    fig, ax = plt.subplots()

    df["total ads"].hist(
        bins=50,
        ax=ax
    )

    ax.set_title("Distribution of Total Ads Seen")
    ax.set_xlabel("Total Ads")
    ax.set_ylabel("Frequency")

    plt.tight_layout()

    return fig