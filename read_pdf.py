import pymupdf
pdf = pymupdf.open("data/sec/SEC-2023-CYBER-RULE.pdf")
print("Number of pages:", len(pdf))
page = pdf[0]           
text = page.get_text() 

print(text[:1000])    