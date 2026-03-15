nextflow.enable.dsl=2

// Giriş dosyası parametresi
params.fastq = "data/sample.fastq"
params.outdir = "results"

process RUN_QC_TOOL {
    publishDir "${params.outdir}/qc_tool", mode: 'copy'

    input:
    path fastq

    output:
    path "qc_report.html"

    script:
    """
    fastp -i $fastq -o out.fastq -h qc_report.html --thread 4
    """
}

process RUN_CUSTOM_ANALYSIS {
    publishDir "${params.outdir}/analysis", mode: 'copy'

    input:
    path fastq

    output:
    path "read_stats.csv"

    script:
    """
    python ${projectDir}/scripts/qc_analysis.py $fastq read_stats.csv
    """
}

process GENERATE_PLOTS {
    publishDir "${params.outdir}/plots", mode: 'copy'

    input:
    path stats_csv

    output:
    path "*.png"

    script:
    """
    python ${projectDir}/scripts/visualize_results.py $stats_csv
    """
}

workflow {
    qc_output = RUN_QC_TOOL(params.fastq)
    analysis_csv = RUN_CUSTOM_ANALYSIS(params.fastq)
    GENERATE_PLOTS(analysis_csv)
}