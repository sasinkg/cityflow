"""Regression tests for the CityFlow gravity model."""

import math
import unittest

import numpy as np

from cityflow.models import gravity


class GravityTests(unittest.TestCase):
    def test_notebook_scenarios_match_scalar_reference(self):
        preferences = np.array([
            [2, 4, 3, 3, 1, 2],
            [2, 4, 3, 4, 3, 3],
            [3, 5, 2, 4, 5, 4],
            [1, 4, 2, 5, 1, 3],
            [5, 3, 4, 1, 2, 2],
        ])
        features = np.array([
            [5, 2, 4, 0, 0, 0],
            [3, 2, 5, 3, 0, 0],
            [5, 3, 3, 0, 0, 0],
            [2, 3, 1, 5, 5, 3],
        ])
        travel_times = np.array([[5, 8, 18, 20], [18, 15, 5, 15], [20, 22, 15, 5]])
        demand = np.array([
            [500, 300, 800, 100, 300],
            [1050, 750, 300, 300, 600],
            [250, 200, 400, 50, 100],
        ])
        decay = 0.15
        scenarios = {
            "baseline": (features, travel_times),
            "new store": (
                np.vstack([features, features[1]]),
                np.column_stack([travel_times, [17, 6, 16]]),
            ),
        }
        for name, (scenario_features, times) in scenarios.items():
            with self.subTest(scenario=name):
                expected_attractiveness = [
                    [sum(p * f for p, f in zip(cohort, store)) for store in scenario_features]
                    for cohort in preferences
                ]
                expected_resistance = [
                    [math.exp(-decay * time) for time in origin] for origin in times
                ]
                expected_weights = [
                    [[a * r for a, r in zip(cohort, origin)] for cohort in expected_attractiveness]
                    for origin in expected_resistance
                ]
                expected_probabilities = [
                    [[w / sum(cohort) for w in cohort] for cohort in origin]
                    for origin in expected_weights
                ]
                expected_trips = [
                    [[p * trips for p in cohort] for trips, cohort in zip(origin_demand, origin)]
                    for origin_demand, origin in zip(demand, expected_probabilities)
                ]
                expected_od = [
                    [sum(destination) for destination in zip(*origin)]
                    for origin in expected_trips
                ]

                attractiveness = gravity.calculate_attractiveness(preferences, scenario_features)
                resistance = gravity.calculate_resistance(times, decay)
                weights = gravity.calculate_weights(attractiveness, resistance)
                probabilities = gravity.calculate_probabilities(weights)
                trips = gravity.calculate_trips(demand, probabilities)
                od = gravity.aggregate_trips(trips)
                result = gravity.run_gravity_model(
                    preferences, scenario_features, times, decay, demand
                )

                np.testing.assert_allclose(attractiveness, expected_attractiveness)
                np.testing.assert_allclose(resistance, expected_resistance)
                np.testing.assert_allclose(weights, expected_weights)
                np.testing.assert_allclose(probabilities, expected_probabilities)
                np.testing.assert_allclose(trips, expected_trips)
                np.testing.assert_allclose(od, expected_od)
                np.testing.assert_allclose(result, expected_od)
                np.testing.assert_allclose(probabilities.sum(axis=2), 1)
                np.testing.assert_allclose(trips.sum(axis=2), demand)
                np.testing.assert_allclose(result.sum(axis=1), [2000, 3000, 1000])
                self.assertAlmostEqual(result.sum(), 6000)

    def test_zero_decay_and_zero_demand(self):
        np.testing.assert_array_equal(gravity.calculate_resistance([[0, 10]], 0), [[1, 1]])
        result = gravity.run_gravity_model([[1]], [[1], [3]], [[0, 10]], 0, [[0]])
        np.testing.assert_array_equal(result, [[0, 0]])

    def test_invalid_inputs_raise_value_error(self):
        cases = [
            (gravity.calculate_attractiveness, ([[1, 2]], [[1]]), "feature count"),
            (gravity.calculate_resistance, ([[np.inf]], 0.15), "finite"),
            (gravity.calculate_resistance, ([[-1]], 0.15), "nonnegative"),
            (gravity.calculate_resistance, ([[1]], -1), "nonnegative"),
            (gravity.calculate_resistance, ([[1]], [1]), "0-dimensional"),
            (gravity.calculate_weights, ([[1, 2]], [[1]]), "destination count"),
            (gravity.calculate_probabilities, ([[[0, 0]]],), "positive"),
            (gravity.calculate_probabilities, (np.empty((1, 1, 0)),), "nonempty"),
            (gravity.calculate_trips, ([[1, 2]], [[[1]]]), "origin and cohort"),
            (gravity.calculate_trips, ([[1]], [[[0.2, 0.3]]]), "sum to one"),
            (gravity.aggregate_trips, ([[1]],), "3-dimensional"),
        ]
        for function, args, message in cases:
            with self.subTest(function=function.__name__, args=args):
                with self.assertRaisesRegex(ValueError, message):
                    function(*args)
