# 📡 MIMO Tower Simulation (Interactive)

This project simulates a **MIMO (Multiple Input Multiple Output)** wireless communication system with real-time visualization using Python.

Users can move their cursor to act as a **mobile device**, and the system dynamically shows:
- Signal connections
- Radiation waves
- Distance-based signal strength

---

## 🚀 Features

- 🖱 **Mouse-controlled user position**
- 📡 **Multiple tower simulation**
- 🌐 **Hexagonal cell structure**
- 🌊 **Animated radiation waves**
- 🎨 **Signal strength color coding**
  - 🟢 Strong (near)
  - 🟡 Medium
  - 🔴 Weak (far)
- ⌨ **Keyboard controls**
  - `C` → Show tower signal data
  - `Q` → Quit simulation

---

## 🧠 How It Works

- Towers are placed in a **hexagonal grid**
- Distance between user and towers is calculated
- Signal strength is derived from distance
- Color changes based on signal quality

---

## 📂 Project Structure
```bash
├── main.py # Main simulation file
├── towerMap.py # Tower engine logic
└── README.md # Project documentation
```

---

## ⚙️ Requirements

Install dependencies:

```bash
pip install matplotlib numpy
python main.py
```

---

## 🎮 Controls

| Key        | Action           |
| ---------- | ---------------- |
| Mouse Move | Move user device |
| C          | Show tower data  |
| Q          | Exit simulation  |

---

## 📊 Output

* Real-time animated simulation
* Signal connection lines
* Popup showing:
* Tower position
* Distance
* Signal power

---

## 🔥 Future Improvements
* 📶 Realistic signal models (Path loss, fading)
* 🌈 Heatmap visualization
* 📡 5G beamforming simulation
* 🖥 GUI dashboard (buttons, controls)

---

## 🤝 Contribution

Feel free to fork and improve the project!

---

## 📜 License

This project is licensed under the MIT License.
