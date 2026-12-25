
import pandas as pd

from adaptive_ml.data.batch_stream import BatchStream


data = pd.DataFrame({
    "value": [10, 20, 30, 40, 50, 60, 70]
})

stream = BatchStream(data, batch_size=3)

print("Total observations:", stream.total_observations)
print("Total batches:", len(stream))
print("Remaining batches:", stream.remaining)

print("\n========== BATCHES ==========")

batch_number = 1

for batch in stream:
    print(f"\nBatch {batch_number}")
    print(batch)

    batch_number += 1

print("\n========== STREAM STATUS ==========")

print("Has next:", stream.has_next())
print("Remaining:", stream.remaining)

print("\n========== RESET TEST ==========")

stream.reset()

print("Remaining after reset:", stream.remaining)

first_batch = next(stream)

print("\nFirst batch after reset:")
print(first_batch)
