🏋️‍♂️ Athlete Injury & Performance Tracking System

A professional desktop-based analytical application built using Python (Tkinter, ttkbootstrap, Matplotlib, and Pandas) to monitor, visualize, and predict athlete performance and injury risk through data-driven insights.

🚀 Features
🎯 Intelligent Data Management

Add and save player data with parameters like:

Player ID, Name, Age, Matches Played

Average Session Load, Match Intensity, Training Hours, Recovery Hours

Auto-calculated Risk Score based on load, intensity, training, and recovery balance

All records stored in a local CSV file (player_data.csv)

📈 Modern Analytical Dashboard

Opens an advanced visualization window after data entry

Displays multiple professional charts:

Training Load vs Fatigue (Area Graph)

Performance Composition (Pie Chart)

Predicted Performance Over Time (Line Graph)

Injury Risk Projection (Line Graph)

Attractive card-style layout with player metrics summary

💡 User Interface

Built with ttkbootstrap (light theme) for a clean, professional GUI

Separate panels for data entry, risk computation, and analytics visualization

Supports both manual entry and spin controls for numeric inputs

Popup messages for real-time feedback on calculations and data saving

🔍 Data Visualization

Embedded Matplotlib charts inside Tkinter windows

Auto-generates visual predictions based on entered player metrics

Real-time visual feedback for performance and injury trends

🧠 Risk Score Formula

A simple, explainable model:

Risk Score
=
Average Session Load
×
Match Intensity
×
(
1
+
Training Hours
10
)
Recovery Hours
Risk Score=
Recovery Hours
Average Session Load×Match Intensity×(1+
10
Training Hours
	​

)
	​


Higher score → Greater injury risk

Encourages balanced training and recovery cycles

🧩 Project Structure
athlete_injury_tracker/
│
├── data_loader.py          # Handles data loading and CSV operations
├── models.py               # Data model structures for players and metrics
├── risk_engine.py          # Contains risk computation and prediction logic
├── visualize.py            # Handles all graphs and visualization logic
├── gui_app.py              # Basic version of GUI
├── main.py                 # Entry point of the application
├── player_data.csv         # Stores athlete records
└── __pycache__/            # Compiled cache files

🛠️ Technology Stack
Component	Technology Used
Language	Python 3.8+
GUI Library	Tkinter with ttkbootstrap
Data Handling	Pandas
Visualization	Matplotlib
File Storage	CSV (local persistence)
Styling	Flatly Light Theme
⚙️ Installation & Setup
Prerequisites

Ensure you have Python 3.8+ and pip installed.

Step 1: Clone the Repository
git clone https://github.com/your-username/athlete_injury_tracker.git
cd athlete_injury_tracker

Step 2: Install Dependencies
pip install ttkbootstrap matplotlib pandas pillow

Step 3: Run the Application
python main.py

🖥️ Application Flow

Launch Application
Opens the light-themed main GUI window

Enter Player Data
Fill in details like Player ID, Name, Load, Intensity, etc.

Compute Risk
Instantly calculates player’s Risk Score and displays a popup

Save Data
Data is appended to player_data.csv

View Dashboard
Opens the Visual Analytics Dashboard
Displays multiple graphs with predictions and risk trends

📊 Dashboard Overview
Chart Type	Description
Area Chart	Tracks historical Training Load vs Fatigue
Pie Chart	Shows performance factor composition
Performance Line Chart	Predicts performance trend for next 14 days
Injury Risk Line Chart	Projects risk probability over upcoming days
🔮 Future Enhancements

Integration with Machine Learning Models for accurate injury prediction

Player Profile Management (upload image, detailed stats)

Export Reports (PDF/Excel)

Historical Trend Comparison

Cloud Sync Support for multi-device use

📂 Sample Data File

Sample entry in player_data.csv:

Player ID	Player Name	Age	Matches Played	Avg Load	Intensity	Training Hrs	Recovery Hrs
P001	Aishani Roy	20	5	70	8	4	6

🧑‍💻 Author

Vishal Mehta

📜 License

This project is open-source and free for educational and research use.

⚡ Athlete Injury & Performance Tracking — Built for Smart Training Decisions!