# Validated miRNA–mRNA regulatory network linking inflammatory signalling to colorectal cancer

Code for the manuscript:

> Sree Varshini, Kavitha Thirumurugan. \\\*Integrative analysis of an experimentally validated microRNA–mRNA regulatory network links inflammatory signaling to colorectal cancer.

School of Bio Sciences and Technology, Vellore Institute of Technology, Vellore, India.

## What the code does



1. **notebooks/01\\\\\\\_network\\\\\\\_ML\\\\\\\_survival\\\\\\\_analysis.ipynb**



Differential expression (GSE44076, GSE35834) → miRTarBase-validated inverse miRNA–mRNA network → hubs → Enrichr enrichment and inflammatory terms → STRING PPI and candidate genes → validation in GSE9348 → DGIdb → machine-learning feature selection and cross-platform classifier transfer → miRNA signature → NMF subtypes → LASSO-Cox survival (GSE39582) → sensitivity analyses



**2. notebooks/02\\\\\\\_miRNA\\\\\\\_target\\\\\\\_binding\\\\\\\_analysis.ipynb**



3′UTR download (RefSeq), TargetScan seed-match sites, ViennaRNA RNAduplex ΔG, shuffled-miRNA background

scripts/arm\\\\\\\_matching\\\\\\\_sensitivity.py`	Strict miRNA-arm matching sensitivity analysis (paste below Step 5 of notebook 01)

Both notebooks are saved **with their outputs**, so every number in the manuscript can be checked without re-running.

## Data

|Role|Source|Platform|
|-|-|-|
|mRNA discovery|GEO GSE44076|GPL13667|
|miRNA discovery|GEO GSE35834 (metastases excluded)|GPL8786|
|Independent validation|GEO GSE9348|GPL570|
|Survival|GEO GSE39582 (discovery subset)|GPL570|
|Validated miRNA–target interactions|miRTarBase human MTI table|—|
|3′UTR sequences|NCBI RefSeq NM\_000610.4, NM\_053056.3, NM\_000963.4|—|

GEO and RefSeq data are downloaded automatically. The miRTarBase table is **not** included in this repository; see [`data/README.md`](data/README.md).

## How to run

1. **Google Colab** 
2. Open a notebook in Colab (File → Upload notebook, or open it from GitHub).
3. Notebook 01: upload `miRTarBase\\\_MTI.xlsx` when asked.
Notebook 02: put your e-mail address in Step 1 (NCBI requirement).
4. Runtime → Run all. Outputs are saved as `analysis\\\_outputs.zip` / `binding\\\_outputs.zip`.

**Locally**



bash
pip install -r requirements.txt
jupyter lab
```

## Reproducibility notes

* All random seeds are fixed (42 unless stated in the code).
* Enrichr, STRING and DGIdb are queried online; their content changes over time. The results in the paper were obtained on **28 October 2026** (notebook 01) and **9 December 2026** (notebook 02).
* Software versions are listed in `requirements.txt`; notebook 01 also writes them to `tables/software\\\_versions.csv`.

## Citation

If you use this code, please cite the article (details will be added on publication).

## Contact

Sree Varshini R — sreevarshini.r2024@vitstudent.ac.in
Corresponding author: Dr. Kavitha Thirumurugan — m.kavitha@vit.ac.in

