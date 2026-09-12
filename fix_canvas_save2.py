import re

with open('src/components/MobileGuestbookEditor.tsx', 'r') as f:
    content = f.read()

# Fix the navigation logic bug where mobileStep doesn't go forward
# It was previously pushing to handleSaveAndComplete too early
parts = content.split('const handleSaveAndComplete = async () => {')
if len(parts) == 2:
    new_save = """
  const handleSaveAndComplete = async () => {
    if (!guestName.trim()) {
      alert("Vui lòng nhập tên của bạn trước khi gửi.");
      return;
    }
    
    // We are handling saving across multiple steps.
    // If not on step 1, temporarily switch to capture canvas if it needs to render.
    if (mobileStep !== 1) {
      setMobileStep(1);
      setTimeout(handleSaveAndComplete, 100);
      return;
    }
"""
    rest = parts[1].split('if (mobileStep !== 1) {')
    if len(rest) > 1:
        rest2 = rest[1].split('return;\n    }')
        if len(rest2) > 1:
            content = parts[0] + new_save + rest2[1]
            with open('src/components/MobileGuestbookEditor.tsx', 'w') as f:
                f.write(content)
                print("Successfully updated save function logic")
        else:
            print("Could not find end of return block")
    else:
        # It's already been modified or the split failed, let's just make sure it's correct
        if "if (mobileStep !== 1) {" not in parts[1]:
            new_save = """
  const handleSaveAndComplete = async () => {
    if (!guestName.trim()) {
      alert("Vui lòng nhập tên của bạn trước khi gửi.");
      return;
    }
    
    if (mobileStep !== 1) {
      setMobileStep(1);
      setTimeout(handleSaveAndComplete, 100);
      return;
    }
"""
            # find first if (!guestName.trim()) block
            rest_guest = parts[1].split('return;\n    }')
            if len(rest_guest) > 1:
                content = parts[0] + new_save + rest_guest[1]
                with open('src/components/MobileGuestbookEditor.tsx', 'w') as f:
                    f.write(content)
                    print("Successfully updated save function logic fallback")
