import numpy as np
import pandas as pd
from sklearn.svm import LinearSVC
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score
from sklearn.preprocessing import StandardScaler

df = pd.read_csv("../processed_features.csv", on_bad_lines='skip')

species_counts = df['primary_label'].value_counts()
valid_species = species_counts[species_counts >= 20].index
df = df[df['primary_label'].isin(valid_species)].copy()

print(f"Filtered to {len(valid_species)} species with sufficient data.")
print(f"Total usable rows: {len(df)}")

base_features = ['latitude', 'longitude', 'zcr_mean', 'rolloff_mean', 'chroma_mean']
mfcc_features = [f'mfcc_{i}' for i in range(1, 11)]
delta_features = [f'mfcc_delta_{i}' for i in range(1, 11)]
contrast_features = [f'contrast_{i}' for i in range(1, 8)]

features = base_features + mfcc_features + contrast_features + delta_features

features = [f for f in features if f in df.columns]

# Drop rows with missing values
df = df.dropna(subset=features + ['primary_label'])

# Prepare data
X = df[features]
y = df['primary_label']

# Scale features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Linear SVM - Fastest SVM Model
model = LinearSVC(
    C=1.0,
    class_weight='balanced',
    max_iter=5000,
    random_state=42,
    dual='auto'
)

model.fit(X_train, y_train)

# Feature extraction
importance = np.mean(np.abs(model.coef_), axis=0)
feature_importance = pd.Series(importance, index=features).sort_values(ascending=False)

print("\nFEATURE RANKING (SVM - Linear):")
print(feature_importance)

# Prediction
y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
print(f"\nSVM Accuracy: {accuracy:.2%}")

print("\nClassification Report:\n")
print(classification_report(y_test, y_pred, zero_division=0))

missing_classes = set(y_test) - set(y_pred)
print("\nClasses never predicted:")
print(missing_classes)

print("\nTOP 10 FEATURES:")
print(feature_importance.head(10))

print("\nLOW IMPACT FEATURES:")
print(feature_importance.tail(10))
