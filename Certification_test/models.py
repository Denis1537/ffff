from dataclasses import dataclass
from typing import List


@dataclass
class Student:
    id: int
    name: str
    grade: str  # Класс (например, "10А")
    school: str  # Школа

    def __str__(self):
        return f"{self.name} ({self.grade}, {self.school})"


@dataclass
class Question:
    id: int
    text: str
    options: List[str]
    correct_option: int
    explanation: str = ""


@dataclass
class TestResult:
    student: Student
    total_questions: int
    correct_answers: int
    score_percentage: float

    def get_score(self) -> int:
        return self.correct_answers

    def get_grade(self) -> str:
        """Возвращает оценку по 5-балльной шкале"""
        percentage = self.score_percentage
        if percentage >= 90:
            return "5 (Отлично)"
        elif percentage >= 75:
            return "4 (Хорошо)"
        elif percentage >= 60:
            return "3 (Удовлетворительно)"
        else:
            return "2 (Неудовлетворительно)"