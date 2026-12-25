import pandas as p
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
import joblib as jb

#Load the Data
df = p.read_csv('income_data_clean.csv')
print(df.head())

corr_matrix = df.corr()
print(corr_matrix)

print(df.columns)

#Split the data to X and y
X = df.drop('income_after_tax', axis=1)
y = df['income_after_tax']

#Split the data to train and test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

#Train the model
model = LinearRegression()
model.fit(X_train, y_train)

#Evaluate the model
y_pred = model.predict(X_test)
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
print(f"Mean Squared Error: {mse}")
print(f"R^2 Score: {r2}")

#Save the model
jb.dump(model, 'income_model.pkl')