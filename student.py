import cv2
import os


def register_student(name):

    path = f"student_data/{name}"

    if not os.path.exists(path):
        os.makedirs(path)

    cap = cv2.VideoCapture(0)

    count = 0

    while True:

        ret, frame = cap.read()

        cv2.imshow("Capture Face", frame)

        key = cv2.waitKey(1)

        if key == ord('s'):

            img_path = f"{path}/{count}.jpg"
            cv2.imwrite(img_path, frame)

            count += 1
            print("Image saved:", count)

        if count >= 20:
            break

    cap.release()
    cv2.destroyAllWindows()

    print("Student registered successfully")