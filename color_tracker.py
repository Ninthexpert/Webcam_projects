import cv2

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("Error: Could not open webcam.")
    exit()

while True:
    ret, frame = cap.read()

    if not ret:
        print("Error: Could not read frame.")
        break

    # Flip the image horizontally so it behaves like a mirror
    frame = cv2.flip(frame, 1)

    # Get frame dimensions
    height, width = frame.shape[:2]

    # Compute the center of the frame
    center_x = width // 2
    center_y = height // 2

    #cv2.circle(frame, (center_x, center_y), 5, (255, 0, 0), -1)

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    lower_red = (0, 120, 70)
    upper_red = (10, 255, 255)
    lower_red2 = (170, 100, 50)
    upper_red2 = (180, 255, 255)

    mask1 = cv2.inRange(hsv, lower_red, upper_red)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)

    mask = mask1 + mask2
    mask = cv2.GaussianBlur(mask, (9, 9), 0)

    mask = cv2.inRange(hsv, lower_red, upper_red)
    cv2.imshow("Mask", mask)

    cv2.imshow("Webcam", frame)

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()