import re

with open('src/components/MobileGuestbookEditor.tsx', 'r') as f:
    content = f.read()

# Make sure all elements in the canvas are un-rounded.
content = content.replace("rounded", "rounded-none")
# Just to be absolutely sure because we replaced it before.
# It seems ok.

with open('src/components/MobileGuestbookEditor.tsx', 'w') as f:
    f.write(content)
