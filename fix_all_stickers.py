import re

with open('src/components/MobileGuestbookEditor.tsx', 'r') as f:
    content = f.read()

# Make corners sharp (remove rounded classes)
content = re.sub(r'rounded-xl', 'rounded-none', content)
content = re.sub(r'rounded-lg', 'rounded-none', content)
content = re.sub(r'rounded-md', 'rounded-none', content)
content = re.sub(r'rounded-sm', 'rounded-none', content)
content = re.sub(r'rounded-full', 'rounded-none', content)
content = re.sub(r'rounded', 'rounded-none', content)

content = content.replace("https://i.ibb.co/3W6qWq9/sticker1.png", "https://cdn-icons-png.flaticon.com/512/10473/10473489.png")
content = content.replace("https://i.ibb.co/L5k6nYZ/sticker2.png", "https://cdn-icons-png.flaticon.com/512/10473/10473456.png")
content = content.replace("https://i.ibb.co/v4x3p4V/sticker3.png", "https://cdn-icons-png.flaticon.com/512/10473/10473471.png")
content = content.replace("https://i.ibb.co/Ssw1D44/sticker4.png", "https://cdn-icons-png.flaticon.com/512/10473/10473460.png")


with open('src/components/MobileGuestbookEditor.tsx', 'w') as f:
    f.write(content)

with open('src/components/GuestbookEditor.tsx', 'r') as f:
    content = f.read()

content = content.replace("https://i.ibb.co/3W6qWq9/sticker1.png", "https://cdn-icons-png.flaticon.com/512/10473/10473489.png")
content = content.replace("https://i.ibb.co/L5k6nYZ/sticker2.png", "https://cdn-icons-png.flaticon.com/512/10473/10473456.png")
content = content.replace("https://i.ibb.co/v4x3p4V/sticker3.png", "https://cdn-icons-png.flaticon.com/512/10473/10473471.png")
content = content.replace("https://i.ibb.co/Ssw1D44/sticker4.png", "https://cdn-icons-png.flaticon.com/512/10473/10473460.png")

with open('src/components/GuestbookEditor.tsx', 'w') as f:
    f.write(content)

