class Case:
    def __init__(self, test_case_id, name, step_description, expected_result):
        self.test_case_id = test_case_id
        self.name = name
        self.step_description = step_description
        self.expected_result = expected_result

    def print_test_case_info(self):
        print(f"ID тест-кейса:  {self.test_case_id}"
              f"\nНазвание: {self.name}"
              f"\nОписание шага: {self.step_description}"
              f"\nОжидаемый результат: {self.expected_result}")

# Создаем подкласс ExtendedCase
class ExtendedCase(Case):
    def __init__(self, test_case_id, name, step_description, expected_result, precondition, environment):
        # Вызываем конструктор суперкласса
        super().__init__(test_case_id, name, step_description, expected_result)
        # Добавляем новые атрибуты
        self.precondition = precondition
        self.environment = environment
    
    # Переопределяем метод print_test_case_info
    def print_test_case_info(self):
        # Выводим атрибуты суперкласса
        super().print_test_case_info()
        # Добавляем новые атрибуты подкласса
        print(f"Предусловие: {self.precondition}")
        print(f"Окружение: {self.environment}")

# Создаем объект case класса ExtendedCase
case = ExtendedCase(
    '1', 
    'Наличие кнопки Принять', 
    '1. Открыть вкладку приёма документов 2. Проверить наличие кнопки ', 
    'Кнопка доступна', 
    'Открыть сервис', 
    'Яндекс Браузер'
)

# Вызываем метод print_test_case_info() для объекта case
case.print_test_case_info()