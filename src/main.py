import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Rectangle

from src.particles import generate_particles
from src.channel import CHANNEL_LENGTH, CHANNEL_HEIGHT
from src.simulation import update_particles

# Initialize particles
x_positions, y_positions, x_velocities, y_velocities = generate_particles()

# Create the figure and channel
fig, ax = plt.subplots(figsize=(12, 4))

ax.set_xlim(0, CHANNEL_LENGTH)
ax.set_ylim(0, CHANNEL_HEIGHT)

ax.set_xlabel("Channel Length")
ax.set_ylabel("Channel Height")
ax.set_title("MicroFlow Particle Simulation")

# Draw channel boundaries
channel = Rectangle(
    (0, 0),
    CHANNEL_LENGTH,
    CHANNEL_HEIGHT,
    fill=False,
    linewidth=2
)

ax.add_patch(channel)

# Draw particles
particles = ax.scatter(x_positions, y_positions, s=30)

# Update animation
def animate(frame):
    global x_positions, y_positions

    x_positions, y_positions = update_particles(
        x_positions,
        y_positions,
        x_velocities,
        y_velocities,
        0.1
    )

    particles.set_offsets(list(zip(x_positions, y_positions)))

    return particles,

animation = FuncAnimation(
    fig,
    animate,
    frames=200,
    interval=30,
    blit=True
)

plt.show()
