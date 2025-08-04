import tensorflow as tf
import cv2
import numpy as np
import os
from django.conf import settings
import json

# Load the model
model_path = os.path.join(settings.BASE_DIR, 'C:/Users/HP/my_modelll.h5')
model = tf.keras.models.load_model(model_path)

# Load class labels
labels_path = os.path.join(settings.BASE_DIR, 'C:/Users/HP/class_labels.json')
with open(labels_path, 'r') as f:
    classes = json.load(f)

def predict_class(image_path):
    img = cv2.imread(image_path)
    img = cv2.resize(img, (224,224))
    prediction = model.predict(img.reshape(1,224,224,3) , verbose = 0)
    pred_class , prob = classes[np.argmax(prediction)] , np.max(prediction) * 100
    print(image_path)
    # Read and preprocess the image
    '''img = cv2.imread(image_path)
    if img is None:
        return None, "Error: Image not found or unable to read the image."

    img = cv2.resize(img, (224, 224))
    img = img / 255.0

    print("Image shape after resize:", img.shape)
    print("Prediction shape:", model.predict(img.reshape(1, 224, 224, 3), verbose=0).shape)

    # Predict the class
    prediction = model.predict(img.reshape(1, 224, 224, 3), verbose=0)
    pred_index = np.argmax(prediction)
    pred_class = classes[pred_index]  # Access class name using integer index
    prob = np.max(prediction) * 100'''

    print("Predicted class:", pred_class)
    print("Probability:", prob)
   
    return pred_class, prob
