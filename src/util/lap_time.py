import time

total_start = time.perf_counter()

lap_start = total_start

def lap_time(name):

    global lap_start

    now = time.perf_counter()
    elapsed = now - lap_start

    print(f"⏱️ {name}: {elapsed:.2f}秒")

    lap_start = now