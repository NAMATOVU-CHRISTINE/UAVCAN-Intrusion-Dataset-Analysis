"""
UAVCAN Intrusion Dataset Analysis - Quiz 1
"""

import pandas as pd
import matplotlib.pyplot as plt
import re

def parse_uavcan_file(filepath):
    """Parse UAVCAN .bin file into DataFrame."""
    data = []
    pattern = r'(\w+)\s+\(([\d.]+)\)\s+(\w+)\s+([A-Fa-f0-9]+)\s+\[(\d+)\]\s+([\sA-Fa-f0-9]+)'
    
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        for line in f:
            match = re.match(pattern, line.strip())
            if match:
                label, timestamp, interface, can_id, dlc, data_bytes = match.groups()
                data.append({
                    'Label': label,
                    'Timestamp': float(timestamp),
                    'Interface': interface,
                    'CAN_ID': can_id,
                    'DLC': int(dlc),
                    'Data': data_bytes.replace(' ', '')
                })
    
    return pd.DataFrame(data)

def generate_summary_statistics(df):
    """Generate summary statistics (silent)."""
    return df

def create_visualization(df, output_filename='uavcan_analysis.png'):
    """Create 4-panel visualization."""
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    fig.suptitle('UAVCAN Dataset Analysis - Quiz 1', fontsize=16, fontweight='bold')
    
    # Plot 1: Label Distribution
    label_counts = df['Label'].value_counts()
    colors = ['#2ecc71' if label == 'Normal' else '#e74c3c' for label in label_counts.index]
    label_counts.plot(kind='bar', ax=axes[0, 0], color=colors)
    axes[0, 0].set_title('Message Labels: Normal vs Attack', fontweight='bold')
    axes[0, 0].set_xlabel('Label')
    axes[0, 0].set_ylabel('Count')
    axes[0, 0].tick_params(axis='x', rotation=0)
    for i, v in enumerate(label_counts.values):
        axes[0, 0].text(i, v, f'{v:,}', ha='center', va='bottom')
    
    # Plot 2: Top 10 CAN IDs
    df['CAN_ID'].value_counts().head(10).plot(kind='barh', ax=axes[0, 1], color='#3498db')
    axes[0, 1].set_title('Top 10 Most Frequent CAN IDs', fontweight='bold')
    axes[0, 1].set_xlabel('Message Count')
    axes[0, 1].set_ylabel('CAN ID')
    
    # Plot 3: Message Frequency Over Time
    df_sorted = df.sort_values('Timestamp')
    time_bins = pd.cut(df_sorted['Timestamp'], bins=50)
    messages_per_bin = time_bins.value_counts().sort_index()
    bin_centers = [interval.mid for interval in messages_per_bin.index]
    axes[1, 0].plot(bin_centers, messages_per_bin.values, color='#9b59b6', linewidth=2)
    axes[1, 0].fill_between(bin_centers, messages_per_bin.values, alpha=0.3, color='#9b59b6')
    axes[1, 0].set_title('Message Frequency Over Time', fontweight='bold')
    axes[1, 0].set_xlabel('Time (seconds)')
    axes[1, 0].set_ylabel('Messages per Time Bin')
    axes[1, 0].grid(True, alpha=0.3)
    
    # Plot 4: DLC Distribution
    dlc_counts = df['DLC'].value_counts().sort_index()
    dlc_counts.plot(kind='bar', ax=axes[1, 1], color='#f39c12')
    axes[1, 1].set_title('DLC (Data Length Code) Distribution', fontweight='bold')
    axes[1, 1].set_xlabel('DLC Value')
    axes[1, 1].set_ylabel('Count')
    axes[1, 1].tick_params(axis='x', rotation=0)
    for i, v in enumerate(dlc_counts.values):
        axes[1, 1].text(i, v, f'{v:,}', ha='center', va='bottom')
    
    plt.tight_layout()
    plt.savefig(output_filename, dpi=300, bbox_inches='tight')
    plt.show()

def main():
    filepath = 'UAVCAN_Attack_dataset(DroneCAN)/type7_label.bin'
    
    df = parse_uavcan_file(filepath)
    df = generate_summary_statistics(df)
    create_visualization(df)

if __name__ == "__main__":
    main()
