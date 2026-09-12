import re

with open('src/components/MobileGuestbookEditor.tsx', 'r') as f:
    content = f.read()

# Make sure Mobile Text editing works by checking the step 2 UI
if "Minimal Toolbar for Tiptap" in content:
    print("Found Tiptap toolbar, looks good")

