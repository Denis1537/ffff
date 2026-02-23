import tkinter as tk
from tkinter import ttk
from models import TestResult


class DarkTheme:
    BG = "#1a1a1a"
    FG = "#ffffff"
    ACCENT = "#0d6efd"
    SUCCESS = "#198754"
    WARNING = "#ffc107"
    DANGER = "#dc3545"
    CARD_BG = "#2d2d2d"


class ResultWindow:
    def __init__(self, root, result: TestResult, on_close_callback):
        self.root = root
        self.result = result
        self.on_close_callback = on_close_callback

        self.root.title("Результат теста")
        self.root.geometry("600x700")
        self.root.configure(bg=DarkTheme.BG)

        self.setup_ui()
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    def setup_ui(self):
        # Заголовок
        title_frame = tk.Frame(self.root, bg=DarkTheme.BG)
        title_frame.pack(pady=30)

        title_label = tk.Label(
            title_frame,
            text="📊 Результат сертификации",
            font=("Segoe UI", 24, "bold"),
            bg=DarkTheme.BG,
            fg=DarkTheme.FG
        )
        title_label.pack()

        # Карточка с информацией об ученике
        student_card = tk.Frame(self.root, bg=DarkTheme.CARD_BG, relief=tk.FLAT)
        student_card.pack(fill=tk.X, padx=30, pady=10)

        student_icon = tk.Label(
            student_card,
            text="👨‍🎓",
            font=("Segoe UI", 48),
            bg=DarkTheme.CARD_BG,
            fg=DarkTheme.FG
        )
        student_icon.pack(pady=15)

        student_name = tk.Label(
            student_card,
            text=self.result.student.name,
            font=("Segoe UI", 18, "bold"),
            bg=DarkTheme.CARD_BG,
            fg=DarkTheme.FG
        )
        student_name.pack()

        student_info = tk.Label(
            student_card,
            text=f"{self.result.student.grade} • {self.result.student.school}",
            font=("Segoe UI", 12),
            bg=DarkTheme.CARD_BG,
            fg="#888888"
        )
        student_info.pack(pady=(5, 15))

        # Карточка с результатами
        result_card = tk.Frame(self.root, bg=DarkTheme.CARD_BG, relief=tk.FLAT)
        result_card.pack(fill=tk.X, padx=30, pady=10)

        # Круг с процентом
        canvas_frame = tk.Frame(result_card, bg=DarkTheme.CARD_BG)
        canvas_frame.pack(pady=20)

        # Рисуем круг с процентом
        canvas = tk.Canvas(
            canvas_frame,
            width=150,
            height=150,
            bg=DarkTheme.CARD_BG,
            highlightthickness=0
        )
        canvas.pack()

        score = self.result.score_percentage

        # Определяем цвет круга
        if score >= 90:
            circle_color = DarkTheme.SUCCESS
            emoji = "🌟"
        elif score >= 75:
            circle_color = DarkTheme.SUCCESS
            emoji = "👍"
        elif score >= 60:
            circle_color = DarkTheme.WARNING
            emoji = "📚"
        else:
            circle_color = DarkTheme.DANGER
            emoji = "💪"

        # Рисуем круг
        canvas.create_oval(10, 10, 140, 140, outline=circle_color, width=8)

        # Текст внутри круга
        canvas.create_text(
            75, 75,
            text=f"{score:.0f}%",
            font=("Segoe UI", 24, "bold"),
            fill=DarkTheme.FG
        )

        # Эмодзи под кругом
        emoji_label = tk.Label(
            canvas_frame,
            text=emoji,
            font=("Segoe UI", 24),
            bg=DarkTheme.CARD_BG,
            fg=DarkTheme.FG
        )
        emoji_label.pack(pady=(5, 0))

        # Статистика
        stats_frame = tk.Frame(result_card, bg=DarkTheme.CARD_BG)
        stats_frame.pack(fill=tk.X, padx=30, pady=20)

        # Правильные ответы
        correct_frame = tk.Frame(stats_frame, bg=DarkTheme.CARD_BG)
        correct_frame.pack(fill=tk.X, pady=5)

        tk.Label(
            correct_frame,
            text="✅ Правильные ответы:",
            font=("Segoe UI", 12),
            bg=DarkTheme.CARD_BG,
            fg=DarkTheme.FG
        ).pack(side=tk.LEFT)

        tk.Label(
            correct_frame,
            text=f"{self.result.correct_answers} из {self.result.total_questions}",
            font=("Segoe UI", 12, "bold"),
            bg=DarkTheme.CARD_BG,
            fg=DarkTheme.SUCCESS
        ).pack(side=tk.RIGHT)

        # Разделитель
        separator = tk.Frame(stats_frame, bg="#404040", height=1)
        separator.pack(fill=tk.X, pady=10)

        # Оценка
        grade_frame = tk.Frame(stats_frame, bg=DarkTheme.CARD_BG)
        grade_frame.pack(fill=tk.X, pady=5)

        tk.Label(
            grade_frame,
            text="🎓 Оценка:",
            font=("Segoe UI", 12),
            bg=DarkTheme.CARD_BG,
            fg=DarkTheme.FG
        ).pack(side=tk.LEFT)

        grade = self.result.get_grade()
        grade_color = DarkTheme.SUCCESS if "5" in grade or "4" in grade else DarkTheme.WARNING if "3" in grade else DarkTheme.DANGER

        tk.Label(
            grade_frame,
            text=grade,
            font=("Segoe UI", 12, "bold"),
            bg=DarkTheme.CARD_BG,
            fg=grade_color
        ).pack(side=tk.RIGHT)

        # Разделитель
        separator2 = tk.Frame(stats_frame, bg="#404040", height=1)
        separator2.pack(fill=tk.X, pady=10)

        # Баллы
        points_frame = tk.Frame(stats_frame, bg=DarkTheme.CARD_BG)
        points_frame.pack(fill=tk.X, pady=5)

        tk.Label(
            points_frame,
            text="⭐ Баллы:",
            font=("Segoe UI", 12),
            bg=DarkTheme.CARD_BG,
            fg=DarkTheme.FG
        ).pack(side=tk.LEFT)

        tk.Label(
            points_frame,
            text=str(self.result.get_score()),
            font=("Segoe UI", 18, "bold"),
            bg=DarkTheme.CARD_BG,
            fg=DarkTheme.ACCENT
        ).pack(side=tk.RIGHT)

        # Мотивационное сообщение
        message_frame = tk.Frame(result_card, bg=DarkTheme.CARD_BG)
        message_frame.pack(fill=tk.X, padx=30, pady=20)

        if score >= 90:
            message = "Отличный результат! Так держать! 🌟"
        elif score >= 75:
            message = "Хорошая работа! Продолжай в том же духе! 👍"
        elif score >= 60:
            message = "Неплохо, но есть куда расти! 📚"
        else:
            message = "Не расстраивайся! Попробуй ещё раз! 💪"

        tk.Label(
            message_frame,
            text=message,
            font=("Segoe UI", 12, "italic"),
            bg=DarkTheme.CARD_BG,
            fg="#888888",
            wraplength=400,
            justify=tk.CENTER
        ).pack()

        # Кнопка закрытия
        button_frame = tk.Frame(self.root, bg=DarkTheme.BG)
        button_frame.pack(fill=tk.X, padx=30, pady=30)

        close_btn = tk.Button(
            button_frame,
            text="✓ Завершить",
            command=self.on_close,
            font=("Segoe UI", 12, "bold"),
            bg=DarkTheme.ACCENT,
            fg=DarkTheme.FG,
            relief=tk.FLAT,
            padx=40,
            pady=10,
            cursor="hand2"
        )
        close_btn.pack()

        close_btn.bind("<Enter>", lambda e: close_btn.configure(bg="#0b5ed7"))
        close_btn.bind("<Leave>", lambda e: close_btn.configure(bg=DarkTheme.ACCENT))

    def on_close(self):
        """Закрытие окна"""
        self.root.destroy()
        self.on_close_callback()