from functools import singledispatch

@singledispatch
def calculate_discount(identifier) -> float:
    """Базова функція: обробка непідтримуваних типів."""
    raise TypeError(f"Непідтримуваний тип аргументу: {type(identifier).__name__}")

@calculate_discount.register
def _(client_id: int) -> float:
    """
    Перевантаження 1 (тип int):
    Визначення знижки за персональним ID клієнта клубу.
    """
    if client_id < 100:
        return 0.15
    return 0.05

@calculate_discount.register
def _(category: str) -> float:
    """
    Перевантаження 2 (тип str):
    Визначення знижки за соціальною або спеціальною категорією.
    """
    categories = {
        "student": 0.20,
        "senior": 0.25,
        "vip": 0.30,
        "standard": 0.00
    }
    return categories.get(category.lower(), 0.00)


if __name__ == "__main__":
    print("=== ТЕСТУВАННЯ ПЕРЕВАНТАЖЕННЯ ЗА ТИПОМ ===")

    discount_vip_id = calculate_discount(42)
    discount_regular_id = calculate_discount(150)
    print(f"Знижка для ID 42: {discount_vip_id * 100}%")
    print(f"Знижка для ID 150: {discount_regular_id * 100}%")

    discount_student = calculate_discount("student")
    discount_senior = calculate_discount("senior")
    print(f"Знижка для категорії 'student': {discount_student * 100}%")
    print(f"Знижка для категорії 'senior': {discount_senior * 100}%")