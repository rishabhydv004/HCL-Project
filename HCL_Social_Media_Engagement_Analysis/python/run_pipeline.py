"""Run the complete synthetic-data, cleaning, analysis and Power BI-model pipeline."""
from generate_synthetic_dataset import main as generate
from clean_posts import main as clean
from analyze_posts import main as analyze
from build_powerbi_model import main as build_model

if __name__ == "__main__":
    print("[1/4] Generating reproducible synthetic raw dataset...")
    generate()
    print("[2/4] Cleaning records and producing quality report...")
    clean()
    print("[3/4] Running EDA, verification and insights...")
    analyze()
    print("[4/4] Building Power BI star-schema CSV files...")
    build_model()
    print("Pipeline completed successfully.")
