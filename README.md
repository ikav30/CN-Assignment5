# CN_LAB-05: Congestion Control & ARQ Protocols

This repository contains implementations of **Stop-and-Wait ARQ**, **Go-Back-N ARQ**, and **Congestion Control** algorithms for the Computer Networks Laboratory (CN_LAB-05). The programs are written in Python and demonstrate reliable data transfer and congestion management in networks.

---

## 📂 Project Structure

CN_LAB-05/
│
├── congestion_control.py # Simulation of congestion control algorithms
├── go_back_n.py # Go-Back-N ARQ protocol implementation
├── stop_and_wait.py # Stop-and-Wait ARQ protocol implementation
├── requirements.txt # Python dependencies (if any)
├── screenshots/ # Output screenshots of program execution
├── README.md # Project documentation
└── .gitignore # Files and folders ignored by Git


---

## 💡 Features

- **Stop-and-Wait ARQ**
  - Implements reliable data transfer by sending one frame at a time.
  - Waits for acknowledgment before sending the next frame.
  
- **Go-Back-N ARQ**
  - Sends multiple frames in a window without waiting for individual acknowledgments.
  - Retransmits all frames in the window if any frame is lost.

- **Congestion Control**
  - Simulates TCP congestion control mechanisms.
  - Demonstrates window adjustment strategies for efficient data transmission.

---

## 🛠 Installation & Setup

1. Clone this repository

2. Install dependencies:
    pip install -r requirements.txt

3. How to Run:
    python stop_and_wait.py
    python go_back_n.py
    python congestion_control.py

📸 Screenshots

All program outputs are stored in the screenshots folder to demonstrate functionality.