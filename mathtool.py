import sys
import time
from calc import equation, stats, series, integration, arrays, sorting, selection
from cli import build_parser


def handle_solve(args):
    """Обработчик команды solve. Возвращает код завершения."""
    # Коэффициенты: либо все три, либо ни одного
    if args.a is None and args.b is None and args.c is None:
        raw_a = input("Введите A: ")
        raw_b = input("Введите B: ")
        raw_c = input("Введите C: ")
        try:
            a = int(raw_a)
            b = int(raw_b)
            c = int(raw_c)
        except ValueError:
            raise ValueError("коэффициент не является целым числом")
    elif args.a is not None and args.b is not None and args.c is not None:
        a = args.a
        b = args.b
        c = args.c
    else:
        raise ValueError("укажите все три коэффициента либо ни одного")

    equation.check_coefficients({"A": a, "B": b, "C": c})
    kind, d, roots = equation.solve(a, b, c)

    if kind == "линейное":
        print("Уравнение линейное")
        print(f"x = {roots[0]:.3f}")
    else:
        print("Уравнение квадратное")
        print(f"D = {d}")
        if len(roots) == 2:
            print(f"x1 = {roots[0]:.3f}")
            print(f"x2 = {roots[1]:.3f}")
        elif len(roots) == 1:
            print(f"x = {roots[0]:.3f}")
        else:
            print("Действительных корней нет")

    return 0


def read_numbers(source):
    """Читает числа из открытого источника (файл или стандартный ввод)."""
    values = []
    for line in source:
        for word in line.split():
            try:
                values.append(float(word))
            except ValueError:
                raise ValueError(f"{word} не является числом")
    return values


def handle_stats(args):
    """Обработчик команды stats. Возвращает код завершения."""
    if args.input is not None:
        with open(args.input, encoding="utf-8-sig") as handle:
            values = read_numbers(handle)
    else:
        text = ""
        line = input()
        while line != "":
            text = text + " " + line
            line = input()
        values = read_numbers([text])
        
        # values = read_numbers(sys.stdin)


    stats.check_numbers(values)

    # Печать всех показателей одним циклом по таблице
    for label, function, form in stats.REPORT:
        value = function(values)
        if value is None:
            print(f"{label}: НЕ СУЩЕСТВУЕТ")
        else:
            print(f"{label}: {value:{form}}")

    return 0

def handle_series(args):
    """Обработчик команды series. Возвращает код завершения."""
    # Проверка параметров — до любого вывода
    if args.terms is not None:
        series.check_terms(args.terms)
    else:
        series.check_eps(args.eps)

    term, formula = series.FORMULAS[args.func]

    # Расчёт по выбранному способу остановки
    if args.terms is not None:
        count = args.terms
        result = series.sum_by_count(term, count)
    else:
        result, count = series.sum_by_eps(term, args.eps)

    print(formula)
    print(f"Слагаемых: {count}")
    print(f"Сумма ряда: {result:.{series.DIGITS}f}")
    return 0

def handle_integrate(args):
    """Обработчик команды integrate. Возвращает код завершения."""
    # Проверка параметров — до любого вывода
    integration.check_params(args.func, args.start, args.to, args.steps)

    function, formula = integration.FUNCTIONS[args.func][:2]
    result = integration.integrate(function, args.start, args.to, args.steps)

    print(formula)
    print(f"Значение интеграла: {result:.{integration.DIGITS}f}")
    return 0

def read_array(path):
    """Читает массив целых чисел из файла или с клавиатуры и проверяет его.

    Общая функция для команд sort и search.
    """
    if path is not None:
        # Файл читается целиком
        with open(path, encoding="utf-8-sig") as handle:
            text = handle.read()
    else:
        # С клавиатуры: строки до пустой строки (или из пробелов) либо до конца ввода
        print("Введите целые числа; пустая строка — конец ввода:", file=sys.stderr)
        lines = []
        while True:
            try:
                line = input()
            except EOFError:          # конец потока: Ctrl+Z и Enter или конец конвейера
                break
            if line.strip() == "":    # пустая строка или строка из пробелов
                break
            lines.append(line)
        text = " ".join(lines)

    # Запятые считаются разделителями так же, как пробелы
    values = []
    for word in text.replace(",", " ").split():
        try:
            values.append(int(word))
        except ValueError:
            raise ValueError(f"{word} не является целым числом")

    arrays.check_array(values)
    return values


def format_array(values):
    """Строка с элементами массива через пробел."""
    return " ".join(str(x) for x in values)


def write_array(path, values):
    """Записывает массив в файл одной строкой (UTF-8)."""
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(format_array(values) + "\n")


def output_array(values, path):
    """Выводит массив на экран или, если задан путь, записывает его в файл."""
    if path is None:
        print(format_array(values))
    else:
        write_array(path, values)
        print(f"Записано элементов: {len(values)} в файл {path}")


def measure(name, operation, parameters):
    """Выполняет operation(*parameters), выводит время в stderr и возвращает результат."""
    start = time.perf_counter()               # отметка времени до операции
    result = operation(*parameters)           # список параметров распаковывается
    elapsed = time.perf_counter() - start     # сколько секунд прошло
    print(f"Время операции {name}: {elapsed:.6f} с", file=sys.stderr)
    return result


def handle_fill(args):
    """Обработчик команды fill. Возвращает код завершения."""
    arrays.check_fill_params(args.count, args.min, args.max)
    values = arrays.fill(args.count, args.min, args.max, args.seed)
    output_array(values, args.output)
    return 0


def handle_sort(args):
    """Обработчик команды sort. Возвращает код завершения."""
    values = read_array(args.input)
    method = sorting.METHODS[args.method]     # функция сортировки по имени
    descending = args.order == "desc"         # True — по убыванию
    # замеряется только сама сортировка: данные уже прочитаны, вывод ещё не начался
    measure(f"sort ({args.method})", method, [values, descending])
    output_array(values, args.output)
    print("Массив отсортирован.")
    return 0


def handle_search(args):
    """Обработчик команды search. Возвращает код завершения."""
    arrays.check_search_value(args.value)
    values = read_array(args.input)
    arrays.check_ascending(values)            # порядок проверяется до поиска
    index = arrays.binary_search(values, args.value)
    if index is None:
        print(f"Значение {args.value} не найдено.")
        return 1
    # пользователю показываем номер с единицы
    print(f"Значение {args.value} имеет элемент с индексом {index + 1}.")
    return 0


def handle_select(args):
    """Обработчик команды select. Возвращает код завершения."""
    values = read_array(args.input)
    # недопустимый k: statistic вызывает ValueError, main выводит его как ошибку данных
    value = selection.statistic(values, args.rank, args.seed)
    print(f"Значение порядковой статистики: {value}")
    return 0


def handle_shuffle(args):
    """Обработчик команды shuffle. Возвращает код завершения."""
    values = read_array(args.input)
    arrays.shuffle(values, args.seed)         # перемешивает сам список
    output_array(values, args.output)
    print("Массив перемешан.")
    return 0


HANDLERS = {
    "solve": handle_solve,
    "stats": handle_stats,
    "series": handle_series,
    "integrate": handle_integrate,
    "fill": handle_fill,
    "sort": handle_sort,
    "search": handle_search,
    "select": handle_select,
    "shuffle": handle_shuffle,
}


def main(argv):
    """Точка входа: разбирает параметры и вызывает обработчик. Возвращает код завершения."""
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command is None:
        parser.print_help()
        return 0

    try:
        return HANDLERS[args.command](args)
    except (ValueError, OSError) as error:
        print(f"ОШИБКА: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))