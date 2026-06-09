#!/data/data/com.termux/files/usr/bin/bash
# سكريبت التثبيت التلقائي

GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
RED='\033[0;31m'
NC='\033[0m'

echo ""
echo -e "${CYAN}╔══════════════════════════════════╗${NC}"
echo -e "${CYAN}║   📱 Phone Controller Installer  ║${NC}"
echo -e "${CYAN}╚══════════════════════════════════╝${NC}"
echo ""

# تحديث وتثبيت المتطلبات
echo -e "${YELLOW}[1/3] تحديث الحزم...${NC}"
pkg update -y && pkg upgrade -y

echo -e "${YELLOW}[2/3] تثبيت Python و Termux:API...${NC}"
pkg install -y python termux-api

echo -e "${YELLOW}[3/3] إعداد الأداة...${NC}"
chmod +x controller.py

# إنشاء اختصار سريع
echo '#!/data/data/com.termux/files/usr/bin/bash
cd "$(dirname "$0")"
python controller.py' > run.sh
chmod +x run.sh

echo ""
echo -e "${GREEN}✅ تم التثبيت بنجاح!${NC}"
echo ""
echo -e "${CYAN}⚠️  تأكد من تثبيت تطبيق 'Termux:API' من F-Droid${NC}"
echo ""
echo -e "${YELLOW}لتشغيل الأداة:${NC}"
echo -e "  ${GREEN}python controller.py${NC}"
echo -e "  أو: ${GREEN}./run.sh${NC}"
echo ""
