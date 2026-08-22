import tkinter as tk

from config import (
    BG,
    SURFACE,
    TEXT,
    PRIMARY,
    HOVER,
    SUCCESS,
    ERROR,
    MUTED,
    DARKER,
    BORDER,
    WINDOW_WIDTH,
    WINDOW_HEIGHT
)

from typing_engine import TypingEngine


class ModernTypingApp:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "Pro Typing Speed Calculator"
        )

        self.root.geometry(
            f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}"
        )

        self.root.resizable(
            False,
            False
        )

        self.root.configure(
            bg=BG
        )

        self.center_window()

        self.engine = TypingEngine()

        self.test_running = False
        self.timer_job = None

        self.difficulty = tk.StringVar(
            value="Easy"
        )

        self.user_input = tk.StringVar()

        self.create_header()
        self.create_control_panel()
        self.create_target_card()
        self.create_input_area()
        self.create_results_dashboard()
        self.create_status_bar()

        self.user_input.trace_add(
            "write",
            self.update_character_counter
        )

        self.root.bind(
            "<Return>",
            self.handle_submit
        )

    def center_window(self):

        self.root.update_idletasks()

        screen_width = (
            self.root.winfo_screenwidth()
        )

        screen_height = (
            self.root.winfo_screenheight()
        )

        x = (
            screen_width
            - WINDOW_WIDTH
        ) // 2

        y = (
            screen_height
            - WINDOW_HEIGHT
        ) // 2

        self.root.geometry(
            f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}+{x}+{y}"
        )

    def create_header(self):

        header = tk.Frame(
            self.root,
            bg=BG
        )

        header.pack(
            fill="x",
            padx=35,
            pady=(22, 8)
        )

        top_line = tk.Frame(
            header,
            bg=PRIMARY,
            height=3
        )

        top_line.pack(
            fill="x",
            pady=(0, 14)
        )

        title_row = tk.Frame(
            header,
            bg=BG
        )

        title_row.pack(
            fill="x"
        )

        title = tk.Label(
            title_row,
            text="PRO TYPING",
            font=("Helvetica", 28, "bold"),
            fg=TEXT,
            bg=BG
        )

        title.pack(
            side="left"
        )

        accent = tk.Label(
            title_row,
            text=" SPEED",
            font=("Helvetica", 28, "bold"),
            fg=PRIMARY,
            bg=BG
        )

        accent.pack(
            side="left"
        )

        self.header_status = tk.Label(
            title_row,
            text="● READY",
            font=("Helvetica", 9, "bold"),
            fg=SUCCESS,
            bg=BG
        )

        self.header_status.pack(
            side="right",
            pady=(10, 0)
        )

        subtitle = tk.Label(
            header,
            text="TEST YOUR SPEED • IMPROVE YOUR ACCURACY • MASTER THE KEYBOARD",
            font=("Helvetica", 8, "bold"),
            fg=MUTED,
            bg=BG
        )

        subtitle.pack(
            anchor="w",
            pady=(3, 0)
        )

    def create_control_panel(self):

        panel = tk.Frame(
            self.root,
            bg=SURFACE,
            highlightbackground=BORDER,
            highlightthickness=1
        )

        panel.pack(
            fill="x",
            padx=35,
            pady=(8, 12)
        )

        left = tk.Frame(
            panel,
            bg=SURFACE
        )

        left.pack(
            side="left",
            padx=18,
            pady=12
        )

        label = tk.Label(
            left,
            text="DIFFICULTY",
            font=("Helvetica", 8, "bold"),
            fg=MUTED,
            bg=SURFACE
        )

        label.pack(
            anchor="w",
            pady=(0, 5)
        )

        radio_frame = tk.Frame(
            left,
            bg=SURFACE
        )

        radio_frame.pack(
            anchor="w"
        )

        for level in [
            "Easy",
            "Medium",
            "Hard",
            "Expert"
        ]:

            radio = tk.Radiobutton(
                radio_frame,
                text=level,
                variable=self.difficulty,
                value=level,
                command=self.change_difficulty,
                font=("Helvetica", 9, "bold"),
                fg=TEXT,
                bg=SURFACE,
                activebackground=SURFACE,
                activeforeground=PRIMARY,
                selectcolor=DARKER,
                cursor="hand2",
                padx=5
            )

            radio.pack(
                side="left",
                padx=(0, 5)
            )

        self.start_button = tk.Button(
            panel,
            text="▶  START TEST",
            command=self.start_test,
            font=("Helvetica", 10, "bold"),
            fg=DARKER,
            bg=PRIMARY,
            activeforeground=DARKER,
            activebackground=HOVER,
            relief="flat",
            bd=0,
            cursor="hand2",
            padx=24,
            pady=11
        )

        self.start_button.pack(
            side="right",
            padx=18
        )

        self.add_hover_effect(
            self.start_button,
            PRIMARY,
            HOVER
        )

    def create_target_card(self):

        wrapper = tk.Frame(
            self.root,
            bg=BG
        )

        wrapper.pack(
            fill="x",
            padx=35,
            pady=(0, 12)
        )

        header = tk.Frame(
            wrapper,
            bg=BG
        )

        header.pack(
            fill="x",
            pady=(0, 6)
        )

        label = tk.Label(
            header,
            text="TYPING CHALLENGE",
            font=("Helvetica", 9, "bold"),
            fg=PRIMARY,
            bg=BG
        )

        label.pack(
            side="left"
        )

        self.word_count_label = tk.Label(
            header,
            text="15 WORDS",
            font=("Helvetica", 8, "bold"),
            fg=MUTED,
            bg=BG
        )

        self.word_count_label.pack(
            side="right"
        )

        card = tk.Frame(
            wrapper,
            bg=SURFACE,
            highlightbackground=PRIMARY,
            highlightthickness=1
        )

        card.pack(
            fill="x"
        )

        inner = tk.Frame(
            card,
            bg=SURFACE
        )

        inner.pack(
            fill="x",
            padx=20,
            pady=18
        )

        self.target_label = tk.Label(
            inner,
            text="Press START TEST to generate your challenge.",
            font=("Courier New", 15, "bold"),
            fg=TEXT,
            bg=SURFACE,
            wraplength=750,
            justify="left"
        )

        self.target_label.pack(
            fill="x"
        )

    def create_input_area(self):

        title_row = tk.Frame(
            self.root,
            bg=BG
        )

        title_row.pack(
            fill="x",
            padx=35,
            pady=(0, 6)
        )

        label = tk.Label(
            title_row,
            text="YOUR INPUT",
            font=("Helvetica", 9, "bold"),
            fg=PRIMARY,
            bg=BG
        )

        label.pack(
            side="left"
        )

        self.character_counter = tk.Label(
            title_row,
            text="0 characters",
            font=("Helvetica", 8, "bold"),
            fg=MUTED,
            bg=BG
        )

        self.character_counter.pack(
            side="right"
        )

        container = tk.Frame(
            self.root,
            bg=BG
        )

        container.pack(
            fill="x",
            padx=35,
            pady=(0, 12)
        )

        input_frame = tk.Frame(
            container,
            bg=DARKER,
            highlightbackground=BORDER,
            highlightthickness=1
        )

        input_frame.pack(
            side="left",
            fill="x",
            expand=True
        )

        self.entry = tk.Entry(
            input_frame,
            textvariable=self.user_input,
            font=("Courier New", 14),
            fg=TEXT,
            bg=DARKER,
            insertbackground=PRIMARY,
            disabledforeground=MUTED,
            relief="flat",
            bd=0
        )

        self.entry.pack(
            fill="x",
            padx=15,
            pady=12
        )

        self.entry.config(
            state="disabled"
        )

        self.submit_button = tk.Button(
            container,
            text="SUBMIT  ↵",
            command=self.finish_test,
            font=("Helvetica", 10, "bold"),
            fg=DARKER,
            bg=SURFACE,
            activebackground=HOVER,
            activeforeground=DARKER,
            relief="flat",
            bd=0,
            cursor="hand2",
            padx=20,
            pady=12,
            state="disabled"
        )

        self.submit_button.pack(
            side="right",
            padx=(10, 0)
        )

        self.progress_background = tk.Frame(
            self.root,
            bg=SURFACE,
            height=4
        )

        self.progress_background.pack(
            fill="x",
            padx=35,
            pady=(0, 12)
        )

        self.progress_background.pack_propagate(
            False
        )

        self.progress_bar = tk.Frame(
            self.progress_background,
            bg=PRIMARY,
            height=4,
            width=0
        )

        self.progress_bar.place(
            x=0,
            y=0,
            relheight=1
        )

    def create_results_dashboard(self):

        title = tk.Label(
            self.root,
            text="PERFORMANCE",
            font=("Helvetica", 9, "bold"),
            fg=PRIMARY,
            bg=BG
        )

        title.pack(
            anchor="w",
            padx=35,
            pady=(0, 6)
        )

        dashboard = tk.Frame(
            self.root,
            bg=BG
        )

        dashboard.pack(
            fill="x",
            padx=35,
            pady=(0, 10)
        )

        self.wpm_card = self.create_result_card(
            dashboard,
            "WPM",
            "00",
            "WORDS PER MINUTE"
        )

        self.accuracy_card = self.create_result_card(
            dashboard,
            "ACCURACY",
            "00%",
            "MATCH PRECISION"
        )

        self.time_card = self.create_result_card(
            dashboard,
            "TIME",
            "0.0s",
            "COMPLETION TIME"
        )

        self.wpm_card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 6)
        )

        self.accuracy_card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=6
        )

        self.time_card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(6, 0)
        )

    def create_result_card(
        self,
        parent,
        title,
        value,
        description
    ):

        card = tk.Frame(
            parent,
            bg=SURFACE,
            highlightbackground=BORDER,
            highlightthickness=1,
            height=90
        )

        card.pack_propagate(False)

        top = tk.Frame(
            card,
            bg=SURFACE
        )

        top.pack(
            fill="x",
            padx=14,
            pady=(10, 0)
        )

        title_label = tk.Label(
            top,
            text=title,
            font=("Helvetica", 8, "bold"),
            fg=MUTED,
            bg=SURFACE
        )

        title_label.pack(
            side="left"
        )

        value_label = tk.Label(
            card,
            text=value,
            font=("Helvetica", 22, "bold"),
            fg=PRIMARY,
            bg=SURFACE
        )

        value_label.pack(
            pady=(0, 0)
        )

        description_label = tk.Label(
            card,
            text=description,
            font=("Helvetica", 7),
            fg=MUTED,
            bg=SURFACE
        )

        description_label.pack()

        card.value_label = value_label

        return card

    def create_status_bar(self):

        status = tk.Frame(
            self.root,
            bg=BG
        )

        status.pack(
            fill="x",
            padx=35,
            pady=(0, 5)
        )

        self.status_label = tk.Label(
            status,
            text="● READY  •  Select a difficulty and start typing",
            font=("Helvetica", 8, "bold"),
            fg=MUTED,
            bg=BG
        )

        self.status_label.pack(
            side="left"
        )

        timer_container = tk.Frame(
            status,
            bg=SURFACE
        )

        timer_container.pack(
            side="right"
        )

        timer_text = tk.Label(
            timer_container,
            text="TIME ",
            font=("Helvetica", 7, "bold"),
            fg=MUTED,
            bg=SURFACE
        )

        timer_text.pack(
            side="left",
            padx=(8, 0),
            pady=4
        )

        self.timer_label = tk.Label(
            timer_container,
            text="00:00.0",
            font=("Courier New", 9, "bold"),
            fg=PRIMARY,
            bg=SURFACE
        )

        self.timer_label.pack(
            side="left",
            padx=(2, 8),
            pady=4
        )

    def add_hover_effect(
        self,
        widget,
        normal_color,
        hover_color
    ):

        widget.bind(
            "<Enter>",
            lambda event: widget.config(
                bg=hover_color
            )
        )

        widget.bind(
            "<Leave>",
            lambda event: widget.config(
                bg=normal_color
            )
        )

    def update_character_counter(
        self,
        *args
    ):

        count = len(
            self.user_input.get()
        )

        self.character_counter.config(
            text=f"{count} characters"
        )

        if self.test_running:

            target_length = len(
                self.target_text
            )

            if target_length > 0:

                progress = min(
                    count / target_length,
                    1
                )

                self.progress_bar.place(
                    relwidth=progress,
                    relheight=1
                )

    def change_difficulty(self):

        if self.test_running:
            return

        level = self.difficulty.get()

        self.engine.set_difficulty(
            level
        )

        self.status_label.config(
            text=(
                f"● READY  •  "
                f"{level.upper()} MODE"
            ),
            fg=MUTED
        )

    def start_test(self):

        if self.timer_job:

            self.root.after_cancel(
                self.timer_job
            )

            self.timer_job = None

        level = self.difficulty.get()

        self.engine.set_difficulty(
            level
        )

        self.target_text = (
            self.engine.start_test()
        )

        self.test_running = True

        self.user_input.set("")

        self.target_label.config(
            text=self.target_text,
            fg=TEXT
        )

        self.entry.config(
            state="normal"
        )

        self.submit_button.config(
            state="normal",
            bg=PRIMARY,
            fg=DARKER
        )

        self.start_button.config(
            text="↻  RESTART",
            bg=ERROR,
            fg=DARKER,
            activebackground=ERROR
        )

        self.add_hover_effect(
            self.start_button,
            ERROR,
            "#E77F9A"
        )

        self.set_result(
            self.wpm_card,
            "00",
            PRIMARY
        )

        self.set_result(
            self.accuracy_card,
            "00%",
            PRIMARY
        )

        self.set_result(
            self.time_card,
            "0.0s",
            PRIMARY
        )

        self.progress_bar.place(
            relwidth=0,
            relheight=1
        )

        self.timer_label.config(
            text="00:00.0"
        )

        self.status_label.config(
            text=(
                f"● TEST RUNNING  •  "
                f"{level.upper()} MODE"
            ),
            fg=SUCCESS
        )

        self.header_status.config(
            text="● RUNNING",
            fg=SUCCESS
        )

        self.entry.focus_set()

        self.update_timer()

    def update_timer(self):

        if not self.test_running:
            return

        elapsed = (
            self.engine.get_elapsed_time()
        )

        self.timer_label.config(
            text=f"{elapsed:05.1f}s"
        )

        self.timer_job = self.root.after(
            100,
            self.update_timer
        )

    def handle_submit(
        self,
        event=None
    ):

        if self.test_running:
            self.finish_test()

    def finish_test(self):

        if not self.test_running:
            return

        typed_text = self.user_input.get()

        result = (
            self.engine.finish_test(
                typed_text
            )
        )

        self.test_running = False

        if self.timer_job:

            self.root.after_cancel(
                self.timer_job
            )

            self.timer_job = None

        wpm = result["wpm"]
        accuracy = result["accuracy"]
        elapsed = result["time"]

        wpm_color = (
            SUCCESS
            if wpm > 40
            else PRIMARY
        )

        accuracy_color = (
            SUCCESS
            if accuracy > 90
            else ERROR
        )

        self.set_result(
            self.wpm_card,
            f"{wpm:.1f}",
            wpm_color
        )

        self.set_result(
            self.accuracy_card,
            f"{accuracy:.1f}%",
            accuracy_color
        )

        self.set_result(
            self.time_card,
            f"{elapsed:.1f}s",
            PRIMARY
        )

        self.progress_bar.place(
            relwidth=1,
            relheight=1
        )

        self.entry.config(
            state="disabled"
        )

        self.submit_button.config(
            state="disabled",
            bg=SURFACE
        )

        self.status_label.config(
            text=(
                "● TEST COMPLETE  •  "
                "Press RESTART for another test"
            ),
            fg=SUCCESS
        )

        self.header_status.config(
            text="● COMPLETE",
            fg=SUCCESS
        )

        self.root.focus_set()

    def set_result(
        self,
        card,
        value,
        color
    ):

        card.value_label.config(
            text=value,
            fg=color
        )