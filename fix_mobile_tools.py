import re

with open('src/components/MobileGuestbookEditor.tsx', 'r') as f:
    content = f.read()

# Replace the Floating Toolbar in STEP 1: CANVAS with a comprehensive one
# Search for Floating Toolbar for Canvas
parts = content.split('{/* Floating Toolbar for Canvas */}')
if len(parts) == 2:
    part2_split = parts[1].split('{/* STEP 2: LONG TEXT */}')
    if len(part2_split) == 2:
        new_toolbar = """
         {/* Floating Toolbar for Canvas - Compact & Complete */}
         <div className="absolute bottom-4 left-2 right-2 bg-black border border-zinc-800 text-white p-2 flex flex-col gap-2 z-50">
            {/* Top row: Tools */}
            <div className="flex gap-1 justify-between overflow-x-auto custom-scrollbar">
               <button onClick={() => setTool('pen')} className={cn("p-2", tool === 'pen' ? "bg-brat text-black" : "text-white")}> <PenTool className="w-5 h-5"/> </button>
               <button onClick={() => setTool('eraser')} className={cn("p-2", tool === 'eraser' ? "bg-brat text-black" : "text-white")}> <Eraser className="w-5 h-5"/> </button>
               <button onClick={() => setTool('text')} className={cn("p-2", tool === 'text' ? "bg-brat text-black" : "text-white")}> <Type className="w-5 h-5"/> </button>
               <button onClick={() => setTool('select')} className={cn("p-2", tool === 'select' ? "bg-brat text-black" : "text-white")}> <MousePointer2 className="w-5 h-5"/> </button>
               <div className="w-px bg-zinc-700 mx-1"></div>
               <button onClick={handleUndo} className="p-2 text-white"><Undo2 className="w-5 h-5"/></button>
               <button onClick={handleRedo} className="p-2 text-white"><Redo2 className="w-5 h-5"/></button>
               <button onClick={() => { setLines([]); setTexts([]); setImages([]); }} className="p-2 text-red-500"><Trash2 className="w-5 h-5"/></button>
            </div>

            {/* Bottom row: Contextual Options */}
            {tool === 'pen' && (
               <div className="flex flex-col gap-2 bg-zinc-900 p-2 border border-zinc-800">
                  <div className="flex items-center gap-2">
                     <label className="text-[10px] uppercase font-bold w-12 shrink-0">Size</label>
                     <input type="range" min="1" max="50" value={penSize} onChange={(e) => setPenSize(Number(e.target.value))} className="flex-1 accent-white h-1 bg-zinc-700 appearance-none" />
                  </div>
                  <div className="flex gap-1 h-6">
                     {['#000000', '#ffffff', '#ff0000', '#00ff00', '#0000ff', '#ffff00'].map(c => (
                        <button key={c} onClick={() => setPenColor(c)} className={cn("flex-1 border", penColor === c ? 'border-white' : 'border-transparent')} style={{ backgroundColor: c }} />
                     ))}
                     <label className="flex-1 cursor-pointer border border-zinc-700 relative flex justify-center items-center" style={{ backgroundColor: penColor }}>
                        <input type="color" value={penColor} onChange={(e) => setPenColor(e.target.value)} className="absolute opacity-0 w-full h-full" />
                     </label>
                  </div>
               </div>
            )}

            {tool === 'text' && (
               <div className="flex flex-col gap-2 bg-zinc-900 p-2 border border-zinc-800">
                  <div className="flex gap-2">
                     <input type="text" value={textInput} onChange={(e) => setTextInput(e.target.value)} onKeyDown={(e) => { if (e.key === 'Enter') addTextToCanvas(); }} placeholder="Nhập văn bản..." className="flex-1 bg-black border border-zinc-700 text-white p-2 text-xs" />
                     <button onClick={addTextToCanvas} className="bg-brat text-black font-bold uppercase text-[10px] px-3 border border-black">Thêm</button>
                  </div>
                  <div className="flex gap-2">
                     <select value={textFont} onChange={(e) => setTextFont(e.target.value)} className="bg-black border border-zinc-700 text-white p-1 text-[10px] w-1/2">
                        {fonts.map(f => <option key={f.value} value={f.value}>{f.name}</option>)}
                     </select>
                     <input type="number" value={textSize} onChange={(e) => setTextSize(Number(e.target.value))} className="bg-black border border-zinc-700 text-white p-1 text-[10px] w-1/4 text-center" />
                     <label className="w-1/4 border border-zinc-700 relative flex justify-center items-center" style={{ backgroundColor: textColor }}>
                        <input type="color" value={textColor} onChange={(e) => setTextColor(e.target.value)} className="absolute opacity-0 w-full h-full" />
                     </label>
                  </div>
               </div>
            )}

            {tool === 'select' && (
               <div className="flex flex-col gap-2">
                  <div className="flex gap-1 overflow-x-auto bg-zinc-900 p-2 border border-zinc-800">
                     <label className="flex-shrink-0 flex justify-center items-center px-4 bg-black border border-zinc-700 text-[10px] uppercase font-bold text-white hover:bg-zinc-800 cursor-pointer">
                        + Ảnh
                        <input type="file" accept="image/*" onChange={handleImageUpload} className="hidden" />
                     </label>
                     <button onClick={() => { const newImg: ImageNode = { id: Date.now().toString(), url: 'https://i.ibb.co/3W6qWq9/sticker1.png', x: 50, y: 50, width: 80, height: 80, rotation: 0 }; setImages([...images, newImg]); saveHistory(lines, texts, [...images, newImg]); }} className="w-10 h-10 bg-white p-1 shrink-0"><img src="https://i.ibb.co/3W6qWq9/sticker1.png" className="w-full h-full object-contain"/></button>
                     <button onClick={() => { const newImg: ImageNode = { id: Date.now().toString(), url: 'https://i.ibb.co/L5k6nYZ/sticker2.png', x: 50, y: 50, width: 80, height: 80, rotation: 0 }; setImages([...images, newImg]); saveHistory(lines, texts, [...images, newImg]); }} className="w-10 h-10 bg-white p-1 shrink-0"><img src="https://i.ibb.co/L5k6nYZ/sticker2.png" className="w-full h-full object-contain"/></button>
                     <button onClick={() => { const newImg: ImageNode = { id: Date.now().toString(), url: 'https://i.ibb.co/v4x3p4V/sticker3.png', x: 50, y: 50, width: 80, height: 80, rotation: 0 }; setImages([...images, newImg]); saveHistory(lines, texts, [...images, newImg]); }} className="w-10 h-10 bg-white p-1 shrink-0"><img src="https://i.ibb.co/v4x3p4V/sticker3.png" className="w-full h-full object-contain"/></button>
                     <button onClick={() => { const newImg: ImageNode = { id: Date.now().toString(), url: 'https://i.ibb.co/Ssw1D44/sticker4.png', x: 50, y: 50, width: 80, height: 80, rotation: 0 }; setImages([...images, newImg]); saveHistory(lines, texts, [...images, newImg]); }} className="w-10 h-10 bg-white p-1 shrink-0"><img src="https://i.ibb.co/Ssw1D44/sticker4.png" className="w-full h-full object-contain"/></button>
                  </div>
                  {selectedId && images.find(i => i.id === selectedId) && (
                     <div className="flex gap-1 bg-zinc-900 p-2 border border-zinc-800">
                        <button onClick={() => scaleSelectedImage(1.1)} className="flex-1 h-8 bg-zinc-800 text-[10px] font-bold"><ZoomIn className="w-4 h-4 mx-auto"/></button>
                        <button onClick={() => scaleSelectedImage(0.9)} className="flex-1 h-8 bg-zinc-800 text-[10px] font-bold"><ZoomOut className="w-4 h-4 mx-auto"/></button>
                        <button onClick={rotateSelectedImage} className="flex-1 h-8 bg-zinc-800 text-[10px] font-bold"><RotateCw className="w-4 h-4 mx-auto"/></button>
                        <button onClick={deleteSelectedImage} className="flex-1 h-8 bg-red-900 text-[10px] font-bold"><Trash2 className="w-4 h-4 mx-auto"/></button>
                     </div>
                  )}
               </div>
            )}
         </div>
      </div>
      
      {/* STEP 2: LONG TEXT */}
"""
        with open('src/components/MobileGuestbookEditor.tsx', 'w') as f:
            f.write(parts[0] + new_toolbar + part2_split[1])
            print("Successfully updated toolbar")
