# mmWave Sensor-Based Human Activity Detection

## 📌 Overview
This project focuses on **elderly care and safety monitoring**, particularly in scenarios such as bathroom usage where individuals often prefer privacy but may face medical emergencies.  
The system combines **24GHz mmWave radar sensing** with **sound analysis** of the bathroom area to detect human activity patterns with high precision. By fusing radar motion signatures and acoustic data, the system provides a **privacy-preserving, non-intrusive solution** for real-time monitoring.

---

## 📅 Timeline
- **Project Start:** October 2025 
- **Current Status:** Functional prototype with mmWave sensing and activity classification; ongoing work on multi-sensor fusion for enhanced accuracy.  

---

## 🚩 Problem Statement
Elderly individuals often prefer independence, especially when using bathrooms. However, this independence can pose risks in case of sudden medical emergencies such as falls, fainting, or loss of balance.  
Traditional monitoring solutions rely on cameras, which compromise privacy, or wearable devices, which may be inconvenient or forgotten. The challenge was to design a system that ensures **safety, privacy, and reliability** without requiring constant human supervision.

---

## 💡 Solution
The system uses the **Ai-Thinker RD03D 24GHz mmWave radar sensor** to capture motion signatures and classify human activity patterns.  
- **Radar Sensing**: Detects motion, posture changes, and activity states without visual data.  
- **Sound Analysis**: Monitors acoustic cues in the bathroom area to complement radar data.  
- **Sensor Fusion**: Combining radar and sound inputs improves precision in detecting abnormal events.  
- **Processing Unit**: A **Raspberry Pi Zero 2W** enables lightweight computation, portability, and real-time monitoring.  

This approach ensures **privacy-preserving monitoring** while providing timely detection of emergencies.

---

## ⚙️ System Flow
1. **Radar Sensing**: mmWave sensor captures motion signatures (walking, sitting, falling).  
2. **Sound Monitoring**: Microphone records bathroom sounds for contextual analysis.  
3. **Data Fusion**: Signals are processed together to classify activity with higher accuracy.  
4. **Processing**: Raspberry Pi Zero 2W runs signal processing and classification algorithms.  
5. **Output**: Alerts or logs are generated for caregivers or monitoring systems.  

---

## 🛠️ Hardware & Software
- **Ai-Thinker RD03D 24GHz mmWave Radar Sensor**  
- **Microphone Module** (sound analysis)  
- **Raspberry Pi Zero 2W** (processing unit)  
- **Python** (signal processing, classification, and fusion)  

---
## 👤 Author
Developed by **[Arpan Dutta]**  
B.Tech Undergraduate, Electronics and Communication Engineering  
National Institute of Technology, Durgapur  
**Date:** October 2025  
**Role:** Worked on mmWave sensor integration, signal processing, and activity classification.
