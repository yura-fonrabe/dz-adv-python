""" Модуль декоратора """

# mode: "error" или "clip"


def limit_args(max_value: int, mode: str):
    """ Декоратор для ограничения числовых аргументов функции """

    def decorator(fn):
        def wrapper(*args, **kwargs):
            match mode:
                case "error":
                    for i in args:
                        if i > max_value:
                            raise ValueError(f"{i} должен быть меньше {max_value}")
                    if kwargs:
                        for k, v in kwargs.items():
                            if v > max_value:
                                raise ValueError(f"{v} должен быть меньше {max_value}")
                    return fn(*args, **kwargs)
                case "clip":
                    newargs = []
                    for i in args:
                        newargs.append(max_value if i > max_value else i)
                    if kwargs:
                        newkwargs = {}
                        for k, v in kwargs.items():
                            newkwargs[k] = max_value if v > max_value else v
                        return fn(*newargs, **newkwargs) 
                    else:
                        return fn(*newargs, **kwargs)  
                           
        return wrapper
    return decorator  


@limit_args(max_value = 5, mode = "clip")
def multiplay(a: int, b: int):
    return a * b

print(multiplay(2,3))
print(multiplay(a = 100, b = 3))