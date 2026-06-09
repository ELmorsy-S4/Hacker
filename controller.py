#!/usr/bin/env python3
"""
ELmorsy ADB Controller - Control your Android phone via ADB over WiFi
"""

import subprocess, json, sys, os, time, random
from datetime import datetime

# Colors
R    = "\033[0;31m"
G    = "\033[0;32m"
Y    = "\033[0;33m"
B    = "\033[0;34m"
M    = "\033[0;35m"
C    = "\033[0;36m"
W    = "\033[1;37m"
DIM  = "\033[2m"
BOLD = "\033[1m"
RST  = "\033[0m"
RED_B  = "\033[1;31m"
CYN_B  = "\033[1;36m"
GRN_B  = "\033[1;32m"
YLW_B  = "\033[1;33m"

LOGO = [
    "  ███████╗██╗     ███╗   ███╗ ██████╗ ██████╗ ███████╗██╗   ██╗",
    "  ██╔════╝██║     ████╗ ████║██╔═══██╗██╔══██╗██╔════╝╚██╗ ██╔╝",
    "  █████╗  ██║     ██╔████╔██║██║   ██║██████╔╝███████╗ ╚████╔╝ ",
    "  ██╔══╝  ██║     ██║╚██╔╝██║██║   ██║██╔══██╗╚════██║  ╚██╔╝  ",
    "  ███████╗███████╗██║ ╚═╝ ██║╚██████╔╝██║  ██║███████║   ██║   ",
    "  ╚══════╝╚══════╝╚═╝     ╚═╝ ╚═════╝ ╚═╝  ╚═╝╚══════╝   ╚═╝   ",
]
GRADIENT = [CYN_B, CYN_B, C, C, DIM+C, DIM+C]

DEVICE_IP = None

# ═══════════════════════════════════════
#              Helpers
# ═══════════════════════════════════════

def run(cmd, capture=True):
    try:
        if capture:
            r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
            return r.stdout.strip(), r.returncode
        else:
            subprocess.run(cmd, shell=True, timeout=30)
            return "", 0
    except subprocess.TimeoutExpired:
        return "timeout", 1
    except Exception as e:
        return str(e), 1

def adb(cmd):
    global DEVICE_IP
    if DEVICE_IP:
        return run(f"adb -s {DEVICE_IP} {cmd}")
    return run(f"adb {cmd}")

def typing_effect(text, delay=0.018):
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def animate_banner():
    os.system("clear")
    sys.stdout.write(f"\n  {DIM+C}")
    for _ in range(64):
        sys.stdout.write(random.choice(["▓","▒","░","█","▄","▀"]))
        sys.stdout.flush()
        time.sleep(0.004)
    sys.stdout.write(RST + "\r  " + " "*64 + "\r")
    sys.stdout.flush()
    print()
    for i, line in enumerate(LOGO):
        print(f"{GRADIENT[i]}{line}{RST}")
        time.sleep(0.04)
    print()
    typing_effect(f"  {DIM}{'·'*64}{RST}", delay=0.004)
    typing_effect(f"  {Y}  Android Remote Control via ADB over WiFi{RST}", delay=0.015)
    typing_effect(f"  {DIM}{'·'*64}{RST}", delay=0.004)
    print()
    lines = [
        f"  {DIM}╔{'═'*58}╗{RST}",
        f"  {DIM}║{RST}  {CYN_B}ELmorsy ADB Controller v1.0{RST}{' '*30}{DIM}║{RST}",
        f"  {DIM}║{RST}  {DIM}Author  :{RST} {W}Dr. Mohamed ELmorsy{RST}{' '*30}{DIM}║{RST}",
        f"  {DIM}║{RST}  {DIM}Mode    :{RST} {G}ADB over WiFi{RST}{' '*36}{DIM}║{RST}",
        f"  {DIM}║{RST}  {DIM}Python  :{RST} {Y}{sys.version.split()[0]}{RST}{' '*(49-len(sys.version.split()[0]))}{DIM}║{RST}",
        f"  {DIM}╚{'═'*58}╝{RST}",
    ]
    for line in lines:
        print(line)
        time.sleep(0.04)
    print()

def banner():
    os.system("clear")
    print()
    for i, line in enumerate(LOGO):
        print(f"{GRADIENT[i]}{line}{RST}")
    print()
    status = f"{GRN_B}Connected: {DEVICE_IP}{RST}" if DEVICE_IP else f"{R}Not Connected{RST}"
    print(f"  {DIM}{'·'*64}{RST}")
    print(f"  {Y}  ELmorsy ADB Controller  {DIM}|{RST}  {status}")
    print(f"  {DIM}{'·'*64}{RST}")
    print()

def menu_header(title, icon="◈"):
    print(f"\n  {DIM+C}╔{'═'*50}╗{RST}")
    pad = 47 - len(title)
    print(f"  {DIM+C}║{RST}  {icon}  {W}{BOLD}{title}{RST}{' '*pad}{DIM+C}║{RST}")
    print(f"  {DIM+C}╚{'═'*50}╝{RST}\n")

SEP = f"  {DIM}{'─'*62}{RST}"
def success(m): print(f"\n  {GRN_B}[+]{RST} {G}{m}{RST}")
def error(m):   print(f"\n  {RED_B}[!]{RST} {R}{m}{RST}")
def info(m):    print(f"\n  {CYN_B}[i]{RST} {C}{m}{RST}")
def warn(m):    print(f"\n  {YLW_B}[*]{RST} {Y}{m}{RST}")
def pause():
    print(f"\n{SEP}")
    input(f"  {DIM}  Enter to go back...{RST}  ")

# ═══════════════════════════════════════
#         Connection Manager
# ═══════════════════════════════════════

def connect_device():
    global DEVICE_IP
    menu_header("Connect to Device", "🔌")

    # Show current devices
    out, _ = run("adb devices")
    print(f"  {W}Current devices:{RST}")
    print(f"{SEP}")
    lines = out.strip().split("\n")[1:]
    devices = [l for l in lines if l.strip() and "offline" not in l]
    if devices:
        for i, d in enumerate(devices, 1):
            print(f"  {CYN_B}[{i}]{RST}  {W}{d}{RST}")
    else:
        print(f"  {DIM}  No devices found{RST}")
    print(f"{SEP}\n")

    print(f"  {CYN_B}[1]{RST}  Connect to new device (IP)")
    print(f"  {CYN_B}[2]{RST}  Pair new device (first time)")
    print(f"  {CYN_B}[3]{RST}  Use already connected device")
    print(f"  {CYN_B}[4]{RST}  Disconnect")

    choice = input(f"\n  {Y}  Choose: {RST}").strip()

    if choice == "1":
        ip = input(f"  {Y}  Device IP:Port (e.g. 192.168.1.7:44657): {RST}").strip()
        info(f"Connecting to {ip}...")
        out, code = run(f"adb connect {ip}")
        if "connected" in out.lower():
            DEVICE_IP = ip
            success(f"Connected to {ip}")
        else:
            error(f"Failed: {out}")

    elif choice == "2":
        ip = input(f"  {Y}  Pairing IP:Port: {RST}").strip()
        code_input = input(f"  {Y}  Pairing code: {RST}").strip()
        out, rc = run(f"adb pair {ip} {code_input}")
        if rc == 0 or "successfully" in out.lower():
            success("Paired! Now connect:")
            ip2 = input(f"  {Y}  Connection IP:Port: {RST}").strip()
            out2, _ = run(f"adb connect {ip2}")
            if "connected" in out2.lower():
                DEVICE_IP = ip2
                success(f"Connected to {ip2}")
            else:
                error(f"Failed: {out2}")
        else:
            error(f"Pairing failed: {out}")

    elif choice == "3":
        if devices:
            if len(devices) == 1:
                DEVICE_IP = devices[0].split()[0]
                success(f"Using {DEVICE_IP}")
            else:
                idx = input(f"  {Y}  Choose number: {RST}").strip()
                try:
                    DEVICE_IP = devices[int(idx)-1].split()[0]
                    success(f"Using {DEVICE_IP}")
                except:
                    error("Invalid choice")
        else:
            error("No devices connected")

    elif choice == "4":
        if DEVICE_IP:
            run(f"adb disconnect {DEVICE_IP}")
            DEVICE_IP = None
            success("Disconnected")
        else:
            warn("No active connection")

    pause()

# ═══════════════════════════════════════
#           Phone Controls
# ═══════════════════════════════════════

def check_connected():
    if not DEVICE_IP:
        error("No device connected! Connect first.")
        pause()
        return False
    return True

# --- Screen ---
def screen_on():
    menu_header("Screen Control", "📱")
    print(f"  {CYN_B}[1]{RST}  Turn screen ON")
    print(f"  {CYN_B}[2]{RST}  Turn screen OFF")
    print(f"  {CYN_B}[3]{RST}  Unlock screen")
    print(f"  {CYN_B}[4]{RST}  Screenshot")
    choice = input(f"\n  {Y}  Choose: {RST}").strip()
    if choice == "1":
        adb("shell input keyevent 224")
        success("Screen ON")
    elif choice == "2":
        adb("shell input keyevent 223")
        success("Screen OFF")
    elif choice == "3":
        adb("shell input keyevent 82")
        success("Unlock sent")
    elif choice == "4":
        ts = datetime.now().strftime('%Y%m%d_%H%M%S')
        adb(f"shell screencap -p /sdcard/ELmorsy_screen_{ts}.png")
        adb(f"pull /sdcard/ELmorsy_screen_{ts}.png /sdcard/ELmorsy_screen_{ts}.png")
        success(f"Screenshot saved: ELmorsy_screen_{ts}.png")
    pause()

# --- Calls ---
def make_call():
    menu_header("Make a Call", "📞")
    number = input(f"  {Y}  Phone number: {RST}").strip()
    if not number: error("Empty number!"); pause(); return
    adb(f'shell am start -a android.intent.action.CALL -d tel:{number}')
    success(f"Calling {number}...")
    pause()

def send_sms():
    menu_header("Send SMS", "💬")
    number = input(f"  {Y}  Recipient: {RST}").strip()
    if not number: error("Empty number!"); pause(); return
    msg = input(f"  {Y}  Message: {RST}").strip()
    if not msg: error("Empty message!"); pause(); return
    adb(f'shell am start -a android.intent.action.SENDTO -d sms:{number} --es sms_body "{msg}" --ez exit_on_sent true')
    success("SMS app opened with message ready")
    pause()

# --- Volume ---
def volume_control():
    menu_header("Volume Control", "🔉")
    print(f"  {CYN_B}[1]{RST}  Volume UP")
    print(f"  {CYN_B}[2]{RST}  Volume DOWN")
    print(f"  {CYN_B}[3]{RST}  Mute")
    print(f"  {CYN_B}[4]{RST}  Max volume")
    choice = input(f"\n  {Y}  Choose: {RST}").strip()
    if choice == "1":
        for _ in range(3): adb("shell input keyevent 24")
        success("Volume UP x3")
    elif choice == "2":
        for _ in range(3): adb("shell input keyevent 25")
        success("Volume DOWN x3")
    elif choice == "3":
        adb("shell input keyevent 164")
        success("Muted")
    elif choice == "4":
        for _ in range(15): adb("shell input keyevent 24")
        success("Max volume set")
    pause()

# --- Apps ---
def open_app():
    menu_header("Open App", "📲")
    apps = {
        "1": ("WhatsApp",  "com.whatsapp"),
        "2": ("YouTube",   "com.google.android.youtube"),
        "3": ("Camera",    "android.media.action.IMAGE_CAPTURE"),
        "4": ("Settings",  "android.settings.SETTINGS"),
        "5": ("Chrome",    "com.android.chrome"),
        "6": ("Gallery",   "com.google.android.apps.photos"),
        "7": ("Custom package", None),
    }
    for k, (name, _) in apps.items():
        print(f"  {CYN_B}[{k}]{RST}  {name}")
    choice = input(f"\n  {Y}  Choose: {RST}").strip()
    if choice in apps:
        name, pkg = apps[choice]
        if choice == "7":
            pkg = input(f"  {Y}  Package name: {RST}").strip()
            name = pkg
        if "." in str(pkg):
            adb(f"shell monkey -p {pkg} -c android.intent.category.LAUNCHER 1")
        else:
            adb(f"shell am start -a {pkg}")
        success(f"Opening {name}...")
    pause()

def list_apps():
    menu_header("Installed Apps", "📋")
    print(f"  {CYN_B}[1]{RST}  All apps")
    print(f"  {CYN_B}[2]{RST}  User-installed only")
    choice = input(f"\n  {Y}  Choose: {RST}").strip()
    flag = "-3" if choice == "2" else ""
    out, code = adb(f"shell pm list packages {flag}")
    if code == 0 and out:
        pkgs = [l.replace("package:","") for l in out.split("\n") if l.strip()]
        search = input(f"  {Y}  Search (leave empty for all): {RST}").strip().lower()
        print(f"\n{SEP}")
        count = 0
        for p in pkgs:
            if search and search not in p.lower(): continue
            print(f"  {DIM}▸{RST} {p}")
            count += 1
        print(f"{SEP}")
        info(f"Showing {count} apps")
    else:
        error("Failed to get apps")
    pause()

# --- Files ---
def file_manager():
    menu_header("File Manager", "📁")
    print(f"  {CYN_B}[1]{RST}  List files on phone")
    print(f"  {CYN_B}[2]{RST}  Pull file from phone to tab")
    print(f"  {CYN_B}[3]{RST}  Push file from tab to phone")
    print(f"  {CYN_B}[4]{RST}  Delete file on phone")
    choice = input(f"\n  {Y}  Choose: {RST}").strip()
    if choice == "1":
        path = input(f"  {Y}  Path (default /sdcard/): {RST}").strip() or "/sdcard/"
        out, code = adb(f"shell ls {path}")
        if code == 0:
            print(f"\n{SEP}")
            for f in out.split("\n"):
                if f.strip(): print(f"  {DIM}▸{RST} {f}")
        else:
            error(f"Failed: {out}")
    elif choice == "2":
        src = input(f"  {Y}  Phone path: {RST}").strip()
        dst = input(f"  {Y}  Tab path (default ./): {RST}").strip() or "./"
        out, code = adb(f"pull {src} {dst}")
        success(f"Pulled to {dst}") if code == 0 else error(f"Failed: {out}")
    elif choice == "3":
        src = input(f"  {Y}  Tab path: {RST}").strip()
        dst = input(f"  {Y}  Phone path (default /sdcard/): {RST}").strip() or "/sdcard/"
        out, code = adb(f"push {src} {dst}")
        success(f"Pushed to {dst}") if code == 0 else error(f"Failed: {out}")
    elif choice == "4":
        path = input(f"  {Y}  File path on phone: {RST}").strip()
        confirm = input(f"  {R}  Confirm delete? (y/n): {RST}").strip().lower()
        if confirm == "y":
            out, code = adb(f"shell rm {path}")
            success("Deleted!") if code == 0 else error(f"Failed: {out}")
    pause()

# --- Device Info ---
def device_info():
    menu_header("Device Info", "📊")
    checks = [
        ("Model",       "shell getprop ro.product.model"),
        ("Android",     "shell getprop ro.build.version.release"),
        ("Brand",       "shell getprop ro.product.brand"),
        ("Battery",     "shell dumpsys battery | grep level"),
        ("Storage",     "shell df /sdcard | tail -1"),
        ("RAM",         "shell cat /proc/meminfo | grep MemAvailable"),
        ("IP Address",  "shell ip addr show wlan0 | grep 'inet '"),
        ("Screen Size", "shell wm size"),
        ("Screen DPI",  "shell wm density"),
    ]
    print(f"{SEP}")
    for label, cmd in checks:
        out, code = adb(cmd)
        if out:
            val = out.strip().split("\n")[0]
            print(f"  {DIM}{label:<14}:{RST}  {W}{val}{RST}")
    print(f"{SEP}")
    pause()

# --- Input ---
def send_input():
    menu_header("Send Input", "⌨️")
    print(f"  {CYN_B}[1]{RST}  Type text")
    print(f"  {CYN_B}[2]{RST}  Press key")
    print(f"  {CYN_B}[3]{RST}  Swipe")
    print(f"  {CYN_B}[4]{RST}  Tap on screen")
    choice = input(f"\n  {Y}  Choose: {RST}").strip()
    if choice == "1":
        text = input(f"  {Y}  Text to type: {RST}").strip()
        adb(f'shell input text "{text}"')
        success(f"Typed: {text}")
    elif choice == "2":
        keys = {
            "1": ("Home",   3),
            "2": ("Back",   4),
            "3": ("Menu",  82),
            "4": ("Power", 26),
            "5": ("Enter", 66),
            "6": ("Vol+",  24),
            "7": ("Vol-",  25),
        }
        for k, (n, _) in keys.items(): print(f"  {CYN_B}[{k}]{RST}  {n}")
        k = input(f"\n  {Y}  Choose: {RST}").strip()
        if k in keys:
            adb(f"shell input keyevent {keys[k][1]}")
            success(f"Pressed {keys[k][0]}")
    elif choice == "3":
        print(f"  {DIM}Format: x1 y1 x2 y2 duration_ms{RST}")
        coords = input(f"  {Y}  Coords (e.g. 500 1000 500 300 300): {RST}").strip()
        adb(f"shell input swipe {coords}")
        success("Swiped!")
    elif choice == "4":
        coords = input(f"  {Y}  Coords (e.g. 540 960): {RST}").strip()
        adb(f"shell input tap {coords}")
        success(f"Tapped at {coords}")
    pause()

# --- Torch ---
def torch():
    menu_header("Flashlight", "🔦")
    print(f"  {CYN_B}[1]{RST}  Turn ON")
    print(f"  {CYN_B}[2]{RST}  Turn OFF")
    choice = input(f"\n  {Y}  Choose: {RST}").strip()
    if choice == "1":
        adb("shell cmd flashlight on 2>/dev/null || settings put system flashlight_enabled 1")
        success("Flashlight ON!")
    elif choice == "2":
        adb("shell cmd flashlight off 2>/dev/null || settings put system flashlight_enabled 0")
        success("Flashlight OFF!")
    pause()

# --- Custom ADB ---
def custom_adb():
    menu_header("Custom ADB Command", "⚙️")
    info(f"Example: {W}shell getprop ro.product.model{RST}")
    cmd = input(f"  {Y}  Command (without 'adb'): {RST}").strip()
    if not cmd: return
    out, code = adb(cmd)
    print(f"\n{SEP}")
    if out: print(f"\n{out}\n")
    success("Done") if code == 0 else error(f"Exit code: {code}")
    pause()

# ═══════════════════════════════════════
#                Menus
# ═══════════════════════════════════════

MENUS = {
    "main": {
        "title": "Main Menu", "icon": "◈",
        "items": [
            ("🔌  Connect / Manage Device",   "connect"),
            ("📱  Screen Control",             "screen"),
            ("📞  Calls & SMS",               "calls"),
            ("🔉  Volume Control",             volume_control),
            ("📲  Open App",                   open_app),
            ("📋  List Apps",                  list_apps),
            ("📁  File Manager",               file_manager),
            ("📊  Device Info",                device_info),
            ("⌨️   Send Input / Keys",          send_input),
            ("🔦  Flashlight",                 torch),
            ("⚙️   Custom ADB Command",         custom_adb),
            ("🚪  Exit",                       "exit"),
        ]
    },
    "connect": {
        "title": "Device Connection", "icon": "🔌",
        "items": [
            ("🔗  Connect / Pair Device",  connect_device),
            ("↩️   Back",                  "back"),
        ]
    },
    "screen": {
        "title": "Screen Control", "icon": "📱",
        "items": [
            ("💡  Screen ON/OFF/Unlock",   screen_on),
            ("↩️   Back",                  "back"),
        ]
    },
    "calls": {
        "title": "Calls & SMS", "icon": "📞",
        "items": [
            ("📞  Make a Call",    make_call),
            ("💬  Send SMS",       send_sms),
            ("↩️   Back",          "back"),
        ]
    },
}

def show_menu(key):
    menu = MENUS[key]
    while True:
        banner()
        menu_header(menu["title"], menu["icon"])
        items = menu["items"]
        for i, (label, _) in enumerate(items, 1):
            is_exit = label.startswith("↩") or label.startswith("🚪")
            nc = DIM+C if is_exit else CYN_B
            lc = DIM   if is_exit else W
            print(f"  {nc}[{i}]{RST}  {lc}{label}{RST}")
        print(f"\n{SEP}")
        choice = input(f"  {Y}  Choose: {RST}").strip()
        try:
            idx = int(choice) - 1
            label, action = items[idx]
        except (ValueError, IndexError):
            continue

        if action == "back":  return "back"
        if action == "exit":  return "exit"
        if action in MENUS:
            r = show_menu(action)
            if r == "exit": return "exit"
        elif action == connect_device:
            connect_device()
        elif callable(action):
            if not check_connected(): continue
            action()

def main():
    animate_banner()
    time.sleep(0.3)

    # Auto-detect connected device
    out, _ = run("adb devices")
    lines = [l for l in out.split("\n")[1:] if l.strip() and "offline" not in l]
    if lines:
        global DEVICE_IP
        DEVICE_IP = lines[0].split()[0]
        info(f"Auto-detected: {W}{DEVICE_IP}{RST}")
        time.sleep(1)

    result = show_menu("main")
    os.system("clear")
    print()
    for i, line in enumerate(LOGO):
        print(f"{GRADIENT[i]}{line}{RST}")
    print(f"\n  {GRN_B}Goodbye! -- ELmorsy{RST}\n")

if __name__ == "__main__":
    main()
