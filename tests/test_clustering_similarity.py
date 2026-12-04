
import numpy as np
import pandas as pd
import pytest

from nba_archetypes.clustering_similarity import (
    OFFENSE_FEATURES,
    fit_offensive_clusters,
    add_archetype_names,
    similar_players,
    explain_similarity,
)


def make_sample_players():
    """Create a small, predictable dataset for testing."""

    players = pd.DataFrame({
        "PLAYER_ID": range(101, 115),
        "PLAYER_NAME": [f"Player {i}" for i in range(14)],
    })

    for j, feature in enumerate(OFFENSE_FEATURES):
        players[feature] = [
            float(i + j * 0.1) for i in range(14)
        ]

    return players


def test_offensive_clustering_assignments():
    players = make_sample_players()

    model, assignments = fit_offensive_clusters(players)
    assignments = add_archetype_names(assignments)

    assert len(assignments) == len(players)
    assert assignments["PLAYER_ID"].is_unique
    assert set(assignments["PLAYER_ID"]) == set(players["PLAYER_ID"])

    assert model.n_clusters == 7
    assert assignments["OFFENSIVE_CLUSTER"].nunique() == 7
    assert assignments["OFFENSIVE_ARCHETYPE"].notna().all()


def test_similar_players_excludes_self_and_sorts():
    players = make_sample_players()

    neighbors = similar_players(
        players,
        player_id=101,
        top_n=3,
    )

    assert len(neighbors) == 3
    assert 101 not in neighbors["PLAYER_ID"].values

    assert neighbors["PLAYER_ID"].tolist() == [102, 103, 104]

    assert neighbors["OFFENSIVE_DISTANCE"].tolist() == (
        pytest.approx([1.0, 2.0, 3.0])
    )


def test_similarity_explanation_matches_distance():
    players = make_sample_players()

    distance, explanation = explain_similarity(
        players,
        player_id_a=101,
        player_id_b=102,
    )

    neighbors = similar_players(
        players,
        player_id=101,
        top_n=1,
    )

    nearest_distance = neighbors.iloc[0]["OFFENSIVE_DISTANCE"]

    assert distance == pytest.approx(nearest_distance)

    assert len(explanation) == len(OFFENSE_FEATURES)

    assert explanation["DISTANCE_CONTRIBUTION"].sum() == (
        pytest.approx(distance ** 2)
    )

    assert explanation["DISTANCE_SHARE"].sum() == (
        pytest.approx(1.0)
    )


def test_invalid_offensive_features_raise_error():
    players = make_sample_players()

    players.loc[0, OFFENSE_FEATURES[0]] = np.nan

    with pytest.raises(ValueError):
        fit_offensive_clusters(players)

    with pytest.raises(ValueError):
        similar_players(players, player_id=101, top_n=3)
