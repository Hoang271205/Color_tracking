import cv2
import numpy as np
import imutils

# Open webcam (device index 0 = default camera)
cap = cv2.VideoCapture(0)

while True:
    # Capture one frame from the webcam
    ret, frame = cap.read()
    if not ret:  # If no frame is captured, exit the loop
        break

    # Apply Gaussian blur to reduce noise and smooth the image
    blur = cv2.GaussianBlur(frame, (11, 11), 0)

    # Convert the blurred image from BGR (OpenCV default) to HSV color space
    hsv = cv2.cvtColor(blur, cv2.COLOR_BGR2HSV)

    # Define HSV color range for detecting the object
    # (here: tuned for a yellow/green object, adjust as needed)
    lower = np.array([24, 90, 97])
    upper = np.array([46, 245, 255])

    # Create a binary mask where the target colors are white and the rest is black
    mask = cv2.inRange(hsv, lower, upper)

    # Remove small noise in the mask (erosion shrinks white areas)
    mask = cv2.erode(mask, None, iterations=2)

    # Restore the size of the main object (dilation enlarges white areas)
    mask = cv2.dilate(mask, None, iterations=2)

    # Find contours (shapes) from the mask
    ball_cnts = cv2.findContours(mask.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    ball_cnts = imutils.grab_contours(ball_cnts)  # compatibility across OpenCV versions

    # If at least one contour is found
    if len(ball_cnts) > 0:
        # Take the largest contour (assumed to be the object/ball)
        c = max(ball_cnts, key=cv2.contourArea)

        # Compute the minimum enclosing circle for the contour
        ((x, y), radius) = cv2.minEnclosingCircle(c)

        # Only draw if the circle is reasonably large
        if radius > 10:
            # Draw the circle on the original frame (red outline)
            cv2.circle(frame, (int(x), int(y)), int(radius), (0, 0, 255), 2)

    # Show the original frame with the drawn circle
    cv2.imshow('frame', frame)

    # Show the mask (white = detected area, black = ignored area)
    cv2.imshow('mask', mask)

    # Press 'q' to exit the loop
    if cv2.waitKey(50) & 0xFF == ord('q'):
        break

# Release the camera and close all windows
cap.release()
cv2.destroyAllWindows()