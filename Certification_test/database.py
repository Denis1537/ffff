import json
import os
import sys
from typing import List
from models import Student, Question


def get_data_dir():
    """Возвращает правильный путь к папке data"""
    if getattr(sys, 'frozen', False):
        application_path = os.path.dirname(sys.executable)
    else:
        application_path = os.path.dirname(os.path.abspath(__file__))

    data_dir = os.path.join(application_path, "data")
    return data_dir


DATA_DIR = get_data_dir()


def load_students() -> List[Student]:
    """Загружает список учеников из JSON файла"""
    file_path = os.path.join(DATA_DIR, "students.json")
    print(f"Загрузка учеников из: {file_path}")

    try:
        if not os.path.exists(file_path):
            print("Файл students.json не найден, создаем тестовые данные")
            return create_sample_students()

        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        students = []
        for item in data:
            student = Student(
                id=item['id'],
                name=item['name'],
                grade=item['grade'],
                school=item['school']
            )
            students.append(student)

        print(f"Загружено {len(students)} учеников")
        return students

    except Exception as e:
        print(f"Ошибка при загрузке учеников: {e}")
        return create_sample_students()


def create_sample_students() -> List[Student]:
    """Создает тестовые данные об учениках"""
    print("Создание тестовых данных об учениках")

    schools = ["Школа №1", "Гимназия №3", "Лицей №5", "Школа №7", "Гимназия №12"]
    grades = ["9А", "9Б", "10А", "10Б", "11А", "11Б"]

    students = []
    names = [
        "Иванов Иван", "Петрова Анна", "Сидоров Петр", "Козлова Мария",
        "Смирнов Алексей", "Кузнецова Елена", "Васильев Дмитрий", "Попова Ольга",
        "Новиков Андрей", "Морозова Татьяна", "Волков Сергей", "Соколова Наталья",
        "Лебедев Михаил", "Ковалева Екатерина", "Семенов Артем", "Зайцева Юлия",
        "Павлов Денис", "Фролова Анастасия", "Григорьев Максим", "Белова Кристина"
    ]

    for i, name in enumerate(names[:20], 1):
        student = Student(
            id=i,
            name=name,
            grade=grades[i % len(grades)],
            school=schools[i % len(schools)]
        )
        students.append(student)

    save_students(students)
    return students


def save_students(students: List[Student]):
    """Сохраняет список учеников в JSON файл"""
    try:
        os.makedirs(DATA_DIR, exist_ok=True)
        file_path = os.path.join(DATA_DIR, "students.json")

        data = []
        for student in students:
            data.append({
                'id': student.id,
                'name': student.name,
                'grade': student.grade,
                'school': student.school
            })

        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        print(f"Ученики сохранены в {file_path}")

    except Exception as e:
        print(f"Ошибка при сохранении учеников: {e}")


def load_questions() -> List[Question]:
    """Загружает вопросы теста из JSON файла"""
    file_path = os.path.join(DATA_DIR, "questions.json")
    print(f"Загрузка вопросов из: {file_path}")

    try:
        os.makedirs(DATA_DIR, exist_ok=True)

        if not os.path.exists(file_path):
            print("Файл questions.json не найден, создаем тестовые вопросы")
            return create_sample_questions()

        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        if not content.strip():
            print("Файл questions.json пуст, создаем тестовые вопросы")
            return create_sample_questions()

        data = json.loads(content)

        if not data:
            print("Файл questions.json не содержит данных, создаем тестовые вопросы")
            return create_sample_questions()

        questions = []
        for item in data:
            question = Question(
                id=item['id'],
                text=item['text'],
                options=item['options'],
                correct_option=item['correct_option'],
                explanation=item.get('explanation', '')
            )
            questions.append(question)

        print(f"Загружено {len(questions)} вопросов")
        return questions

    except Exception as e:
        print(f"Ошибка при загрузке вопросов: {e}")
        return create_sample_questions()


def create_sample_questions() -> List[Question]:
    """Создает тестовые вопросы по сертификации информационных систем (20 вопросов)"""
    print("Создание тестовых вопросов")

    questions = [
        Question(
            id=1,
            text="Что такое сертификация информационных систем?",
            options=[
                "Процесс установки программного обеспечения",
                "Процесс подтверждения соответствия системы установленным требованиям",
                "Процесс создания резервных копий",
                "Процесс обучения пользователей"
            ],
            correct_option=1,
            explanation="Сертификация - это процедура подтверждения соответствия"
        ),
        Question(
            id=2,
            text="Какой стандарт относится к управлению информационной безопасностью?",
            options=[
                "ISO 9001",
                "ISO 27001",
                "ISO 14001",
                "ISO 50001"
            ],
            correct_option=1,
            explanation="ISO 27001 - международный стандарт по информационной безопасности"
        ),
        Question(
            id=3,
            text="Что включает в себя процесс сертификации?",
            options=[
                "Только тестирование ПО",
                "Только документацию",
                "Анализ документации, аудит, тестирование и выдачу сертификата",
                "Только обучение персонала"
            ],
            correct_option=2,
            explanation="Сертификация включает комплексную проверку"
        ),
        Question(
            id=4,
            text="Как часто обычно проводится ресертификация?",
            options=[
                "Каждый месяц",
                "Каждые 6 месяцев",
                "Каждый год",
                "Каждые 3 года"
            ],
            correct_option=3,
            explanation="Обычно сертификат действителен 3 года"
        ),
        Question(
            id=5,
            text="Что такое орган по сертификации?",
            options=[
                "Компания-разработчик ПО",
                "Государственный орган, выдающий лицензии",
                "Независимая организация, проводящая сертификацию",
                "Отдел ИТ в компании"
            ],
            correct_option=2,
            explanation="Орган по сертификации - аккредитованная организация"
        ),
        Question(
            id=6,
            text="Какие этапы включает сертификация ИС?",
            options=[
                "Только подачу заявки",
                "Подача заявки, анализ документов, проверка, решение",
                "Только проверку на месте",
                "Только выдачу сертификата"
            ],
            correct_option=1,
            explanation="Сертификация проходит в несколько этапов"
        ),
        Question(
            id=7,
            text="Что такое соответствие ИС?",
            options=[
                "Наличие лицензионного ПО",
                "Соответствие требованиям стандартов и нормативных документов",
                "Наличие антивируса",
                "Высокая скорость работы"
            ],
            correct_option=1,
            explanation="Соответствие означает выполнение всех требований"
        ),
        Question(
            id=8,
            text="Какой документ подтверждает сертификацию?",
            options=[
                "Лицензия",
                "Сертификат соответствия",
                "Диплом",
                "Аттестат"
            ],
            correct_option=1,
            explanation="Сертификат соответствия - основной документ"
        ),
        Question(
            id=9,
            text="Кто проводит сертификацию?",
            options=[
                "Любая ИТ-компания",
                "Аккредитованный орган по сертификации",
                "Сам заявитель",
                "Покупатель"
            ],
            correct_option=1,
            explanation="Только аккредитованные органы имеют право проводить сертификацию"
        ),
        Question(
            id=10,
            text="Что такое добровольная сертификация?",
            options=[
                "Обязательная для всех",
                "Проводится по инициативе заявителя",
                "Запрещена законом",
                "Только для государственных организаций"
            ],
            correct_option=1,
            explanation="Добровольная сертификация проводится по желанию"
        ),
        Question(
            id=11,
            text="Что такое обязательная сертификация?",
            options=[
                "Проводится только для новых систем",
                "Устанавливается законодательством",
                "Не проводится в РФ",
                "Только для иностранных систем"
            ],
            correct_option=1,
            explanation="Обязательная сертификация требуется по закону"
        ),
        Question(
            id=12,
            text="Какой срок действия сертификата?",
            options=[
                "1 год",
                "3 года",
                "5 лет",
                "Бессрочно"
            ],
            correct_option=1,
            explanation="Обычно сертификат действителен 3 года"
        ),
        Question(
            id=13,
            text="Что такое инспекционный контроль?",
            options=[
                "Проверка после выдачи сертификата",
                "Первичная проверка",
                "Отмена сертификата",
                "Продление сертификата"
            ],
            correct_option=0,
            explanation="Инспекционный контроль - проверка в период действия сертификата"
        ),
        Question(
            id=14,
            text="Какие требования предъявляются к документации ИС?",
            options=[
                "Любые документы",
                "Только техническая документация",
                "Полнота, актуальность, доступность",
                "Только на бумажном носителе"
            ],
            correct_option=2,
            explanation="Документация должна быть полной и актуальной"
        ),
        Question(
            id=15,
            text="Что такое аудит ИС?",
            options=[
                "Проверка бухгалтерии",
                "Проверка соответствия требованиям",
                "Установка ПО",
                "Обновление системы"
            ],
            correct_option=1,
            explanation="Аудит - независимая проверка соответствия"
        ),
        Question(
            id=16,
            text="Какие бывают виды сертификации?",
            options=[
                "Только обязательная",
                "Только добровольная",
                "Обязательная и добровольная",
                "Только международная"
            ],
            correct_option=2,
            explanation="Существует обязательная и добровольная сертификация"
        ),
        Question(
            id=17,
            text="Что такое знак соответствия?",
            options=[
                "Логотип компании",
                "Знак, подтверждающий соответствие требованиям",
                "Товарный знак",
                "Знак качества"
            ],
            correct_option=1,
            explanation="Знак соответствия наносится на сертифицированную продукцию"
        ),
        Question(
            id=18,
            text="Кто разрабатывает стандарты сертификации?",
            options=[
                "Любая компания",
                "Государственные органы и международные организации",
                "Только покупатели",
                "Только производители"
            ],
            correct_option=1,
            explanation="Стандарты разрабатываются уполномоченными органами"
        ),
        Question(
            id=19,
            text="Что такое технический регламент?",
            options=[
                "Документ производителя",
                "Документ, устанавливающий обязательные требования",
                "Инструкция пользователя",
                "Рекламный буклет"
            ],
            correct_option=1,
            explanation="Технический регламент содержит обязательные требования"
        ),
        Question(
            id=20,
            text="Зачем нужна сертификация ИС?",
            options=[
                "Для повышения стоимости",
                "Для подтверждения качества и безопасности",
                "Для рекламы",
                "Не нужна"
            ],
            correct_option=1,
            explanation="Сертификация подтверждает качество и безопасность"
        )
    ]

    # Сохраняем в файл
    save_questions(questions)
    print(f"Создано {len(questions)} тестовых вопросов")
    return questions


def save_questions(questions: List[Question]):
    """Сохраняет вопросы в JSON файл"""
    try:
        os.makedirs(DATA_DIR, exist_ok=True)
        file_path = os.path.join(DATA_DIR, "questions.json")

        data = []
        for q in questions:
            data.append({
                'id': q.id,
                'text': q.text,
                'options': q.options,
                'correct_option': q.correct_option,
                'explanation': q.explanation
            })

        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        print(f"Вопросы сохранены в {file_path}")

    except Exception as e:
        print(f"Ошибка при сохранении вопросов: {e}")