import re

with open('src/components/MobileGuestbookEditor.tsx', 'r') as f:
    content = f.read()

content = content.replace(
    'className={cn("flex-1 relative bg-brat flex flex-col overflow-hidden", mobileStep === 1 ? "flex" : "hidden")}',
    'className={cn("flex-1 relative bg-brat flex-col overflow-hidden", mobileStep === 1 ? "flex" : "hidden")}'
)

with open('src/components/MobileGuestbookEditor.tsx', 'w') as f:
    f.write(content)
