import cv2

def create_tracker():
    if hasattr(cv2, "legacy"):
        return cv2.legacy.TrackerCSRT_create()
    else:
        return cv2.TrackerCSRT_create()

# Open webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not open webcam.")
    exit()

# Read the first frame
ret, frame = cap.read()
if not ret:
    print("Error: Could not read first frame.")
    cap.release()
    exit()

# Let the user select the object to track
# This opens a window where you drag a box around the object
bbox = cv2.selectROI("Select Object", frame, False)
cv2.destroyWindow("Select Object")

# Create and initialize tracker
tracker = create_tracker()
tracker.init(frame, bbox)

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error: Could not read frame.")
        break

    # Update tracker with the new frame
    success, bbox = tracker.update(frame)

    if success:
        # bbox = (x, y, w, h)
        x, y, w, h = [int(v) for v in bbox]

        # Draw rectangle around tracked object
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        # Find center of the object
        center_x = x + w // 2
        center_y = y + h // 2

        # Draw center point
        cv2.circle(frame, (center_x, center_y), 5, (0, 0, 255), -1)

        # Display text
        cv2.putText(frame, f"Tracking", (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

        cv2.putText(frame, f"Center: ({center_x}, {center_y})", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
    else:
        cv2.putText(frame, "Tracking lost!", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 2)

    cv2.imshow("Webcam Tracker", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()