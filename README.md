# Protein Sequence Validator & Cleaner

A lightweight Python program that checks raw protein sequences for invalid or non-standard characters, pinpoints their exact 1-based positions, and outputs a cleaned amino acid sequence.


| ⚠️ Important Note |
| :--- |
| Works best for sequences under **4,000 amino acids**. Very long sequences may get cut off if pasted directly into the terminal. |


## Why Sequence Verification Is Important

In bioinformatics and computational biology, raw sequence data frequently contains formatting artifacts, accidental numbers, spaces, or ambiguous/non-standard characters introduced during manual entry, file parsing, or sequencing errors. 

Running unverified sequences through downstream tools—such as **BLAST searches, molecular weight calculators, multiple sequence alignments, or 3D structure predictors**—can cause software crashes or produce inaccurate biological results. Verifying and sanitizing sequences against the 20 standard IUPAC amino acids (`A, C, D, E, F, G, H, I, K, L, M, N, P, Q, R, S, T, V, W, Y`) ensures data integrity before analysis.

## Features

* **Input Normalization:** Automatically converts lowercase letters to uppercase and strips out accidental spaces.
* **Empty Input Handling:** Detects blank submissions and prompts the user to try again.
* **Standard Amino Acid Validation:** Checks every residue against the 20 standard amino acids.
* **Position-Specific Error Reporting:** Identifies all invalid characters and maps their exact sequence positions (`{position: character}`).
* **Sequence Correction:** Outputs a cleaned, ready-to-use protein sequence alongside sequence length metrics.

## How to Run

1. Make sure you have **Python 3** installed.
2. Clone this repository or download the script.
3. Run the script in your terminal:
   ```bash
   python protein_validation_and_correction.py
   ```

## Example Usage

**Input with inconsistencies:**
```text
Enter the protein sequence to be checked for inconsistencies: MEEPQSDPSVEPPLSQETFSDLWKL2zzxLPENNVLSPLPSQAMDDLMLSPDDIEQWFTEDPGPDEAPRMPEAA PPVAPAPAAPTPAAPAxzPAPSWPLSSSVPSQKTYQGSYGFRLGFLHSGTAKSVTCTYSPALNKMFCQLAKT
Length of the original protein sequence (including inconsistencies) is 146
Following is the sequence inconsistency: 2ZZXXZ 
Following is the corrected sequence: MEEPQSDPSVEPPLSQETFSDLWKLLPENNVLSPLPSQAMDDLMLSPDDIEQWFTEDPGPDEAPRMPEAAPPVAPAPAAPTPAAPAPAPSWPLSSSVPSQKTYQGSYGFRLGFLHSGTAKSVTCTYSPALNKMFCQLAKT
The detailed list of inconsistencies and their location is as follows {26: '2', 27: 'Z', 28: 'Z', 29: 'X', 91: 'X', 92: 'Z'}
```

**Valid input:**
```text
Enter the protein sequence to be checked for inconsistencies: ACDEFGHIK
No inconsistencies found in the protein sequence.
The protein sequence is ACDEFGHIK
```

## Current Limitations & Future Scope

* **Ambiguous & Non-Standard Residues:** Standard IUPAC ambiguity codes (`B`, `Z`, `X`) and rare amino acids (`U` for Selenocysteine, `O` for Pyrrolysine) are currently flagged as inconsistencies.
* **Stop Codons:** Terminal stop codon symbols (`*`) are stripped out rather than preserved.
* **Input Format:** Currently accepts pasted terminal input rather than reading `.fasta` or `.txt` files directly from disk, and does not parse or ignore `>` FASTA headers.


