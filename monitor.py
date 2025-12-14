import tkinter as tk

# -------------------------
# NORMAL CLINICAL RANGES
# -------------------------
HR_MIN, HR_MAX = 60, 100
SPO2_MIN = 95
TEMP_MIN, TEMP_MAX = 36.5, 37.5
RR_MIN, RR_MAX = 12, 20


def is_normal(value, low=None, high=None):
    if low is not None and value < low:
        return False
    if high is not None and value > high:
        return False
    return True


def update_display(x=None):
    hr = hr_slider.get()
    spo2 = spo2_slider.get()
    temp = temp_slider.get()
    rr = rr_slider.get()

    hr_ok = is_normal(hr, HR_MIN, HR_MAX)
    spo2_ok = is_normal(spo2, SPO2_MIN)
    temp_ok = is_normal(temp, TEMP_MIN, TEMP_MAX)
    rr_ok = is_normal(rr, RR_MIN, RR_MAX)

    update_card(hr_card, hr_value, f"{hr} bpm", hr_ok)
    update_card(spo2_card, spo2_value, f"{spo2} %", spo2_ok)
    update_card(temp_card, temp_value, f"{temp:.1f} °C", temp_ok)
    update_card(rr_card, rr_value, f"{rr} /min", rr_ok)

    # Alarm bar
    if all([hr_ok, spo2_ok, temp_ok, rr_ok]):
        alarm_bar.config(text="STATUS: NORMAL", bg="green")
    else:
        alarm_bar.config(text="STATUS: ALARM", bg="red")


def update_card(frame, value_label, text, ok):
    color = "#003300" if ok else "#660000"  # dark green / dark red
    frame.config(bg=color)
    value_label.config(text=text)


# -------------------------
# UI DESIGN
# -------------------------
root = tk.Tk()
root.title("Patient Monitor")
root.geometry("500x300")
root.configure(bg="black")

alarm_bar = tk.Label(root, text="STATUS", font=("Arial", 14, "bold"), fg="white")
alarm_bar.pack(fill="x")

screen = tk.Frame(root, bg="black")
screen.pack(fill="both", expand=True)

def create_card(title, color):
    frame = tk.Frame(screen, bg=color, width=200, height=100, relief="ridge", bd=2)
    frame.pack_propagate(False)

    title_label = tk.Label(frame, text=title, fg="white", bg=color)
    title_label.pack()

    value_label = tk.Label(frame, text="--", font=("Arial", 16, "bold"), fg="white", bg=color)
    value_label.pack(expand=True)

    return frame, value_label


hr_card, hr_value = create_card("HEART RATE", "#003300")
spo2_card, spo2_value = create_card("SPO₂", "#003366")
temp_card, temp_value = create_card("TEMPERATURE", "#663300")
rr_card, rr_value = create_card("RESP RATE", "#333333")

hr_card.grid(row=0, column=0, padx=5, pady=5)
spo2_card.grid(row=0, column=1, padx=5, pady=5)
temp_card.grid(row=1, column=0, padx=5, pady=5)
rr_card.grid(row=1, column=1, padx=5, pady=5)

# Controls
controls = tk.Frame(root)
controls.pack()

hr_slider = tk.Scale(controls, from_=40, to=180, label="HR", command=update_display, orient="horizontal")
hr_slider.pack(side="left")

spo2_slider = tk.Scale(controls, from_=85, to=100, label="SpO₂", command=update_display, orient="horizontal")
spo2_slider.pack(side="left")

temp_slider = tk.Scale(controls, from_=35, to=40, resolution=0.1, label="Temp", command=update_display, orient="horizontal")
temp_slider.pack(side="left")

rr_slider = tk.Scale(controls, from_=10, to=30, label="RR", command=update_display, orient="horizontal")
rr_slider.pack(side="left")

update_display()
root.mainloop()
