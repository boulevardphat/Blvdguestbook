import re

with open('src/components/MobileGuestbookEditor.tsx', 'r') as f:
    content = f.read()

# Replace any missing translations in step 3
content = content.replace('{isSaving ? t.sending : t.send}', '{isSaving ? "ĐANG GỬI..." : "GỬI TÂM THƯ"}')
content = content.replace('{isSaving ? t.sending : \'Gửi\'}', '{isSaving ? "ĐANG GỬI..." : "GỬI TÂM THƯ"}')


with open('src/components/MobileGuestbookEditor.tsx', 'w') as f:
    f.write(content)
