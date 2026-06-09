#!/usr/bin/env python3
"""
ELmorsy Phone Controller - أداة التحكم الكامل في الهاتف
"""

import subprocess, json, sys, os, time, random
from datetime import datetime

# ═══════════════════════════════════════
#                 ألوان
# ═══════════════════════════════════════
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
BLU_B  = "\033[1;34m"
MAG_B  = "\033[1;35m"

# ═══════════════════════════════════════
#              ASCII Art Banner
# ═══════════════════════════════════════

LOGO = [
    "███████╗██╗     ███╗   ███╗ ██████╗ ██████╗ ███████╗██╗   ██╗",
    "██╔════╝██║     ████╗ ████║██╔═══██╗██╔══██╗██╔════╝╚██╗ ██╔╝",
    "█████╗  ██║     ██╔████╔██║██║   ██║██████╔╝███████╗ ╚████╔╝ ",
    "██╔══╝  ██║     ██║╚██╔╝██║██║   ██║██╔══██╗╚════██║  ╚██╔╝  ",
    "███████╗███████╗██║ ╚═╝ ██║╚██████╔╝██║  ██║███████║   ██║   ",
    "╚══════╝╚══════╝╚═╝     ╚═╝ ╚═════╝ ╚═╝  ╚═╝╚══════╝   ╚═╝   ",
]

GRADIENT = [CYN_B, CYN_B, C, C, DIM+C, DIM+C]

INFO_LINES = [
    f"  {DIM}╔{'═'*60}╗{RST}",
    f"  {DIM}║{RST}  {CYN_B}⚡ Phone Controller v2.0{RST}{' '*34}{DIM}║{RST}",
    f"  {DIM}║{RST}  {DIM}Author  :{RST} {W}Dr. Mohamed ELmorsy{RST}{' '*32}{DIM}║{RST}",
    f"  {DIM}║{RST}  {DIM}Platform:{RST} {G}Android / Termux:API{RST}{' '*31}{DIM}║{RST}",
    f"  {DIM}║{RST}  {DIM}Python  :{RST} {Y}{sys.version.split()[0]}{RST}{' '*(51-len(sys.version.split()[0]))}{DIM}║{RST}",
    f"  {DIM}╚{'═'*60}╝{RST}",
]

SEPARATOR = f"  {DIM}{'─'*64}{RST}"


def typing_effect(text, delay=0.018):
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    print()


def animate_banner():
    os.system("clear")
    # Glitch intro line
    glitch_chars = ["▓", "▒", "░", "█", "▄", "▀"]
    sys.stdout.write(f"\n  {DIM+C}")
    for _ in range(62):
        sys.stdout.write(random.choice(glitch_chars))
        sys.stdout.flush()
        time.sleep(0.005)
    sys.stdout.write(RST + "\r  " + " "*62 + "\r")
    sys.stdout.flush()

    # Print logo with gradient + fade-in
    print()
    for i, line in enumerate(LOGO):
        color = GRADIENT[i % len(GRADIENT)]
        print(f"  {color}{line}{RST}")
        time.sleep(0.04)

    # Subtitle typing
    print()
    typing_effect(f"  {DIM}{'·'*64}{RST}", delay=0.005)
    time.sleep(0.1)
    typing_effect(f"  {Y}  📱 Android Remote Control via Termux:API{RST}", delay=0.015)
    typing_effect(f"  {DIM}{'·'*64}{RST}", delay=0.005)
    print()

    # Info box
    for line in INFO_LINES:
        print(line)
        time.sleep(0.04)
    print()


def banner():
    os.system("clear")
    print()
    for i, line in enumerate(LOGO):
        color = GRADIENT[i % len(GRADIENT)]
        print(f"  {color}{line}{RST}")
    print()
    print(f"  {DIM}{'·'*64}{RST}")
    print(f"  {Y}  📱 ELmorsy Phone Controller  {DIM}│{RST}  {DIM}Termux:API{RST}")
    print(f"  {DIM}{'·'*64}{RST}")
    print()


def menu_header(title, icon="◈"):
    print(f"\n  {DIM+C}╔{'═'*50}╗{RST}")
    print(f"  {DIM+C}║{RST}  {icon}  {W}{BOLD}{title}{RST}{' '*(47-len(title))}{DIM+C}║{RST}")
    print(f"  {DIM+C}╚{'═'*50}╝{RST}\n")


def success(msg): print(f"\n  {GRN_B}[✔]{RST} {G}{msg}{RST}")
def error(msg):   print(f"\n  {RED_B}[✘]{RST} {R}{msg}{RST}")
def info(msg):    print(f"\n  {CYN_B}[i]{RST} {C}{msg}{RST}")
def warn(msg):    print(f"\n  {YLW_B}[!]{RST} {Y}{msg}{RST}")
def step(msg):    print(f"  {DIM}»{RST} {msg}")


def pause():
    print(f"\n{SEPARATOR}")
    input(f"  {DIM}  ↩  اضغط Enter للرجوع...{RST}  ")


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


def check_termux_api():
    out, code = run("termux-battery-status")
    if code != 0 or "not found" in out.lower():
        os.system("clear")
        print(f"\n  {RED_B}╔══════════════════════════════════╗{RST}")
        print(f"  {RED_B}║  ❌  Termux:API غير مثبت!        ║{RST}")
        print(f"  {RED_B}╚══════════════════════════════════╝{RST}")
        print(f"\n  {Y}الحل:{RST}")
        step(f"{G}pkg install termux-api{RST}")
        step(f"{G}ثم ثبّت تطبيق Termux:API من F-Droid{RST}")
        print()
        sys.exit(1)


# ═══════════════════════════════════════
#         الاتصال والرسائل
# ═══════════════════════════════════════

def make_call():
    menu_header("إجراء مكالمة", "📞")
    number = input(f"  {Y}  رقم الهاتف :{RST} ").strip()
    if not number: error("رقم فارغ!"); pause(); return
    out, code = run(f'termux-telephony-call "{number}"')
    success(f"جاري الاتصال بـ {number}") if code == 0 else error(f"فشل: {out}")
    pause()

def send_sms():
    menu_header("إرسال رسالة SMS", "💬")
    number = input(f"  {Y}  رقم المستقبل :{RST} ").strip()
    if not number: error("رقم فارغ!"); pause(); return
    msg = input(f"  {Y}  نص الرسالة   :{RST} ").strip()
    if not msg: error("رسالة فارغة!"); pause(); return
    out, code = run(f'termux-sms-send -n "{number}" "{msg}"')
    success("تم إرسال الرسالة!") if code == 0 else error(f"فشل: {out}")
    pause()

def read_sms():
    menu_header("قراءة الرسائل", "📩")
    limit = input(f"  {Y}  عدد الرسائل (افتراضي 10) :{RST} ").strip() or "10"
    out, code = run(f"termux-sms-list -l {limit}")
    if code == 0 and out:
        try:
            messages = json.loads(out)
            if not messages: info("لا توجد رسائل."); pause(); return
            print(f"\n{SEPARATOR}")
            for i, m in enumerate(messages, 1):
                sender = m.get("address", "غير معروف")
                body   = m.get("body", "")[:80]
                date   = m.get("received", "")[:16]
                mtype  = m.get("type", "")
                icon   = "📥" if mtype == "inbox" else "📤"
                print(f"\n  {CYN_B}[{i:02d}]{RST} {icon}  {W}{sender}{RST}")
                print(f"       {DIM}{date}{RST}")
                print(f"       {body}")
        except: print(out)
    else: error("تعذّر قراءة الرسائل")
    pause()

def call_log():
    menu_header("سجل المكالمات", "📋")
    limit = input(f"  {Y}  عدد السجلات (افتراضي 10) :{RST} ").strip() or "10"
    out, code = run(f"termux-call-log -l {limit}")
    if code == 0 and out:
        try:
            calls = json.loads(out)
            if not calls: info("لا يوجد سجل."); pause(); return
            tmap = {"INCOMING": f"{G}📥 واردة{RST}", "OUTGOING": f"{C}📤 صادرة{RST}", "MISSED": f"{R}❌ فائتة{RST}"}
            print(f"\n{SEPARATOR}")
            for c in calls:
                number   = c.get("number", "مجهول")
                ctype    = tmap.get(c.get("type",""), c.get("type",""))
                duration = c.get("duration", 0)
                date     = c.get("date","")[:16]
                print(f"  {W}{number:<20}{RST} {ctype:<20}  {DIM}{duration}ث   {date}{RST}")
        except: print(out)
    else: error("تعذّر قراءة السجل")
    pause()

def contacts():
    menu_header("جهات الاتصال", "👥")
    out, code = run("termux-contact-list")
    if code == 0 and out:
        try:
            cl = json.loads(out)
            search = input(f"  {Y}  بحث (فارغ للكل) :{RST} ").strip().lower()
            count = 0
            print(f"\n{SEPARATOR}")
            for c in cl:
                name   = c.get("name","")
                number = c.get("number","")
                if search and search not in name.lower() and search not in number: continue
                print(f"  {C}👤{RST}  {W}{name:<30}{RST}  {DIM}{number}{RST}")
                count += 1
            print(f"\n{SEPARATOR}")
            info(f"عُرض {count} جهة اتصال")
        except: print(out)
    else: error("تعذّر جلب جهات الاتصال")
    pause()

# ═══════════════════════════════════════
#           الكاميرا والوسائط
# ═══════════════════════════════════════

def take_photo():
    menu_header("التقاط صورة", "📸")
    print(f"  {CYN_B}[0]{RST}  كاميرا خلفية")
    print(f"  {CYN_B}[1]{RST}  كاميرا أمامية")
    cam = input(f"\n  {Y}  اختر :{RST} ").strip() or "0"
    camera = "back" if cam == "0" else "front"
    filename = f"/sdcard/ELmorsy_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
    info("جاري الالتقاط...")
    out, code = run(f'termux-camera-photo -c {camera} "{filename}"')
    success(f"تم الحفظ:\n  {W}{filename}{RST}") if code == 0 else error(f"فشل: {out}")
    pause()

def record_audio():
    menu_header("تسجيل صوت", "🎙️")
    duration = input(f"  {Y}  المدة بالثواني (افتراضي 10) :{RST} ").strip() or "10"
    filename = f"/sdcard/ELmorsy_audio_{datetime.now().strftime('%Y%m%d_%H%M%S')}.m4a"
    info(f"جاري التسجيل لمدة {duration} ثانية...")
    for i in range(int(duration), 0, -1):
        sys.stdout.write(f"\r  {R}● REC{RST}  {W}{i:02d}s{RST}  ")
        sys.stdout.flush()
        time.sleep(1)
    print()
    out, code = run(f'termux-microphone-record -d {duration} -f "{filename}"')
    success(f"تم الحفظ: {filename}") if code == 0 else error(f"فشل: {out}")
    pause()

def text_to_speech():
    menu_header("نص إلى كلام (TTS)", "🔊")
    text = input(f"  {Y}  أدخل النص :{RST} ").strip()
    if not text: error("نص فارغ!"); pause(); return
    info("جاري التشغيل...")
    out, code = run(f'termux-tts-speak "{text}"')
    success("تم التشغيل!") if code == 0 else error(f"فشل: {out}")
    pause()

def play_media():
    menu_header("تشغيل ملف صوتي", "🎵")
    path = input(f"  {Y}  مسار الملف :{RST} ").strip()
    if not path: error("مسار فارغ!"); pause(); return
    out, code = run(f'termux-media-player play "{path}"')
    success("جاري التشغيل...") if code == 0 else error(f"فشل: {out}")
    pause()

# ═══════════════════════════════════════
#          المعلومات والحساسات
# ═══════════════════════════════════════

def battery_info():
    menu_header("حالة البطارية", "🔋")
    out, code = run("termux-battery-status")
    if code == 0 and out:
        try:
            data   = json.loads(out)
            level  = data.get("percentage", 0)
            status = data.get("status","?")
            health = data.get("health","?")
            temp   = data.get("temperature","?")
            plug   = data.get("plugged","?")
            filled = int(level / 5)
            empty  = 20 - filled
            color  = GRN_B if level > 50 else YLW_B if level > 20 else RED_B
            bar = f"{color}{'█'*filled}{DIM}{'░'*empty}{RST}"
            print(f"\n  {bar}  {color}{BOLD}{level}%{RST}")
            print(f"\n{SEPARATOR}")
            print(f"  {DIM}الحالة  :{RST}  {W}{status}{RST}")
            print(f"  {DIM}الصحة   :{RST}  {W}{health}{RST}")
            print(f"  {DIM}الحرارة :{RST}  {W}{temp}°C{RST}")
            print(f"  {DIM}الشحن   :{RST}  {W}{plug}{RST}")
        except: print(out)
    else: error("تعذّر قراءة البطارية")
    pause()

def device_info():
    menu_header("معلومات الجهاز", "📱")
    out, _ = run("termux-telephony-deviceinfo")
    if out:
        try:
            data = json.loads(out)
            print(f"  {DIM}IMEI         :{RST}  {W}{data.get('imei','?')}{RST}")
            print(f"  {DIM}المشغل       :{RST}  {W}{data.get('network_operator_name','?')}{RST}")
            print(f"  {DIM}نوع الشبكة  :{RST}  {W}{data.get('data_network_type','?')}{RST}")
        except: pass
    out2, _ = run("termux-wifi-connectioninfo")
    if out2:
        try:
            wifi = json.loads(out2)
            print(f"\n  {CYN_B}📶 WiFi{RST}")
            print(f"  {DIM}الشبكة  :{RST}  {W}{wifi.get('ssid','?')}{RST}")
            print(f"  {DIM}IP      :{RST}  {W}{wifi.get('ip','?')}{RST}")
            print(f"  {DIM}الإشارة :{RST}  {W}{wifi.get('rssi','?')} dBm{RST}")
        except: pass
    pause()

def location():
    menu_header("الموقع الجغرافي", "📍")
    warn("قد يستغرق بضع ثوانٍ...")
    for i in range(3):
        sys.stdout.write(f"\r  {C}{'⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏'[i%10]} جاري تحديد الموقع...{RST}")
        sys.stdout.flush()
        time.sleep(0.3)
    out, code = run("termux-location")
    print()
    if code == 0 and out:
        try:
            data = json.loads(out)
            lat = data.get("latitude","?")
            lon = data.get("longitude","?")
            alt = data.get("altitude","?")
            acc = data.get("accuracy","?")
            print(f"\n{SEPARATOR}")
            print(f"  {DIM}خط العرض  :{RST}  {W}{lat}{RST}")
            print(f"  {DIM}خط الطول  :{RST}  {W}{lon}{RST}")
            print(f"  {DIM}الارتفاع  :{RST}  {W}{alt}م{RST}")
            print(f"  {DIM}الدقة     :{RST}  {W}{acc}م{RST}")
            print(f"\n  {CYN_B}🗺  https://maps.google.com/?q={lat},{lon}{RST}")
        except: print(out)
    else: error("تعذّر تحديد الموقع")
    pause()

def sensors():
    menu_header("قراءة الحساسات", "🌡️")
    out, code = run("termux-sensor -l")
    if code == 0 and out:
        print(f"  {W}الحساسات المتاحة:{RST}\n")
        for line in out.split("\n"):
            if line.strip(): print(f"  {DIM}▸{RST} {line}")
    info("لقراءة حساس: termux-sensor -s 'اسم' -n 1")
    pause()

def wifi_scan():
    menu_header("فحص شبكات WiFi", "📶")
    info("جاري الفحص...")
    out, code = run("termux-wifi-scaninfo")
    if code == 0 and out:
        try:
            networks = json.loads(out)
            print(f"\n{SEPARATOR}")
            print(f"  {W}{'الشبكة':<30}{'الإشارة':<12}{'الأمان'}{RST}")
            print(f"{SEPARATOR}")
            for n in networks[:15]:
                ssid   = n.get("ssid","?")[:28]
                rssi   = n.get("rssi", -100)
                caps   = str(n.get("capabilities",""))
                secure = f"{G}🔒 WPA{RST}" if "WPA" in caps else f"{Y}🔓 Open{RST}"
                strength = min(4, max(1, (rssi+100)//15))
                bars = ["▂   ","▂▄  ","▂▄▆ ","▂▄▆█"][strength-1]
                color = GRN_B if rssi > -60 else YLW_B if rssi > -75 else R
                print(f"  {color}{bars}{RST}  {W}{ssid:<28}{RST}  {DIM}{rssi}dBm{RST:<8}  {secure}")
        except: print(out)
    else: error("تعذّر فحص الشبكات")
    pause()

# ═══════════════════════════════════════
#           النظام والإعدادات
# ═══════════════════════════════════════

def send_notification():
    menu_header("إرسال إشعار", "🔔")
    title   = input(f"  {Y}  العنوان  :{RST} ").strip() or "ELmorsy"
    content = input(f"  {Y}  المحتوى  :{RST} ").strip() or "رسالة من Phone Controller"
    out, code = run(f'termux-notification --title "{title}" --content "{content}"')
    success("تم إرسال الإشعار!") if code == 0 else error(f"فشل: {out}")
    pause()

def vibrate():
    menu_header("اهتزاز الهاتف", "📳")
    duration = input(f"  {Y}  المدة ms (افتراضي 500) :{RST} ").strip() or "500"
    out, code = run(f"termux-vibrate -d {duration}")
    success("اهتزّ! 📳") if code == 0 else error(f"فشل: {out}")
    pause()

def torch():
    menu_header("الفلاش / المصباح", "🔦")
    print(f"  {CYN_B}[1]{RST}  تشغيل الفلاش")
    print(f"  {CYN_B}[2]{RST}  إيقاف الفلاش")
    choice = input(f"\n  {Y}  اختر :{RST} ").strip()
    if choice == "1":
        out, code = run("termux-torch on")
        success("تم تشغيل الفلاش! 🔦") if code == 0 else error(out)
    elif choice == "2":
        out, code = run("termux-torch off")
        success("تم إيقاف الفلاش!") if code == 0 else error(out)
    pause()

def set_volume():
    menu_header("ضبط الصوت", "🔉")
    streams = ["ring","music","alarm","notification","system"]
    for i, s in enumerate(streams, 1):
        print(f"  {CYN_B}[{i}]{RST}  {s}")
    choice = input(f"\n  {Y}  اختر :{RST} ").strip()
    try:
        stream = streams[int(choice)-1]
    except:
        error("اختيار غير صحيح"); pause(); return
    vol = input(f"  {Y}  المستوى (0-15) :{RST} ").strip()
    out, code = run(f"termux-volume {stream} {vol}")
    success(f"تم ضبط {stream} على {vol}") if code == 0 else error(f"فشل: {out}")
    pause()

def clipboard():
    menu_header("الحافظة", "📋")
    print(f"  {CYN_B}[1]{RST}  قراءة الحافظة")
    print(f"  {CYN_B}[2]{RST}  كتابة للحافظة")
    choice = input(f"\n  {Y}  اختر :{RST} ").strip()
    if choice == "1":
        out, code = run("termux-clipboard-get")
        if code == 0:
            print(f"\n{SEPARATOR}")
            print(f"  {W}محتوى الحافظة:{RST}\n  {out}")
        else: error("تعذّر القراءة")
    elif choice == "2":
        text = input(f"  {Y}  النص :{RST} ").strip()
        out, code = run(f'echo "{text}" | termux-clipboard-set')
        success("تم النسخ!") if code == 0 else error(f"فشل: {out}")
    pause()

def run_custom():
    menu_header("أمر Termux مخصص", "⚙️")
    info(f"مثال: {W}termux-battery-status{RST}")
    cmd = input(f"  {Y}  الأمر :{RST} ").strip()
    if not cmd: return
    print(f"\n{SEPARATOR}")
    out, code = run(cmd)
    if out: print(f"\n{out}")
    success("تم التنفيذ") if code == 0 else error(f"كود الخطأ: {code}")
    pause()

# ═══════════════════════════════════════
#                القوائم
# ═══════════════════════════════════════

MENUS = {
    "main": {
        "title": "القائمة الرئيسية",
        "icon": "◈",
        "items": [
            ("📞  الاتصال والرسائل",     "calls"),
            ("📸  الكاميرا والوسائط",    "media"),
            ("📊  المعلومات والحساسات",  "info"),
            ("⚙️   النظام والإعدادات",    "system"),
            ("🛠️   أمر Termux مخصص",     "custom"),
            ("🚪  خروج",                 "exit"),
        ]
    },
    "calls": {
        "title": "الاتصال والرسائل", "icon": "📞",
        "items": [
            ("📞  إجراء مكالمة",    make_call),
            ("💬  إرسال SMS",       send_sms),
            ("📩  قراءة الرسائل",   read_sms),
            ("📋  سجل المكالمات",   call_log),
            ("👥  جهات الاتصال",    contacts),
            ("↩️   رجوع",            "back"),
        ]
    },
    "media": {
        "title": "الكاميرا والوسائط", "icon": "📸",
        "items": [
            ("📸  التقاط صورة",      take_photo),
            ("🎙️   تسجيل صوت",       record_audio),
            ("🔊  نص إلى كلام",      text_to_speech),
            ("🎵  تشغيل ملف",        play_media),
            ("↩️   رجوع",             "back"),
        ]
    },
    "info": {
        "title": "المعلومات والحساسات", "icon": "📊",
        "items": [
            ("🔋  حالة البطارية",    battery_info),
            ("📱  معلومات الجهاز",   device_info),
            ("📍  الموقع الجغرافي",  location),
            ("🌡️   الحساسات",         sensors),
            ("📶  فحص WiFi",         wifi_scan),
            ("↩️   رجوع",             "back"),
        ]
    },
    "system": {
        "title": "النظام والإعدادات", "icon": "⚙️",
        "items": [
            ("🔔  إرسال إشعار",      send_notification),
            ("📳  اهتزاز",           vibrate),
            ("🔦  الفلاش",           torch),
            ("🔉  ضبط الصوت",        set_volume),
            ("📋  الحافظة",          clipboard),
            ("↩️   رجوع",             "back"),
        ]
    },
}


def show_menu(menu_key):
    menu = MENUS[menu_key]
    while True:
        banner()
        menu_header(menu["title"], menu["icon"])
        items = menu["items"]
        for i, (label, _) in enumerate(items, 1):
            is_last = (label.startswith("↩") or label.startswith("🚪"))
            num_color = DIM+C if is_last else CYN_B
            lbl_color = DIM if is_last else W
            print(f"  {num_color}[{i}]{RST}  {lbl_color}{label}{RST}")
        print(f"\n{SEPARATOR}")
        choice = input(f"  {Y}  اختر :{RST} ").strip()
        try:
            idx = int(choice) - 1
            label, action = items[idx]
        except (ValueError, IndexError):
            continue

        if action == "back":
            return "back"
        elif action == "exit":
            return "exit"
        elif action == "custom":
            run_custom()
        elif action in MENUS:
            result = show_menu(action)
            if result == "exit":
                return "exit"
        elif callable(action):
            action()


def main():
    check_termux_api()
    animate_banner()
    time.sleep(0.5)
    result = show_menu("main")
    os.system("clear")
    print()
    for i, line in enumerate(LOGO):
        print(f"  {GRADIENT[i]}{line}{RST}")
    print(f"\n  {GRN_B}مع السلامة! 👋  — ELmorsy{RST}\n")


if __name__ == "__main__":
    main()
