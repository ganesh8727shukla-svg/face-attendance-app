import face_recognition
import os

def load_encodings(path="students"):
    encodings = []
    names = []

    for student in os.listdir(path):
        folder = os.path.join(path, student)

        for img_name in os.listdir(folder):
            img_path = os.path.join(folder, img_name)
            img = face_recognition.load_image_file(img_path)
            encode = face_recognition.face_encodings(img)

            if encode:
                encodings.append(encode[0])
                names.append(student)

    return encodings, names