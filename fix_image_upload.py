import re

with open('src/components/MobileGuestbookEditor.tsx', 'r') as f:
    content = f.read()

# Add missing handleImageUpload method
handle_image_upload = """
  const handleImageUpload = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      const url = URL.createObjectURL(e.target.files[0]);
      const newImg: ImageNode = {
        id: Date.now().toString(),
        url,
        x: dimensions.width / 2 - 50,
        y: dimensions.height / 2 - 50,
        width: 100,
        height: 100,
        rotation: 0
      };
      const newImages = [...images, newImg];
      setImages(newImages);
      saveHistory(lines, texts, newImages);
      setTool('select');
    }
  };
"""

if "const handleImageUpload" not in content:
    # Insert it right before "const scaleSelectedImage" or addTextToCanvas
    content = content.replace("const addTextToCanvas = () => {", handle_image_upload + "\n  const addTextToCanvas = () => {")

with open('src/components/MobileGuestbookEditor.tsx', 'w') as f:
    f.write(content)

