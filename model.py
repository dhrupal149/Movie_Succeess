import pandas as pd
from sklearn.linear_model import LogisticRegression
import pickle

# Sample dataset
data = pd.DataFrame({
    'budget':[50,100,30,150,20,80,120,60],
    'duration':[120,150,110,180,100,140,160,130],
    'genre':[0,1,2,1,0,2,1,0],  # 0=Drama,1=Action,2=Comedy
    'star_power':[5,8,4,9,3,7,8,6],
    'marketing':[20,40,10,60,5,30,50,25],
    'success':[0,1,0,1,0,1,1,0]
})

x = data.drop('success', axis=1)
y = data['success']

model = LogisticRegression()
model.fit(x, y)

pickle.dump(model, open('model.pkl', 'wb'))

print("Model trained and saved!")