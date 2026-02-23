import tkinter as tk
from tkinter import ttk, messagebox
from typing import List
from database import load_students
from models import Student
from gui.test_window import TestWindow


# Цветовая схема для темной темы
class DarkTheme:
    BG = "#1a1a1a"  # Темно-серый фон
    FG = "#ffffff"  # Белый текст
    SELECT_BG = "#2a2a2a"  # Фон при наведении
    BUTTON_BG = "#0d6efd"  # Синий для кнопок
    BUTTON_FG = "#ffffff"  # Белый текст на кнопках
    TREE_BG = "#2d2d2d"  # Фон таблицы
    TREE_FG = "#ffffff"  # Текст таблицы
    TREE_SELECT_BG = "#0d6efd"  # Выделенный элемент
    HEADER_BG = "#363636"  # Фон заголовков


class MainWindow:
    def __init__(self, root):
        self.root = root
        self.students: List[Student] = load_students()

        # Настройка темы
        self.setup_theme()
        self.setup_ui()
        self.load_students_list()

    def setup_theme(self):
        """Настройка темной темы для всего приложения"""
        self.root.configure(bg=DarkTheme.BG)

        # Настройка стилей для ttk
        style = ttk.Style()
        style.theme_use('clam')

        # Настройка цветов для различных элементов
        style.configure('Dark.TLabel',
                        background=DarkTheme.BG,
                        foreground=DarkTheme.FG,
                        font=('Segoe UI', 10))

        style.configure('Dark.TButton',
                        background=DarkTheme.BUTTON_BG,
                        foreground=DarkTheme.BUTTON_FG,
                        borderwidth=0,
                        focuscolor='none',
                        font=('Segoe UI', 10, 'bold'))

        style.map('Dark.TButton',
                  background=[('active', '#0b5ed7')])

        style.configure('Dark.TFrame',
                        background=DarkTheme.BG)

        style.configure('Dark.Treeview',
                        background=DarkTheme.TREE_BG,
                        foreground=DarkTheme.TREE_FG,
                        fieldbackground=DarkTheme.TREE_BG,
                        borderwidth=0,
                        font=('Segoe UI', 10))

        style.map('Dark.Treeview',
                  background=[('selected', DarkTheme.TREE_SELECT_BG)])

        style.configure('Dark.Treeview.Heading',
                        background=DarkTheme.HEADER_BG,
                        foreground=DarkTheme.FG,
                        relief='flat',
                        font=('Segoe UI', 10, 'bold'))

        style.map('Dark.Treeview.Heading',
                  background=[('active', '#404040')])

    def setup_ui(self):
        # Заголовок с иконкой (эмодзи вместо иконки)
        title_frame = ttk.Frame(self.root, style='Dark.TFrame')
        title_frame.pack(fill=tk.X, padx=30, pady=(30, 10))

        title_label = ttk.Label(
            title_frame,
            text="📚 Сертификация знаний учеников",
            font=("Segoe UI", 24, "bold"),
            style='Dark.TLabel'
        )
        title_label.pack()

        subtitle_label = ttk.Label(
            title_frame,
            text="Выберите ученика для прохождения теста",
            font=("Segoe UI", 12),
            style='Dark.TLabel'
        )
        subtitle_label.pack(pady=(5, 0))

        # Фрейм для поиска
        search_frame = ttk.Frame(self.root, style='Dark.TFrame')
        search_frame.pack(fill=tk.X, padx=30, pady=20)

        search_label = ttk.Label(
            search_frame,
            text="🔍 Поиск:",
            font=("Segoe UI", 10),
            style='Dark.TLabel'
        )
        search_label.pack(side=tk.LEFT, padx=(0, 10))

        self.search_var = tk.StringVar()
        self.search_var.trace('w', self.filter_students)

        search_entry = ttk.Entry(
            search_frame,
            textvariable=self.search_var,
            font=("Segoe UI", 10),
            width=40
        )
        search_entry.pack(side=tk.LEFT)

        # Фрейм для списка
        list_frame = ttk.Frame(self.root, style='Dark.TFrame')
        list_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=10)

        # Создаем Treeview для отображения списка учеников
        columns = ("id", "name", "grade", "school")
        self.tree = ttk.Treeview(
            list_frame,
            columns=columns,
            show="headings",
            height=15,
            style='Dark.Treeview'
        )

        # Определяем заголовки
        self.tree.heading("id", text="№")
        self.tree.heading("name", text="ФИО ученика")
        self.tree.heading("grade", text="Класс")
        self.tree.heading("school", text="Школа")

        # Настраиваем ширину колонок
        self.tree.column("id", width=50, anchor=tk.CENTER)
        self.tree.column("name", width=300)
        self.tree.column("grade", width=100, anchor=tk.CENTER)
        self.tree.column("school", width=200)

        # Добавляем скроллбар
        scrollbar = ttk.Scrollbar(
            list_frame,
            orient=tk.VERTICAL,
            command=self.tree.yview
        )
        self.tree.configure(yscrollcommand=scrollbar.set)

        # Размещаем элементы
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Фрейм для кнопок
        button_frame = ttk.Frame(self.root, style='Dark.TFrame')
        button_frame.pack(fill=tk.X, padx=30, pady=30)

        # Кнопка начала теста
        self.select_btn = ttk.Button(
            button_frame,
            text="🚀 Начать тест",
            command=self.on_select_student,
            style='Dark.TButton',
            width=25
        )
        self.select_btn.pack(side=tk.LEFT, padx=(0, 10))

        # Кнопка обновления списка
        self.refresh_btn = ttk.Button(
            button_frame,
            text="🔄 Обновить",
            command=self.load_students_list,
            style='Dark.TButton',
            width=15
        )
        self.refresh_btn.pack(side=tk.LEFT)

        # Информация о количестве
        self.info_label = ttk.Label(
            self.root,
            text="",
            font=("Segoe UI", 10, "italic"),
            style='Dark.TLabel'
        )
        self.info_label.pack(pady=(0, 20))

        # Статус бар
        status_frame = ttk.Frame(self.root, style='Dark.TFrame')
        status_frame.pack(fill=tk.X, side=tk.BOTTOM)

        status_label = ttk.Label(
            status_frame,
            text="✅ Готов к работе",
            font=("Segoe UI", 9),
            style='Dark.TLabel'
        )
        status_label.pack(side=tk.LEFT, padx=10, pady=5)

    def load_students_list(self, filter_text=""):
        """Загружает список учеников в Treeview"""
        # Очищаем текущий список
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Фильтруем и добавляем учеников
        filtered_students = self.students
        if filter_text:
            filter_text = filter_text.lower()
            filtered_students = [
                s for s in self.students
                if filter_text in s.name.lower()
                   or filter_text in s.grade.lower()
                   or filter_text in s.school.lower()
            ]

        for student in filtered_students:
            self.tree.insert(
                "",
                tk.END,
                values=(student.id, student.name, student.grade, student.school)
            )

        self.info_label.config(
            text=f"📊 Всего учеников: {len(filtered_students)} из {len(self.students)}"
        )

    def filter_students(self, *args):
        """Фильтрует список учеников при вводе в поле поиска"""
        self.load_students_list(self.search_var.get())

    def on_select_student(self):
        """Обработчик выбора ученика"""
        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning(
                "Предупреждение",
                "Пожалуйста, выберите ученика из списка"
            )
            return

        # Получаем ID выбранного ученика
        item = self.tree.item(selected[0])
        student_id = item['values'][0]

        # Находим объект Student по ID
        selected_student = next(
            (s for s in self.students if s.id == student_id),
            None
        )

        if selected_student:
            # Открываем окно теста
            self.root.withdraw()
            test_window = tk.Toplevel(self.root)
            test_window.configure(bg=DarkTheme.BG)
            TestWindow(test_window, selected_student, self.on_test_completed)

    def on_test_completed(self):
        """Вызывается после завершения теста"""
        self.root.deiconify()