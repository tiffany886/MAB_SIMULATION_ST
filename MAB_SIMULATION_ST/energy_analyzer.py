#!/usr/bin/env python3
"""
Energy Analyzer - scans energy_*.txt and outputs summary statistics.

Usage:
    python energy_analyzer.py --timestamp 20260416_094517
    python energy_analyzer.py
"""

import argparse
import glob
import os
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


class EnergyAnalyzer:
    def __init__(self, base_dir="."):
        self.base_dir = base_dir
        self.algorithms = [
            "LRU",
            "Popularity",
            "MAB_Original",
            "MAB_Contextual",
            "MAB_Contextual_EnergyAware",
            "Federated_MAB",
            "Federated_MAB_EnergyAware",
            "Enhanced_Federated_MAB",
            "Enhanced_Federated_MAB_EnergyAware",
        ]
        self.content_mappings = {
            "satellite": ["I", "II", "III"],
            "UAV": ["II", "III", "IV"],
            "grid": ["II", "III", "IV"],
        }
        self.colors = {
            "LRU": "#FF6B6B",
            "Popularity": "#4ECDC4",
            "MAB_Original": "#45B7D1",
            "MAB_Contextual": "#96CEB4",
            "MAB_Contextual_EnergyAware": "#1ABC9C",
            "Federated_MAB": "#F39C12",
            "Federated_MAB_EnergyAware": "#E67E22",
            "Enhanced_Federated_MAB": "#FFEAA7",
            "Enhanced_Federated_MAB_EnergyAware": "#D35400",
        }

    def _alpha_has_samples(self, energy_data, alpha):
        for algorithm in self.algorithms:
            for content_type in self.content_mappings:
                for category in self.content_mappings[content_type]:
                    values = energy_data.get(alpha, {}).get(algorithm, {}).get(content_type, {}).get(category, [])
                    if values:
                        return True
        return False

    def load_energy_files(self, alpha_values=None):
        if alpha_values is None:
            alpha_values = [0.25, 0.5, 1.0, 2.0]

        energy_data = {}
        print(f"Loading energy files from: {self.base_dir}")

        for alpha in alpha_values:
            energy_data[alpha] = {}
            for algorithm in self.algorithms:
                energy_data[alpha][algorithm] = {}
                for content_type in self.content_mappings:
                    energy_data[alpha][algorithm][content_type] = {}
                    for category in self.content_mappings[content_type]:
                        pattern = os.path.join(
                            self.base_dir,
                            f"energy_{algorithm}_{content_type}_{category}_{alpha}_*.txt",
                        )
                        files = glob.glob(pattern)
                        all_values = []
                        for file in files:
                            try:
                                with open(file, "r") as f:
                                    vals = [float(line.strip()) for line in f if line.strip()]
                                    all_values.extend(vals)
                            except Exception as exc:
                                print(f"Warning: failed to read {file}: {exc}")

                        if all_values:
                            energy_data[alpha][algorithm][content_type][category] = all_values

        return energy_data

    def create_summary_statistics(self, energy_data, save_dir):
        save_path = Path(save_dir)
        save_path.mkdir(parents=True, exist_ok=True)

        rows = []
        for alpha in energy_data.keys():
            for algorithm in self.algorithms:
                for content_type in self.content_mappings:
                    for category in self.content_mappings[content_type]:
                        values = energy_data.get(alpha, {}).get(algorithm, {}).get(content_type, {}).get(category, [])
                        if not values:
                            continue
                        arr = np.array(values, dtype=float)
                        rows.append(
                            {
                                "Alpha": alpha,
                                "Algorithm": algorithm,
                                "Content_Type": content_type,
                                "Category": category,
                                "Mean_Energy": float(np.mean(arr)),
                                "Std_Energy": float(np.std(arr)),
                                "Median_Energy": float(np.median(arr)),
                                "Min_Energy": float(np.min(arr)),
                                "Max_Energy": float(np.max(arr)),
                                "P95_Energy": float(np.percentile(arr, 95)),
                                "Sample_Count": int(len(arr)),
                            }
                        )

        if not rows:
            print("No energy samples found.")
            return None

        df = pd.DataFrame(rows)
        df.to_csv(save_path / "energy_summary_statistics.csv", index=False)
        print(f"Saved: {save_path / 'energy_summary_statistics.csv'}")
        return df

    def create_comparative_graphs(self, energy_data, save_dir):
        save_path = Path(save_dir)
        save_path.mkdir(parents=True, exist_ok=True)

        generated = 0
        for alpha in energy_data.keys():
            if not self._alpha_has_samples(energy_data, alpha):
                continue

            fig, axes = plt.subplots(1, 3, figsize=(20, 6))
            fig.suptitle(f"Retrieval Energy Comparison Across Algorithms (alpha = {alpha})", fontsize=16)

            for ax_idx, content_type in enumerate(["satellite", "UAV", "grid"]):
                ax = axes[ax_idx]
                categories = self.content_mappings[content_type]

                algs_present = []
                means_by_cat = {cat: [] for cat in categories}

                for algorithm in self.algorithms:
                    vals = []
                    for cat in categories:
                        arr = energy_data.get(alpha, {}).get(algorithm, {}).get(content_type, {}).get(cat, [])
                        vals.append(float(np.mean(arr)) if arr else np.nan)
                    if not np.all(np.isnan(vals)):
                        algs_present.append(algorithm)
                        for i, cat in enumerate(categories):
                            means_by_cat[cat].append(vals[i])

                if not algs_present:
                    ax.set_title(f"{content_type}: no data")
                    ax.axis("off")
                    continue

                x = np.arange(len(categories))
                width = 0.8 / len(algs_present)
                for i, alg in enumerate(algs_present):
                    means = [means_by_cat[cat][i] for cat in categories]
                    ax.bar(
                        x + i * width,
                        means,
                        width,
                        label=alg,
                        color=self.colors.get(alg, "#888888"),
                        edgecolor="black",
                        linewidth=0.8,
                    )

                ax.set_title(f"{content_type} content")
                ax.set_ylabel("Mean Energy (J)")
                ax.set_xlabel("Category")
                ax.set_xticks(x + width * (len(algs_present) - 1) / 2)
                ax.set_xticklabels(categories)
                ax.grid(True, alpha=0.25, axis="y")
                ax.legend(fontsize=8)

            plt.tight_layout(rect=[0, 0.03, 1, 0.93])
            png_file = save_path / f"comparative_energy_analysis_alpha_{alpha}.png"
            pdf_file = save_path / f"comparative_energy_analysis_alpha_{alpha}.pdf"
            plt.savefig(png_file, dpi=300, bbox_inches="tight")
            plt.savefig(pdf_file, bbox_inches="tight")
            plt.close(fig)
            print(f"Saved: {png_file}")
            print(f"Saved: {pdf_file}")
            generated += 1

        return generated

    def run_complete_analysis(self, alpha_values=None, output_subdir="delay_analysis"):
        energy_data = self.load_energy_files(alpha_values=alpha_values)
        output_dir = Path(self.base_dir) / output_subdir
        summary = self.create_summary_statistics(energy_data, output_dir)
        if summary is not None:
            self.create_comparative_graphs(energy_data, output_dir)


def main():
    parser = argparse.ArgumentParser(description="Analyze energy files from simulation results")
    parser.add_argument("--timestamp", type=str, help="Timestamp subdirectory under results/")
    args = parser.parse_args()

    if args.timestamp:
        base_dir = os.path.join("results", args.timestamp)
        if not os.path.isdir(base_dir):
            print(f"Directory not found: {base_dir}")
            return
    else:
        base_dir = "."

    analyzer = EnergyAnalyzer(base_dir=base_dir)
    analyzer.run_complete_analysis(alpha_values=[0.25, 0.5, 1.0, 2.0])


if __name__ == "__main__":
    main()
