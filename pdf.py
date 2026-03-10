import pypdf
import sys

#include as many PDFs as we want
inputs = sys.argv[1:]

def pdf_combiner(pdf_list):
    merger = pypdf.PdfWriter()
    # print(merger)
    for pdf in pdf_list:
        merger.append(pdf)
    merger.write('super.pdf')

pdf_combiner(inputs)