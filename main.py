import tkinter as tk

class Timer:
    def __init__(self, root, label_text, minutes, column):
        self.root = root
        self.total_time = minutes * 60
        self.remaining = self.total_time
        self.running = False
        self.timer_id = None

        # ラベル
        self.title_label = tk.Label(root, text=label_text, font=("Arial", 14))
        self.title_label.grid(row=0, column=column, padx=20, pady=5)

        self.time_label = tk.Label(root, text=self.format_time(self.remaining), font=("Arial", 30))
        self.time_label.grid(row=1, column=column, padx=20, pady=5)

        # ボタン
        self.start_button = tk.Button(root, text="スタート", command=self.start)
        self.start_button.grid(row=2, column=column, pady=2)

        self.stop_button = tk.Button(root, text="ストップ", command=self.stop)
        self.stop_button.grid(row=3, column=column, pady=2)

        self.reset_button = tk.Button(root, text="リセット", command=self.reset)
        self.reset_button.grid(row=4, column=column, pady=2)

    def format_time(self, seconds):
        m = seconds // 60
        s = seconds % 60
        return f"{m:02d}:{s:02d}"

    def update(self):
        if self.running and self.remaining > 0:
            self.remaining -= 1
            self.time_label.config(text=self.format_time(self.remaining))
            self.timer_id = self.root.after(1000, self.update)
        else:
            self.running = False

    def start(self):
        if not self.running:
            self.running = True
            self.update()

    def stop(self):
        if self.running:
            self.running = False
            if self.timer_id:
                self.root.after_cancel(self.timer_id)
                self.timer_id = None

    def reset(self):
        self.stop()
        self.remaining = self.total_time
        self.time_label.config(text=self.format_time(self.remaining))


if __name__ == "__main__":
    root = tk.Tk()
    root.title("25分 & 5分 タイマー")

    # 左に25分、右に5分
    work_timer = Timer(root, "作業 25分", 25, 0)
    break_timer = Timer(root, "休憩 5分", 5, 1)

    root.mainloop()
