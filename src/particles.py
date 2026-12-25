import numpy as np
from src.channel import CHANNEL_LENGTH, CHANNEL_HEIGHT

NUM_PARTICLES = 20

# Generate random particles within the channel
def generate_particles():
    x_positions = np.random.uniform(0, CHANNEL_LENGTH, NUM_PARTICLES)
    y_positions = np.random.uniform(0, CHANNEL_HEIGHT, NUM_PARTICLES)

    x_velocities = np.random.uniform(2, 5, NUM_PARTICLES)
    y_velocities = np.zeros(NUM_PARTICLES)

    return x_positions, y_positions, x_velocities, y_velocities
