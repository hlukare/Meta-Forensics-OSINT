import os
import pickle
import numpy as np
import face_recognition
from sklearn import svm

dataset_dir = "faces_dataset/"

encodings = []
names = []

for person_name in os.listdir(dataset_dir):
    person_folder = os.path.join(dataset_dir, person_name)
    for img_name in os.listdir(person_folder):
        img_path = os.path.join(person_folder, img_name)
        image = face_recognition.load_image_file(img_path)
        face_locations = face_recognition.face_locations(image)
        face_enc = face_recognition.face_encodings(image, face_locations)
        if face_enc:
            encodings.append(face_enc[0])
            names.append(person_name)

clf = svm.SVC(gamma="scale", probability=True)
clf.fit(encodings, names)

with open("model.pkl", "wb") as f:
    pickle.dump(clf, f)

print("Model trained and saved as model.pkl")
