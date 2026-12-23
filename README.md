# Interpretable machine learning and experimentally validated miRNA–mRNA networks 
for biomarker discovery in colorectal cancer 

Code for the manuscript:

> Sree Varshini R, Bhashkar Datta Chaudhuri, Adrija Bhattacharya, Kavitha Thirumurugan.
> *Interpretable machine learning and experimentally validated miRNA–mRNA networks 
for biomarker discovery in colorectal cancer.*

School of Bio Sciences and Technology, and School of Computer Science and Engineering, Vellore Institute of Technology, Vellore 632 014, Tamil Nadu, India.

## What the code does

**1. `notebooks/01_network_ML_survival_analysis.ipynb`**

Differential expression (GSE44076, GSE35834) → miRTarBase-validated inverse miRNA–mRNA network → hubs → Enrichr enrichment and inflammatory terms → STRING PPI and candidate genes → validation in GSE9348 → DGIdb → machine-learning feature selection and cross-platform classifier transfer → miRNA signature → NMF subtypes → LASSO-Cox survival (GSE39582) → sensitivity analyses

**2. `notebooks/02_miRNA_target_binding_analysis.ipynb`**

3′UTR download (RefSeq), TargetScan seed-match sites, ViennaRNA RNAduplex ΔG, shuffled-miRNA background

**3. `scripts/arm_matching_sensitivity.py`**

Strict miRNA-arm matching sensitivity analysis (paste below Step 5 of notebook 01)

Both notebooks are saved **with their outputs**, so every number in the manuscript can be checked without re-running.

## Data

| Role | Source | Platform |
| --- | --- | --- |
| mRNA discovery | GEO GSE44076 | GPL13667 |
| miRNA discovery | GEO GSE35834 (metastases excluded) | GPL8786 |
| Independent validation | GEO GSE9348 | GPL570 |
| Survival | GEO GSE39582 (discovery subset) | GPL570 |
| Validated miRNA–target interactions | miRTarBase human MTI table | — |
| 3′UTR sequences | NCBI RefSeq NM_000610.4, NM_053056.3, NM_000963.4 | — |

GEO and RefSeq data are downloaded automatically. The miRTarBase table is not included in this repository; see [`data/README.md`](data/README.md).

## How to run

**Google Colab**

1. Open a notebook in Colab (File → Upload notebook, or open it from GitHub).
2. Notebook 01: upload `miRTarBase_MTI.xlsx` when asked.
   Notebook 02: put your e-mail address in Step 1 (NCBI requirement).
3. Runtime → Run all. Outputs are saved as `analysis_outputs.zip` / `binding_outputs.zip`.

**Locally**

```bash
pip install -r requirements.txt
jupyter lab
```

## Reproducibility notes

* All random seeds are fixed (42 unless stated in the code).
* Enrichr, STRING and DGIdb are queried online; their content changes over time. The results in the paper were obtained on **28 October 2026** (notebook 01) and **9 December 2026** (notebook 02).
* Software versions are listed in `requirements.txt`; notebook 01 also writes them to `tables/software_versions.csv`.

## Citation

If you use this code, please cite the article (details will be added on publication).

## Contact

Sree Varshini R — sreevarshini.r2024@vitstudent.ac.in

Corresponding author: Dr. Kavitha Thirumurugan — m.kavitha@vit.ac.in
