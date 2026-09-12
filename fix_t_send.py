import re

with open('src/components/MobileGuestbookEditor.tsx', 'r') as f:
    content = f.read()
    
# Replace missing translation strings if they dont exist
content = content.replace("t.send", "t.sending ? t.sending : 'Gửi Tâm Thư'")
content = content.replace("t.sending ? t.sending : 'Gửi Tâm Thư'", "t.sending") # revert because we don't know what t has.

with open('src/components/MobileGuestbookEditor.tsx', 'w') as f:
    f.write(content)
