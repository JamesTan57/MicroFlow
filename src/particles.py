import numpy as np
from src.channel import CHANNEL_LENGTH, CHANNEL_HEIGHT

NUM_PARTICLES = 100

# Generate random particles within the channel
def generate_particles():
    x_positions = np.random.uniform(0, CHANNEL_LENGTH, NUM_PARTICLES)
    y_positions = np.random.uniform(0, CHANNEL_HEIGHT, NUM_PARTICLES)

    return x_positions, y_positions
