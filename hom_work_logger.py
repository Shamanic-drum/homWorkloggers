import os
from datetime import datetime
from functools import wraps


def logger(path):
    def __logger(old_function):
        @wraps(old_function)
        def new_function(*args, **kwargs):
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            func_name = old_function.__name__
            args_str = ', '.join(map(str, args))
            kwargs_str = ', '.join([f"{k}={v}" for k, v in kwargs.items()])
            
            if args_str and kwargs_str:
                arguments = f"{args_str}, {kwargs_str}"
            elif args_str:
                arguments = args_str
            elif kwargs_str:
                arguments = kwargs_str
            else:
                arguments = ""
            result = old_function(*args, **kwargs)
            log_entry = f"{timestamp} - {func_name}({arguments}) -> {result}\n"
            with open(path, 'a', encoding='utf-8') as log_file:
                log_file.write(log_entry)
            
            return result
        
        return new_function
    
    return __logger


def test_2():
    paths = ('log_1.log', 'log_2.log', 'log_3.log')

    for path in paths:
        if os.path.exists(path):
            os.remove(path)

        @logger(path)
        def hello_world():
            return 'Hello World'

        @logger(path)
        def summator(a, b=0):
            return a + b

        @logger(path)
        def div(a, b):
            return a / b

        assert 'Hello World' == hello_world(), "Функция возвращает 'Hello World'"
        result = summator(2, 2)
        assert isinstance(result, int), 'Должно вернуться целое число'
        assert result == 4, '2 + 2 = 4'
        result = div(6, 2)
        assert result == 3, '6 / 2 = 3'
        summator(4.3, b=2.2)

    for path in paths:
        assert os.path.exists(path), f'файл {path} должен существовать'

        with open(path, encoding='utf-8') as log_file:
            log_file_content = log_file.read()

        assert 'summator' in log_file_content, 'должно записаться имя функции'
        assert 'hello_world' in log_file_content, 'должно записаться имя функции hello_world'
        assert 'div' in log_file_content, 'должно записаться имя функции div'

        for item in (4.3, 2.2, 6.5, 'Hello World', 2, 4, 6, 3):
            if isinstance(item, str):
                assert f"'{item}'" in log_file_content or item in log_file_content, f'{item} должен быть записан в файл'
            else:
                assert str(item) in log_file_content, f'{item} должен быть записан в файл'
        
        # формат временной метки
        assert '202' in log_file_content, 'временная метка'


if __name__ == '__main__':
    test_2()
