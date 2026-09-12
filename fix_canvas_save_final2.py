import re

with open('src/components/MobileGuestbookEditor.tsx', 'r') as f:
    content = f.read()

# We completely overwrite handleSaveAndComplete to not loop
parts = content.split('const handleSaveAndComplete = async () => {')
if len(parts) == 2:
    end_parts = parts[1].split('    } catch (error) {')
    
    new_func = """
  const handleSaveAndComplete = async () => {
    if (!guestName.trim()) {
      alert("Vui lòng nhập tên của bạn trước khi gửi.");
      return;
    }
    
    if (isSaving) return;
    setIsSaving(true);
    
    // Switch to step 1 behind the scenes just to capture canvas safely if needed,
    // though ideally the canvas is just hidden, not completely destroyed. 
    // Since we used 'hidden' class, it should still be in DOM.
    try {
      let finalDataUrl = '';
      if (stageRef.current) {
        // Clear selection before saving
        setSelectedId(null);
        // Add a small delay to let React render the deselection
        await new Promise(resolve => setTimeout(resolve, 50));
        
        finalDataUrl = stageRef.current.toDataURL({
          pixelRatio: 2,
          mimeType: 'image/jpeg',
          quality: 0.9,
          // Use hardcoded dimensions
          width: 320, 
          height: 480
        });
      }
"""
    if len(end_parts) > 1:
        # replace the beginning portion up to try block
        content = parts[0] + new_func + '    } catch (error) {' + end_parts[1]
        with open('src/components/MobileGuestbookEditor.tsx', 'w') as f:
            f.write(content)
            print("Successfully updated save function capture logic fallback")
            
