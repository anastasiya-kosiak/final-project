from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
from analysis import get_mean_mass_by_sex, get_mean_mass_per_species
from load_data import print_header

RESULTS_DIR = Path("results")
SPECIES_COLORS = {"Adelie": "tab:orange", "Chinstrap": "tab:purple", "Gentoo": "tab:green"}


def save_plot(fig, filename):
    RESULTS_DIR.mkdir(exist_ok=True)
    path = RESULTS_DIR / filename

    fig.tight_layout()
    fig.savefig(path, dpi=120)
    plt.close(fig)
    print(f"Saved {path}")


def plot_mean_mass_by_species(df):
    mean_mass = get_mean_mass_per_species(df)
    colors = [SPECIES_COLORS[species] for species in mean_mass.index]

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.bar(mean_mass.index, mean_mass.values, color=colors)
    ax.set_title("Mean body mass by species")
    ax.set_xlabel("Species")
    ax.set_ylabel("Mean body mass (g)")
    save_plot(fig, "bar_mean_mass_by_species.png")


def plot_body_mass_histogram(df):
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.hist(df["body_mass_g"], bins=20, color="tab:blue", edgecolor="white")
    ax.axvline(df["body_mass_g"].mean(), color="black", linestyle="--", label="mean")
    ax.axvline(df["body_mass_g"].median(), color="red", linestyle=":", label="median")
    ax.set_title("Distribution of body mass")
    ax.set_xlabel("Body mass (g)")
    ax.set_ylabel("Number of penguins")
    ax.legend()
    
    save_plot(fig, "hist_body_mass.png")


def plot_flipper_vs_mass(df):
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.scatter(df["flipper_length_mm"], df["body_mass_g"], alpha=0.6)
    ax.set_title("Flipper length vs body mass")
    ax.set_xlabel("Flipper length (mm)")
    ax.set_ylabel("Body mass (g)")
    
    save_plot(fig, "scatter_flipper_vs_mass.png")


def plot_mass_by_sex(df):
    mean_mass = get_mean_mass_by_sex(df)
    positions = np.arange(len(mean_mass.index))
    bar_width = 0.4

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.bar(positions - bar_width / 2, mean_mass["female"], bar_width,
           label="female", color="tab:cyan")
    ax.bar(positions + bar_width / 2, mean_mass["male"], bar_width,
           label="male", color="tab:blue")
    ax.set_xticks(positions)
    ax.set_xticklabels(mean_mass.index)
    ax.set_title("Mean body mass by species and sex")
    ax.set_xlabel("Species")
    ax.set_ylabel("Mean body mass (g)")
    ax.legend()
    
    save_plot(fig, "bar_mass_by_sex.png")


def draw_trend_line(ax, x, y, color, linestyle="-", label=None):
    slope, intercept = np.polyfit(x, y, 1)
    line_x = np.array([x.min(), x.max()])
    ax.plot(line_x, slope * line_x + intercept, color=color, linestyle=linestyle, label=label)


def plot_bill_length_vs_depth(df):
    fig, ax = plt.subplots(figsize=(7, 5))
    for species, group in df.groupby("species"):
        color = SPECIES_COLORS[species]
        ax.scatter(group["bill_length_mm"], group["bill_depth_mm"],
                   alpha=0.6, color=color, label=species)
        draw_trend_line(ax, group["bill_length_mm"], group["bill_depth_mm"], color)

    draw_trend_line(ax, df["bill_length_mm"], df["bill_depth_mm"], "black",
                    linestyle="--", label="all penguins")

    ax.set_title("Bill length vs bill depth")
    ax.set_xlabel("Bill length (mm)")
    ax.set_ylabel("Bill depth (mm)")
    ax.legend()
    
    save_plot(fig, "scatter_bill_length_vs_depth.png")


def make_all_plots(df):
    print_header("PLOTS")
    plot_mean_mass_by_species(df)
    plot_body_mass_histogram(df)
    plot_flipper_vs_mass(df)
    plot_mass_by_sex(df)
    plot_bill_length_vs_depth(df)

