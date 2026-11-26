# -*- coding: utf-8 -*-
import json, os, sys
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from pathlib import Path
from PIL import Image, ImageTk

def resource_path(name):
    return os.path.join(getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__))), name)

def settings_path():
    folder = Path(os.environ.get("APPDATA", str(Path.home()))) / "퇴근안내위젯"
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "settings.json"

def load_time():
    try:
        value = json.loads(settings_path().read_text(encoding="utf-8")).get("leave_time", "18:00")
        datetime.strptime(value, "%H:%M")
        return value
    except Exception:
        return "18:00"

class Widget:
    def __init__(self, root):
        self.root = root
        root.title("퇴근 안내 위젯")
        root.geometry("370x390")
        root.resizable(False, False)
        root.attributes("-topmost", True)
        root.configure(bg="#eaf4fc")
        self.leave_time = load_time()
        self.drag_x = self.drag_y = 0

        self.canvas = tk.Canvas(root, width=370, height=390, bg="#eaf4fc", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.create_text(185, 19, text="오늘의 퇴근 안내 ☁", fill="#536d91",
                               font=("Malgun Gothic", 12, "bold"))

        # Live speech bubble
        self.canvas.create_oval(22, 40, 348, 130, fill="white", outline="#c7dcf5", width=3)
        self.canvas.create_polygon(278, 120, 310, 120, 294, 145, fill="white", outline="#c7dcf5", width=2)
        self.message_id = self.canvas.create_text(185, 84, text="", fill="#53658b",
                                                  font=("Malgun Gothic", 18, "bold"))

        img = Image.open(resource_path("mascot.png")).convert("RGBA")
        img.thumbnail((355, 205), Image.Resampling.LANCZOS)
        self.photo = ImageTk.PhotoImage(img)
        self.canvas.create_image(185, 245, image=self.photo, anchor="center")

        self.canvas.create_rectangle(0, 345, 370, 390, fill="#f7fbff", outline="")
        self.canvas.create_text(20, 367, text="퇴근 시간", anchor="w", fill="#71839b",
                                font=("Malgun Gothic", 9))
        self.time_var = tk.StringVar(value=self.leave_time)
        self.entry = ttk.Entry(root, textvariable=self.time_var, width=7, justify="center")
        self.canvas.create_window(112, 368, window=self.entry, width=70, height=27)
        self.save_btn = ttk.Button(root, text="저장", command=self.save)
        self.canvas.create_window(180, 368, window=self.save_btn, width=48, height=27)
        self.clock_id = self.canvas.create_text(355, 368, text="", anchor="e",
                                                fill="#66758a", font=("Malgun Gothic", 9))
        self.status_id = self.canvas.create_text(185, 326, text="", fill="#7b91ad",
                                                 font=("Malgun Gothic", 8))
        self.canvas.bind("<ButtonPress-1>", self.start_move)
        self.canvas.bind("<B1-Motion>", self.do_move)
        self.update_clock()

    def start_move(self, e):
        self.drag_x = e.x_root - self.root.winfo_x()
        self.drag_y = e.y_root - self.root.winfo_y()

    def do_move(self, e):
        self.root.geometry(f"+{e.x_root-self.drag_x}+{e.y_root-self.drag_y}")

    def save(self):
        value = self.time_var.get().strip()
        try:
            datetime.strptime(value, "%H:%M")
        except ValueError:
            messagebox.showerror("시간 확인", "HH:MM 형식으로 입력해 주세요. 예: 18:00")
            return
        self.leave_time = value
        settings_path().write_text(json.dumps({"leave_time": value}, ensure_ascii=False), encoding="utf-8")
        self.canvas.itemconfigure(self.status_id, text="퇴근 시간이 저장됐어요!")

    def update_clock(self):
        now = datetime.now()
        h, m = map(int, self.leave_time.split(":"))
        target = now.replace(hour=h, minute=m, second=0, microsecond=0)
        seconds = int((target-now).total_seconds())
        if seconds > 0:
            mins = (seconds+59)//60
            self.canvas.itemconfigure(self.message_id, text=f"퇴근까지 {mins}분")
            self.canvas.itemconfigure(self.status_id, text="조금만 더 힘내요! ☁")
        else:
            self.canvas.itemconfigure(self.message_id, text="퇴근 완료! 🎉")
            self.canvas.itemconfigure(self.status_id, text="오늘도 수고했어요!")
        self.canvas.itemconfigure(self.clock_id,
            text=now.strftime("%p %I:%M").replace("AM", "오전").replace("PM", "오후"))
        self.root.after(1000, self.update_clock)

if __name__ == "__main__":
    root = tk.Tk()
    Widget(root)
    root.mainloop()
