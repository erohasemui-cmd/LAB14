"""
Unit Tests for HealthCore Service (pytest)
Used in CI/CD Continuous Testing Pipeline
"""
import pytest
from medical_service import MedicalService


@pytest.fixture
def service():
    return MedicalService()


def test_register_patient_success(service):
    res = service.register_patient("020415501234", "Байнуржан", 24)
    assert res is True
    assert "020415501234" in service.patients


def test_register_patient_invalid_iin(service):
    res = service.register_patient("123", "Қате ИИН", 20)
    assert res is False


def test_calculate_dosage_adult(service):
    # 70 кг * 10 = 700.0
    # 13-тапсырма (Bug injection): егер 700.0 орнына 999 қойсаңыз, Pipeline құлайды
    assert service.calculate_dosage(70.0, 25) == 700.0


def test_calculate_dosage_child(service):
    # 20 кг * 5 = 100.0
    assert service.calculate_dosage(20.0, 8) == 100.0


def test_schedule_visit_success(service):
    service.register_patient("020415501234", "Байнуржан", 24)
    res = service.schedule_visit("020415501234", "Д-р Қасымов", "2026-12-05")
    assert res is True


def test_schedule_visit_unregistered(service):
    res = service.schedule_visit("999999999999", "Д-р Қасымов", "2026-12-05")
    assert res is False


def test_evaluate_emergency(service):
    assert service.evaluate_emergency(39.5, 125) == "CRITICAL"
    assert service.evaluate_emergency(38.0, 90) == "WARNING"
    assert service.evaluate_emergency(36.6, 72) == "NORMAL"
