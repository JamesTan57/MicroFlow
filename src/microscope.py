
import numpy as np
import cv2

from src.channel import CHANNEL_LENGTH, CHANNEL_HEIGHT


# Convert particle positions into a microscope image
def generate_image(x_positions, y_positions, image_width=1000, image_height=300):
    image = np.zeros((image_height, image_width), dtype=np.uint8)

    for x, y in zip(x_positions, y_positions):
        pixel_x = int(x / CHANNEL_LENGTH * image_width)
        pixel_y = int(y / CHANNEL_HEIGHT * image_height)

        cv2.circle(image, (pixel_x, pixel_y), 5, 255, -1)

    return image


# Simulate motion blur during camera exposure
def generate_blurred_image(
    x_positions,
    y_positions,
    x_velocities,
    y_velocities,
    exposure_time=0.1
):
    num_samples = 10
    images = []

    for i in range(num_samples):
        time_offset = (i / (num_samples - 1)) * exposure_time

        new_x_positions = x_positions + x_velocities * time_offset
        new_y_positions = y_positions + y_velocities * time_offset

        image = generate_image(new_x_positions, new_y_positions)
        images.append(image)

    blurred_image = np.mean(images, axis=0).astype(np.uint8)

    return blurred_image


# Measure image sharpness using variance of the Laplacian
def calculate_sharpness(image):
    laplacian = cv2.Laplacian(image, cv2.CV_64F)
    sharpness = laplacian.var()

    return sharpness
