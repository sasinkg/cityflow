"""Spatial interaction and gravity modeling for CityFlow.

Arrays use I origins, G cohorts, J destinations, and F features. Inputs
must be real, finite, and nonnegative, with nonempty axes. Arrays are
converted to float64 for computation.
"""

import numpy as np
from numpy.typing import ArrayLike, NDArray


def _nonnegative_array(
    name: str, values: ArrayLike, ndim: int
) -> NDArray[np.float64]:
    """Validate an input and return it as a floating-point array."""
    array = np.asarray(values)
    if array.ndim != ndim or 0 in array.shape:
        raise ValueError(f"{name} must be a nonempty {ndim}-dimensional array.")
    if array.dtype.kind not in "iuf":
        raise ValueError(f"{name} must contain real numbers.")
    with np.errstate(over="ignore"):
        array = array.astype(np.float64, copy=False)
    if not np.isfinite(array).all() or np.any(array < 0):
        raise ValueError(f"{name} must contain finite, nonnegative values.")
    return array


def calculate_attractiveness(
    preferences: ArrayLike, features: ArrayLike
) -> NDArray[np.float64]:
    """Compute attractiveness (G, J) as preferences @ features.T.

    Preferences (G, F) and destination features (J, F) must share the
    same feature axis. Raise ValueError for invalid inputs.
    """
    preferences = _nonnegative_array("preferences", preferences, 2)
    features = _nonnegative_array("features", features, 2)
    if preferences.shape[1] != features.shape[1]:
        raise ValueError("Preferences and features must have the same feature count.")
    return preferences @ features.T


def calculate_resistance(
    travel_times: ArrayLike, decay: float
) -> NDArray[np.float64]:
    """Compute resistance (I, J) as exp(-decay * travel_times).

    Travel times (I, J) are in minutes and decay is a scalar in inverse
    minutes. Zero decay yields ones. Raise ValueError for invalid inputs.
    """
    travel_times = _nonnegative_array("travel_times", travel_times, 2)
    coefficient = _nonnegative_array("decay", decay, 0).item()
    with np.errstate(over="ignore", under="ignore"):
        return np.exp(-coefficient * travel_times)


def calculate_weights(
    attractiveness: ArrayLike, resistance: ArrayLike
) -> NDArray[np.float64]:
    """Multiply attractiveness (G, J) by resistance (I, J) to get (I, G, J).

    Both inputs must have the same destination count. Raise ValueError
    for invalid inputs.
    """
    attractiveness = _nonnegative_array("attractiveness", attractiveness, 2)
    resistance = _nonnegative_array("resistance", resistance, 2)
    if attractiveness.shape[1] != resistance.shape[1]:
        raise ValueError("Attractiveness and resistance must have the same destination count.")
    return attractiveness[None, :, :] * resistance[:, None, :]


def calculate_probabilities(weights: ArrayLike) -> NDArray[np.float64]:
    """Normalize weights (I, G, J) across destinations for each origin and cohort.

    Return probabilities with the same shape as weights. Raise ValueError
    for invalid inputs or a row without a positive, finite weight sum.
    """
    weights = _nonnegative_array("weights", weights, 3)
    with np.errstate(over="ignore"):
        totals = weights.sum(axis=2, keepdims=True)
    if np.any(totals == 0) or not np.isfinite(totals).all():
        raise ValueError("Each origin and cohort must have a positive, finite weight sum.")
    return weights / totals


def calculate_trips(
    demand: ArrayLike, probabilities: ArrayLike
) -> NDArray[np.float64]:
    """Allocate demand (I, G) to destinations using probabilities (I, G, J).

    Return trips (I, G, J) as demand[:, :, None] * probabilities. Raise
    ValueError for invalid inputs, mismatched origin or cohort axes, or
    probability rows that do not sum to one within floating-point tolerance.
    """
    demand = _nonnegative_array("demand", demand, 2)
    probabilities = _nonnegative_array("probabilities", probabilities, 3)
    if demand.shape != probabilities.shape[:2]:
        raise ValueError("Demand must match the origin and cohort axes of probabilities.")
    if np.any(probabilities > 1) or not np.allclose(probabilities.sum(axis=2), 1):
        raise ValueError("Probabilities must be at most one and sum to one over destinations.")
    return demand[:, :, None] * probabilities


def aggregate_trips(trips: ArrayLike) -> NDArray[np.float64]:
    """Sum trips (I, G, J) across cohorts to get the OD matrix (I, J).

    Raise ValueError for invalid inputs.
    """
    trips = _nonnegative_array("trips", trips, 3)
    return trips.sum(axis=1)


def run_gravity_model(
    preferences: ArrayLike,
    features: ArrayLike,
    travel_times: ArrayLike,
    decay: float,
    demand: ArrayLike,
) -> NDArray[np.float64]:
    """Run the notebook gravity model and return the OD matrix (I, J).

    Supply preferences (G, F), features (J, F), travel times (I, J) in
    minutes, decay in inverse minutes, and trip demand (I, G). Raise
    ValueError if an input is invalid or a weight row cannot be normalized.
    """
    attractiveness = calculate_attractiveness(preferences, features)
    resistance = calculate_resistance(travel_times, decay)
    weights = calculate_weights(attractiveness, resistance)
    probabilities = calculate_probabilities(weights)
    trips = calculate_trips(demand, probabilities)
    return aggregate_trips(trips)
