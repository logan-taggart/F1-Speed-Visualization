# 🏎️ F1 Speed Map Visualizer

A Python project that generates **Formula 1 Speed Maps** using the [**FastF1**](https://docs.fastf1.dev/) library.  
Each map displays a driver’s fastest lap around a circuit, with color representing speed along the track.

---

## 📸 Example Output

<img src="https://github.com/logan-taggart/F1-Speed-Visualization/blob/main/Speed_Maps/Bahrain_Norris_2025.png" width="400" alt="Speed Map Example 1">
<img src="https://github.com/logan-taggart/F1-Speed-Visualization/blob/main/Speed_Maps/Monaco_Tsunoda_2025.png" width="400" alt="Speed Map Example 2">
<img src="https://github.com/logan-taggart/F1-Speed-Visualization/blob/main/Speed_Maps/Spanish_Verstappen_2025.png" width="400" alt="Speed Map Example 3">

---

## 🚀 Features

- Load official Formula 1 telemetry data using FastF1
- Visualize a driver’s fastest lap speed trace on the circuit
- Automatic color scaling based on minimum and maximum speeds
- Customizable color map, race, and driver selection
- Clean Matplotlib output

---

## 🧠 How It Works

1. The script fetches telemetry data from the specified F1 weekend and driver.
2. It extracts the fastest lap and plots the X/Y coordinates of the lap.
3. Speed data is mapped to a color gradient along the circuit path.

---

## ⚙️ Requirements

You’ll need Python and the following libraries to be able to run the script:

```bash
pip install fastf1 matplotlib numpy
