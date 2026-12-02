import sys, fitz
for n in sys.argv[1:]:
    d = fitz.open(f"{n}.svg")
    pdf = fitz.open("pdf", d.convert_to_pdf()); pdf.save(f"{n}.pdf")
    pdf[0].get_pixmap(dpi=200).save(f"{n}.png")
print("rendered")
