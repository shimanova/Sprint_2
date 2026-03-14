class EmployeeSalary:
    # Почасовая оплата (переменная класса)
    hourly_payment = 400
    
    def __init__(self, name, hours, rest_days, email):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email
    
    @classmethod
    def get_hours(cls, name, hours, rest_days, email):
        """Если значение hours неизвестно, рассчитывает часы из количества выходных"""
        if hours is None:
            hours = (7 - rest_days) * 8
        return cls(name, hours, rest_days, email)
    
    @classmethod
    def get_email(cls, name, hours, rest_days, email):
        """Если значение email неизвестно, генерирует его"""
        if email is None:
            email = f"{name}@email.com"
        return cls(name, hours, rest_days, email)
    
    @classmethod
    def set_hourly_payment(cls, new_payment):
        """Меняет значение почасовой оплаты"""
        cls.hourly_payment = new_payment
    
    def salary(self):
        """Расчет заработной платы: hours * hourly_payment"""
        return self.hours * self.hourly_payment


# Пример использования
if __name__ == "__main__":
    # Создание сотрудника с известными часами
    emp1 = EmployeeSalary("Иван", 40, 2, "ivan@company.com")
    print(f"Зарплата Ивана: {emp1.salary()}")
    
    # Создание сотрудника без указания часов (будут рассчитаны)
    emp2 = EmployeeSalary.get_hours("Петр", None, 2, "petr@company.com")
    print(f"Часы Петра: {emp2.hours}")
    print(f"Зарплата Петра: {emp2.salary()}")
    
    # Создание сотрудника без email (будет сгенерирован)
    emp3 = EmployeeSalary.get_email("Мария", 35, 3, None)
    print(f"Email Марии: {emp3.email}")
    
    # Изменение почасовой оплаты
    EmployeeSalary.set_hourly_payment(500)
    print(f"Новая зарплата Ивана: {emp1.salary()}")