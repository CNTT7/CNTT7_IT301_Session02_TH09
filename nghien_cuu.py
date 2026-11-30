"""Do thoi gian report_fast tren 50.000 don."""
import statistics
import sys
import timeit
from time import perf_counter

from bao_cao_ca import make_big_orders, report_fast

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def ms(value):
    """Chuyen doi giay sang mili giay."""
    return value * 1000


orders = make_big_orders(50000)

perf_samples = []
for _ in range(20):
    started = perf_counter()
    report_fast(orders, 3)
    elapsed = perf_counter() - started
    perf_samples.append(ms(elapsed))

repeat_samples = timeit.repeat(
    lambda: report_fast(orders, 3),
    repeat=5,
    number=10,
)
repeat_per_call = [ms(value / 10) for value in repeat_samples]

print(
    "20 perf_counter (ms): "
    f"nhỏ nhất={min(perf_samples):.3f}, "
    f"lớn nhất={max(perf_samples):.3f}, "
    f"trung vị={statistics.median(perf_samples):.3f}"
)
print(
    "timeit.repeat repeat=5, number=10 (ms/lần): "
    f"nhỏ nhất={min(repeat_per_call):.3f}, "
    f"lớn nhất={max(repeat_per_call):.3f}, "
    f"trung vị={statistics.median(repeat_per_call):.3f}"
)
