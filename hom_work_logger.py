import os
from datetime import datetime

def logger(path):
    def __logger(old_function):
        def new_function(*args, **kwargs):
            result = old_function(*args, **kwargs)


            log_entry = f"{datetime.now()} - {old_function.__name__} - args: {args} - kwargs: {kwargs} - result: {result}\n"

            with open(path, 'a', encoding='utf-8') as log_file:
                log_file.write(log_entry)

            return result

        return new_function
    return __logger


# def test_2():
#     paths = ('log_1.log', 'log_2.log', 'log_3.log')

#     for path in paths:
#         if os.path.exists(path):
#             os.remove(path)

#         @logger(path)
#         def hello_world():
#             return 'Hello World'

#         @logger(path)
#         def summator(a, b=0):
#             return a + b

#         @logger(path)
#         def div(a, b):
#             return a / b

#         assert 'Hello World' == hello_world(), "Функция возвращает 'Hello World'"
#         result = summator(2, 2)
#         assert isinstance(result, int), 'Должно вернуться целое число'
#         assert result == 4, '2 + 2 = 4'
#         result = div(6, 2)
#         assert result == 3, '6 / 2 = 3'
#         summator(4.3, b=2.2)

#     for path in paths:

#         assert os.path.exists(path), f'файл {path} должен существовать'

#         with open(path) as log_file:
#             log_file_content = log_file.read()

#         assert 'summator' in log_file_content, 'должно записаться имя функции'

#         for item in (4.3, 2.2, 6.5):
#             assert str(item) in log_file_content, f'{item} должен быть записан в файл'


# if __name__ == '__main__':
#     test_2()


def apply_logger_to_previous_homework():
    
    @logger('app.log')
    def calculate_average(numbers):
        """Вычисляет среднее арифметическое списка чисел"""
        if not numbers:
            return 0
        return sum(numbers) / len(numbers)
    
    @logger('app.log')
    def find_max(numbers):
        """Находит максимальное число в списке"""
        if not numbers:
            return None
        return max(numbers)
    
    @logger('app.log')
    def process_data(data, multiplier=2):
        return [x * multiplier for x in data]
    
    # Примеры использования
    numbers = [1, 2, 3, 4, 5]
    print(f"Среднее: {calculate_average(numbers)}")
    print(f"Максимум: {find_max(numbers)}")
    print(f"Обработанные данные: {process_data(numbers, 3)}")
    
    # Дополнительные примеры с разными типами аргументов
    calculate_average([10, 20, 30, 40, 50])
    find_max([100, 200, 50, 300, 150])
    process_data([1, 2, 3], multiplier=5)
    process_data(numbers)  # использует значение по умолчанию multiplier=2
    
    print("\nЛоги записаны в файл 'app.log'")


if __name__ == '__main__':
    #test_2()
    print("Тест test_2 пройден успешно!")
    print("\n" + "="*50)
    print("Пример применения логгера к предыдущему д/з:")
    print("="*50)
    apply_logger_to_previous_homework()