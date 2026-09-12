import re

with open('src/components/MobileGuestbookEditor.tsx', 'r') as f:
    content = f.read()

# Make the step button actually transition properly
parts = content.split('{/* Header Wizard */}')
if len(parts) == 2:
    header_end = parts[1].split('{/* STEP 1: CANVAS */}')
    if len(header_end) == 2:
        new_header = """
      <header className="flex justify-between items-center p-3 border-b-4 border-black bg-white z-50 shrink-0">
         <div className="text-sm font-black uppercase italic">
            Bước {mobileStep}/3: {mobileStep === 1 ? 'Sáng tạo' : mobileStep === 2 ? 'Tâm thư' : 'Ghi âm'}
         </div>
         <div className="flex gap-2">
            {mobileStep === 2 && (
               <button onClick={() => setMobileStep(1)} className="px-3 py-1 bg-zinc-200 text-black font-bold uppercase text-xs border border-black hover:bg-zinc-300">
                 Quay lại
               </button>
            )}
            {mobileStep === 3 && (
               <button onClick={() => setMobileStep(2)} className="px-3 py-1 bg-zinc-200 text-black font-bold uppercase text-xs border border-black hover:bg-zinc-300">
                 Quay lại
               </button>
            )}
            
            {mobileStep === 1 && (
               <button onClick={() => setMobileStep(2)} className="px-4 py-1 bg-black text-brat font-bold uppercase text-xs border border-black">
                 Tiếp tục
               </button>
            )}
            {mobileStep === 2 && (
               <button onClick={() => setMobileStep(3)} className="px-4 py-1 bg-black text-brat font-bold uppercase text-xs border border-black">
                 Tiếp tục
               </button>
            )}
            {mobileStep === 3 && (
               <button onClick={handleSaveAndComplete} disabled={isSaving} className="px-4 py-1 bg-black text-brat font-bold uppercase text-xs border border-black disabled:opacity-50">
                 {isSaving ? "ĐANG GỬI..." : "GỬI TÂM THƯ"}
               </button>
            )}
         </div>
      </header>
"""
        with open('src/components/MobileGuestbookEditor.tsx', 'w') as f:
            f.write(parts[0] + '{/* Header Wizard */}\n' + new_header + '\n{/* STEP 1: CANVAS */}' + header_end[1])
            print("Successfully updated wizard header")

