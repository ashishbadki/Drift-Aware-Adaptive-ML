
import pandas as pd

from adaptive_ml.data.stream import DataStream


data = pd.DataFrame({
    "value": [10, 20, 30, 40, 50]
})

stream = DataStream(data)

print("Total:", len(stream))
print("Remaining:", stream.remaining)

print("\nFirst observation:")
print(next(stream))

print("Remaining:", stream.remaining)

print("\nAll remaining observations:")
for observation in stream:
    print(observation.to_dict())

print("\nHas next:", stream.has_next())

print("\nResetting stream...")
stream.reset()

print("Position:", stream.position)
print("First observation after reset:")
print(next(stream))
