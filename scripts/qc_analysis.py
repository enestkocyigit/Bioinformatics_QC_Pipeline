import argparse
import pandas as pd
from Bio import SeqIO
import statistics


def calculate_read_metrics(fastq_file, output_csv):
    """
    Reads a FASTQ file and calculates GC content, read length,
    and mean quality score for each read.
    """
    print(f"Analyzing {fastq_file}...")

    metrics_list = []

    # Biopython ile FASTQ dosyasını parse ediyoruz
    for record in SeqIO.parse(fastq_file, "fastq"):
        sequence = str(record.seq)

        # 1. Read Length (Okuma Uzunluğu)
        read_length = len(sequence)

        # 2. GC Content (GC İçeriği Yüzdesi)
        g_count = sequence.count('G')
        c_count = sequence.count('C')
        # Sıfıra bölünme hatasını önlemek için küçük bir kontrol
        gc_content = ((g_count + c_count) / read_length * 100) if read_length > 0 else 0

        # 3. Mean Read Quality Score (Ortalama Kalite Skoru)
        quality_scores = record.letter_annotations["phred_quality"]
        mean_quality = statistics.mean(quality_scores) if quality_scores else 0

        # Her okuma için sözlük oluşturup listeye ekliyoruz
        metrics_list.append({
            'Read_ID': record.id,
            'Read_Length': read_length,
            'GC_Content_Pct': gc_content,
            'Mean_Quality': mean_quality
        })

    # Listeyi Pandas DataFrame'e çevir ve CSV olarak kaydet
    df = pd.DataFrame(metrics_list)
    df.to_csv(output_csv, index=False)

    print(f"Analysis complete! Results saved to {output_csv}")


if __name__ == "__main__":
    # Terminalden argüman alabilmek için argparse kullanıyoruz
    parser = argparse.ArgumentParser(description="Calculate QC metrics from a FASTQ file.")
    parser.add_argument("-i", "--input", required=True, help="Path to input FASTQ file")
    parser.add_argument("-o", "--output", required=True, help="Path to output CSV file")

    args = parser.parse_args()

    calculate_read_metrics(args.input, args.output)