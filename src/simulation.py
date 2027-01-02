from src.channel import CHANNEL_LENGTH, CHANNEL_HEIGHT, MAX_FLOW_SPEED

# Calculate particle velocities using a laminar flow profile
def calculate_velocities(y_positions):
    normalized_position = (2 * y_positions / CHANNEL_HEIGHT) - 1

    x_velocities = MAX_FLOW_SPEED * (1 - normalized_position ** 2)

    y_velocities = x_velocities * 0

    return x_velocities, y_velocities


# Update particle positions based on their velocities
def update_particles(x_positions, y_positions, dt):
    x_velocities, y_velocities = calculate_velocities(y_positions)

    x_positions = x_positions + x_velocities * dt
    y_positions = y_positions + y_velocities * dt

    # Wrap particles around when they reach the channel outlet
    x_positions = x_positions % CHANNEL_LENGTH

    return x_positions, y_positions, x_velocities
