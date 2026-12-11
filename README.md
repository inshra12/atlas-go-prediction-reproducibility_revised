# ATLAS molecular-dynamics features for Gene Ontology prediction

This repository contains the notebooks, input data, processed features, model checkpoints, ten-seed results, explainability outputs, and figures used in the study. The analysis evaluates 27 architecture–feature combinations across ten training seeds (42, 1, 7, 21, 35, 50, 63, 77, 91, and 105).

## Repository contents

- `src/`: ordered Jupyter notebooks for setup, data preparation, feature extraction, training/evaluation, PESD and PES explainability, and publication figures.
- `configs/config.yaml`: relative paths and analysis settings.
- `data/raw/`: ATLAS, UniProtKB-derived labels/sequences, and Gene Ontology ontology inputs.
- `data/processed/`: homology-aware split, features, labels, scaling/imputation objects, audit tables, and model checkpoints.
- `results/tables/`: per-seed and summary metrics, matched tests, hyperparameter logs, prevalence audits, and explainability tables.
- `results/figures/`: analysis figures; `manuscript_figure_updates/` contains corrected figure assets used for the manuscript.
- `package_versions.txt`: captured environment snapshot from the supplied project.

## Run from a clean checkout

The notebooks use paths relative to the repository root. Start Jupyter or Colab with the repository root as the working directory. For Google Colab, clone the repository and change into it before opening/running notebooks:

```bash
 git clone https://github.com/inshra12/atlas-go-prediction-reproducibility_revised.git
 cd <repository>
 pip install -r requirements.txt
```

The data-preparation notebook uses CD-HIT for 40% identity clustering. On Debian/Ubuntu/Colab, install it with `apt-get install cd-hit`; on other systems, install CD-HIT and make the executable available on `PATH`. Install a PyTorch build compatible with the available hardware before running the notebooks. `package_versions.txt` records the reference environment; its PyTorch wheel is platform-specific.

Run notebooks in this order:

1. `src/00_setup.ipynb`
2. `src/01_data_preparation.ipynb`
3. `src/02_feature_extraction.ipynb`
4. `src/03_training_evaluation.ipynb`
5. `src/04_xai_pesd.ipynb` and `src/05_xai_pes.ipynb`
6. `src/06_publication_figures.ipynb`

Feature extraction downloads pretrained protein-language-model weights and can require substantial GPU memory and runtime. Training executes 27 model-feature configurations over ten seeds. The processed arrays and result tables are included, so the figure notebook can be run without rerunning model training. Full training and feature extraction regenerate their respective outputs.

## Reproducing the manuscript-specific corrected figures

After installing the dependencies, run:

```bash
python src/07_reproduce_manuscript_figures.py
```

This creates PNG and PDF files for manuscript Figures 5, 11, and 15 from the supplied result tables. The source tables remain the numeric source of truth.

## Data sources

`data/raw/ATLAS.csv` contains ATLAS protein-dynamics descriptors; `data/raw/sequence_GoLabels.csv` contains sequence and GO-label inputs derived from UniProtKB; and `data/raw/go-basic.obo` contains the Gene Ontology ontology. Cite the corresponding data resources and papers when reusing these files. Raw source data are included for reproducibility; check the source providers' current terms before redistribution outside this package.

## Known manuscript-alignment item

The manuscript's headline comparison reports ResFFN + PE (test Fmax 0.454), while `src/06_publication_figures.ipynb` selects the ResFFN feature set with the highest mean validation Fmax, which is PES in the supplied summary CSV. These are different selection rules. The authors should reconcile this choice in the manuscript and figures before publication; the package preserves both the supplied source results and the manuscript-specific PE figure mapping transparently.

## Publication and licensing

Before public release, add the final repository URL to the manuscript and select a software/data license approved by all authors and compatible with the upstream data terms. No new license has been assigned in this package.
