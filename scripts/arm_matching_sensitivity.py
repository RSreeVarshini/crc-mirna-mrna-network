"""
Sensitivity analysis: strict miRNA-arm matching (manuscript Sections 2.4, 2.14 and 3.11; Supplementary Table S4).

How to run: open notebooks/01_network_ML_survival_analysis.ipynb, run Steps 0-5,
then paste this file into a new cell directly below Step 5 and run it.
It uses the objects `mti`, `mir_df`, `edges`, `re`, `pd` and `nx` created in those steps
and does not change any result of the notebook.
"""

# ---- 1. Network pairs supported only by a miRTarBase record for the opposite arm ----
sup = (mti[["miRNA", "mkey", "Target Gene"]]
       .merge(mir_df[["miRNA_id", "mkey"]], on="mkey")
       .rename(columns={"Target Gene": "gene"})
       .merge(edges[["miRNA_id", "gene"]], on=["miRNA_id", "gene"]))

def arm(s):
    m = re.search(r"-(5p|3p)$", str(s))
    return m.group(1) if m else None

sup["array_arm"] = sup.miRNA_id.map(arm)
sup["miRTarBase_arm"] = sup.miRNA.map(arm)
sup["arm_ok"] = sup.array_arm.isna() | (sup.array_arm == sup.miRTarBase_arm)

ok = sup.groupby(["miRNA_id", "gene"]).arm_ok.any()
bad = ok[~ok]
print("Total network edges checked:", len(ok))
print("Edges supported ONLY by the other arm:", len(bad))
if len(bad):
    print(sup.merge(bad.reset_index()[["miRNA_id", "gene"]], on=["miRNA_id", "gene"])
             [["miRNA_id", "gene", "miRNA"]].drop_duplicates().to_string(index=False))

# ---- 2. Network, hubs and candidates after removing these pairs ----
bad_set = set(map(tuple, bad.reset_index()[["miRNA_id", "gene"]].values))
edges_strict = edges[[(m, g) not in bad_set for m, g in zip(edges.miRNA_id, edges.gene)]]
print("\nStrict network: pairs / miRNAs / genes =", len(edges_strict), "/",
      edges_strict.miRNA_id.nunique(), "/", edges_strict.gene.nunique())
print("Genes lost from network:", sorted(set(edges.gene) - set(edges_strict.gene)))
print("miRNAs lost from network:", sorted(set(edges.miRNA_id) - set(edges_strict.miRNA_id)))

G2 = nx.Graph(); G2.add_edges_from(zip(edges_strict.miRNA_id, edges_strict.gene))
deg2 = pd.Series(dict(G2.degree())); mirs2 = set(edges_strict.miRNA_id)
mdeg2 = deg2[deg2.index.isin(mirs2)].sort_values(ascending=False)
gdeg2 = deg2[~deg2.index.isin(mirs2)].sort_values(ascending=False)
print("\nTop miRNAs by degree:\n", mdeg2.head(12).to_string())
cut2 = int(gdeg2.iloc[14])
hub_incl2 = list(gdeg2[gdeg2 >= cut2].index)
print(f"\nDegree at 15th gene position: {cut2}; genes with degree >= {cut2}:", hub_incl2)

# Top-20 STRING hubs as obtained in Step 9 of notebook 01 (query date 28 October 2026)
PPI_HUB = ["MYC", "E2F1", "CCNA2", "BCL2", "BIRC5", "CCND1", "CCNB1", "PLK1", "MMP9", "CDKN1A",
           "CDK4", "FOXM1", "AURKB", "IL6", "EZH2", "CDC25A", "CCNE1", "PPARG", "CD44", "CDKN2A"]
print("Candidates (inclusive rule):", [g for g in hub_incl2 if g in PPI_HUB])
print("Original 5 all retained:", {"BCL2", "CDKN1A", "CCND1", "CD44", "PPARG"} <= set(hub_incl2))
ml26 = ["ARID3A", "MACC1", "MET", "MMP11", "MYC", "PHLPP2", "TGIF2", "WNT2", "ADCY6", "CASP7", "CBFB",
        "CCND1", "CDK4", "CPEB3", "CXCL12", "DSC2", "E2F6", "EIF5A2", "HPGD", "IL6R", "KLF4", "MEST",
        "NSUN5", "SOX9", "TCF21", "WEE1"]
print("26-panel genes no longer in network:", [g for g in ml26 if g not in set(edges_strict.gene)])

# Output obtained for the manuscript:
#   11 of 211 edges opposite-arm only; strict network 200 / 51 / 124;
#   genes lost: ADA, CXCL12, GPC4; miRNAs lost: miR-140-3p, miR-28-3p, miR-342-5p, miR-886-5p;
#   same 10 hub miRNAs; all 5 candidates retained; same 9 inclusive-rule candidates;
#   26-panel gene no longer in network: CXCL12.
