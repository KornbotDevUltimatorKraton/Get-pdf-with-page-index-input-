from pypdf import PdfReader

mapping_key = {} 
context_extraction = {} #Getting the context extraction
reader = PdfReader("static/Components_PDFdoc/kornbot380@hotmail/Smart_Robots/Microcontroller/stm32f401cb.pdf")
total_pages = len(reader.pages)
print("Page indexing: ",total_pages)
outlines = reader.outline
print(outlines[2])
def extract_outline(outlines, reader, level=0, result=None):
    if result is None:
        result = []

    for item in outlines:
        if isinstance(item, list):
            extract_outline(item, reader, level + 1, result)
        else:
            page_index = reader.get_destination_page_number(item)
            result.append({
                "title": item.title,
                "page_index": page_index,   # 0-based
                "page_number": page_index + 1,
                "level": level
            })

    return result
toc = extract_outline(reader.outline, reader)

for entry in toc:
    print(entry)

'''
for index in range(0,total_pages):
      page = reader.pages[index]
      category = page.extract_text()
      #.split("\n")
      print("Category: ",index,category)
      #print(index+1,page.extract_text())
      #mapping_key[str(category)] = index 
      #print("Context extract: ",category[1])
      #context_extraction[category] = index
#print("Mapping data: ",mapping_key) 
#print("Context mapping: ",context_extraction)
'''
