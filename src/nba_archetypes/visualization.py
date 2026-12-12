import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from nba_archetypes.clustering_similarity import (
    explain_similarity,
)

RADAR_FEATURES = [
    "BALL_DOMINANCE_SCORE",
    "PLAYMAKING_SCORE",
    "BALL_MOVEMENT_SCORE",
    "PERIMETER_SHOOTING_SCORE",
    "OFFENSIVE_REBOUNDING_SCORE",
    "INTERIOR_OFFENSE_SCORE",
    "RIM_PRESSURE_SCORE",
    "ON_BALL_CREATION_SCORE",
]

RADAR_LABELS = [
    "Ball\nDominance",
    "Playmaking",
    "Ball\nMovement",
    "Perimeter\nShooting",
    "Offensive\nRebounding",
    "Interior\nOffense",
    "Rim\nPressure",
    "On-Ball\nCreation",
]

DIMENSIONS = {
    "BALL_DOMINANCE_SCORE": "Ball Dominance",
    "PLAYMAKING_SCORE": "Playmaking",
    "BALL_MOVEMENT_SCORE": "Ball Movement",
    "PERIMETER_SHOOTING_SCORE": "Perimeter Shooting",
    "OFFENSIVE_REBOUNDING_SCORE": "Offensive Rebounding",
    "INTERIOR_OFFENSE_SCORE": "Interior Offense",
    "RIM_PRESSURE_SCORE": "Rim Pressure",
    "ON_BALL_CREATION_SCORE": "On-Ball Creation",
}

BACKGROUND = "#111827"
GRID_COLOR = "#475569"
TEXT_COLOR = "#F8FAFC"
PRIMARY_COLOR = "#38BDF8"
SECONDARY_COLOR = "#F59E0B"
NEUTRAL_COLOR = "#94A3B8"


def plot_archetype_radar(archetype, profiles, ax=None):
    """Plot an eight-dimensional offensive archetype profile."""

    standalone = ax is None

    if standalone:
        fig, ax = plt.subplots(
            figsize=(8, 8),
            subplot_kw={"projection": "polar"},
        )
    else:
        fig = ax.figure

    # Retrieve values in the same order as the axis labels.
    profile = (
        profiles.reset_index()
        .set_index("OFFENSIVE_ARCHETYPE")
        .loc[archetype, RADAR_FEATURES]
        .to_numpy(dtype=float)
    )

    # Use a common radial scale for all seven archetypes.
    limit = max(
        2,
        int(np.ceil(np.abs(
            profiles[RADAR_FEATURES].to_numpy()
        ).max())),
    )

    angles = np.linspace(
        0, 2 * np.pi, len(RADAR_FEATURES),
        endpoint=False,
    )
    closed_angles = np.r_[angles, angles[0]]
    closed_radii = np.r_[profile + limit, profile[0] + limit]

    # Figure appearance.
    fig.patch.set_facecolor(BACKGROUND)
    ax.set_facecolor(BACKGROUND)

    ax.set_theta_offset(np.pi / 2)
    ax.set_theta_direction(-1)
    ax.set_ylim(0, 2 * limit)

    ax.set_xticks(angles)
    ax.set_xticklabels(
        RADAR_LABELS,
        fontsize=11 if standalone else 9,
        color=TEXT_COLOR,
    )
    ax.tick_params(axis="x", pad=10)

    # Display the original standardized scores.
    tick_values = [-1, 0, 1, limit]

    ax.set_yticks(
        np.array(tick_values) + limit
    )
    ax.set_yticklabels(
        [f"{value:+g}" for value in tick_values],
        fontsize=9,
        color=TEXT_COLOR,
    )
    ax.set_rlabel_position(22.5)

    # Custom octagonal grid and outer border.
    ax.grid(False)
    ax.spines["polar"].set_visible(False)

    for value in tick_values:
        radius = value + limit
        ax.plot(
            closed_angles,
            np.full(len(closed_angles), radius),
            color=GRID_COLOR,
            linewidth=1.1 if value == limit else 0.7,
        )

    # Eight radial spokes.
    ax.xaxis.grid(
        True,
        color=GRID_COLOR,
        linewidth=0.7,
    )

    # Archetype profile.
    ax.plot(
        closed_angles,
        closed_radii,
        color=PRIMARY_COLOR,
        linewidth=2.5,
        marker="o",
        markersize=5,
    )
    ax.fill(
        closed_angles,
        closed_radii,
        color=PRIMARY_COLOR,
        alpha=0.18,
    )

    title = (
        f"{archetype}\nOffensive Style Profile"
        if standalone
        else archetype
    )

    ax.set_title(
        title,
        fontsize=16 if standalone else 11,
        fontweight="bold",
        color=TEXT_COLOR,
        pad=30,
    )

    if standalone:
        fig.tight_layout()
        plt.show()

    return fig, ax

def get_player_row(player_name, data):
    matches = data.loc[data["PLAYER_NAME"] == player_name]
    if len(matches) != 1:
        raise ValueError(
            f"Expected exactly one match for '{player_name}', found {len(matches)}."
        )
    return matches.iloc[0]

def get_player_vector(player_name, data, features=RADAR_FEATURES):
    row = get_player_row(player_name, data=data)
    return row[features].to_numpy(dtype=float)

def plot_similarity_radar(
    profiles,
    title,
    colors=None,
    labels=None,
):
    if colors is None:
        colors = [PRIMARY_COLOR] * len(profiles)

    # Scale the chart to the profiles being displayed.
    limit = max(
        2,
        int(np.ceil(
            max(np.abs(profile).max() for profile in profiles)
        )),
    )

    angles = np.linspace(0, 2 * np.pi, len(RADAR_FEATURES), endpoint=False)
    closed_angles = np.r_[angles, angles[0]]

    fig, ax = plt.subplots(
        figsize=(8, 8),
        subplot_kw={"projection": "polar"},
    )

    fig.patch.set_facecolor(BACKGROUND)
    ax.set_facecolor(BACKGROUND)

    ax.set_theta_offset(np.pi / 2)
    ax.set_theta_direction(-1)
    ax.set_ylim(0, 2 * limit)

    ax.set_xticks(angles)
    ax.set_xticklabels(
        RADAR_LABELS,
        fontsize=11,
        color=TEXT_COLOR,
    )
    ax.tick_params(axis="x", pad=10)

    tick_values = np.arange(-limit + 1, limit + 1)

    ax.set_yticks(np.array(tick_values) + limit)
    ax.set_yticklabels(
        [f"{x:+g}" for x in tick_values],
        fontsize=9,
        color=TEXT_COLOR,
    )
    ax.set_rlabel_position(22.5)

    # Custom octagonal grid
    ax.grid(False)
    ax.spines["polar"].set_visible(False)

    for value in tick_values:
        radius = value + limit
        ax.plot(
            closed_angles,
            np.full(len(closed_angles), radius),
            color=GRID_COLOR,
            linewidth=1.1 if value == limit else 0.7,
        )

    ax.xaxis.grid(True, color=GRID_COLOR, linewidth=0.7)

    for i, profile in enumerate(profiles):
        closed_radii = np.r_[profile + limit, profile[0] + limit]
        color = colors[i]

        ax.plot(
            closed_angles,
            closed_radii,
            color=color,
            linewidth=2.5,
            marker="o",
            markersize=5,
            label=None if labels is None else labels[i],
        )
        ax.fill(
            closed_angles,
            closed_radii,
            color=color,
            alpha=0.08,
        )

    if labels is not None:
        legend = ax.legend(
            loc="upper right",
            bbox_to_anchor=(1.28, 1.12),
            facecolor=BACKGROUND,
            edgecolor=GRID_COLOR,
            framealpha=1.0,
        )
        for text in legend.get_texts():
            text.set_color(TEXT_COLOR)

    ax.set_title(
        title,
        fontsize=16,
        fontweight="bold",
        color=TEXT_COLOR,
        pad=30,
    )

    fig.tight_layout()
    plt.show()

def plot_player_vs_archetype_radar(player_name, data):
    player = get_player_row(player_name, data=data)
    archetype = player["OFFENSIVE_ARCHETYPE"]

    player_profile = get_player_vector(player_name, data=data)
    archetype_profile = (
        data.loc[
            data["OFFENSIVE_ARCHETYPE"] == archetype,
            RADAR_FEATURES
        ]
        .mean()
        .to_numpy(dtype=float)
    )

    plot_similarity_radar(
        profiles=[player_profile, archetype_profile],
        title=f"{player_name}\nvs. {archetype} Average",
        colors=[PRIMARY_COLOR, SECONDARY_COLOR],
        labels=[player_name, f"{archetype} Average"],
    )

def plot_head_to_head_dumbbell(player_a, player_b, data):
    values_a = get_player_vector(player_a, data=data)
    values_b = get_player_vector(player_b, data=data)

    
    plot_df = pd.DataFrame({
        "Dimension": [
            DIMENSIONS[f] for f in RADAR_FEATURES
        ],
        player_a: values_a,
        player_b: values_b,
    })

    # Calculate the absolute score difference.
    plot_df["Absolute Difference"] = (
        plot_df[player_a] - plot_df[player_b]
    ).abs()

    # Sort from smallest to largest difference.
    plot_df = plot_df.sort_values(
        "Absolute Difference",
        ascending=True,
    ).reset_index(drop=True)

    y = np.arange(len(plot_df))

    fig, ax = plt.subplots(figsize=(10, 5.8))
    fig.patch.set_facecolor(BACKGROUND)
    ax.set_facecolor(BACKGROUND)

    # Connecting lines
    for i in range(len(plot_df)):
        ax.plot(
            [plot_df.loc[i, player_a], plot_df.loc[i, player_b]],
            [y[i], y[i]],
            color=GRID_COLOR,
            linewidth=2,
            zorder=1,
        )

    # Endpoints
    ax.scatter(
        plot_df[player_a],
        y,
        color=PRIMARY_COLOR,
        s=90,
        label=player_a,
        zorder=3,
    )
    ax.scatter(
        plot_df[player_b],
        y,
        color=SECONDARY_COLOR,
        s=90,
        label=player_b,
        zorder=3,
    )

    ax.axvline(0, color=NEUTRAL_COLOR, linestyle="--", linewidth=1)

    ax.set_yticks(y)
    ax.set_yticklabels(plot_df["Dimension"], color=TEXT_COLOR, fontsize=11)
    ax.invert_yaxis()
    ax.set_xlabel("Standardized offensive dimension score", color=TEXT_COLOR)
    ax.set_title(
        f"{player_a} vs. {player_b}\nHead-to-Head Offensive Profile Comparison",
        color=TEXT_COLOR,
        fontsize=15,
        fontweight="bold",
        pad=12,
    )
    ax.tick_params(axis="x", colors=TEXT_COLOR)
    ax.tick_params(axis="y", colors=TEXT_COLOR)

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(GRID_COLOR)
    ax.spines["bottom"].set_color(GRID_COLOR)
    ax.xaxis.grid(True, color=GRID_COLOR, linewidth=0.7)
    ax.set_axisbelow(True)

    legend = ax.legend(
        facecolor=BACKGROUND,
        edgecolor=GRID_COLOR,
        framealpha=1.0,
    )
    for text in legend.get_texts():
        text.set_color(TEXT_COLOR)

    fig.tight_layout()
    plt.show()

def plot_player_vs_player_radar(player_a, player_b, data):
    profile_a = get_player_vector(player_a, data=data)
    profile_b = get_player_vector(player_b, data=data)

    plot_similarity_radar(
        profiles=[profile_a, profile_b],
        title=f"{player_a} vs. {player_b}\nOffensive Style Profiles",
        colors=[PRIMARY_COLOR, SECONDARY_COLOR],
        labels=[player_a, player_b],
    )

def plot_distance_contribution_chart(player_a, player_b, data):
    row_a = get_player_row(player_a, data=data)
    row_b = get_player_row(player_b, data=data)

    distance, explanation = explain_similarity(
        data,
        int(row_a["PLAYER_ID"]),
        int(row_b["PLAYER_ID"]),
    )

    plot_df = explanation.copy()
    plot_df["Dimension"] = plot_df["DIMENSION"].map(DIMENSIONS)
    plot_df["SharePct"] = 100 * plot_df["DISTANCE_SHARE"]
    plot_df = plot_df.sort_values("SharePct", ascending=True)

    fig, ax = plt.subplots(figsize=(9, 4.8))
    fig.patch.set_facecolor(BACKGROUND)
    ax.set_facecolor(BACKGROUND)

    ax.barh(
        plot_df["Dimension"],
        plot_df["SharePct"],
        color=PRIMARY_COLOR,
        alpha=0.9,
    )

    ax.set_title(
        f"Which Dimensions Distinguish {player_a} and {player_b}?",
        color=TEXT_COLOR,
        fontsize=15,
        fontweight="bold",
        pad=12,
    )
    ax.set_xlabel("Share of squared distance (%)", color=TEXT_COLOR)
    ax.tick_params(colors=TEXT_COLOR)

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(GRID_COLOR)
    ax.spines["bottom"].set_color(GRID_COLOR)
    ax.xaxis.grid(True, color=GRID_COLOR, linewidth=0.7)
    ax.set_axisbelow(True)

    fig.tight_layout()
    plt.show()

    print(f"{player_a} vs. {player_b}: distance = {distance:.3f}")

    return distance, explanation