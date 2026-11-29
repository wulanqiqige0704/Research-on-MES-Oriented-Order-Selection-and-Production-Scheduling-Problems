import numpy as np

DEFAULT_SEED = 42


def get_rng(seed: int = DEFAULT_SEED) -> np.random.Generator:
    return np.random.default_rng(seed)
