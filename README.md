# MangoGuard - AI for Mango Farmers

## 1. Your idea in a nutshell
MangoGuard is an AI tool that looks at a photo of a mango leaf and tells the farmer which disease it has and what treatment to use.

## 2. Background
Multan is called the "City of Mangoes". Every year farmers lose crops because they detect leaf disease too late. They don't have time or money to visit an expert. I am from Multan and I have seen farmers spray the wrong medicine and destroy their crop. That is why this topic is important to me.

## 3. Data and AI techniques
Data: Labelled photos of mango leaves - Healthy, Anthracnose, Powdery Mildew, Bacterial Spot.
AI Technique: Image Classification. We extract color and texture features from the leaf image and train a k-Nearest Neighbours (k-NN) / Logistic Regression classifier, as learned in Building AI course. Data is split into Train (80%) and Test (20%).

## 4. How is it used?
Farmer takes a photo of the leaf on mobile and uploads it. AI predicts the disease in seconds. Users: Farmers, Agri-shop owners. It helps increase farmer income and gives consumers healthy mangoes.

## 5. Challenges
This project only identifies the disease, it does not guarantee 100% cure. If the photo is blurry or lighting is poor, the result can be wrong. It cannot replace an agriculture expert, it can only assist.

## 6. What next?
Next steps: Urdu voice support, weather-based spray warning, and market price prediction.

## 7. Acknowledgments
Inspiration: Elements of AI / Building AI course, University of Helsinki.
Data: PlantVillage open dataset concept.

## How to Run
pip install scikit-learn pillow numpy
python app.py
