
import pandas as pd

from adaptive_ml.data.loader import load_dataset
from adaptive_ml.data.batch_stream import BatchStream


# Load actual Electricity dataset
data = load_dataset("data/raw/electricity.csv")

print("Dataset shape:", data.shape)

batch_sizes = [1, 32, 64, 128, 256]

print("\n========== BATCH STREAM VALIDATION ==========")

for batch_size in batch_sizes:

    stream = BatchStream(data, batch_size)

    total_rows = 0
    total_batches = 0
    collected_indices = []

    for batch in stream:

        total_rows += len(batch)
        total_batches += 1

        collected_indices.extend(batch.index.tolist())

    # Validate row count
    row_count_valid = total_rows == len(data)

    # Validate number of batches
    expected_batches = (
        len(data) + batch_size - 1
    ) // batch_size

    batch_count_valid = total_batches == expected_batches

    # Validate original order and uniqueness
    order_valid = collected_indices == data.index.tolist()

    print(f"\nBatch size: {batch_size}")
    print("Total batches:", total_batches)
    print("Total processed rows:", total_rows)
    print("Row count valid:", row_count_valid)
    print("Batch count valid:", batch_count_valid)
    print("Original order preserved:", order_valid)

    assert row_count_valid
    assert batch_count_valid
    assert order_valid

print("\nAll batch stream validations passed!")
