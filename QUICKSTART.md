# Natural Disaster Prediction System - Quick Start Guide

## 🚀 Quick Setup (5 minutes)

### 1. Install Flask
```bash
python -m pip install flask scikit-learn numpy pandas
```

### 2. Train the Missing Models
Run these commands in the project directory:

```bash
python train_earthquake_model.py
python train_flood_model.py
```

### 3. Start the App
```bash
python app.py
```

### 4. Open in Browser
Go to: **http://127.0.0.1:5000/**

---

## 🗺️ App Structure

| Route | Purpose |
|-------|---------|
| `/` | Home page - Choose disaster type |
| `/forest-fire` | Forest fire prediction |
| `/earthquake` | Earthquake forecasting |
| `/flood` | Flood detection |

---

## 📊 Models Available

### Forest Fire ✅ (Already trained)
- Predicts fire probability from: Temperature, Oxygen, Humidity
- Model: Logistic Regression

### Earthquake 📍 (Ready to train)
- Predicts magnitude from: Depth, Stations, Gap, RMS
- Model: Random Forest Regressor
- Data: 14,698 seismic records

### Flood 💧 (Ready to train)
- Predicts flood risk from: Rainfall, River Level, Soil Moisture
- Model: Logistic Regression
- Data: Synthetic (can be replaced)

---

## ⚠️ Common Issues

**Q: "Model not available" error?**  
A: Run `python train_earthquake_model.py` and `python train_flood_model.py`

**Q: "No module named Flask"?**  
A: Run `python -m pip install flask scikit-learn numpy pandas`

**Q: Port 5000 already in use?**  
A: Edit app.py line 107: `app.run(debug=True, port=5001)`

---

## 📚 Full Documentation
See `SETUP_GUIDE.md` for detailed information.

---

## ✨ What's New

Previously, the app only had **Forest Fire Detection**. Now it includes:

✅ **Home Page** - Dashboard to select which disaster to predict  
✅ **Unified Navigation** - Easy switching between all three modules  
✅ **Earthquake Forecasting** - Complete seismic data analysis  
✅ **Flood Detection** - Ready for image-based prediction  
✅ **Responsive Design** - Works on desktop and mobile  
✅ **Professional UI** - Materialize CSS with custom styling  

---

Enjoy your Natural Disaster Prediction System! 🎯
