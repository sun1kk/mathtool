import sys
from calc import equation, stats, series, integration, arrays, sorting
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

def handle_fill(args):
    """Обработчик команды fill. Возвращает код завершения."""
    raise ValueError("команда fill ещё не реализована")


def handle_sort(args):
    """Обработчик команды sort. Возвращает код завершения."""
    raise ValueError("команда sort ещё не реализована")


def handle_search(args):
    """Обработчик команды search. Возвращает код завершения."""
    raise ValueError("команда search ещё не реализована")


HANDLERS = {
    "solve": handle_solve,
    "stats": handle_stats,
    "series": handle_series,
    "integrate": handle_integrate,
    "fill": handle_fill,
    "sort": handle_sort,
    "search": handle_search,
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