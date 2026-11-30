"""
HealthCore Service Module
Тақырып: CI/CD және Continuous Testing (№14 Практикалық жұмыс)
"""


class MedicalService:
    def __init__(self):
        self.patients = {}
        self.appointments = []

    def register_patient(self, iin: str, name: str, age: int) -> bool:
        """Жаңа емделушіні жүйеге тіркеу"""
        if len(iin) != 12 or not iin.isdigit() or age < 0:
            return False
        if iin in self.patients:
            return False
        self.patients[iin] = {"name": name, "age": age}
        return True

    def calculate_dosage(self, weight_kg: float, age: int) -> float:
        """Салмақ пен жасқа байланысты дозаны есептеу"""
        if weight_kg <= 0 or age <= 0:
            return 0.0
        base_rate = 10.0 if age >= 12 else 5.0
        return round(weight_kg * base_rate, 2)

    def schedule_visit(self, iin: str, doctor: str, date_str: str) -> bool:
        """Дәрігер қабылдауына жазу"""
        if iin not in self.patients or not doctor:
            return False
        self.appointments.append({"iin": iin, "doctor": doctor, "date": date_str})
        return True

    def evaluate_emergency(self, temp: float, pulse: int) -> str:
        """Шұғыл басымдықты бағалау"""
        if temp >= 39.0 or pulse >= 120:
            return "CRITICAL"
        if temp >= 37.5 or pulse >= 95:
            return "WARNING"
        return "NORMAL"
