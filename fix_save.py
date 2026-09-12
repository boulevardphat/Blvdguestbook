import re

with open('src/components/MobileGuestbookEditor.tsx', 'r') as f:
    content = f.read()

# Make sure handleSaveAndComplete is correctly passed to the Gửi button
if 'onClick={handleSaveAndComplete}' not in content:
    content = content.replace('{isSaving ? "ĐANG GỬI..." : "GỬI TÂM THƯ"}', '<button onClick={handleSaveAndComplete} disabled={isSaving} className="px-4 py-1 bg-black text-brat font-bold uppercase text-xs border border-black disabled:opacity-50">{isSaving ? "ĐANG GỬI..." : "GỬI TÂM THƯ"}</button>')

with open('src/components/MobileGuestbookEditor.tsx', 'w') as f:
    f.write(content)
