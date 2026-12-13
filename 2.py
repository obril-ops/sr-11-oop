class SportsClubService:
    @staticmethod
    def book_workout(client_name: str, workout_type: str, date_str: str = None, trainer_name: str = None) -> str:
        """
        Перевантаження за кількістю аргументів для бронювання тренувань.
        """
        base_price = 300.0

        if date_str is None and trainer_name is None:
            return (f"[Спортивний Клуб] Клієнт '{client_name}' заброньовав '{workout_type}' "
                    f"на СЬОГОДНІ. Вартість: {base_price:.2f} грн.")

        elif trainer_name is None:
            return (f"[Спортивний Клуб] Клієнт '{client_name}' заброньовав '{workout_type}' "
                    f"на дату: {date_str}. Вартість: {base_price:.2f} грн.")

        else:
            total_price = base_price + 250.0  # Доплата за персонального тренера
            return (f"[Спортивний Клуб] Персональне тренування '{workout_type}' для '{client_name}' "
                    f"з тренером {trainer_name} на {date_str}. Вартість: {total_price:.2f} грн.")


if __name__ == "__main__":
    service = SportsClubService()

    print(service.book_workout("Рафаель", "Кросфіт"))

    print(service.book_workout("Мірон", "Йога", "15.11.2026"))

    print(service.book_workout("Дарина", "Тренажерний зал", "16.11.2026", "Марія Т"))
