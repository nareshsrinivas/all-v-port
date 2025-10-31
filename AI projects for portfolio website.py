AI projects for portfolio website 

1] AI in health care code 

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split, GridSearchCV, cross_val_score
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import KNNImputer
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, classification_report, roc_auc_score, confusion_matrix
from sklearn.feature_selection import SelectFromModel
from imblearn.over_sampling import SMOTE
from xgboost import XGBClassifier
import shap
import joblib
import logging

# Set up logging
logging.basicConfig(filename='model.log', level=logging.INFO,
                    format='%(asctime)s:%(levelname)s:%(message)s')

# Load the data
data = pd.read_csv('patient_data.csv')

# Define features and target
features = ['age', 'gender', 'bmi', 'blood_pressure', 'cholesterol', 'smoking', 
            'alcohol_consumption', 'exercise_hours_per_week', 'diagnosis_code', 
            'previous_admissions', 'medication_count', 'comorbidities']
target = 'readmission_risk'

X = data[features]
y = data[target]

# Split the data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Define preprocessing steps
numeric_features = ['age', 'bmi', 'blood_pressure', 'cholesterol', 'exercise_hours_per_week', 
                    'previous_admissions', 'medication_count']
categorical_features = ['gender', 'smoking', 'alcohol_consumption', 'diagnosis_code', 'comorbidities']

numeric_transformer = Pipeline(steps=[
    ('imputer', KNNImputer(n_neighbors=5)),
    ('scaler', StandardScaler())
])

categorical_transformer = Pipeline(steps=[
    ('imputer', KNNImputer(n_neighbors=5, categorical_features=True)),
    ('onehot', OneHotEncoder(handle_unknown='ignore'))
])

preprocessor = ColumnTransformer(
    transformers=[
        ('num', numeric_transformer, numeric_features),
        ('cat', categorical_transformer, categorical_features)
    ])

# Feature selection
selector = SelectFromModel(estimator=XGBClassifier(random_state=42))

# Define models
rf_model = RandomForestClassifier(random_state=42)
gb_model = GradientBoostingClassifier(random_state=42)
nn_model = MLPClassifier(random_state=42)
xgb_model = XGBClassifier(random_state=42)

models = [
    ('Random Forest', rf_model),
    ('Gradient Boosting', gb_model),
    ('Neural Network', nn_model),
    ('XGBoost', xgb_model)
]

# Function to train and evaluate a model
def train_evaluate_model(name, model, X_train, X_test, y_train, y_test):
    pipeline = Pipeline([
        ('preprocessor', preprocessor),
        ('selector', selector),
        ('classifier', model)
    ])

    # Handle class imbalance
    smote = SMOTE(random_state=42)
    X_train_resampled, y_train_resampled = smote.fit_resample(X_train, y_train)

    # Train the model
    pipeline.fit(X_train_resampled, y_train_resampled)

    # Make predictions
    y_pred = pipeline.predict(X_test)
    y_pred_proba = pipeline.predict_proba(X_test)[:, 1]

    # Evaluate the model
    accuracy = accuracy_score(y_test, y_pred)
    auc_roc = roc_auc_score(y_test, y_pred_proba)
    
    logging.info(f"{name} - Accuracy: {accuracy:.4f}, AUC-ROC: {auc_roc:.4f}")
    
    print(f"\n{name} Results:")
    print(f"Accuracy: {accuracy:.4f}")
    print(f"AUC-ROC: {auc_roc:.4f}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))

    # Confusion Matrix
    cm = confusion_matrix(y_test, y_pred)
    plt.figure(figsize=(10,7))
    sns.heatmap(cm, annot=True, fmt='d')
    plt.title(f'Confusion Matrix - {name}')
    plt.ylabel('Actual')
    plt.xlabel('Predicted')
    plt.savefig(f'{name.lower().replace(" ", "_")}_confusion_matrix.png')
    plt.close()

    return pipeline

# Train and evaluate all models
trained_models = {}
for name, model in models:
    trained_models[name] = train_evaluate_model(name, model, X_train, X_test, y_train, y_test)

# Select the best model (you can change the criterion)
best_model_name = max(trained_models, key=lambda x: roc_auc_score(y_test, trained_models[x].predict_proba(X_test)[:, 1]))
best_model = trained_models[best_model_name]

print(f"\nBest Model: {best_model_name}")

# Feature importance for the best model
if best_model_name in ['Random Forest', 'Gradient Boosting', 'XGBoost']:
    feature_importance = best_model.named_steps['classifier'].feature_importances_
    feature_names = best_model.named_steps['preprocessor'].get_feature_names_out()
    
    importance_df = pd.DataFrame({'feature': feature_names, 'importance': feature_importance})
    importance_df = importance_df.sort_values('importance', ascending=False)
    
    plt.figure(figsize=(10, 6))
    sns.barplot(x='importance', y='feature', data=importance_df.head(10))
    plt.title('Top 10 Feature Importance')
    plt.tight_layout()
    plt.savefig('feature_importance.png')
    plt.close()

# SHAP values for model interpretability
explainer = shap.TreeExplainer(best_model.named_steps['classifier'])
shap_values = explainer.shap_values(best_model.named_steps['preprocessor'].transform(X_test))

plt.figure(figsize=(10, 6))
shap.summary_plot(shap_values, X_test, plot_type="bar", feature_names=feature_names)
plt.tight_layout()
plt.savefig('shap_summary.png')
plt.close()

# Function to predict for a new patient
def predict_readmission_risk(patient_data):
    patient_df = pd.DataFrame([patient_data])
    risk_probability = best_model.predict_proba(patient_df)[0][1]
    return risk_probability

# Example usage
new_patient = {
    'age': 65,
    'gender': 'male',
    'bmi': 28.5,
    'blood_pressure': 140,
    'cholesterol': 200,
    'smoking': 'no',
    'alcohol_consumption': 'moderate',
    'exercise_hours_per_week': 3,
    'diagnosis_code': 'I25.10',
    'previous_admissions': 2,
    'medication_count': 5,
    'comorbidities': 'diabetes,hypertension'
}

risk = predict_readmission_risk(new_patient)
print(f"\nReadmission risk for the new patient: {risk:.2f}")

# Save the best model
joblib.dump(best_model, 'best_model.joblib')
logging.info(f"Best model ({best_model_name}) saved to best_model.joblib")

print("\nModel training and evaluation completed. Check the log file and generated plots for more details.")
```

This advanced version includes:

1. More sophisticated data preprocessing with KNN imputation for both numeric and categorical features.
2. Handling of class imbalance using SMOTE.
3. Feature selection using SelectFromModel.
4. Multiple model types: Random Forest, Gradient Boosting, Neural Network, and XGBoost.
5. Model evaluation using accuracy, AUC-ROC, classification report, and confusion matrix.
6. Visualization of confusion matrices and feature importance.
7. SHAP (SHapley Additive exPlanations) values for model interpretability.
8. Logging of important information.
9. Saving of the best model for future use.

To use this code:

1. Ensure you have all necessary libraries installed (`pandas`, `numpy`, `matplotlib`, `seaborn`, `scikit-learn`, `imbalanced-learn`, `xgboost`, `shap`, `joblib`).
2. Prepare your dataset in a CSV file named 'patient_data.csv' with the appropriate columns.
3. Run the script. It will train multiple models, evaluate them, and save various plots and the best model.

This implementation provides a more robust framework for healthcare predictive modeling. However, remember that in a real-world scenario, you would need to:

1. Ensure HIPAA compliance and data security.
2. Implement a user interface for healthcare professionals.
3. Set up a system for continuous model monitoring and updating.
4. Perform thorough testing and validation in a clinical setting.
5. Consider ethical implications and potential biases in the model.






2] Deep Learning Algorithm for Image Recognition
Created a deep learning algorithm to improve image and face recognition accuracy. code 

```python
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, Dataset
from torchvision import models, transforms
import numpy as np
import cv2
import os
from sklearn.model_selection import train_test_split
from facenet_pytorch import MTCNN, InceptionResnetV1
from tqdm import tqdm
import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix, roc_curve, auc
import seaborn as sns

# Set device
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# Data augmentation and normalization
data_transforms = transforms.Compose([
    transforms.ToPILImage(),
    transforms.Resize((224, 224)),
    transforms.RandomHorizontalFlip(),
    transforms.RandomRotation(10),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
])

# Custom Dataset
class ImageDataset(Dataset):
    def __init__(self, image_paths, labels, transform=None):
        self.image_paths = image_paths
        self.labels = labels
        self.transform = transform

    def __len__(self):
        return len(self.image_paths)

    def __getitem__(self, idx):
        img = cv2.imread(self.image_paths[idx])
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        if self.transform:
            img = self.transform(img)
        return img, self.labels[idx]

# Load and prepare data
def load_data(data_dir):
    image_paths = []
    labels = []
    label_to_idx = {}
    for label in os.listdir(data_dir):
        label_dir = os.path.join(data_dir, label)
        if os.path.isdir(label_dir):
            if label not in label_to_idx:
                label_to_idx[label] = len(label_to_idx)
            for img_name in os.listdir(label_dir):
                image_paths.append(os.path.join(label_dir, img_name))
                labels.append(label_to_idx[label])
    return image_paths, labels, label_to_idx

# Load data
data_dir = "path/to/your/dataset"
image_paths, labels, label_to_idx = load_data(data_dir)
num_classes = len(label_to_idx)

# Split data
train_paths, val_paths, train_labels, val_labels = train_test_split(
    image_paths, labels, test_size=0.2, stratify=labels, random_state=42
)

# Create datasets and dataloaders
train_dataset = ImageDataset(train_paths, train_labels, transform=data_transforms)
val_dataset = ImageDataset(val_paths, val_labels, transform=data_transforms)

train_loader = DataLoader(train_dataset, batch_size=32, shuffle=True, num_workers=4)
val_loader = DataLoader(val_dataset, batch_size=32, shuffle=False, num_workers=4)

# Model definition
class ImageRecognitionModel(nn.Module):
    def __init__(self, num_classes):
        super(ImageRecognitionModel, self).__init__()
        self.base_model = models.resnet50(pretrained=True)
        in_features = self.base_model.fc.in_features
        self.base_model.fc = nn.Identity()
        self.fc = nn.Linear(in_features, num_classes)

    def forward(self, x):
        features = self.base_model(x)
        return self.fc(features)

# Siamese network for face verification
class SiameseNetwork(nn.Module):
    def __init__(self):
        super(SiameseNetwork, self).__init__()
        self.backbone = InceptionResnetV1(pretrained='vggface2').eval()
        for param in self.backbone.parameters():
            param.requires_grad = False

    def forward_one(self, x):
        return self.backbone(x)

    def forward(self, x1, x2):
        feat1 = self.forward_one(x1)
        feat2 = self.forward_one(x2)
        return feat1, feat2

# Face detection
mtcnn = MTCNN(keep_all=True, device=device)

# Initialize models
model = ImageRecognitionModel(num_classes).to(device)
siamese_model = SiameseNetwork().to(device)

# Loss and optimizer
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=0.001)
scheduler = optim.lr_scheduler.ReduceLROnPlateau(optimizer, patience=3, factor=0.1)

# Mixed precision training
scaler = torch.cuda.amp.GradScaler()

# Training function
def train_epoch(model, loader, criterion, optimizer, scaler):
    model.train()
    running_loss = 0.0
    correct = 0
    total = 0
    for i, (inputs, labels) in enumerate(tqdm(loader)):
        inputs, labels = inputs.to(device), labels.to(device)

        optimizer.zero_grad()

        with torch.cuda.amp.autocast():
            outputs = model(inputs)
            loss = criterion(outputs, labels)

        scaler.scale(loss).backward()
        scaler.step(optimizer)
        scaler.update()

        running_loss += loss.item()
        _, predicted = outputs.max(1)
        total += labels.size(0)
        correct += predicted.eq(labels).sum().item()

    epoch_loss = running_loss / len(loader)
    epoch_acc = correct / total
    return epoch_loss, epoch_acc

# Validation function
def validate(model, loader, criterion):
    model.eval()
    running_loss = 0.0
    correct = 0
    total = 0
    with torch.no_grad():
        for inputs, labels in tqdm(loader):
            inputs, labels = inputs.to(device), labels.to(device)
            outputs = model(inputs)
            loss = criterion(outputs, labels)
            running_loss += loss.item()
            _, predicted = outputs.max(1)
            total += labels.size(0)
            correct += predicted.eq(labels).sum().item()

    val_loss = running_loss / len(loader)
    val_acc = correct / total
    return val_loss, val_acc

# Training loop
num_epochs = 50
best_val_acc = 0.0

for epoch in range(num_epochs):
    train_loss, train_acc = train_epoch(model, train_loader, criterion, optimizer, scaler)
    val_loss, val_acc = validate(model, val_loader, criterion)
    
    scheduler.step(val_loss)
    
    print(f"Epoch {epoch+1}/{num_epochs}")
    print(f"Train Loss: {train_loss:.4f}, Train Acc: {train_acc:.4f}")
    print(f"Val Loss: {val_loss:.4f}, Val Acc: {val_acc:.4f}")
    
    if val_acc > best_val_acc:
        best_val_acc = val_acc
        torch.save(model.state_dict(), 'best_model.pth')

print("Training completed.")

# Load best model for evaluation
model.load_state_dict(torch.load('best_model.pth'))
model.eval()

# Evaluation
all_preds = []
all_labels = []

with torch.no_grad():
    for inputs, labels in tqdm(val_loader):
        inputs, labels = inputs.to(device), labels.to(device)
        outputs = model(inputs)
        _, preds = outputs.max(1)
        all_preds.extend(preds.cpu().numpy())
        all_labels.extend(labels.cpu().numpy())

# Confusion Matrix
cm = confusion_matrix(all_labels, all_preds)
plt.figure(figsize=(10, 8))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
plt.title('Confusion Matrix')
plt.ylabel('True label')
plt.xlabel('Predicted label')
plt.savefig('confusion_matrix.png')
plt.close()

# ROC Curve (one-vs-rest)
fpr = dict()
tpr = dict()
roc_auc = dict()

for i in range(num_classes):
    fpr[i], tpr[i], _ = roc_curve((np.array(all_labels) == i).astype(int), 
                                  (np.array(all_preds) == i).astype(int))
    roc_auc[i] = auc(fpr[i], tpr[i])

plt.figure(figsize=(10, 8))
for i in range(num_classes):
    plt.plot(fpr[i], tpr[i], label=f'Class {i} (AUC = {roc_auc[i]:.2f})')
plt.plot([0, 1], [0, 1], 'k--')
plt.xlim([0.0, 1.0])
plt.ylim([0.0, 1.05])
plt.xlabel('False Positive Rate')
plt.ylabel('True Positive Rate')
plt.title('Receiver Operating Characteristic (ROC) Curve')
plt.legend(loc="lower right")
plt.savefig('roc_curve.png')
plt.close()

# Face verification function
def verify_faces(img1_path, img2_path, threshold=0.7):
    img1 = cv2.imread(img1_path)
    img2 = cv2.imread(img2_path)
    
    img1 = cv2.cvtColor(img1, cv2.COLOR_BGR2RGB)
    img2 = cv2.cvtColor(img2, cv2.COLOR_BGR2RGB)
    
    faces1 = mtcnn(img1)
    faces2 = mtcnn(img2)
    
    if faces1 is None or faces2 is None:
        return False, 0.0
    
    face1 = faces1[0].unsqueeze(0).to(device)
    face2 = faces2[0].unsqueeze(0).to(device)
    
    with torch.no_grad():
        feat1, feat2 = siamese_model(face1, face2)
    
    distance = torch.nn.functional.pairwise_distance(feat1, feat2).item()
    similarity = 1 / (1 + distance)
    
    return similarity > threshold, similarity

# Example usage of face verification
img1_path = "path/to/face1.jpg"
img2_path = "path/to/face2.jpg"
is_same_person, similarity = verify_faces(img1_path, img2_path)
print(f"Same person: {is_same_person}, Similarity: {similarity:.2f}")

# Save label mapping
import json
with open('label_mapping.json', 'w') as f:
    json.dump(label_to_idx, f)

print("Evaluation completed. Check the generated confusion matrix and ROC curve.")
```

This advanced implementation includes:

1. Transfer learning using a pre-trained ResNet50 model for image recognition.
2. Data augmentation techniques to improve model generalization.
3. Mixed precision training for faster computation and reduced memory usage.
4. Learning rate scheduling to adapt the learning rate during training.
5. A Siamese network using a pre-trained InceptionResnetV1 model for face verification.
6. Face detection using MTCNN for preprocessing in face verification.
7. Evaluation metrics including confusion matrix and ROC curve visualization.
8. A face verification function that can be used to compare two face images.

To use this code:

1. Install the required libraries: `torch`, `torchvision`, `numpy`, `opencv-python`, `scikit-learn`, `matplotlib`, `seaborn`, `tqdm`, and `facenet-pytorch`.
2. Prepare your dataset in a directory structure where each subdirectory represents a class.
3. Update the `data_dir` variable with the path to your dataset.
4. Run the script. It will train the model, evaluate it, and generate visualizations.

Note that this implementation assumes a multi-class image recognition task. The face verification part is separate and uses a pre-trained model. In a real-world scenario, you might want to:

1. Implement more robust error handling and logging.
2. Add data validation and sanity checks.
3. Implement cross-validation for more reliable performance estimation.
4. Use techniques like pruning or quantization for model optimization.
5. Develop a user interface or API for easy interaction with the model.
6. Implement privacy-preserving techniques for handling sensitive facial data.
7. Conduct thorough testing, especially for the face verification system, to ensure it meets the required accuracy and fairness standards.




3] LLM model and AI assistance code 

import speech_recognition as sr
import pyttsx3
import openai
import webbrowser
import subprocess
import requests
import json
from threading import Thread
from queue import Queue
import os
from dotenv import load_dotenv
import logging
import sqlite3
import asyncio
import aiohttp
from fastapi import FastAPI, WebSocket
from fastapi.staticfiles import StaticFiles
import uvicorn
from pydantic import BaseModel
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import spacy
import platform
import pyaudio
import wave
import keyboard
from transformers import pipeline

# Load environment variables
load_dotenv()

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Initialize OpenAI API
openai.api_key = os.getenv("OPENAI_API_KEY")

# Initialize text-to-speech engine
engine = pyttsx3.init()

# Initialize speech recognizer
recognizer = sr.Recognizer()

# Initialize spaCy for NLP tasks
nlp = spacy.load("en_core_web_sm")

# Initialize sentiment analysis pipeline
sentiment_analyzer = pipeline("sentiment-analysis")

# Task queue
task_queue = Queue()

# FastAPI app
app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

# Database setup
conn = sqlite3.connect('assistant.db')
cursor = conn.cursor()
cursor.execute('''
    CREATE TABLE IF NOT EXISTS user_preferences (
        id INTEGER PRIMARY KEY,
        news_topics TEXT,
        voice_rate INTEGER,
        voice_volume REAL
    )
''')
cursor.execute('''
    CREATE TABLE IF NOT EXISTS command_history (
        id INTEGER PRIMARY KEY,
        command TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
''')
conn.commit()

# User preferences
def get_user_preferences():
    cursor.execute("SELECT * FROM user_preferences WHERE id = 1")
    result = cursor.fetchone()
    if result:
        return {
            "news_topics": json.loads(result[1]),
            "voice": {"rate": result[2], "volume": result[3]}
        }
    else:
        return {
            "news_topics": ["technology", "science", "world"],
            "voice": {"rate": 150, "volume": 0.8}
        }

user_preferences = get_user_preferences()

# Update user preferences
def update_user_preferences(preferences):
    cursor.execute('''
        INSERT OR REPLACE INTO user_preferences (id, news_topics, voice_rate, voice_volume)
        VALUES (?, ?, ?, ?)
    ''', (1, json.dumps(preferences['news_topics']), preferences['voice']['rate'], preferences['voice']['volume']))
    conn.commit()

# Speech-to-text function
def speech_to_text():
    with sr.Microphone() as source:
        logger.info("Listening...")
        audio = recognizer.listen(source)
        try:
            text = recognizer.recognize_google(audio)
            logger.info(f"User said: {text}")
            return text
        except sr.UnknownValueError:
            logger.warning("Speech recognition could not understand audio")
            return None
        except sr.RequestError as e:
            logger.error(f"Could not request results from speech recognition service; {e}")
            return None

# Text-to-speech function
def text_to_speech(text):
    engine.setProperty('rate', user_preferences['voice']['rate'])
    engine.setProperty('volume', user_preferences['voice']['volume'])
    engine.say(text)
    engine.runAndWait()

# Process query using OpenAI
async def process_query(query):
    try:
        response = await openai.Completion.acreate(
            engine="text-davinci-002",
            prompt=f"User: {query}\nAssistant:",
            max_tokens=150
        )
        return response.choices[0].text.strip()
    except Exception as e:
        logger.error(f"Error processing query with OpenAI: {e}")
        return "I'm sorry, I encountered an error while processing your request."

# Open website function
def open_website(url):
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url
    webbrowser.open(url)
    return f"Opening website: {url}"

# Launch application function
def launch_application(app_name):
    try:
        if platform.system() == "Windows":
            subprocess.Popen(app_name)
        elif platform.system() == "Darwin":  # macOS
            subprocess.Popen(["open", "-a", app_name])
        else:  # Linux
            subprocess.Popen(app_name)
        return f"Launching application: {app_name}"
    except FileNotFoundError:
        return f"Sorry, I couldn't find the application '{app_name}'."
    except Exception as e:
        logger.error(f"Error launching application: {e}")
        return f"An error occurred while trying to launch '{app_name}'."

# Get news function
async def get_news():
    news_api_key = os.getenv("NEWS_API_KEY")
    topics = ",".join(user_preferences["news_topics"])
    url = f"https://newsapi.org/v2/top-headlines?category={topics}&apiKey={news_api_key}"
    
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            if response.status == 200:
                news = await response.json()
                if news["status"] == "ok":
                    articles = news["articles"][:5]  # Get top 5 articles
                    return "\n".join([f"- {article['title']}" for article in articles])
            
    return "Sorry, I couldn't fetch the news at the moment."

# Execute task function
async def execute_task(task):
    # Log the command
    cursor.execute("INSERT INTO command_history (command) VALUES (?)", (task,))
    conn.commit()

    # Perform sentiment analysis
    sentiment = sentiment_analyzer(task)[0]
    logger.info(f"Task sentiment: {sentiment['label']} (score: {sentiment['score']})")

    # Extract entities
    doc = nlp(task)
    entities = [(ent.text, ent.label_) for ent in doc.ents]
    logger.info(f"Extracted entities: {entities}")

    if "open website" in task.lower():
        url = task.split("open website")[-1].strip()
        return open_website(url)
    elif "launch application" in task.lower():
        app = task.split("launch application")[-1].strip()
        return launch_application(app)
    elif "get news" in task.lower():
        return await get_news()
    else:
        return await process_query(task)

# Task worker function
async def task_worker():
    while True:
        task = await task_queue.get()
        if task is None:
            break
        response = await execute_task(task)
        text_to_speech(response)
        task_queue.task_done()

# Main function
async def main():
    logger.info("AI Assistant is ready. Say 'Hey Assistant' to start.")
    
    # Start the task worker
    worker_task = asyncio.create_task(task_worker())
    
    while True:
        text = speech_to_text()
        if text and "hey assistant" in text.lower():
            text_to_speech("How can I help you?")
            task = speech_to_text()
            if task:
                await task_queue.put(task)
        elif text and "goodbye" in text.lower():
            text_to_speech("Goodbye! Have a great day!")
            break
    
    # Stop the worker task
    await task_queue.put(None)
    await worker_task

# API models
class UserPreferences(BaseModel):
    news_topics: list
    voice: dict

# API routes
@app.get("/")
async def read_root():
    return {"message": "Welcome to the AI Assistant API"}

@app.get("/preferences")
async def get_preferences():
    return user_preferences

@app.post("/preferences")
async def update_preferences(preferences: UserPreferences):
    global user_preferences
    user_preferences = preferences.dict()
    update_user_preferences(user_preferences)
    return {"message": "Preferences updated successfully"}

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    while True:
        data = await websocket.receive_text()
        response = await execute_task(data)
        await websocket.send_text(response)

# Voice activity detection
def is_speech(audio_data, threshold=0.1):
    return np.max(np.abs(audio_data)) > threshold

# Continuous listening function
def continuous_listening():
    chunk = 1024
    format = pyaudio.paInt16
    channels = 1
    rate = 16000

    p = pyaudio.PyAudio()
    stream = p.open(format=format, channels=channels, rate=rate, input=True, frames_per_buffer=chunk)

    frames = []
    is_recording = False

    while True:
        data = stream.read(chunk)
        audio_data = np.frombuffer(data, dtype=np.int16)

        if is_speech(audio_data):
            if not is_recording:
                logger.info("Speech detected, start recording...")
                is_recording = True
            frames.append(data)
        elif is_recording:
            logger.info("End of speech detected, processing...")
            is_recording = False
            
            audio_data = b''.join(frames)
            frames = []

            # Save audio to a temporary file
            with wave.open("temp.wav", "wb") as wf:
                wf.setnchannels(channels)
                wf.setsampwidth(p.get_sample_size(format))
                wf.setframerate(rate)
                wf.writeframes(audio_data)

            # Process the audio file
            with sr.AudioFile("temp.wav") as source:
                audio = recognizer.record(source)
                try:
                    text = recognizer.recognize_google(audio)
                    logger.info(f"Recognized: {text}")
                    if "hey assistant" in text.lower():
                        text_to_speech("How can I help you?")
                        task = speech_to_text()
                        if task:
                            asyncio.run(task_queue.put(task))
                except sr.UnknownValueError:
                    logger.warning("Speech recognition could not understand audio")
                except sr.RequestError as e:
                    logger.error(f"Could not request results from speech recognition service; {e}")

            os.remove("temp.wav")

    stream.stop_stream()
    stream.close()
    p.terminate()

# Keyboard shortcut handler
def on_hotkey():
    logger.info("Hotkey pressed, listening for command...")
    text_to_speech("How can I help you?")
    task = speech_to_text()
    if task:
        asyncio.run(task_queue.put(task))

# Set up keyboard shortcut
keyboard.add_hotkey('ctrl+shift+a', on_hotkey)

if __name__ == "__main__":
    # Start continuous listening in a separate thread
    listening_thread = Thread(target=continuous_listening)
    listening_thread.start()

    # Run the main assistant loop
    asyncio.run(main())

    # Start the FastAPI server
    uvicorn.run(app, host="0.0.0.0", port=8000)
    
informations about projects 


Asynchronous programming using asyncio for better performance and concurrency.
A FastAPI-based web API for remote control and integration with other services.
WebSocket support for real-time communication.
Sentiment analysis of user commands using the Hugging Face Transformers library.
Entity extraction using spaCy for better understanding of user intents.
Continuous listening mode with voice activity detection.
Keyboard shortcut support for activating the assistant.
Improved error handling and logging.
SQLite database for storing user preferences and command history.
Platform-specific application launching (Windows, macOS, Linux).
More robust website opening functionality.
Modular design for easier extensibility.

To use this advanced version, you'll need to:

Install additional libraries: fastapi, uvicorn, aiohttp, sklearn, spacy, pyaudio, keyboard, transformers, and numpy.
Download the spaCy English model: python -m spacy download en_core_web_sm
Set up a .env file with your OpenAI API key and NewsAPI key.
Create a static folder for serving static files through FastAPI.
Implement a simple web interface to interact with the API (not included in this code).

This implementation provides a solid foundation for a sophisticated AI assistant. You can further expand it by:

Implementing more advanced NLP techniques for better intent recognition.
Adding support for multiple languages.
Integrating with smart home devices or other IoT systems.
Implementing a plugin system for easy addition of new capabilities.
Adding user authentication and multi-user support.
Implementing context awareness to maintain conversation history.
Adding voice biometrics for user identification.
Implementing more advanced security features, such as encryption for sensitive data.