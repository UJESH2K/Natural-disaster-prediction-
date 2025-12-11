# ⚡ Quick Reference Card

## 🎯 One-Minute Summary

| Aspect | Details |
|--------|---------|
| **Purpose** | Multi-disaster prediction system |
| **Disasters Supported** | Forest Fire, Earthquake, Flood |
| **Tech Stack** | Flask, scikit-learn, numpy, pandas |
| **Setup Time** | 5 minutes |
| **Models** | Logistic Regression, Random Forest |
| **Data Source** | CSV files (earthquake, forest fire, synthetic flood) |

---

## 🚀 Quick Start Command

```bash
# Install dependencies
pip install -r requirements.txt

# Train models
python train_earthquake_model.py
python train_flood_model.py

# Run app
python app.py

# Open browser
http://127.0.0.1:5000/
```

---

## 📍 System Routes

```
Home:           GET  /
Forest Fire:    GET  /forest-fire     → POST /predict/forest-fire
Earthquake:     GET  /earthquake       → POST /predict/earthquake
Flood:          GET  /flood            → POST /predict/flood
```

---

## 🧠 Models at a Glance

### Forest Fire 🔥
- **Input**: Temperature, Oxygen, Humidity
- **Output**: Probability (0-1)
- **Model**: Logistic Regression
- **Status**: ✅ Pre-trained (model.pkl)

### Earthquake 📍
- **Input**: Magnitude, Depth, NST, Gap, RMS
- **Output**: Magnitude (continuous)
- **Model**: Random Forest
- **Status**: ⏳ Needs training (run script)

### Flood 💧
- **Input**: Image, Vegetation, Water Index
- **Output**: Probability (Flood/No Flood)
- **Model**: Logistic Regression
- **Status**: ⏳ Needs training (run script)

---

## 📁 Key Files

```
Core App:
├─ app.py ......................... Main Flask application
├─ requirements.txt ............... Dependencies

Templates (UI):
├─ templates/index.html ........... Home/Dashboard
├─ templates/forest_fire.html ..... Forest fire form
├─ templates/earthquake.html ...... Earthquake form
└─ templates/flood.html ........... Flood form

Training Scripts:
├─ train_earthquake_model.py ...... Train earthquake model
└─ train_flood_model.py ........... Train flood model

Documentation:
├─ QUICKSTART.md .................. 5-min setup
├─ SETUP_GUIDE.md ................. Complete guide
├─ ARCHITECTURE.md ................ Technical details
└─ CHANGELOG.md ................... All changes
```

---

## 🔧 Troubleshooting

| Problem | Solution |
|---------|----------|
| "No module Flask" | `pip install flask` |
| "Model not found" | `python train_earthquake_model.py` |
| "Port 5000 in use" | Edit app.py: `app.run(port=5001)` |
| "Permission denied" | Use virtual environment |
| Template not found | Check `templates/` folder exists |

---

## 📊 Expected Results

### Forest Fire Example
```
Input:  Temperature=45, Oxygen=32, Humidity=60
Output: "Your Forest is in Danger. Probability: 0.70"
```

### Earthquake Example
```
Input:  Magnitude=5.2, Depth=15, NST=50, Gap=120, RMS=0.45
Output: "WARNING: High magnitude. Predicted: 5.80"
```

### Flood Example
```
Input:  Vegetation=0.65, Water=0.42
Output: "WARNING: High probability of flooding: 0.65"
```

---

## 🎓 Understanding the Output

### Forest Fire & Flood (Probability)
- **0.0 - 0.5**: ✅ Safe/Low Risk
- **0.5 - 1.0**: ⚠️ Danger/High Risk

### Earthquake (Magnitude)
- **< 3.0**: Minor
- **3.0 - 5.0**: Moderate  
- **5.0 - 7.0**: Strong
- **> 7.0**: Major

---

## 💾 Model Files

```
After first run:
├─ model.pkl ...................... Forest fire model (exists)
├─ earthquake_model.pkl ........... Earthquake model (after training)
└─ flood_model.pkl ............... Flood model (after training)

Size: ~1-5 MB each
Format: Python pickle (.pkl)
Action: Load with pickle.load()
```

---

## 🔐 Security Notes

- Models are local (no cloud dependency)
- No user data stored permanently
- Only processes current request
- Safe for offline use
- Add database for historical tracking

---

## 📈 Performance

| Operation | Time |
|-----------|------|
| App startup | < 1 second |
| Forest fire prediction | < 100ms |
| Earthquake prediction | < 100ms |
| Flood prediction | < 100ms |
| Training (earthquake) | ~10 seconds |
| Training (flood) | ~5 seconds |

---

## 🎯 Common Customizations

### Change App Port
```python
# In app.py, line 107
app.run(debug=True, port=5001)
```

### Add New Disaster Type
1. Create training script: `train_<disaster>.py`
2. Create template: `templates/<disaster>.html`
3. Add routes in `app.py`:
   - GET `/< disaster>`
   - POST `/predict/<disaster>`

### Update Model Training
Edit `train_*.py` files to:
- Use your own dataset
- Adjust algorithm parameters
- Add feature engineering
- Change evaluation metrics

---

## 📚 Documentation Map

```
START HERE:
└─ This file (QUICK_REFERENCE.md)
   │
   ├─ Want to use? → QUICKSTART.md (5 min)
   ├─ Want to setup? → SETUP_GUIDE.md (detailed)
   ├─ Want to understand? → ARCHITECTURE.md (technical)
   └─ Want to see changes? → CHANGELOG.md (complete list)
```

---

## ✨ Features at a Glance

| Feature | Status |
|---------|:------:|
| Forest Fire Prediction | ✅ |
| Earthquake Forecasting | ✅ |
| Flood Detection | ✅ |
| Mobile Responsive | ✅ |
| Error Handling | ✅ |
| Documentation | ✅ |
| Multiple Models | ✅ |
| Extensible Design | ✅ |

---

## 🎉 You're All Set!

```
1. Install:  pip install -r requirements.txt
2. Train:    python train_*.py
3. Run:      python app.py
4. Enjoy:    http://127.0.0.1:5000/
```

---

## 📞 Need Help?

- **Setup Issues**: See SETUP_GUIDE.md
- **Quick Help**: See QUICKSTART.md  
- **Technical**: See ARCHITECTURE.md
- **Changes**: See CHANGELOG.md
- **Code**: Check comments in app.py

---

**Ready to predict natural disasters?** 🚀

*Last Updated: December 2024*
*Version: 2.0 (Multi-Disaster)*
