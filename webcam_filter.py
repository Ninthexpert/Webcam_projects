import cv2
import numpy as np

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("Camera error")
    exit()

def adjust_gamma(image, gamma=1.2):
    invGamma = 1.0 / gamma
    table = np.array([
        ((i / 255.0) ** invGamma) * 255
        for i in np.arange(256)
    ]).astype("uint8")
    return cv2.LUT(image, table)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    frame = cv2.resize(frame, (640, 480))

    smooth = cv2.GaussianBlur(frame, (3, 3), 0)

    hsv = cv2.cvtColor(smooth, cv2.COLOR_BGR2HSV)
    h, s, v = cv2.split(hsv)

    s = cv2.add(s, 70)  
    v = cv2.add(v, 35)  

    boosted = cv2.merge([h, s, v])
    boosted = cv2.cvtColor(boosted, cv2.COLOR_HSV2BGR)

    boosted = adjust_gamma(boosted, gamma=1.3)

    gray = cv2.cvtColor(boosted, cv2.COLOR_BGR2GRAY)

    edges = cv2.Canny(gray, 60, 140)

    edges = cv2.dilate(edges, np.ones((2, 2), np.uint8), iterations=1)
    edges = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
    
    sketch = cv2.bitwise_and(boosted, edges)

    noise = np.random.randint(0, 20, sketch.shape, dtype='uint8')
    sketch = cv2.addWeighted(sketch, 0.92, noise, 0.08, 0)

    kernel = np.array([
        [0, -1, 0],
        [-1, 5, -1],
        [0, -1, 0]
    ])

    sketch = cv2.filter2D(sketch, -1, kernel)

    cv2.imshow("Bright Colored Pencil Sketch", sketch)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()