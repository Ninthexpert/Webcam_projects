import cv2

# 1. Open the default webcam (0 usually means your main webcam)
cap = cv2.VideoCapture(0)

# Check if camera opened successfully
if not cap.isOpened():
    print("Error: Could not open webcam.")
    exit()

while True:
    # 2. Read one frame from the webcam
    ret, frame = cap.read()

    # ret = True if frame was read correctly
    if not ret:
        print("Error: Could not read frame.")
        break

    # 3. Show the frame in a window
    cv2.imshow("Webcam", frame)

    # 4. Wait for a key press for 1 millisecond
    # If the key is q, quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# 5. Release camera and close windows
cap.release()
cv2.destroyAllWindows()