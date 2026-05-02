import cv2
from deepface import DeepFace
import os
import time

cap = cv2.VideoCapture(0)
last_emotion = None

print("Show your face to control apps")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    try:
        result = DeepFace.analyze(frame, actions=['emotion'], enforce_detection=False)
        emotion = result[0]['dominant_emotion']

        cv2.putText(frame, f"Emotion: {emotion}", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        if emotion != last_emotion:

            if emotion == "happy":
                os.startfile("chrome.exe")

            elif emotion == "sad":
                os.startfile("calc.exe")

            elif emotion == "angry":
                os.startfile("notepad.exe")

            elif emotion == "neutral":
                os.startfile("youtube.exe")

            last_emotion = emotion
            time.sleep(5)

    except:
        pass

    cv2.imshow("Emotion App Controller", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
