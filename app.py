# MangoGuard - Simple AI Demo
# Run: pip install scikit-learn pillow numpy

import os
import numpy as np
from PIL import Image
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

def get_features(image_path):
    img = Image.open(image_path).convert('RGB').resize((64, 64))
    arr = np.array(img) / 255.0
    features = []
    for channel in range(3):
        hist, _ = np.histogram(arr[:, :, channel], bins=8, range=(0, 1))
        features.extend(hist)
    features.extend([arr[:, :, 0].mean(), arr[:, :, 1].mean(), arr[:, :, 2].mean()])
    return features

X, y = [], []
base = "data"
for label in os.listdir(base):
    folder = os.path.join(base, label)
    if not os.path.isdir(folder):
        continue
    for file in os.listdir(folder):
        if file.lower().endswith(('.jpg', '.png', '.jpeg')):
            try:
                X.append(get_features(os.path.join(folder, file)))
                y.append(label)
            except:
                pass

print(f"Total images: {len(X)}")
print(f"Classes: {set(y)}")

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = KNeighborsClassifier(n_neighbors=3)
model.fit(X_train, y_train)

pred = model.predict(X_test)
print(f"Accuracy: {accuracy_score(y_test, pred) * 100:.2f}%")

def predict_new_leaf(image_path):
    result = model.predict([get_features(image_path)])[0]
    treatments = {
        "healthy": "Poda sehatmand hai. Normal pani aur khad jari rakhein.",
        "anthracnose": "Anthracnose hai. Copper-based fungicide spray karein.",
        "powdery_mildew": "Powdery Mildew hai. Sulfur spray karein.",
        "bacterial_spot": "Bacterial Spot hai. Mutasira patte tor dein aur Copper spray karein."
    }
    print(f"Prediction: {result}")
    print(f"Treatment: {treatments.get(result, 'Expert se mashwara karein.')}")
    return result
