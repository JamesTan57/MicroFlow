from src.channel import CHANNEL_LENGTH, CHANNEL_HEIGHT

# Update particle positions based on their velocities
def update_particles(x_positions, y_positions, x_velocities, y_velocities, dt):
    x_positions = x_positions + x_velocities * dt
    y_positions = y_positions + y_velocities * dt

    # Wrap particles around when they reach the channel outlet
    x_positions = x_positions % CHANNEL_LENGTH

    # Keep particles within the channel height
    y_positions = y_positions.clip(0, CHANNEL_HEIGHT)

    return x_positions, y_positions
