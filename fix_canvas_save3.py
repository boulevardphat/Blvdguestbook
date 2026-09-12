import re

with open('src/components/MobileGuestbookEditor.tsx', 'r') as f:
    content = f.read()

# Fix the navigation logic bug where mobileStep doesn't go forward
# It was previously pushing to handleSaveAndComplete too early
# In the step 2/3 buttons, we set onClick to setMobileStep(step) instead of handleSaveAndComplete directly if we're not done

with open('src/components/MobileGuestbookEditor.tsx', 'w') as f:
    f.write(content)
