import pandas as pd
from load_data import MEASUREMENT_COLUMNS, print_header

HEAVY_LIMIT_G = 4500

def get_min(df):
    return df[MEASUREMENT_COLUMNS].min()


def get_max(df):
    return df[MEASUREMENT_COLUMNS].max()


def get_mean(df):
    return df[MEASUREMENT_COLUMNS].mean()


def get_median(df):
    return df[MEASUREMENT_COLUMNS].median()


def show_basic_statistics(df):
    print_header("Question #1: Basic statistics")
    
    statistics = pd.DataFrame({
        "min": get_min(df),
        "max": get_max(df),
        "mean": get_mean(df),
        "median": get_median(df),
    })
    statistics["mean_vs_median_%"] = (
        (statistics["mean"] - statistics["median"]) / statistics["median"] * 100
    )
    print(statistics.round(2))


def get_heaviest_penguins(df, count=3):
    return df.sort_values("body_mass_g", ascending=False).head(count)


def get_lightest_penguins(df, count=3):
    return df.sort_values("body_mass_g").head(count)


def show_heaviest_and_lightest(df):
    print_header("Question #2: Top 3 and bottom 3 by body mass")
    
    columns_to_show = ["species", "island", "sex", "body_mass_g"]
    print("Heaviest 3:")
    print(get_heaviest_penguins(df)[columns_to_show])
    print("\nLightest 3:")
    print(get_lightest_penguins(df)[columns_to_show])


def count_penguins_per_species(df):
    return df.groupby("species").size()


def get_mean_mass_per_species(df):
    return df.groupby("species")["body_mass_g"].mean()


def show_species_summary(df):
    print_header("Question #3: Count and mean body mass per species")
    
    summary = pd.DataFrame({
        "count": count_penguins_per_species(df),
        "mean_body_mass_g": get_mean_mass_per_species(df),
    })
    print(summary.round(1))


def get_heavy_penguins(df):
    return df[df["body_mass_g"] > HEAVY_LIMIT_G]


def get_percentage(part, total):
    return part / total * 100


def show_heavy_penguins(df):
    print_header(f"Question #4: Penguins heavier than {HEAVY_LIMIT_G} g")
    
    heavy_penguins = get_heavy_penguins(df)
    heavy_count = len(heavy_penguins)
    heavy_percent = get_percentage(heavy_count, len(df))
    print(f"{heavy_count} of {len(df)} penguins ({heavy_percent:.1f}%)")
    print("\nHeavy penguins by species:")
    print(heavy_penguins["species"].value_counts())


def get_correlation(df, first_column, second_column):
    return df[first_column].corr(df[second_column])


def show_flipper_mass_correlation(df):
    print_header("Question #5: Correlation between flipper length and body mass")
    
    correlation = get_correlation(df, "flipper_length_mm", "body_mass_g")
    print(f"Pearson correlation: {correlation:.2f}")


def answer_required_questions(df):
    show_basic_statistics(df)
    show_heaviest_and_lightest(df)
    show_species_summary(df)
    show_heavy_penguins(df)
    show_flipper_mass_correlation(df)


def get_mean_mass_by_sex(df):
    known_sex = df[df["sex"] != "unknown"]
    return known_sex.groupby(["species", "sex"])["body_mass_g"].mean().unstack()


def show_mass_difference_by_sex(df):
    print_header("Own research question #1: Body mass of males and females in each species")
    
    mean_mass = get_mean_mass_by_sex(df)
    mean_mass["difference_g"] = mean_mass["male"] - mean_mass["female"]
    mean_mass["difference_percent"] = get_percentage(mean_mass["difference_g"], mean_mass["female"])
    print(mean_mass.round(1))


def show_bill_correlation_by_species(df):
    print_header("Own research question #2: Bill length vs bill depth")
    
    overall = get_correlation(df, "bill_length_mm", "bill_depth_mm")
    print(f"All penguins together: correlation {overall:.2f}")
    for species, group in df.groupby("species"):
        correlation = get_correlation(group, "bill_length_mm", "bill_depth_mm")
        print(f"  {species}: correlation {correlation:.2f}")


def answer_own_questions(df):
    show_mass_difference_by_sex(df)
    show_bill_correlation_by_species(df)

