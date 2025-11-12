# # visualize.py
# import matplotlib.pyplot as plt
# from datetime import datetime
# from risk_engine import compute_daily_load, compute_acwr, compute_risk_score

# def plot_athlete_data(sessions):
#     sessions.sort(key=lambda x: datetime.strptime(x.date, "%Y-%m-%d"))

#     dates = [datetime.strptime(s.date, "%Y-%m-%d") for s in sessions]
#     loads = [compute_daily_load(s) for s in sessions]
#     acwr_values = [compute_acwr(sessions, i) for i in range(len(sessions))]
#     risk_scores = [
#         compute_risk_score(acwr_values[i], s.soreness, s.sleep_hours, s.mobility_score)
#         for i, s in enumerate(sessions)
#     ]

#     fig, axs = plt.subplots(3, 1, figsize=(10, 8), sharex=True)
#     fig.suptitle("Athlete Performance and Injury Risk Analysis", fontsize=14, fontweight='bold')

#     axs[0].plot(dates, loads, marker='o')
#     axs[0].set_ylabel("Training Load")
#     axs[0].grid(True)

#     axs[1].plot(dates, acwr_values, color='orange', marker='o')
#     axs[1].set_ylabel("ACWR Ratio")
#     axs[1].axhline(y=1.5, color='r', linestyle='--', label="High Risk Zone")
#     axs[1].legend()
#     axs[1].grid(True)

#     axs[2].plot(dates, risk_scores, color='green', marker='o')
#     axs[2].set_ylabel("Injury Risk Score")
#     axs[2].axhline(y=70, color='red', linestyle='--', label="Alert Level")
#     axs[2].legend()
#     axs[2].grid(True)

#     plt.xlabel("Date")
#     plt.tight_layout()
#     plt.show()

import pandas as pd
import matplotlib.pyplot as plt

def visualize_data(file_path):
    df = pd.read_csv(file_path)

    plt.figure(figsize=(10,6))
    plt.suptitle("Athlete Performance Trends", fontsize=16, fontweight='bold')

    # Subplot 1: Training Load vs Fatigue
    plt.subplot(2,1,1)
    plt.plot(df["Training Load"], label="Training Load", linewidth=2)
    plt.plot(df["Fatigue"], label="Fatigue", linestyle="--", linewidth=2)
    plt.legend()
    plt.title("Training Load vs Fatigue")

    # Subplot 2: Sleep & Wellness
    plt.subplot(2,1,2)
    plt.plot(df["Sleep Hours"], label="Sleep Hours", linewidth=2, color='green')
    plt.plot(df["Wellness Score"], label="Wellness", linewidth=2, color='blue')
    plt.legend()
    plt.title("Sleep & Wellness Patterns")

    plt.tight_layout()
    plt.show()
