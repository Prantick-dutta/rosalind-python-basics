s="AAAACCCGGT"
reverse_dna=s[::-1]
print(reverse_dna)
complement={"A":"T","T":"A","C":"G","G":"C"}
result=""
for base in reverse_dna:
    result+=complement[base]
print(result )