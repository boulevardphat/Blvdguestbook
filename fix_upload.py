import re

with open('src/components/MobileGuestbookEditor.tsx', 'r') as f:
    content = f.read()

# Make the image upload button match desktop translation strings
content = content.replace('                        + Ảnh', '                        {t.image}')

with open('src/components/MobileGuestbookEditor.tsx', 'w') as f:
    f.write(content)
