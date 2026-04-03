import os
import pickle
from django.shortcuts import render

# Load model safely
model_path = os.path.join(os.path.dirname(__file__), 'model.pkl')
model = pickle.load(open(model_path, 'rb'))

def home(request):
    prediction = None

    if request.method == 'POST':
        open_price = float(request.POST['open'])
        high = float(request.POST['high'])
        low = float(request.POST['low'])
        volume = float(request.POST['volume'])

        prediction = model.predict([[open_price, high, low, volume]])[0]

    return render(request, 'index.html', {'prediction': prediction})