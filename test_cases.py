from solution import min_total_runtime

def test(label, got, expected):
    status = "PASS" if got == expected else f"FAIL (expected {expected})"
    print(f"{label}: {got}  ->  {status}")

test("No idle needed",
     min_total_runtime(100, 100, [[5, 10]], 2), 5.0)

test("Charge between tasks",
     min_total_runtime(100, 50, [[10, 5], [10, 8]], 2), 60.0)

test("Impossible task",
     min_total_runtime(50, 50, [[10, 6]], 2), -1)

test("Start with empty battery",
     min_total_runtime(100, 0, [[10, 5]], 2), 35.0)

test("Multiple charges",
     min_total_runtime(60, 10, [[5, 10], [5, 10]], 5), 28.0)

test("No tasks",
     min_total_runtime(100, 50, [], 2), 0.0)

test("Zero charge rate insufficient",
     min_total_runtime(100, 20, [[10, 5]], 0), -1)

test("Zero charge rate sufficient",
     min_total_runtime(100, 50, [[10, 5]], 0), 10.0)
