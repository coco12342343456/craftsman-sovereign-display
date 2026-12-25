"""Direct Windows Bluetooth OBEX Object Push (OPP 0x1105) client.

Zero external dependencies: uses Windows ws2_32.dll AF_BTH + BTHPROTO_RFCOMM.
MIT License — Copyright (c) 2026 jk / jksakkiw (Team Craftsman)
"""
import ctypes
import os
import struct
import sys

AF_BTH = 32
SOCK_STREAM = 1
BTHPROTO_RFCOMM = 3
SOL_SOCKET = 0xFFFF
SO_RCVTIMEO = 0x1006
SO_SNDTIMEO = 0x1005
INVALID_SOCKET = ctypes.c_uint64(-1).value if ctypes.sizeof(ctypes.c_void_p) == 8 else 0xFFFFFFFF

ws2 = ctypes.WinDLL("ws2_32", use_last_error=True)

class WSADATA(ctypes.Structure):
    _fields_ = [("data", ctypes.c_byte * 408)]

ws2.WSAStartup.argtypes = [ctypes.c_uint16, ctypes.POINTER(WSADATA)]
ws2.WSAStartup.restype = ctypes.c_int
ws2.WSACleanup.argtypes = []
ws2.WSACleanup.restype = ctypes.c_int
ws2.WSAGetLastError.argtypes = []
ws2.WSAGetLastError.restype = ctypes.c_int
ws2.socket.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_int]
ws2.socket.restype = ctypes.c_size_t
ws2.connect.argtypes = [ctypes.c_size_t, ctypes.c_void_p, ctypes.c_int]
ws2.connect.restype = ctypes.c_int
ws2.send.argtypes = [ctypes.c_size_t, ctypes.c_char_p, ctypes.c_int, ctypes.c_int]
ws2.send.restype = ctypes.c_int
ws2.recv.argtypes = [ctypes.c_size_t, ctypes.c_char_p, ctypes.c_int, ctypes.c_int]
ws2.recv.restype = ctypes.c_int
ws2.setsockopt.argtypes = [ctypes.c_size_t, ctypes.c_int, ctypes.c_int, ctypes.c_void_p, ctypes.c_int]
ws2.setsockopt.restype = ctypes.c_int
ws2.closesocket.argtypes = [ctypes.c_size_t]
ws2.closesocket.restype = ctypes.c_int


def pack_sockaddr_bth(bt_addr: int, port: int = 0) -> bytes:
    # OBEX Object Push Profile UUID: {00001105-0000-1000-8000-00805F9B34FB}
    return struct.pack(
        "<HQIHH8BI",
        AF_BTH,
        bt_addr,
        0x00001105,
        0x0000,
        0x1000,
        0x80, 0x00, 0x00, 0x80, 0x5F, 0x9B, 0x34, 0xFB,
        port,
    )


def send_all(sock: int, data: bytes) -> None:
    view = memoryview(data)
    sent = 0
    while sent < len(data):
        n = ws2.send(sock, bytes(view[sent:]), len(data) - sent, 0)
        if n <= 0:
            raise OSError(f"send failed (WSA={ws2.WSAGetLastError()})")
        sent += n


def recv_exact(sock: int, length: int) -> bytes:
    buf = bytearray()
    while len(buf) < length:
        chunk = ctypes.create_string_buffer(length - len(buf))
        n = ws2.recv(sock, chunk, length - len(buf), 0)
        if n <= 0:
            raise OSError(f"recv failed (n={n}, WSA={ws2.WSAGetLastError()})")
        buf.extend(chunk.raw[:n])
    return bytes(buf)


def recv_obex_pkt(sock: int) -> tuple[int, bytes]:
    hdr = recv_exact(sock, 3)
    code, pkt_len = struct.unpack(">BH", hdr)
    body = recv_exact(sock, pkt_len - 3) if pkt_len > 3 else b""
    return code, body


def obex_push(bt_addr_hex: str, file_path: str) -> None:
    bt_addr = int(bt_addr_hex.replace(":", "").replace("-", ""), 16)
    filename = os.path.basename(file_path)
    with open(file_path, "rb") as f:
        payload = f.read()
    total = len(payload)

    wsa = WSADATA()
    rc = ws2.WSAStartup(0x0202, ctypes.byref(wsa))
    if rc != 0:
        raise OSError(f"WSAStartup failed: {rc}")

    sock = INVALID_SOCKET
    try:
        sock = ws2.socket(AF_BTH, SOCK_STREAM, BTHPROTO_RFCOMM)
        if sock == INVALID_SOCKET:
            raise OSError(f"socket(AF_BTH) failed (WSA={ws2.WSAGetLastError()})")

        timeout_ms = ctypes.c_uint32(90_000)
        ws2.setsockopt(sock, SOL_SOCKET, SO_RCVTIMEO, ctypes.byref(timeout_ms), 4)
        ws2.setsockopt(sock, SOL_SOCKET, SO_SNDTIMEO, ctypes.byref(timeout_ms), 4)

        sa = pack_sockaddr_bth(bt_addr, port=0)
        print(f"Connecting OBEX OPP (0x1105) -> {bt_addr_hex} ...", flush=True)
        if ws2.connect(sock, sa, len(sa)) != 0:
            raise OSError(f"connect() failed (WSA={ws2.WSAGetLastError()})")
        print("RFCOMM connected!", flush=True)

        # 1) OBEX CONNECT
        conn_pkt = struct.pack(">BHBBH", 0x80, 7, 0x10, 0x00, 0x2000)
        send_all(sock, conn_pkt)
        code, body = recv_obex_pkt(sock)
        if code != 0xA0 or len(body) < 4:
            raise RuntimeError(f"OBEX CONNECT rejected: 0x{code:02X}")
        srv_ver, srv_flags, max_pkt = struct.unpack(">BBH", body[:4])
        print(f"OBEX CONNECTED (ver=0x{srv_ver:02X}, max_pkt={max_pkt})", flush=True)

        # 2) OBEX PUT headers (Name + Length) + Body chunks
        name_bytes = (filename + "\x00").encode("utf-16-be")
        hdr_name = struct.pack(">BH", 0x01, 3 + len(name_bytes)) + name_bytes
        hdr_len = struct.pack(">BI", 0xC3, total)

        pkt_cap = max(255, min(max_pkt, 8192))
        offset = 0
        first = True
        sent_chunks = 0

        print(f"Pushing '{filename}' ({total} bytes) — waiting for projector Accept if prompted...", flush=True)
        while True:
            headers = (hdr_name + hdr_len) if first else b""
            first = False
            avail = pkt_cap - 3 - len(headers) - 3
            if avail <= 0:
                raise RuntimeError("OBEX max_pkt too small for headers")
            chunk = payload[offset : offset + avail]
            offset += len(chunk)
            is_final = offset >= total

            body_tag = 0x49 if is_final else 0x48
            body_hdr = struct.pack(">BH", body_tag, 3 + len(chunk)) + chunk
            opcode = 0x82 if is_final else 0x02
            pkt_body = headers + body_hdr
            pkt = struct.pack(">BH", opcode, 3 + len(pkt_body)) + pkt_body
            send_all(sock, pkt)

            code, _ = recv_obex_pkt(sock)
            sent_chunks += 1
            if is_final:
                if code != 0xA0:
                    raise RuntimeError(f"OBEX PUT FINAL failed: 0x{code:02X}")
                print(f"TRANSFER COMPLETE: {filename} ({total} bytes, {sent_chunks} pkts, OK=0xA0)", flush=True)
                break
            else:
                if code != 0x90:
                    raise RuntimeError(f"OBEX PUT rejected at chunk {sent_chunks}: 0x{code:02X}")
                if sent_chunks == 1:
                    print("Projector ACCEPTED transfer! Streaming...", flush=True)

        # 3) OBEX DISCONNECT
        send_all(sock, struct.pack(">BH", 0x81, 3))
        try:
            recv_obex_pkt(sock)
        except Exception:
            pass
    finally:
        if sock != INVALID_SOCKET:
            ws2.closesocket(sock)
        ws2.WSACleanup()


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python bt_obex_push.py <BT_MAC> <FILE_PATH>")
        sys.exit(2)
    obex_push(sys.argv[1], sys.argv[2])
