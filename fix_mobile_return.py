import re

with open('src/components/MobileGuestbookEditor.tsx', 'r') as f:
    content = f.read()

# Find where `return (` starts (around line 750)
# We can search for the last `return (` in the file since the sub-functions are defined earlier
parts = content.rsplit('return (', 1)
if len(parts) == 2:
    new_return = """return (
    <div className="flex flex-col h-[100dvh] w-full bg-brat text-black font-sans overflow-hidden select-none relative">
      
      {/* Header Wizard */}
      <header className="flex justify-between items-center p-3 border-b-4 border-black bg-white z-50 shrink-0">
         <div className="text-sm font-black uppercase italic">
            Bước {mobileStep}/3: {mobileStep === 1 ? 'Sáng tạo' : mobileStep === 2 ? 'Tâm thư' : 'Ghi âm'}
         </div>
         <div className="flex gap-2">
            {mobileStep > 1 && (
               <button onClick={() => setMobileStep((mobileStep - 1) as any)} className="px-3 py-1 bg-zinc-200 text-black font-bold uppercase text-xs border border-black hover:bg-zinc-300">
                 Quay lại
               </button>
            )}
            {mobileStep < 3 ? (
               <button onClick={() => setMobileStep((mobileStep + 1) as any)} className="px-4 py-1 bg-black text-brat font-bold uppercase text-xs border border-black">
                 Tiếp tục
               </button>
            ) : (
               <button onClick={handleSaveAndComplete} disabled={isSaving} className="px-4 py-1 bg-black text-brat font-bold uppercase text-xs border border-black disabled:opacity-50">
                 {isSaving ? t.sending : 'Gửi'}
               </button>
            )}
         </div>
      </header>

      {/* STEP 1: CANVAS */}
      <div className={cn("flex-1 relative bg-brat flex flex-col overflow-hidden", mobileStep === 1 ? "flex" : "hidden")}>
         <div className="flex-1 w-full relative overflow-hidden" ref={containerRef}>
            <Stage
               ref={stageRef}
               width={dimensions.width}
               height={dimensions.height}
               onMouseDown={handleMouseDown}
               onMouseMove={handleMouseMove}
               onMouseUp={handleMouseUp}
               onTouchStart={(e) => { e.evt.preventDefault(); handleMouseDown(e); }}
               onTouchMove={(e) => { e.evt.preventDefault(); handleMouseMove(e); }}
               onTouchEnd={handleMouseUp}
               className="absolute inset-0 z-20"
            >
               <Layer>
                  <CanvasBackground type={background} width={dimensions.width} height={dimensions.height} />
                  <Polaroid
                     url="https://i.ibb.co/TD9mb1pB/avatar.jpg"
                     name="t. phát"
                     x={32} y={32} rotation={-12} scale={0.4}
                  />
                  {guestData.avatarUrl && (
                     <Polaroid
                        url={guestData.avatarUrl}
                        name={formattedName || 'friend'}
                        x={72} y={32} rotation={6} scale={0.4}
                     />
                  )}
                  <KonvaText 
                     text="Kéo thả hoặc vẽ\nlên đây nhé!"
                     x={dimensions.width / 2} y={dimensions.height / 2}
                     fontSize={18} fontFamily='"Be Vietnam Pro"' fill="rgba(0,0,0,0.1)"
                     align="center" fontStyle="italic font-bold"
                     offsetX={100} offsetY={20}
                  />
                  {lines.map((line, i) => (
                     <Line key={i} points={line.points} stroke={line.color} strokeWidth={line.thickness} tension={0.5} lineCap="round" lineJoin="round" globalCompositeOperation={line.isEraser ? 'destination-out' : 'source-over'} />
                  ))}
                  {texts.map((txt) => (
                     <KonvaText key={txt.id} text={txt.text} x={txt.x} y={txt.y} fontSize={txt.fontSize} fontFamily={txt.fontFamily} fill={txt.color} fontStyle={`${txt.isItalic ? 'italic ' : ''}${txt.isBold ? 'bold' : 'normal'}`} textDecoration={txt.isUnderline ? 'underline' : ''} draggable onDragEnd={(e) => { const newTexts = texts.map(t => t.id === txt.id ? { ...t, x: e.target.x(), y: e.target.y() } : t); setTexts(newTexts); saveHistory(lines, newTexts, images); }} onClick={() => setSelectedId(txt.id)} onTap={() => setSelectedId(txt.id)} />
                  ))}
                  {images.map((img) => (
                     <URLImage key={img.id} src={img.url} shapeProps={img} isSelected={img.id === selectedId} onSelect={() => setSelectedId(img.id)} onChange={(newProps) => { const newImages = images.map(i => i.id === img.id ? newProps : i); setImages(newImages); saveHistory(lines, texts, newImages); }} />
                  ))}
               </Layer>
            </Stage>
         </div>

         {/* Floating Toolbar for Canvas */}
         <div className="absolute bottom-4 left-2 right-2 bg-black border-2 border-zinc-800 text-white p-2 rounded-xl flex gap-1 justify-between overflow-x-auto custom-scrollbar z-50">
            <button onClick={() => setTool('pen')} className={cn("p-2 rounded-lg", tool === 'pen' ? "bg-brat text-black" : "text-white")}> <PenTool className="w-5 h-5"/> </button>
            <button onClick={() => setTool('eraser')} className={cn("p-2 rounded-lg", tool === 'eraser' ? "bg-brat text-black" : "text-white")}> <Eraser className="w-5 h-5"/> </button>
            <button onClick={() => setTool('select')} className={cn("p-2 rounded-lg", tool === 'select' ? "bg-brat text-black" : "text-white")}> <MousePointer2 className="w-5 h-5"/> </button>
            <div className="w-px bg-zinc-700 mx-1"></div>
            <button onClick={handleUndo} className="p-2 text-white"><Undo2 className="w-5 h-5"/></button>
            <button onClick={handleRedo} className="p-2 text-white"><Redo2 className="w-5 h-5"/></button>
            <div className="w-px bg-zinc-700 mx-1"></div>
            {/* Draw sticker via rendering sidebar logic but tailored for mobile */}
            <div className="flex gap-1 overflow-x-auto">
               <button onClick={() => { const stickerUrl = 'https://i.ibb.co/3W6qWq9/sticker1.png'; const newImg: ImageNode = { id: Date.now().toString(), url: stickerUrl, x: 50, y: 50, width: 80, height: 80, rotation: 0 }; setImages([...images, newImg]); saveHistory(lines, texts, [...images, newImg]); setTool('select'); }} className="w-10 h-10 bg-white rounded-lg p-1 shrink-0"><img src="https://i.ibb.co/3W6qWq9/sticker1.png" className="w-full h-full object-contain"/></button>
               <button onClick={() => { const stickerUrl = 'https://i.ibb.co/L5k6nYZ/sticker2.png'; const newImg: ImageNode = { id: Date.now().toString(), url: stickerUrl, x: 50, y: 50, width: 80, height: 80, rotation: 0 }; setImages([...images, newImg]); saveHistory(lines, texts, [...images, newImg]); setTool('select'); }} className="w-10 h-10 bg-white rounded-lg p-1 shrink-0"><img src="https://i.ibb.co/L5k6nYZ/sticker2.png" className="w-full h-full object-contain"/></button>
               <button onClick={() => { const stickerUrl = 'https://i.ibb.co/v4x3p4V/sticker3.png'; const newImg: ImageNode = { id: Date.now().toString(), url: stickerUrl, x: 50, y: 50, width: 80, height: 80, rotation: 0 }; setImages([...images, newImg]); saveHistory(lines, texts, [...images, newImg]); setTool('select'); }} className="w-10 h-10 bg-white rounded-lg p-1 shrink-0"><img src="https://i.ibb.co/v4x3p4V/sticker3.png" className="w-full h-full object-contain"/></button>
               <button onClick={() => { const stickerUrl = 'https://i.ibb.co/Ssw1D44/sticker4.png'; const newImg: ImageNode = { id: Date.now().toString(), url: stickerUrl, x: 50, y: 50, width: 80, height: 80, rotation: 0 }; setImages([...images, newImg]); saveHistory(lines, texts, [...images, newImg]); setTool('select'); }} className="w-10 h-10 bg-white rounded-lg p-1 shrink-0"><img src="https://i.ibb.co/Ssw1D44/sticker4.png" className="w-full h-full object-contain"/></button>
            </div>
         </div>
      </div>

      {/* STEP 2: LONG TEXT */}
      <div className={cn("flex-1 bg-white p-4 overflow-y-auto", mobileStep === 2 ? "block" : "hidden")}>
         <div className="w-full h-full flex flex-col border border-black shadow-[4px_4px_0px_0px_rgba(0,0,0,1)] p-4 relative">
            <h2 className="text-xl font-bold italic lowercase mb-4 border-b-4 border-black pb-1 inline-block self-start">viết thêm vài lời...</h2>
            <div className="flex-1 w-full bg-white transition-all overflow-y-auto rich-text-editor" style={{ fontFamily: ltFont, fontSize: `${ltSize}px`, color: ltColor, textAlign: ltAlign, lineHeight: 1.5 }}>
               <EditorContent editor={editor} className="h-full focus:outline-none p-2 border-2 border-black/10 focus-within:border-black min-h-full" />
            </div>
            {/* Minimal Toolbar for Tiptap */}
            <div className="flex gap-2 mt-4 bg-zinc-100 p-2 border border-black justify-between">
               <button onClick={() => editor?.chain().focus().toggleBold().run()} className={cn("p-1", editor?.isActive('bold') ? "bg-black text-white" : "")}><Bold className="w-4 h-4"/></button>
               <button onClick={() => editor?.chain().focus().toggleItalic().run()} className={cn("p-1", editor?.isActive('italic') ? "bg-black text-white" : "")}><Italic className="w-4 h-4"/></button>
               <button onClick={() => editor?.chain().focus().toggleUnderline().run()} className={cn("p-1", editor?.isActive('underline') ? "bg-black text-white" : "")}><Underline className="w-4 h-4"/></button>
               <div className="w-px bg-zinc-300 mx-1"></div>
               <button onClick={() => editor?.chain().focus().setTextAlign('left').run()} className={cn("p-1", editor?.isActive({ textAlign: 'left' }) ? "bg-black text-white" : "")}><AlignLeft className="w-4 h-4"/></button>
               <button onClick={() => editor?.chain().focus().setTextAlign('center').run()} className={cn("p-1", editor?.isActive({ textAlign: 'center' }) ? "bg-black text-white" : "")}><AlignCenter className="w-4 h-4"/></button>
               <button onClick={() => editor?.chain().focus().setTextAlign('right').run()} className={cn("p-1", editor?.isActive({ textAlign: 'right' }) ? "bg-black text-white" : "")}><AlignRight className="w-4 h-4"/></button>
            </div>
         </div>
      </div>

      {/* STEP 3: VOICE */}
      <div className={cn("flex-1 bg-white p-6 flex items-center justify-center", mobileStep === 3 ? "flex" : "hidden")}>
         <div className="w-full max-w-sm border-4 border-black p-6 shadow-[8px_8px_0px_0px_rgba(0,0,0,1)] flex flex-col items-center">
            <h2 className="text-2xl font-black italic lowercase mb-8 text-center">lời nhắn thoại</h2>
            <VoiceRecorder 
               initialAudioUrl={audioUrl}
               onRecordingComplete={(blob) => { setAudioBlob(blob); if (blob) setAudioUrl(URL.createObjectURL(blob)); }} 
               onClear={() => { setAudioBlob(null); setAudioUrl(null); }} 
            />
            <p className="mt-8 text-center text-[11px] text-zinc-500 uppercase font-bold">
               {audioBlob ? "đã lưu bản ghi âm" : "nhấn nút mic để bắt đầu ghi âm"}
            </p>
         </div>
      </div>

    </div>
  );
}
"""
    with open('src/components/MobileGuestbookEditor.tsx', 'w') as f:
        f.write(parts[0] + new_return)

