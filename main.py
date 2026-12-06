import tkinter as tk
from datetime import datetime


class OldBiosScreen:
    def __init__(self, root, on_bios_done):
        self.root = root
        self.on_bios_done = on_bios_done

        self.frame = tk.Frame(self.root, bg="black")
        self.frame.place(x=0, y=0, relwidth=1, relheight=1)

        self.bios_text = tk.Label(
            self.frame, text="", fg="#CCCCCC", bg="black",
            font=("Consolas", 14), justify=tk.LEFT, anchor="nw"
        )
        self.bios_text.pack(fill=tk.BOTH, expand=True, padx=40, pady=40)

        self.lines = [
            "FuadBIOS (C) 2026 Fuad Corporation, Inc.",
            "BIOS Date: 12/06/26 17:48:00 Ver: 08.00.15",
            "CPU: FuadCore i9-Retro @ 3.40 GHz",
            "Memory Test: 65536K OK",
            "",
            "Detecting Primary Master ... Fuad_SSD 256GB",
            "Detecting Primary Slave  ... None",
            "Keyboard ... Detected",
            "Mouse    ... Detected",
            "",
            "Verifying DMI Pool Data ........",
            "Boot from C:\\Fuad_Windows\\system.exe ...",
            "Starting Fuad_Windows..."
        ]
        self.current_line = 0
        self.displayed_text = ""
        self.print_next_line()

    def print_next_line(self):
        if self.current_line < len(self.lines):
            self.displayed_text += self.lines[self.current_line] + "\n"
            self.bios_text.config(text=self.displayed_text)
            self.current_line += 1
            self.root.after(180, self.print_next_line)
        else:
            self.root.after(400, self.finish_bios)

    def finish_bios(self):
        self.frame.destroy()
        self.on_bios_done()


class BootScreen:
    def __init__(self, root, on_finish):
        self.root = root
        self.on_finish = on_finish

        self.frame = tk.Frame(self.root, bg="white")
        self.frame.place(x=0, y=0, relwidth=1, relheight=1)

        # Логотип отображается ТОЛЬКО здесь — на экране загрузки
        try:
            raw_img = tk.PhotoImage(file="Fuad_Windows (1).png")
            self.logo_img = raw_img.subsample(2, 2)
            logo_lbl = tk.Label(self.frame, image=self.logo_img, bg="white")
            logo_lbl.pack(pady=(140, 20))
        except Exception as e:
            print("Ошибка логотипа:", e)

        self.bar_bg = tk.Frame(self.frame, bg="#E0E0E0", width=300, height=18, bd=1, relief=tk.SOLID)
        self.bar_bg.pack(pady=10)
        self.bar_bg.pack_propagate(False)

        self.bar_fill = tk.Frame(self.bar_bg, bg="#0078D7", width=0, height=16)
        self.bar_fill.pack(side=tk.LEFT)

        self.progress = 0
        self.animate_loading()

    def animate_loading(self):
        if self.progress < 300:
            self.progress += 15
            self.bar_fill.config(width=self.progress)
            self.root.after(70, self.animate_loading)
        else:
            self.frame.destroy()
            self.on_finish()


class MyWindowsOS:
    def __init__(self, root):
        self.root = root

        # 1. ЧИСТЫЙ РАБОЧИЙ СТОЛ
        self.desktop = tk.Frame(self.root, bg="#0078D7")
        self.desktop.pack(fill=tk.BOTH, expand=True)

        # 2. ПАНЕЛЬ ЗАДАЧ ВНИЗУ
        self.taskbar = tk.Frame(self.root, bg="#1F1F1F", height=40)
        self.taskbar.pack(side=tk.BOTTOM, fill=tk.X)

        # Обычная кнопка "Пуск" без логотипа
        self.start_btn = tk.Button(
            self.taskbar, text="⊞ Пуск", bg="#005A9E", fg="white",
            font=("Arial", 11, "bold"), bd=0, padx=15,
            command=self.toggle_start_menu
        )
        self.start_btn.pack(side=tk.LEFT, fill=tk.Y)

        # Часы
        self.clock_label = tk.Label(
            self.taskbar, text="", bg="#1F1F1F", fg="white",
            font=("Arial", 10), padx=15
        )
        self.clock_label.pack(side=tk.RIGHT, fill=tk.Y)
        self.update_clock()

        # 3. МЕНЮ "ПУСК"
        self.start_menu = tk.Frame(self.desktop, bg="#2D2D2D", width=250, height=350)
        self.start_menu_open = False
        self.setup_start_menu()

        # 4. ИКОНКИ НА РАБОЧЕМ СТОЛЕ
        self.create_desktop_icon("📝 Блокнот", 30, 30, self.open_notepad)
        self.create_desktop_icon("🚪 Выход из ОС", 30, 120, self.root.destroy)

    def update_clock(self):
        now = datetime.now().strftime("%H:%M:%S\n%d.%m.%Y")
        self.clock_label.config(text=now)
        self.root.after(1000, self.update_clock)

    def setup_start_menu(self):
        title = tk.Label(
            self.start_menu, text="Fuad_Windows v1.0", bg="#2D2D2D", fg="#00A8E8",
            font=("Arial", 12, "bold"), pady=10
        )
        title.pack(fill=tk.X)

        btn_note = tk.Button(
            self.start_menu, text="📝 Открыть Блокнот", bg="#3D3D3D", fg="white",
            bd=0, pady=10, anchor="w", padx=15, command=self.open_notepad
        )
        btn_note.pack(fill=tk.X, pady=2, padx=5)

        btn_about = tk.Button(
            self.start_menu, text="ℹ О системе", bg="#3D3D3D", fg="white",
            bd=0, pady=10, anchor="w", padx=15, command=self.open_about
        )
        btn_about.pack(fill=tk.X, pady=2, padx=5)

        btn_exit = tk.Button(
            self.start_menu, text="⏻ Выключить систему", bg="#A80000", fg="white",
            bd=0, pady=10, anchor="w", padx=15, command=self.root.destroy
        )
        btn_exit.pack(side=tk.BOTTOM, fill=tk.X, pady=10, padx=5)

    def toggle_start_menu(self):
        if self.start_menu_open:
            self.start_menu.place_forget()
            self.start_menu_open = False
        else:
            self.start_menu.place(x=0, rely=1.0, anchor="sw")
            self.start_menu.lift()
            self.start_menu_open = True

    def create_desktop_icon(self, text, x, y, command):
        btn = tk.Button(
            self.desktop, text=text, bg="#0078D7", fg="white",
            activebackground="#005A9E", activeforeground="white",
            font=("Arial", 10), bd=0, command=command
        )
        btn.place(x=x, y=y)

    def open_notepad(self):
        if self.start_menu_open:
            self.toggle_start_menu()

        win = tk.Frame(self.desktop, bg="white", bd=2, relief=tk.RAISED)
        win.place(x=200, y=100, width=450, height=300)

        title_bar = tk.Frame(win, bg="#2B2B2B", height=30)
        title_bar.pack(fill=tk.X)

        title_lbl = tk.Label(title_bar, text="Блокнот - Fuad_Windows", bg="#2B2B2B", fg="white", padx=10)
        title_lbl.pack(side=tk.LEFT)

        close_btn = tk.Button(
            title_bar, text="✕", bg="#E81123", fg="white", bd=0, padx=10,
            command=win.destroy
        )
        close_btn.pack(side=tk.RIGHT)

        text_area = tk.Text(win, font=("Consolas", 11), bd=0)
        text_area.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

    def open_about(self):
        if self.start_menu_open:
            self.toggle_start_menu()

        window = tk.Frame(self.desktop, bg="#1E1E1E", bd=2, relief=tk.RAISED)
        window.place(x=300, y=150, width=350, height=200)

        title_lbl = tk.Label(window, text="Fuad_Windows's System", fg="white", bg="#1E1E1E", font=("Arial", 12, "bold"))
        title_lbl.pack(pady=15)

        info_lbl = tk.Label(window, text="Version 1.0\nCreated by Fuad", fg="#CCCCCC", bg="#1E1E1E")
        info_lbl.pack(pady=5)

        btn_ok = tk.Button(window, text="OK", bg="#0078D7", fg="white", padx=20, command=window.destroy)
        btn_ok.pack(pady=15)


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Fuad_Windows")
    root.attributes('-fullscreen', True)

    OldBiosScreen(root, on_bios_done=lambda: BootScreen(root, on_finish=lambda: MyWindowsOS(root)))
    root.mainloop()
