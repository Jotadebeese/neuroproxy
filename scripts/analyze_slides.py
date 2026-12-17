import pptx
import os

prs = pptx.Presentation(r'G:\My Drive\AI Builder Cup - 2026\NeuroProxy _ AI Builder Cup Pitch Deck.pptx')
os.makedirs('extracted_slide_assets', exist_ok=True)

with open('slide_analysis.txt', 'w', encoding='utf-8') as out:
    out.write(f"Slide Dimensions: Width={prs.slide_width} ({prs.slide_width/914400:.2f} in), Height={prs.slide_height} ({prs.slide_height/914400:.2f} in)\n\n")
    for s_idx, slide in enumerate(prs.slides):
        out.write(f"================================ SLIDE {s_idx + 1} ================================\n")
        for sh_idx, shape in enumerate(slide.shapes):
            if shape.shape_type == pptx.enum.shapes.MSO_SHAPE_TYPE.PICTURE:
                image = shape.image
                filename = f"extracted_slide_assets/s{s_idx+1}_img{sh_idx}_{image.filename}"
                with open(filename, 'wb') as f:
                    f.write(image.blob)
                out.write(f"  [PICTURE {sh_idx}] name='{shape.name}' {image.filename} ({len(image.blob)} bytes) pos: (x={shape.left/914400:.2f}in, y={shape.top/914400:.2f}in, w={shape.width/914400:.2f}in, h={shape.height/914400:.2f}in) file={filename}\n")
            elif shape.has_text_frame:
                text_clean = shape.text_frame.text.replace('\n', '\n    ')
                out.write(f"  [TEXT {sh_idx}] name='{shape.name}' pos: (x={shape.left/914400:.2f}in, y={shape.top/914400:.2f}in, w={shape.width/914400:.2f}in, h={shape.height/914400:.2f}in)\n    {text_clean}\n")
            elif shape.has_table:
                out.write(f"  [TABLE {sh_idx}] name='{shape.name}' rows={len(shape.table.rows)} cols={len(shape.table.columns)} pos: (x={shape.left/914400:.2f}in, y={shape.top/914400:.2f}in, w={shape.width/914400:.2f}in, h={shape.height/914400:.2f}in)\n")
                for row in shape.table.rows:
                    out.write('    | ' + ' | '.join(cell.text.replace('\n', ' ') for cell in row.cells) + ' |\n')
            else:
                out.write(f"  [SHAPE {sh_idx}] type={shape.shape_type} name='{shape.name}' pos: (x={shape.left/914400:.2f}in, y={shape.top/914400:.2f}in, w={shape.width/914400:.2f}in, h={shape.height/914400:.2f}in)\n")

print("Done analyzing slides")
