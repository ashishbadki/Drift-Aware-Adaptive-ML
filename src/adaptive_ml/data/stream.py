from collections.abc import Iterator
from typing import Any

import pandas as pd


class DataStream(Iterator[Any]):
    """
    Sequentially iterates over a Pandas DataFrame.

    Preserves the original observation order and supports
    resetting the stream.
    """

    def __init__(self, data: pd.DataFrame) -> None:
        if not isinstance(data, pd.DataFrame):
            raise TypeError("Data must be a Pandas DataFrame")

        self.data = data
        self.position = 0
        self.total_observations = len(data)

    def __iter__(self) -> "DataStream":
        return self

    def __next__(self) -> Any:
        if not self.has_next():
            raise StopIteration

        observation = self.data.iloc[self.position]

        self.position += 1

        return observation

    def reset(self) -> None:
        """Reset the stream to the first observation."""
        self.position = 0

    def __len__(self) -> int:
        return self.total_observations

    def has_next(self) -> bool:
        """Check whether another observation is available."""
        return self.position < self.total_observations

    @property
    def remaining(self) -> int:
        """Return the number of observations remaining."""
        return self.total_observations - self.position
