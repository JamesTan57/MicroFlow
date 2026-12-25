from src.particles import generate_particles
from src.channel import CHANNEL_LENGTH, CHANNEL_HEIGHT
import matplotlib.pyplot as plt


def particles_in_channel():
    x_positions, y_positions = generate_particles()

    plt.xlim(0, CHANNEL_LENGTH)
    plt.ylim(0, CHANNEL_HEIGHT)

    plt.xlabel("Channel Length")
    plt.ylabel("Channel Height")
    plt.title("MicroFlow Particle Simulation")

    plt.scatter(x_positions, y_positions)
    plt.show(block=True)


if __name__ == "__main__":
    print("Main started")
    particles_in_channel()
    print("Main finished")