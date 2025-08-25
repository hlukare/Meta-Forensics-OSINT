import pickle
import face_recognition

with open("model.pkl", "rb") as f:
    clf = pickle.load(f)

test_image = face_recognition.load_image_file("test.jpg")
face_locations = face_recognition.face_locations(test_image)
face_encodings = face_recognition.face_encodings(test_image, face_locations)

for encoding in face_encodings:
    name = clf.predict([encoding])[0]
    print("Recognized as:", name)
