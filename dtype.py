import numpy as np

# dtype stands for "data type" - it specifies what kind of numbers the array contains

# Example from your convolution code:
kernel = np.array([[1, 0, 1],
                   [0, 1, 0],
                   [1, 0, 1]], dtype=np.float32)

print("Kernel array:")
print(kernel)
print(f"Data type: {kernel.dtype}")
print(f"Each number takes {kernel.itemsize} bytes in memory")

# Common dtypes in OpenCV/NumPy:
# np.uint8   - unsigned 8-bit integer (0-255) - most common for images
# np.float32 - 32-bit floating point number - used for calculations
# np.float64 - 64-bit floating point number - more precision
# np.int32   - 32-bit signed integer

# Why use float32 for kernels?
# - Allows decimal values after normalization
# - Compatible with OpenCV operations
# - Good balance of precision and memory usage
