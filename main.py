import tkinter as tk
import time

root = tk.Tk()
root.title("Lab 2 - Variant 7 (Smooth)")
root.geometry("800x600")
root.configure(bg="white")

canvas = tk.Canvas(root, width=800, height=600, bg="white", highlightthickness=0)
canvas.pack(fill=tk.BOTH, expand=True)

area_x1, area_y1 = 50, 50
area_x2, area_y2 = 750, 550

canvas.create_rectangle(
    area_x1, area_y1, area_x2, area_y2,
    outline="black", width=3
)

x = 400.0
y = 300.0
radius = 15

speed_x = 250.0
speed_y = 150.0

ball = canvas.create_oval(
    x - radius, y - radius,
    x + radius, y + radius,
    fill="black", outline="black"
)

canvas.create_text(400, 20, text="ESC - exit", font=("Arial", 12), fill="black")

last_time = time.perf_counter()

def animate():
    global x, y, speed_x, speed_y, last_time

    current_time = time.perf_counter()
    dt = current_time - last_time
    last_time = current_time

    if dt > 0.1:
        dt = 0.1

    x += speed_x * dt
    y += speed_y * dt

    # Логика отскока (осталась прежней)
    if x - radius <= area_x1:
        speed_x = abs(speed_x)
        x = area_x1 + radius
    elif x + radius >= area_x2:
        speed_x = -abs(speed_x)
        x = area_x2 - radius

    if y - radius <= area_y1:
        speed_y = abs(speed_y)
        y = area_y1 + radius
    elif y + radius >= area_y2:
        speed_y = -abs(speed_y)
        y = area_y2 - radius

    cx = int(round(x))
    cy = int(round(y))

    canvas.coords(
        ball,
        cx - radius, cy - radius,
        cx + radius, cy + radius
    )
    
    root.after(16, animate)

root.bind('<Escape>', lambda e: root.destroy())

animate()
root.mainloop()