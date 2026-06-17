import re
import unittest
from datetime import datetime


def validate_phone(phone: str) -> bool:
    digits = re.sub(r'\D', '', phone)
    return len(digits) == 11 and digits[0] in ('7', '8')


def normalize_answer(text: str) -> str:
    if not text:
        return ""
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text


def compare_answers(student_answer: str, correct_answer: str) -> bool:
    return normalize_answer(student_answer) == normalize_answer(correct_answer)


class DiscrepancyLogger:
    def log(self, student_id: str, exam_type: str, task_number: int,
            robot_score: int, expert_score: int, student_answer: str):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        discrepancy = robot_score != expert_score
        print(f"[{timestamp}] {exam_type} | Участник: {student_id} | Задание: {task_number}")
        print(f"    Оценка робота: {robot_score} | Оценка эксперта: {expert_score} | Расхождение: {discrepancy}")
        print(f"    Ответ ученика: {student_answer}")
        print("-" * 60)


def main():
    print("=" * 60)
    print("Демонстрация работы модулей проверки ЕГЭ и ОГЭ")
    print("=" * 60)

    print("\n1. Модуль валидации телефонных номеров:")
    print(f"   +7 (999) 123-45-67 -> {validate_phone('+7 (999) 123-45-67')}")
    print(f"   8-800-555-35-35   -> {validate_phone('8-800-555-35-35')}")
    print(f"   12345678901       -> {validate_phone('12345678901')}")

    print("\n2. Модуль обработки экзаменационных ответов:")
    ans1 = "  ОТВЕТ: 42  "
    ans2 = "42"
    print(f"   Нормализация '{ans1}' -> '{normalize_answer(ans1)}'")
    print(f"   Сравнение '{ans1}' и '{ans2}': {compare_answers(ans1, ans2)}")

    print("\n3. Модуль логирования расхождений:")
    logger = DiscrepancyLogger()
    print("\n   Пример записи расхождения:")
    logger.log("DEMO001", "ЕГЭ", 24, 1, 2, "Пример ответа ученика")
    logger.log("DEMO002", "ОГЭ", 15, 2, 2, "Правильный ответ")

    print("\n4. Примеры обработки реальных ответов:")
    test_pairs = [
        ("2+2=4", "4"),
        ("Ответ: 15", "15"),
        ("x = 5", "x 5"),
        ("   Иван   Петров   ", "иван петров"),
    ]
    for student, correct in test_pairs:
        result = compare_answers(student, correct)
        print(f"   '{student}' == '{correct}'? {result}")

    print("\n" + "=" * 60)
    print("Демонстрация завершена")
    print("=" * 60)


if __name__ == "__main__":
    main()
    print("\nЗапуск тестов...")
    print("=" * 60)
    unittest.main(argv=[''], verbosity=2, exit=False)