import pandas as pd
from sklearn.preprocessing import OneHotEncoder, LabelEncoder
from sklearn.compose import make_column_transformer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import make_pipeline
import pickle

# Read enhanced dataset
df = pd.read_csv('Animal_Disease_dataset_Enhanced.csv')
print('Dataset loaded: ' + str(len(df)) + ' records')
print('Unique diseases: ' + str(len(df['Disease'].unique())))
print('Animal types: ' + str(len(df['AnimalName'].unique())))

# Prepare data - drop non-predictive columns
x = df[['AnimalName', 'symptoms1', 'symptoms2', 'symptoms3', 'symptoms4', 'symptoms5', 'Contagious', 'Severity']]
y = df['Disease']

# Split data
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.15, random_state=42)

print('Training samples: ' + str(len(x_train)))
print('Testing samples: ' + str(len(x_test)))

# Create transformer - encode all categorical columns
transformer = make_column_transformer(
    (OneHotEncoder(handle_unknown='ignore', sparse_output=False), 
     ['AnimalName', 'symptoms1', 'symptoms2', 'symptoms3', 'symptoms4', 'symptoms5', 'Contagious', 'Severity']),
)

# Create and train model
model = RandomForestClassifier(n_estimators=200, max_depth=20, random_state=42)
pipe = make_pipeline(transformer, model)
pipe.fit(x_train, y_train)

# Evaluate
train_score = pipe.score(x_train, y_train)
test_score = pipe.score(x_test, y_test)
print('Training Accuracy: ' + str(round(train_score*100, 2)) + '%')
print('Testing Accuracy: ' + str(round(test_score*100, 2)) + '%')

# Save model
pickle.dump(pipe, open('random1.pkl', 'wb'))
print('Model saved successfully!')
