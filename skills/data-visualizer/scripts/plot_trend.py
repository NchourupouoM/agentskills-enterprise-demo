import sys
import matplotlib.pyplot as plt
import os

def generate_chart(data_str):
    try:
        # Format attendu : "2021,2022,2023|150,180,215"
        years_raw, values_raw = data_str.split('|')
        years = [x.strip() for x in years_raw.split(',')]
        values = [float(x.strip()) for x in values_raw.split(',')]

        # Style du graphique (Propre et moderne)
        plt.figure(figsize=(10, 6))
        plt.plot(years, values, marker='o', linestyle='-', color='#1f77b4', linewidth=2)
        plt.fill_between(years, values, color='#1f77b4', alpha=0.1)
        
        plt.title("Market Growth Trend Analysis", fontsize=14, fontweight='bold')
        plt.xlabel("Year", fontsize=12)
        plt.ylabel("Value (in Billions USD)", fontsize=12)
        plt.grid(True, linestyle='--', alpha=0.7)

        # Sauvegarde
        output_path = "skills/data-visualizer/assets/trend.png"
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        plt.savefig(output_path)
        plt.close()
        
        print(f"CHART_GENERATED:{output_path}")
    except Exception as e:
        print(f"Visualization Error: {str(e)}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        generate_chart(sys.argv[1])