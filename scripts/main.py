from analysis import answer_own_questions, answer_required_questions
from load_data import (
    explore_data,
    fill_missing_sex,
    load_penguins_data,
    remove_penguins_with_no_measurements,
)
from plots import make_all_plots


def main():
    raw_df = load_penguins_data()
    explore_data(raw_df)

    df = remove_penguins_with_no_measurements(raw_df)
    df = fill_missing_sex(df)
    print(f"\nAfter cleaning: {len(df)} penguins (dropped {len(raw_df) - len(df)})")

    answer_required_questions(df)
    answer_own_questions(df)
    make_all_plots(df)


if __name__ == "__main__":
    main()
