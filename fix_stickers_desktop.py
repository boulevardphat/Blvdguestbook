import re

with open('src/components/GuestbookEditor.tsx', 'r') as f:
    content = f.read()

# Make corners sharp (remove rounded classes)
content = re.sub(r'rounded-xl', 'rounded-none', content)
content = re.sub(r'rounded-lg', 'rounded-none', content)
content = re.sub(r'rounded-md', 'rounded-none', content)
content = re.sub(r'rounded-sm', 'rounded-none', content)
content = re.sub(r'rounded-full', 'rounded-none', content)
content = re.sub(r'rounded', 'rounded-none', content)

# Change imgbb to nice unicons/stickers or actual text stickers since image urls are broken
sticker1_code = """<button onClick={() => { const newImg: ImageNode = { id: Date.now().toString(), url: 'https://cdn-icons-png.flaticon.com/512/10473/10473489.png', x: 50, y: 50, width: 80, height: 80, rotation: 0 }; setImages([...images, newImg]); saveHistory(lines, texts, [...images, newImg]); setTool('select'); }} className="w-10 h-10 bg-white p-1 shrink-0"><img src="https://cdn-icons-png.flaticon.com/512/10473/10473489.png" className="w-full h-full object-contain"/></button>"""
sticker2_code = """<button onClick={() => { const newImg: ImageNode = { id: Date.now().toString(), url: 'https://cdn-icons-png.flaticon.com/512/10473/10473456.png', x: 50, y: 50, width: 80, height: 80, rotation: 0 }; setImages([...images, newImg]); saveHistory(lines, texts, [...images, newImg]); setTool('select'); }} className="w-10 h-10 bg-white p-1 shrink-0"><img src="https://cdn-icons-png.flaticon.com/512/10473/10473456.png" className="w-full h-full object-contain"/></button>"""
sticker3_code = """<button onClick={() => { const newImg: ImageNode = { id: Date.now().toString(), url: 'https://cdn-icons-png.flaticon.com/512/10473/10473471.png', x: 50, y: 50, width: 80, height: 80, rotation: 0 }; setImages([...images, newImg]); saveHistory(lines, texts, [...images, newImg]); setTool('select'); }} className="w-10 h-10 bg-white p-1 shrink-0"><img src="https://cdn-icons-png.flaticon.com/512/10473/10473471.png" className="w-full h-full object-contain"/></button>"""
sticker4_code = """<button onClick={() => { const newImg: ImageNode = { id: Date.now().toString(), url: 'https://cdn-icons-png.flaticon.com/512/10473/10473460.png', x: 50, y: 50, width: 80, height: 80, rotation: 0 }; setImages([...images, newImg]); saveHistory(lines, texts, [...images, newImg]); setTool('select'); }} className="w-10 h-10 bg-white p-1 shrink-0"><img src="https://cdn-icons-png.flaticon.com/512/10473/10473460.png" className="w-full h-full object-contain"/></button>"""

content = re.sub(r'<button onClick=\{[^>]+>\s*<img src="https://i.ibb.co/3W6qWq9/sticker1.png"[^>]+>\s*</button>', sticker1_code, content)
content = re.sub(r'<button onClick=\{[^>]+>\s*<img src="https://i.ibb.co/L5k6nYZ/sticker2.png"[^>]+>\s*</button>', sticker2_code, content)
content = re.sub(r'<button onClick=\{[^>]+>\s*<img src="https://i.ibb.co/v4x3p4V/sticker3.png"[^>]+>\s*</button>', sticker3_code, content)
content = re.sub(r'<button onClick=\{[^>]+>\s*<img src="https://i.ibb.co/Ssw1D44/sticker4.png"[^>]+>\s*</button>', sticker4_code, content)

with open('src/components/GuestbookEditor.tsx', 'w') as f:
    f.write(content)
