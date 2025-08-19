import math
from concurrent.futures import ProcessPoolExecutor

def check_divisor(i, n):
    if n % i == 0:
        return i, n // i
    return None

def get_divisors_parallel(n):
    divisors = set()
    with ProcessPoolExecutor() as executor:
        results = executor.map(check_divisor, range(1, int(math.sqrt(n)) + 1), [n] * int(math.sqrt(n)))
        for res in results:
            if res:
                divisors.update(res)
    return sorted(divisors)

if __name__ == "__main__":
    number = 7_544_827
    if not (1_000_000 <= number <= 20_000_000):
        raise ValueError("Число должно быть в диапазоне от 1000000 до 20000000")
    divs = get_divisors_parallel(number)
    print(f"Найдено {len(divs)} делителей:")
    print(divs)
