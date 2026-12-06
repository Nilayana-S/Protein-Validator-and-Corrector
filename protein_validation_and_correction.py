# Protein Sequence Validator
# Checking for inconsistensies in a protein sequence and reporting them and correcting the sequence
def protein_correction(protein):
    protein = protein.upper().strip().replace(" ","")
    if not protein:
        print("No sequence added. Try Again!")
        return
    amino_acids = "ACDEFGHIKLMNPQRSTVWY"
    inconsistencies = list()
    corrected_seq = list()
    location = {}
    for char in range(len(protein)):
        if protein[char] not in amino_acids:
            inconsistencies.extend(protein[char])
            location.update({char+1 : protein[char]})
            continue
        elif protein[char] in amino_acids:
            corrected_seq.extend(protein[char])
            continue
    if not inconsistencies: # if the list is empty then it means there are no inconsistencies in the protein sequence. 
        # 'not' flips the boolean value: an empty list evaluates to False, so 'not' changes it to True and the 'if' block runs.
        # Simply put: whenever you want to check for a negative/opposite condition, use 'not'.
        print (f"No insconsistencies found in the protein sequence. \nThe protein sequence is {protein}")
    else:
        print(f"Length of the original protein sequence (including inconsistencies) is {len(protein)}")
        print (f"Following is the sequence inconsistency: {''.join(inconsistencies)} \nFollowing is the corrected sequence: {''.join(corrected_seq)}")
        print(f"The detailed list of inconsistencies and their location is as follows {location}")
protein_correction(input("Enter the protein sequence to be checked for inconsistencies: "))