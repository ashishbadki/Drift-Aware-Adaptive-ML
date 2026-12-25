
from collections.abc import Iterator

import pandas as pd


class BatchStream(Iterator[pd.DataFrame]):
    """
    Sequentially generates batches from a Pandas DataFrame.

    Preserves original observation order and supports
    configurable batch sizes and resetting.
    """

    def __init__(
        self,
        data: pd.DataFrame,
        batch_size: int
    ) -> None:

        if not isinstance(data, pd.DataFrame):
            raise TypeError("Data must be a Pandas DataFrame")

        if isinstance(batch_size, bool) or not isinstance(batch_size, int):
            raise TypeError("Batch size must be an integer")

        if batch_size <= 0:
            raise ValueError("Batch size must be greater than zero")

        self.data = data
        self.batch_size = batch_size
        self.total_observations = len(data)

        self.total_batches = (
            self.total_observations + self.batch_size - 1
        ) // self.batch_size

        self.position = 0

    def __iter__(self) -> "BatchStream":
        return self

    def __next__(self) -> pd.DataFrame:

        if not self.has_next():
            raise StopIteration

        start = self.position * self.batch_size
        end = min(
            start + self.batch_size,
            self.total_observations
        )

        batch = self.data.iloc[start:end]

        self.position += 1

        return batch

    def reset(self) -> None:
        """Reset the stream to the first batch."""
        self.position = 0

    def __len__(self) -> int:
        """Return the total number of batches."""
        return self.total_batches

    def has_next(self) -> bool:
        """Check whether another batch is available."""
        return self.position < self.total_batches

    @property
    def remaining(self) -> int:
        """Return the number of batches remaining."""
        return self.total_batches - self.position
