import argparse
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os


def visualize_and_summarize(csv_file, output_dir):
    """
    Reads the QC metrics CSV, prints summary statistics,
    and generates distribution plots for Professor Kilic.
    """
    # Veriyi yükle
    df = pd.read_csv(csv_file)

    # Çıktı klasörü yoksa oluştur
    os.makedirs(output_dir, exist_ok=True)

    # 1. Özet İstatistikleri Hesapla ve Yazdır
    print("\n--- Summary Statistics ---")
    metrics = {
        'GC_Content_Pct': 'GC Content (%)',
        'Read_Length': 'Read Length (bp)',
        'Mean_Quality': 'Mean Quality Score'
    }

    for col, name in metrics.items():
        mean_val = df[col].mean()
        median_val = df[col].median()
        print(f"{name}:")
        print(f"  Mean (Ortalama):   {mean_val:.2f}")
        print(f"  Median (Medyan):   {median_val:.2f}\n")

    # Seaborn ile grafik temasını belirle (Daha profesyonel görünür)
    sns.set_theme(style="whitegrid")

    # 2. GC Content Grafiği
    plt.figure(figsize=(8, 5))
    sns.histplot(df['GC_Content_Pct'], kde=True, color='skyblue')
    plt.title('Distribution of GC Content (%)')
    plt.xlabel('GC Content (%)')
    plt.ylabel('Frequency')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'gc_content_distribution.png'))
    plt.close()

    # 3. Read Length Grafiği
    plt.figure(figsize=(8, 5))
    sns.histplot(df['Read_Length'], kde=True, color='lightgreen')
    plt.title('Distribution of Read Lengths')
    plt.xlabel('Read Length (Base Pairs)')
    plt.ylabel('Frequency')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'read_length_distribution.png'))
    plt.close()

    # 4. Mean Quality Score Grafiği
    plt.figure(figsize=(8, 5))
    sns.histplot(df['Mean_Quality'], kde=True, color='salmon')
    plt.title('Distribution of Mean Read Quality Scores')
    plt.xlabel('Mean Quality Score (Phred)')
    plt.ylabel('Frequency')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'quality_score_distribution.png'))
    plt.close()

    print(f"Plots successfully saved to the '{output_dir}' directory.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Visualize QC metrics from CSV.")
    parser.add_argument("-i", "--input", required=True, help="Path to input CSV file")
    parser.add_argument("-o", "--outdir", required=True, help="Directory to save output plots")
    args = parser.parse_args()

    visualize_and_summarize(args.input, args.outdir)