import tkinter as tk
from tkinter import ttk, messagebox
from typing import List
from database import load_questions
from models import Student, Question, TestResult
from gui.result_window import ResultWindow


class DarkTheme:
    BG = "#1a1a1a"
    FG = "#ffffff"
    ACCENT = "#0d6efd"
    SUCCESS = "#198754"
    DANGER = "#dc3545"
    CARD_BG = "#2d2d2d"


class TestWindow:
    def __init__(self, root, student: Student, on_close_callback):
        self.root = root
        self.student = student
        self.on_close_callback = on_close_callback

        self.root.title(f"Тест: {student.name}")
        self.root.geometry("900x600")
        self.root.configure(bg=DarkTheme.BG)

        # Загружаем вопросы
        self.questions: List[Question] = load_questions()

        if not self.questions or len(self.questions) == 0:
            messagebox.showerror(
                "Ошибка",
                "Не удалось загрузить вопросы теста."
            )
            self.on_close()
            return

        self.current_question_index = 0
        self.correct_answers = 0
        self.selected_answer = tk.IntVar(value=-1)

        self.setup_ui()
        self.load_question()

        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    def setup_ui(self):
        # Верхняя панель с информацией
        header_frame = tk.Frame(self.root, bg=DarkTheme.CARD_BG, height=80)
        header_frame.pack(fill=tk.X, padx=20, pady=(20, 10))
        header_frame.pack_propagate(False)

        # Информация об ученике
        info_frame = tk.Frame(header_frame, bg=DarkTheme.CARD_BG)
        info_frame.pack(side=tk.LEFT, padx=20, pady=10)

        student_icon = tk.Label(
            info_frame,
            text="👨‍🎓",
            font=("Segoe UI", 24),
            bg=DarkTheme.CARD_BG,
            fg=DarkTheme.FG
        )
        student_icon.pack(side=tk.LEFT, padx=(0, 10))

        student_info = tk.Label(
            info_frame,
            text=f"{self.student.name}\n{self.student.grade} • {self.student.school}",
            font=("Segoe UI", 12),
            bg=DarkTheme.CARD_BG,
            fg=DarkTheme.FG,
            justify=tk.LEFT
        )
        student_info.pack(side=tk.LEFT)

        # Прогресс
        progress_frame = tk.Frame(header_frame, bg=DarkTheme.CARD_BG)
        progress_frame.pack(side=tk.RIGHT, padx=20, pady=10)

        self.progress_label = tk.Label(
            progress_frame,
            text="Вопрос 1/20",
            font=("Segoe UI", 14, "bold"),
            bg=DarkTheme.CARD_BG,
            fg=DarkTheme.ACCENT
        )
        self.progress_label.pack()

        self.progress_bar = ttk.Progressbar(
            progress_frame,
            length=200,
            mode='determinate',
            style="Accent.Horizontal.TProgressbar"
        )
        self.progress_bar.pack(pady=(5, 0))

        # Карточка с вопросом
        question_card = tk.Frame(self.root, bg=DarkTheme.CARD_BG, relief=tk.FLAT)
        question_card.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        # Текст вопроса
        question_frame = tk.Frame(question_card, bg=DarkTheme.CARD_BG)
        question_frame.pack(fill=tk.X, padx=20, pady=20)

        question_number = tk.Label(
            question_frame,
            text="Вопрос:",
            font=("Segoe UI", 10),
            bg=DarkTheme.CARD_BG,
            fg="#888888"
        )
        question_number.pack(anchor=tk.W)

        self.question_label = tk.Label(
            question_frame,
            text="",
            font=("Segoe UI", 14, "bold"),
            bg=DarkTheme.CARD_BG,
            fg=DarkTheme.FG,
            wraplength=800,
            justify=tk.LEFT
        )
        self.question_label.pack(anchor=tk.W, pady=(5, 0))

        # Разделитель
        separator = tk.Frame(question_card, bg="#404040", height=1)
        separator.pack(fill=tk.X, padx=20)

        # Варианты ответов
        options_frame = tk.Frame(question_card, bg=DarkTheme.CARD_BG)
        options_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        self.option_radios = []
        for i in range(4):
            option_frame = tk.Frame(options_frame, bg=DarkTheme.CARD_BG)
            option_frame.pack(fill=tk.X, pady=5)

            radio = tk.Radiobutton(
                option_frame,
                text="",
                variable=self.selected_answer,
                value=i,
                wraplength=750,
                justify=tk.LEFT,
                anchor=tk.W,
                font=("Segoe UI", 12),
                bg=DarkTheme.CARD_BG,
                fg=DarkTheme.FG,
                selectcolor=DarkTheme.CARD_BG,
                activebackground=DarkTheme.CARD_BG,
                activeforeground=DarkTheme.FG,
                padx=10,
                pady=5
            )
            radio.pack(fill=tk.X)
            self.option_radios.append(radio)

        # Нижняя панель с кнопками
        bottom_frame = tk.Frame(self.root, bg=DarkTheme.BG)
        bottom_frame.pack(fill=tk.X, padx=20, pady=20)

        self.cancel_btn = tk.Button(
            bottom_frame,
            text="✕ Прервать тест",
            command=self.on_close,
            font=("Segoe UI", 11),
            bg="#404040",
            fg=DarkTheme.FG,
            relief=tk.FLAT,
            padx=20,
            pady=10,
            cursor="hand2"
        )
        self.cancel_btn.pack(side=tk.LEFT)

        self.next_btn = tk.Button(
            bottom_frame,
            text="Далее →",
            command=self.on_next_question,
            font=("Segoe UI", 11, "bold"),
            bg=DarkTheme.ACCENT,
            fg=DarkTheme.FG,
            relief=tk.FLAT,
            padx=30,
            pady=10,
            cursor="hand2"
        )
        self.next_btn.pack(side=tk.RIGHT)

        # Эффекты при наведении
        self.next_btn.bind("<Enter>", lambda e: self.next_btn.configure(bg="#0b5ed7"))
        self.next_btn.bind("<Leave>", lambda e: self.next_btn.configure(bg=DarkTheme.ACCENT))

        self.cancel_btn.bind("<Enter>", lambda e: self.cancel_btn.configure(bg="#4a4a4a"))
        self.cancel_btn.bind("<Leave>", lambda e: self.cancel_btn.configure(bg="#404040"))

    def load_question(self):
        """Загружает текущий вопрос"""
        try:
            question = self.questions[self.current_question_index]

            self.question_label.config(text=question.text)

            for i, option in enumerate(question.options):
                self.option_radios[i].config(text=f"{chr(65 + i)}. {option}")

            self.selected_answer.set(-1)

            # Обновляем прогресс
            total = len(self.questions)
            current = self.current_question_index + 1
            self.progress_label.config(text=f"Вопрос {current} из {total}")

            progress_value = (current / total) * 100
            self.progress_bar['value'] = progress_value

            if self.current_question_index == total - 1:
                self.next_btn.config(text="✓ Завершить тест")
            else:
                self.next_btn.config(text="Далее →")

        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка загрузки вопроса: {e}")
            self.on_close()

    def on_next_question(self):
        """Переход к следующему вопросу"""
        if self.selected_answer.get() == -1:
            messagebox.showwarning(
                "Предупреждение",
                "Пожалуйста, выберите вариант ответа"
            )
            return

        current_question = self.questions[self.current_question_index]
        if self.selected_answer.get() == current_question.correct_option:
            self.correct_answers += 1

        if self.current_question_index < len(self.questions) - 1:
            self.current_question_index += 1
            self.load_question()
        else:
            self.show_result()

    def show_result(self):
        """Показывает результат теста"""
        total = len(self.questions)
        score_percentage = (self.correct_answers / total) * 100

        result = TestResult(
            student=self.student,
            total_questions=total,
            correct_answers=self.correct_answers,
            score_percentage=score_percentage
        )

        self.root.withdraw()
        result_window = tk.Toplevel(self.root)
        result_window.configure(bg=DarkTheme.BG)
        ResultWindow(result_window, result, self.on_result_closed)

    def on_result_closed(self):
        """Закрытие окна с результатом"""
        self.root.destroy()
        self.on_close_callback()

    def on_close(self):
        """Обработчик закрытия окна"""
        if messagebox.askyesno(
                "Подтверждение",
                "Вы уверены, что хотите прервать тест?"
        ):
            self.root.destroy()
            self.on_close_callback()