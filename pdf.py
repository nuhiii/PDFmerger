import pypdf
import sys

#include as many PDFs as we want
inputs = sys.argv[1:]

def pdf_combiner(pdf_list):
    for pdf in pdf_list:
        print(pdf)

pdf_combiner(inputs)