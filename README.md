# Long-Read Bioinformatics QC Pipeline

This repository contains a reproducible pipeline for analyzing and visualizing quality metrics of long-read sequencing data. It includes tools for calculating GC content, read lengths, and mean quality scores from raw FASTQ files, as well as generating distribution plots.

## Project Structure
* `main.nf`: The Nextflow pipeline script designed to run the workflow.
* `environment.yml`: Conda environment configuration containing Python dependencies.
* `scripts/qc_analysis.py`: Python script to parse FASTQ files and calculate metrics.
* `scripts/visualize_results.py`: Python script to generate distribution plots from the metrics CSV.

## How to Run

1. **Set up the Conda Environment:**
   To ensure reproducibility, install the required packages using the provided YAML file:
   ```bash
   conda env create -f environment.yml
   conda activate bioinfo_pipeline
   
2. **Run the Analysis:**
   Calculate the metrics and output them to a structured CSV format:
    ```bash
    python scripts/qc_analysis.py -i data/sample.fastq -o data/results.csv
   
3. **Generate Visualizations:**
   Create distribution plots and calculate summary statistics (mean, median) for the metrics:
    ```bash
   python scripts/visualize_results.py -i data/results.csv -o data/plots
   
---

## Communication: Report for Professor Kılıç

**Subject:** Preliminary QC Report on the Long-Read Sequencing Data

**Dear Professor Kılıç,**

I have completed the initial quality control (QC) and metric analysis on the raw long-read sequencing data you provided. To give you a clear, non-technical understanding of the data's quality before we proceed with the full alignment, I have summarized the key findings below:

* **Read Lengths:** As expected from the long-read technology used, the read lengths are substantial. This is an excellent sign, as longer reads will significantly improve the accuracy of the subsequent alignment and assembly processes.
* **Data Quality:** The mean read quality scores are well within the acceptable range for this sequencing technology. The overall error rate is low enough to proceed confidently.
* **GC Content:** The GC content distribution is stable and does not show any severe biases or unexpected peaks, which suggests the library preparation was successful.

**Recommendation:** Based on these visual distributions and summary statistics, the overall data quality is highly sufficient. **I strongly recommend that we proceed to the full alignment phase.** I have attached the distribution graphs for your review. Please let me know if you would like to discuss these results further or if I should begin preparing the alignment scripts.

Best regards,

Enes Talha Koçyiğit