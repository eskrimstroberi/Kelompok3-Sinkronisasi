import socket
from datetime import datetime, timezone, timedelta
import time
import random

HOST = "127.0.0.1"
PORT = 12345


def fmt(dt):
    return dt.strftime("%H:%M:%S.%f")[:-3]


def get_server_time():
    s = socket.socket()
    s.connect((HOST, PORT))
    s.send(b"TIME")
    data = s.recv(1024).decode()
    s.close()
    return datetime.fromisoformat(data)


# ========================
# NAIVE
# ========================
def naive():
    t0 = datetime.now(timezone.utc)
    ts = get_server_time()
    t1 = datetime.now(timezone.utc)

    return {
        "name": "Naive",
        "result": ts,
        "rtt": (t1 - t0).total_seconds()
    }


# ========================
# CRISTIAN
# ========================
def cristian():
    t0 = datetime.now(timezone.utc)
    ts = get_server_time()
    t1 = datetime.now(timezone.utc)

    rtt = (t1 - t0).total_seconds()
    result = ts + timedelta(seconds=rtt / 2)

    return {
        "name": "Cristian",
        "result": result,
        "rtt": rtt
    }


# ========================
# MINI NTP
# ========================
def mini_ntp():
    t0 = datetime.now(timezone.utc)
    ts = get_server_time()
    t1 = datetime.now(timezone.utc)

    rtt = (t1 - t0).total_seconds()
    offset = ((ts - t0) + (ts - t1)) / 2
    result = datetime.now(timezone.utc) + offset

    return {
        "name": "Mini NTP",
        "result": result,
        "rtt": rtt
    }


# ========================
# BERKELEY (SIMULASI)
# ========================
def berkeley():
    base_time = datetime.now(timezone.utc)

    # simulasi 5 client dengan offset beda
    clients = []
    for _ in range(5):
        offset = random.uniform(-0.5, 0.5)  # beda waktu tiap client
        client_time = base_time + timedelta(seconds=offset)
        clients.append(client_time)

    # hitung rata-rata
    avg_timestamp = sum([c.timestamp() for c in clients]) / len(clients)
    avg_time = datetime.fromtimestamp(avg_timestamp, tz=timezone.utc)

    # server juga ikut disesuaikan
    result = avg_time

    return {
        "name": "Berkeley",
        "result": result,
        "rtt": 0  # tidak pakai RTT langsung
    }


# ========================
# RUN PERBANDINGAN
# ========================
def run():
    print("="*75)
    print("PERBANDINGAN 4 ALGORITMA SINKRONISASI WAKTU")
    print("="*75)

    real_time = datetime.now(timezone.utc)

    data = [
        naive(),
        cristian(),
        mini_ntp(),
        berkeley()
    ]

    print("\nHASIL:\n")

    for d in data:
        error = abs((real_time - d["result"]).total_seconds())
        d["error"] = error

        print(f"{d['name']:<10} | Time: {fmt(d['result'])} | RTT: {d['rtt']:.6f} | Error: {error:.6f}")

    print("\n" + "-"*75)
    print(f"{'Algoritma':<12}{'RTT':<15}{'Error':<15}")
    print("-"*75)

    for d in data:
        print(f"{d['name']:<12}{d['rtt']:<15.6f}{d['error']:<15.6f}")

    terbaik = min(data, key=lambda x: x["error"])
    print("\nAlgoritma terbaik:", terbaik["name"])


if __name__ == "__main__":
    run()
