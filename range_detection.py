import cv2

# Dummy callback function for trackbars (required by OpenCV but not used here)
def callback(value):
    pass

# Function to create trackbars for adjusting HSV range
def setup_trackbars(range_filter):
    # Create a new window for trackbars
    cv2.namedWindow("Trackbars")
    
    # For both minimum and maximum values
    for i in ["MIN", "MAX"]:
        # Default: 0 for MIN sliders, 255 for MAX sliders
        v = 0 if i == "MIN" else 255
        
        # Create a trackbar for each channel (H, S, V)
        for j in range_filter:
            cv2.createTrackbar(
                f"{j}_{i}",   # Trackbar name, e.g. "H_MIN", "S_MAX"
                "Trackbars",  # Window name
                v,            # Initial value
                255,          # Max slider value
                callback      # Function called when slider is moved
            )

# Function to read the current values of the trackbars
def get_trackbar_values(range_filter):
    values = []
    for i in ["MIN", "MAX"]:   # For MIN and MAX sliders
        for j in range_filter: # For H, S, V
            # Get the current position of the trackbar
            v = cv2.getTrackbarPos(f"{j}_{i}", "Trackbars")
            values.append(v)
    return values  # Return list: [H_MIN, S_MIN, V_MIN, H_MAX, S_MAX, V_MAX]

def main():
    # Define filter channels: Hue, Saturation, Value
    range_filter = ["H", "S", "V"]

    # Open the webcam
    cap = cv2.VideoCapture(0)

    # Create trackbars for HSV min/max adjustment
    setup_trackbars(range_filter)

    while True:
        # Capture one frame
        ret, frame = cap.read()
        if not ret:
            break

        # Convert frame from BGR to HSV color space
        frame_to_thresh = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

        # Read current HSV min/max values from the trackbars
        v1_min, v2_min, v3_min, v1_max, v2_max, v3_max = get_trackbar_values(range_filter)

        # Apply thresholding (keep only colors within the range)
        thresh = cv2.inRange(
            frame_to_thresh,
            (v1_min, v2_min, v3_min),  # Lower bound (H, S, V)
            (v1_max, v2_max, v3_max)   # Upper bound (H, S, V)
        )

        # Show original frame
        cv2.imshow("Original", frame)

        # Show the thresholded (binary) image
        cv2.imshow("Thresh", thresh)

        # Press 'q' to quit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Release camera and close all windows
    cap.release()
    cv2.destroyAllWindows()

# Run the program
if __name__ == "__main__":
    main()