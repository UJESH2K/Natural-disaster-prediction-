from flask import Flask, request, url_for, redirect, render_template
import pickle
import numpy as np
import os
import warnings
warnings.filterwarnings('ignore')

app = Flask(__name__)

# Load all models with error handling
forest_fire_model = None
earthquake_model = None
flood_model = None

try:
    forest_fire_model = pickle.load(open('model.pkl', 'rb'))
    print("✓ Forest Fire model loaded")
except Exception as e:
    print(f"✗ Forest Fire model error: {e}")

try:
    earthquake_model = pickle.load(open('earthquake_model.pkl', 'rb'))
    print("✓ Earthquake model loaded")
except Exception as e:
    print(f"✗ Earthquake model error: {e}")

try:
    flood_model = pickle.load(open('flood_model.pkl', 'rb'))
    print("✓ Flood model loaded")
except Exception as e:
    print(f"✗ Flood model error: {e}")


@app.route('/')
def home():
    return render_template("index.html")


@app.route('/forest-fire')
def forest_fire():
    return render_template("forest_fire.html")


@app.route('/earthquake')
def earthquake():
    if earthquake_model is None:
        return render_template("earthquake.html", pred="Model not available. Please train the earthquake model first.")
    return render_template("earthquake.html")


@app.route('/flood')
def flood():
    if flood_model is None:
        return render_template("flood.html", pred="Model not available. Please train the flood model first.")
    return render_template("flood.html")


@app.route('/predict/forest-fire', methods=['POST', 'GET'])
def predict_forest_fire():
    try:
        if forest_fire_model is None:
            return render_template('forest_fire.html', pred="Model not loaded. Please restart the app.")
        
        int_features = [int(x) for x in request.form.values()]
        final = [np.array(int_features)]
        prediction = forest_fire_model.predict_proba(final)
        output = '{0:.{1}f}'.format(prediction[0][1], 2)

        if float(output) > 0.5:
            return render_template('forest_fire.html', pred='Your Forest is in Danger.\nProbability of fire occuring is {}'.format(output), bhai="Take precautions!")
        else:
            return render_template('forest_fire.html', pred='Your Forest is safe.\n Probability of fire occuring is {}'.format(output), bhai="Your Forest is Safe for now")
    except Exception as e:
        return render_template('forest_fire.html', pred='Error: {}'.format(str(e)))


@app.route('/predict/earthquake', methods=['POST', 'GET'])
def predict_earthquake():
    try:
        if earthquake_model is None:
            return render_template('earthquake.html', pred="Earthquake model not available. Please train it first using: python train_earthquake_model.py")
        
        values = [float(x) for x in request.form.values()]
        final = [np.array(values)]
        prediction = earthquake_model.predict(final)
        output = '{0:.{1}f}'.format(prediction[0], 2)
        
        if float(output) > 5.0:
            return render_template('earthquake.html', pred='WARNING: High magnitude earthquake predicted: {}'.format(output))
        else:
            return render_template('earthquake.html', pred='Predicted earthquake magnitude: {}'.format(output))
    except Exception as e:
        return render_template('earthquake.html', pred='Error: {}'.format(str(e)))


@app.route('/predict/flood', methods=['POST', 'GET'])
def predict_flood():
    try:
        if flood_model is None:
            return render_template('flood.html', pred="Flood model not available. Please train it first using: python train_flood_model.py")
        
        int_features = [int(x) for x in request.form.values()]
        final = [np.array(int_features)]
        prediction = flood_model.predict_proba(final)
        output = '{0:.{1}f}'.format(prediction[0][1], 2)
        
        if float(output) > 0.5:
            return render_template('flood.html', pred='WARNING: High probability of flooding: {}'.format(output))
        else:
            return render_template('flood.html', pred='Low probability of flooding: {}'.format(output))
    except Exception as e:
        return render_template('flood.html', pred='Error: {}'.format(str(e)))


if __name__ == '__main__':
    app.run(debug=True)
