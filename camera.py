from picamera2 import Picamera2, Preview
import cv2
import time
import os

# Initialize camera
picam2 = Picamera2()

# Configure preview
preview_config = picam2.create_preview_configuration()
picam2.configure(preview_config)

# Start camera
picam2.start()
time.sleep(2)  # Let the camera warm up

print("Press 'q' to capture image and quit.")

# Start preview using OpenCV
while True:
    frame = picam2.capture_array()
    cv2.imshow("Raspberry Pi Camera", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        filename = os.path.expanduser("~/Pictures/image.jpg")
        cv2.imwrite(filename, frame)
        print(f"Image saved to {filename}")
        break

# Clean up
cv2.destroyAllWindows()
picam2.stop()

