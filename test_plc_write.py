import socket
import struct
import time
import math
import csv
from datetime import datetime, timedelta
from pathlib import Path

# ⚙️ PLC設定
PLC_IP = "192.168.250.1"
PLC_PORT = 44818
VARIABLE_NAME = "SetTemperature"

# 🌡️ 温度スケジュール設定
MIN_TEMP = 13.0
MAX_TEMP = 20.0
TEMP_STEP = 1.0
INTERVAL_SECONDS = 3600  # 1時間

# 📝 ログ設定
LOG_FILE = Path("temperature_schedule_log.csv")


# 🟡 ログ出力
def log(message):
    now = datetime.now().astimezone().isoformat(timespec="seconds")
    print(f"🟡 [{now}] {message}")

# 📡 指定バイト数を受信
def recv_exact(sock, size):
    data = b""

    while len(data) < size:
        chunk = sock.recv(size - len(data))

        if not chunk:
            raise ConnectionError("PLCとの接続が切断されました")

        data += chunk

    return data

# 📡 EtherNet/IPヘッダー作成
def make_header(command, payload, session=0):
    return struct.pack(
        "<HHII8sI",
        command,
        len(payload),
        session,
        0,
        b"\x00" * 8,
        0
    ) + payload

# 📡 EtherNet/IP応答受信
def receive_packet(sock):
    header = recv_exact(sock, 24)

    command, length, session, status, context, options = \
        struct.unpack("<HHII8sI", header)

    payload = recv_exact(sock, length) if length else b""

    if status != 0:
        raise RuntimeError(
            f"EtherNet/IP status: 0x{status:08X}"
        )

    return command, session, payload

# 📦 CIP応答からデータを取り出す
def extract_cip(payload):
    offset = 6

    item_count = struct.unpack_from("<H", payload, offset)[0]
    offset += 2

    for _ in range(item_count):
        item_type, item_length = struct.unpack_from(
            "<HH", payload, offset
        )
        offset += 4

        item_data = payload[offset:offset + item_length]
        offset += item_length

        if item_type == 0x00B2:
            return item_data

    raise RuntimeError("CIP応答データが見つかりません")

# 🧾 CIP応答確認
def check_cip_response(data, expected_service):
    if len(data) < 4:
        raise RuntimeError(
            f"CIP応答が短すぎます: {data.hex()}"
        )

    service = data[0]
    general_status = data[2]
    additional_length = data[3]

    if service != expected_service:
        raise RuntimeError(
            f"サービスコード不一致: 0x{service:02X}"
        )

    if general_status != 0:
        additional = data[4:4 + additional_length * 2]

        raise RuntimeError(
            f"CIPエラー: status=0x{general_status:02X}, "
            f"additional={additional.hex()}"
        )

    return 4 + additional_length * 2


# 📝 PLC変数パス作成
def make_variable_path(name):
    encoded = name.encode("utf-8")

    path = bytes([0x91, len(encoded)]) + encoded

    if len(encoded) % 2 == 1:
        path += b"\x00"

    return path

# 📤 CIP送信
def send_cip(sock, session, cip_request):
    payload = (
        struct.pack("<IHH", 0, 0, 2)
        + struct.pack("<HH", 0x0000, 0)
        + struct.pack("<HH", 0x00B2, len(cip_request))
        + cip_request
    )

    packet = make_header(0x006F, payload, session)
    sock.sendall(packet)

    _, _, response = receive_packet(sock)

    return extract_cip(response)

# 🔑 PLCセッション登録
def register_session(sock):
    register_data = struct.pack("<HH", 1, 0)

    sock.sendall(make_header(0x0065, register_data))

    _, session, _ = receive_packet(sock)

    if session == 0:
        raise RuntimeError("セッション登録に失敗しました")

    log(f"セッション登録成功: {session}")

    return session

# ✏️ PLCに設定温度を書き込む
def write_temperature(sock, session, temperature):
    path = make_variable_path(VARIABLE_NAME)
    path_words = len(path) // 2

    write_request = (
        bytes([0x4D, path_words])
        + path
        + bytes([0xCA, 0x00])
        + struct.pack("<Hf", 1, temperature)
    )

    response = send_cip(sock, session, write_request)

    check_cip_response(response, 0xCD)

    log(f"書き込み成功: {temperature:.1f}℃")

# 📖 PLCから設定温度を読み戻す
def read_temperature(sock, session):
    path = make_variable_path(VARIABLE_NAME)
    path_words = len(path) // 2

    read_request = (
        bytes([0x4C, path_words])
        + path
        + struct.pack("<H", 1)
    )

    response = send_cip(sock, session, read_request)

    data_offset = check_cip_response(response, 0xCC)

    data_type = response[data_offset]
    additional_length = response[data_offset + 1]

    if data_type != 0xCA:
        raise RuntimeError(
            f"REAL型ではありません: 0x{data_type:02X}"
        )

    value_offset = data_offset + 2 + additional_length * 2

    return struct.unpack_from(
        "<f", response, value_offset
    )[0]

# 📝 CSVログ保存
def save_log(temperature, readback):
    file_exists = LOG_FILE.exists()

    with LOG_FILE.open(
        "a",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "timestamp",
                "set_temperature",
                "readback_temperature"
            ])

        writer.writerow([
            datetime.now().astimezone().isoformat(),
            temperature,
            readback
        ])

# 🌡️ 次の設定温度を決定
def get_next_temperature(current, direction):
    next_temp = current + direction * TEMP_STEP

    if next_temp >= MAX_TEMP:
        return MAX_TEMP, -1

    if next_temp <= MIN_TEMP:
        return MIN_TEMP, 1

    return next_temp, direction

# 🔌 温度設定ごとにPLCへ新規接続する
# 🔌 温度設定ごとにPLCへ新規接続する
def set_temperature_with_new_connection(target_temp):

    log(f"PLC新規接続開始: {target_temp:.1f}℃")

    session = 0

    with socket.create_connection(
        (PLC_IP, PLC_PORT),
        timeout=5
    ) as sock:

        sock.settimeout(5)

        try:
            # 🔑 セッション登録
            log("🟡 STEP 1: セッション登録開始")

            session = register_session(sock)

            log(f"🟢 STEP 1: セッション登録成功 session={session}")

            # ✏️ 温度書き込み
            log("🟡 STEP 2: 温度書き込み開始")

            write_temperature(sock, session, target_temp)

            log("🟢 STEP 2: 温度書き込み成功")

            # 📖 温度読み戻し
            log("🟡 STEP 3: 温度読み戻し開始")

            actual = read_temperature(sock, session)

            log(f"🟢 STEP 3: 温度読み戻し成功 actual={actual}")

            # 🔍 値の検証
            log("🟡 STEP 4: 温度検証開始")

            if not math.isclose(
                actual,
                target_temp,
                rel_tol=0,
                abs_tol=0.001
            ):
                raise RuntimeError(
                    f"読み戻し不一致: 予定={target_temp}, 実際={actual}"
                )

            save_log(target_temp, actual)

            log("🟢 温度設定処理完了")

            return actual

        finally:
            # 🔒 セッション解除
            if session:
                try:
                    log("🟡 STEP 5: セッション解除開始")

                    sock.sendall(
                        make_header(0x0066, b"", session)
                    )

                    log("🟢 STEP 5: セッション解除送信成功")

                except OSError as e:
                    log(f"🔴 STEP 5: セッション解除失敗: {repr(e)}")

# 🚀 メイン処理
def main():

    # 🌡️ 初期温度は最低温度より1℃低くする
    current_temp = MIN_TEMP - TEMP_STEP
    direction = 1

    log("PLC温度スケジューラー起動")
    log(f"温度範囲: {MIN_TEMP}℃ ～ {MAX_TEMP}℃")
    log(f"初期温度: {current_temp}℃")
    log(f"変更間隔: {INTERVAL_SECONDS}秒")

    # 🌡️ 起動時の温度設定
    set_temperature_with_new_connection(current_temp)

    log("初期設定確認完了")

    # ⏰ 毎時00分に温度変更
    while True:

        # 🕒 現在時刻を取得
        now = datetime.now().astimezone()

        # 🕒 次の00分を計算
        next_time = (
            now.replace(
                minute=0,
                second=0,
                microsecond=0
            )
            + timedelta(hours=1)
        )

        # ⏳ 次回変更までの待機時間
        remaining = (next_time - now).total_seconds()

        log(f"次回変更予定: {next_time.isoformat()}")
        log(f"待機時間: {remaining:.1f}秒")

        time.sleep(remaining)

        # 🌡️ 次の温度を計算
        current_temp, direction = get_next_temperature(
            current_temp,
            direction
        )

        log(f"次回設定温度: {current_temp:.1f}℃")
        # 🔌 新規接続して温度変更
        set_temperature_with_new_connection(current_temp)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        log("Ctrl+Cを検出。プログラムを停止します")
    except Exception as e:
        log(f"🔴 エラー: {e}")
