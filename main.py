import tkinter as tk
from PIL import ImageGrab
from datetime import datetime
import pyautogui

class ScreenshotApp:
    """Advanced area-based screen capture tool."""

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Advanced Screen Capture Tool")
        self.root.geometry("300x200")
        self.root.configure(bg="#1e1e1e")

        self.selection_box = None  # (x1, y1, x2, y2)

        label = tk.Label(
            self.root,
            text="📷 Area Screenshot Tool",
            fg="white",
            bg="#1e1e1e",
            font=("Arial", 13, "bold")
        )
        label.pack(pady=10)

        self.btn_select = tk.Button(
            self.root, text="🎯 Reselect Area",
            command=self.start_selection,
            bg="#007acc", fg="white", font=("Arial", 11, "bold")
        )
        self.btn_select.pack(pady=5)

        self.btn_take = tk.Button(
            self.root, text="📸 Take Screenshot (T)",
            command=self.take_screenshot,
            bg="#00b050", fg="white", font=("Arial", 11, "bold")
        )
        self.btn_take.pack(pady=5)

        self.status_label = tk.Label(
            self.root, text="No area selected",
            fg="gray", bg="#1e1e1e", font=("Arial", 10)
        )
        self.status_label.pack(pady=10)

        self.root.bind("<t>", lambda e: self.take_screenshot())  # Shortcut key

        self.root.mainloop()

    def start_selection(self):
        """Open fullscreen transparent window to select area"""
        self.root.withdraw()
        self.sel_win = tk.Toplevel()
        self.sel_win.attributes("-fullscreen", True)
        self.sel_win.attributes("-alpha", 0.3)
        self.sel_win.config(bg="gray")

        self.start_x = self.start_y = self.rect_id = None
        self.canvas = tk.Canvas(self.sel_win, cursor="cross", bg="gray")
        self.canvas.pack(fill=tk.BOTH, expand=True)

        self.canvas.bind("<Button-1>", self.on_click)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)

    def on_click(self, event):
        self.start_x = self.sel_win.winfo_pointerx()
        self.start_y = self.sel_win.winfo_pointery()
        if self.rect_id:
            self.canvas.delete(self.rect_id)
        self.rect_id = self.canvas.create_rectangle(
            self.start_x, self.start_y, self.start_x, self.start_y,
            outline="red", width=2
        )

    def on_drag(self, event):
        curr_x = self.sel_win.winfo_pointerx()
        curr_y = self.sel_win.winfo_pointery()
        self.canvas.coords(self.rect_id, self.start_x, self.start_y, curr_x, curr_y)

    def on_release(self, event):
        end_x = self.sel_win.winfo_pointerx()
        end_y = self.sel_win.winfo_pointery()
        self.sel_win.destroy()
        self.root.deiconify()

        x1, y1 = min(self.start_x, end_x), min(self.start_y, end_y)
        x2, y2 = max(self.start_x, end_x), max(self.start_y, end_y)
        self.selection_box = (x1, y1, x2, y2)

        self.status_label.config(
            text=f"Selected Area: {x2 - x1}×{y2 - y1}px",
            fg="lightgreen"
        )

    def take_screenshot(self):
        """Capture the selected area"""
        if not self.selection_box:
            self.status_label.config(text="❌ No area selected!", fg="red")
            return

        x1, y1, x2, y2 = self.selection_box
        screenshot = pyautogui.screenshot(region=(x1, y1, x2 - x1, y2 - y1))

        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filename = f"screenshot_{timestamp}.png"
        screenshot.save(filename)

        self.status_label.config(
            text=f"✅ Saved: {filename}",
            fg="lightblue"
        )
        print(f"✅ Screenshot saved as {filename}")

if __name__ == "__main__":
    ScreenshotApp()
