import argparse
from calc.series import FORMULAS
from calc.integration import FUNCTIONS
from calc.arrays import MIN_VALUE, MAX_VALUE, MAX_COUNT, MAX_SEARCH
from calc.sorting import METHODS


def build_parser():
    """Создаёт и возвращает разборщик параметров командной строки."""
    parser = argparse.ArgumentParser(
        prog="mathtool",
        description="mathtool — расчёты над уравнениями и числовыми последовательностями",
        allow_abbrev=False,
    )
    subparsers = parser.add_subparsers(dest="command")

    # Команда solve
    solve = subparsers.add_parser(
        "solve", help="решение уравнения A*x^2 + B*x + C = 0", allow_abbrev=False
    )
    solve.add_argument("-a", type=int, help="коэффициент A (целое, по модулю не более 10000)")
    solve.add_argument("-b", type=int, help="коэффициент B (целое, по модулю не более 10000)")
    solve.add_argument("-c", type=int, help="коэффициент C (целое, по модулю не более 10000)")

    # Команда stats
    stats = subparsers.add_parser(
        "stats", help="показатели последовательности чисел", allow_abbrev=False
    )
    stats.add_argument(
        "--input",
        help="имя файла с числами; без него числа читаются со стандартного ввода",
    )

    # Команда series
    series = subparsers.add_parser(
        "series", help="сумма числового ряда", allow_abbrev=False
    )
    series.add_argument(
        "--func", required=True, choices=sorted(FORMULAS), help="какой ряд суммировать"
    )
    group = series.add_mutually_exclusive_group(required=True)
    group.add_argument(
        "--terms", type=int, help="сколько слагаемых сложить (остановка по количеству)"
    )
    group.add_argument(
        "--eps", type=float, help="до какой величины слагаемого считать (остановка по точности)"
    )

    # Команда integrate
    integrate = subparsers.add_parser(
        "integrate", help="численное интегрирование", allow_abbrev=False
    )
    integrate.add_argument(
        "--func", required=True, choices=sorted(FUNCTIONS), help="какую функцию интегрировать"
    )
    integrate.add_argument(
        "--from", dest="start", type=float, required=True, help="нижний предел интегрирования"
    )
    integrate.add_argument(
        "--to", type=float, required=True, help="верхний предел интегрирования"
    )
    integrate.add_argument(
        "--steps", type=int, required=True, help="на сколько прямоугольников делится отрезок"
    )

    # Команда fill
    fill = subparsers.add_parser(
        "fill", help="генерация списка случайных целых чисел", allow_abbrev=False
    )
    fill.add_argument(
        "-c", "--count", type=int, required=True,
        help=f"количество элементов, от 1 до {MAX_COUNT}",
    )
    fill.add_argument(
        "--min", type=int, default=MIN_VALUE,
        help=f"нижняя граница значений, по умолчанию {MIN_VALUE}",
    )
    fill.add_argument(
        "--max", type=int, default=MAX_VALUE,
        help=f"верхняя граница значений, по умолчанию {MAX_VALUE}",
    )
    fill.add_argument("--seed", type=int, help="начальное значение генератора")
    fill.add_argument(
        "-o", "--output", help="файл для созданного массива; без него вывод на экран"
    )

    # Команда sort
    sort = subparsers.add_parser(
        "sort", help="сортировка массива целых чисел", allow_abbrev=False
    )
    sort.add_argument(
        "-m", "--method", required=True, choices=sorted(METHODS), help="метод сортировки"
    )
    sort.add_argument(
        "--order", choices=["asc", "desc"], default="asc",
        help="asc — по возрастанию (по умолчанию), desc — по убыванию",
    )
    sort.add_argument(
        "-i", "--input", help="файл с исходным массивом; без него ввод с клавиатуры"
    )
    sort.add_argument(
        "-o", "--output", help="файл для отсортированного массива; без него вывод на экран"
    )

    # Команда search
    search = subparsers.add_parser(
        "search", help="двоичный поиск в массиве по возрастанию", allow_abbrev=False
    )
    search.add_argument(
        "-v", "--value", type=int, required=True,
        help=f"искомое целое число, модуль не больше {MAX_SEARCH}",
    )
    search.add_argument(
        "-i", "--input", help="файл с массивом по возрастанию; без него ввод с клавиатуры"
    )

    # Команда select
    select = subparsers.add_parser(
        "select", help="поиск k-й порядковой статистики", allow_abbrev=False
    )
    select.add_argument(
        "-k", "--rank", type=int, required=True,
        help="номер статистики, целое число от 1 до длины массива",
    )
    select.add_argument(
        "-i", "--input", help="файл с исходным массивом; без него ввод с клавиатуры"
    )
    select.add_argument("--seed", type=int, help="начальное значение генератора")

    # Команда shuffle
    shuffle = subparsers.add_parser(
        "shuffle", help="перемешивание массива", allow_abbrev=False
    )
    shuffle.add_argument(
        "-i", "--input", help="файл с исходным массивом; без него ввод с клавиатуры"
    )
    shuffle.add_argument("--seed", type=int, help="начальное значение генератора")
    shuffle.add_argument(
        "-o", "--output", help="файл с перемешанным массивом; без него вывод на экран"
    )

    return parser

