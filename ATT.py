import numpy as np
import matplotlib.pyplot as plt
from pyscript import display, document

DAYS = np.array(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"])
ABSENTS = np.array([0, 0, 0, 0, 0])

def show_graph():
    plt.clf()
    
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(DAYS, ABSENTS, marker="o", linestyle="-", color="b")

    ax.set_title("Attendance Tracker")
    ax.set_xlabel("DAYS")
    ax.set_ylabel("ABSENTS")
    ax.grid(True)

    output_div = document.getElementById("output")
    output_div.innerHTML = ""   
    display(fig, target="output") 

def addDATA(event):
    day_val = document.getElementById("DAYS").value
    abs_val = document.getElementById("ABSENTS").value

    try:
        value = int(abs_val) if abs_val != "" else 0
    except ValueError:
        value = 0

    index = list(DAYS).index(day_val)
    ABSENTS[index] = value

    show_graph()

show_graph()