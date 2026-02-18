# UAVCAN Intrusion Dataset Analysis - Quiz 1

This project analyzes the UAVCAN (DroneCAN) intrusion detection dataset for a data analysis assignment.

## Files

- `analyze_uavcan.py` - Main Python script that parses, analyzes, and visualizes the data
- `quiz1_observations.md` - Your 5 key observations ready for submission
- `uavcan_analysis.png` - Generated visualization with 4 subplots
- `UAVCAN_Attack_dataset(DroneCAN)/` - Folder containing the 10 .bin data files

## Quick Start

### 1. Run the Analysis

```bash
./venv/bin/python3 analyze_uavcan.py
```

This will:
- Parse type7_label.bin (you can change this in the script)
- Print detailed statistics to the console
- Generate `uavcan_analysis.png` with visualizations

### 2. View Your Results

- Check the console output for detailed statistics
- Open `uavcan_analysis.png` to see the visualization
- Read `quiz1_observations.md` for your 5 observations

### 3. Customize (Optional)

To analyze a different file, edit line 227 in `analyze_uavcan.py`:

```python
filepath = 'UAVCAN_Attack_dataset(DroneCAN)/type7_label.bin'  # Change this
```

## What the Script Does

1. **Parses** the .bin file using regex to extract:
   - Label (Normal/Attack)
   - Timestamp
   - Interface (can0)
   - CAN ID
   - DLC (Data Length Code)
   - Data payload (hex bytes)

2. **Generates Statistics** including:
   - Total message count and time range
   - Normal vs Attack distribution
   - CAN ID frequency analysis
   - DLC distribution
   - Message timing patterns
   - Data pattern analysis

3. **Creates Visualization** with 4 plots:
   - Label distribution bar chart
   - Top 10 CAN IDs horizontal bar chart
   - Message frequency over time line plot
   - DLC distribution bar chart

## Key Findings Summary

From analyzing type7_label.bin (234,162 messages over 240 seconds):

- 60.45% Normal, 39.55% Attack traffic
- 91% of messages use CAN ID 05040601
- 97% of messages use DLC 7 or 8 (7-8 byte payloads)
- Average rate: 975 messages/second
- 137,316 unique data patterns (highly dynamic)

## For Your Quiz Submission

Use the content from `quiz1_observations.md` - it contains 5 detailed observations based on the actual data analysis, plus a description of the visualization.
