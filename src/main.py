
import matplotlib.pyplot as plt

from src.particles import generate_particles
from src.simulation import calculate_velocities
from src.microscope import generate_blurred_image, calculate_sharpness


# Generate particles and their velocities
x_positions, y_positions = generate_particles()
x_velocities, y_velocities = calculate_velocities(y_positions)


# Continuous flow: particles move during exposure
continuous_image = generate_blurred_image(
    x_positions,
    y_positions,
    x_velocities,
    y_velocities
)


# Interrupted flow: particles stop during exposure
interrupted_image = generate_blurred_image(
    x_positions,
    y_positions,
    x_velocities * 0,
    y_velocities * 0
)


# Display both images
fig, axes = plt.subplots(1, 2, figsize=(12, 4))

axes[0].imshow(continuous_image, cmap="gray")
axes[0].set_title("Continuous Flow")

axes[1].imshow(interrupted_image, cmap="gray")
axes[1].set_title("Interrupted Flow")


# Calculate image sharpness
continuous_sharpness = calculate_sharpness(continuous_image)
interrupted_sharpness = calculate_sharpness(interrupted_image)

print("Continuous Flow Sharpness:", continuous_sharpness)
print("Interrupted Flow Sharpness:", interrupted_sharpness)

if interrupted_sharpness > continuous_sharpness:
    print("Interrupted flow produced a sharper image.")
elif continuous_sharpness > interrupted_sharpness:
    print("Continuous flow produced a sharper image.")
else:
    print("Both images have equal sharpness.")


# Remove plot axes
for ax in axes:
    ax.axis("off")

plt.tight_layout()
plt.show()
