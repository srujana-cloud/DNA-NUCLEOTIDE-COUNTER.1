# DNA Nucleotide Counter

dna = input("Enter the DNA sequence: ").upper()

if all(base in "ATGC" for base in dna) and dna:
    print("\nDNA Nucleotide Count:")

    print("Adenine (A):", dna.count("A"))
    print("Thymine (T):", dna.count("T"))
    print("Guanine (G):", dna.count("G"))
    print("Cytosine (C):", dna.count("C"))

    print("\nTotal nucleotides:", len(dna))
else:
    print("Invalid DNA sequence!")