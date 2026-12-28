import numpy as np

# Constants
global CAMERA_DISTANCE, DISTANCE_UNIT
CAMERA_DISTANCE = 164.0  # Distance between cameras in DISTANCE_UNITs
DISTANCE_UNIT = "cm"  # Unit for distance output

# Calculate balloon coordinates
def triangulation(angles: dict, d=CAMERA_DISTANCE, verbose=True):
    alpha = np.radians(angles['x1'])
    beta = np.radians(angles['x2']-90)
    gamma = np.radians(90-angles['y1'])
    delta = np.radians(90-angles['y2'])
    
    if (np.sin(alpha + beta)) == 0:
        raise ValueError("Invalid angles for triangulation.")
    
    n = d * np.sin(beta) / np.sin(alpha + beta)
    m = d * np.sin(alpha) / np.sin(alpha + beta)

    x1 = n * np.cos(alpha)
    y1 = n * np.sin(alpha)
    z1 = n * np.tan(gamma)
    
    x2 = d - (m * np.cos(beta))
    y2 = m * np.sin(beta)
    z2 = m * np.tan(delta)

    x = (x1 + x2) / 2
    y = (y1 + y2) / 2
    z = (z1 + z2) / 2
    
    if verbose:
        print(f"Balloon position: ({x:.2f}, {y:.2f}, {z:.2f})")
    
    return np.array([x, y, z])

# Calculate distance to camera
def get_distance(camera, balloon_position, d=CAMERA_DISTANCE, verbose=True):
    if camera == 'C1':
        camera_position = np.array([0, 0, 0])
    elif camera == 'C2':
        camera_position = np.array([d, 0, 0])
    else:
        raise ValueError("Invalid camera ID. Use 'C1' or 'C2'.")
    
    distance = np.linalg.norm(balloon_position - camera_position)
    
    if verbose:
        print(f"{camera} Distance: {distance:.2f} {DISTANCE_UNIT}")
    
    return distance

# Main function to execute triangulation and distance calculations
def main():
    angles = {
        'x1': 60,  # Angle from camera 1
        'y1': 90,  # Vertical angle from camera 1
        'x2': 105,  # Angle from camera 2
        'y2': 90   # Vertical angle from camera 2
    }
    
    balloon_position = triangulation(angles)
    get_distance('C1', balloon_position)
    get_distance('C2', balloon_position)
    print(f"Balloon position: ({balloon_position[0]:.2f}, {balloon_position[1]:.2f}, {balloon_position[2]:.2f}) {DISTANCE_UNIT}")

if __name__ == "__main__":    main()