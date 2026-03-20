import pickle

with open("model/model.pkl", "rb") as f:
    model = pickle.load(f)

sample = [[80, 30, 70, 250, 0.8, 40]]  # input

prediction = model.predict_proba(sample)

print("Disruption Probability:", prediction[0][1])