# Step Count Analyzer

A Python tool to analyze daily step count data, calculate weekly summaries, and generate visualizations.

## Features

- 📊 Load step count data from CSV files
- 📈 Calculate weekly totals and averages
- 🎯 Generate interactive bar charts
- 📄 Export weekly summaries to CSV
- 💾 Save charts as high-quality PNG images

## Installation

1. **Clone or download this repository**

2. **Install required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

   Or install manually:
   ```bash
   pip install pandas matplotlib numpy
   ```

## Usage

### Quick Start

Run the analysis with the included sample data:

```bash
python step_analyzer.py
```

This will:
- Load data from `steps.csv`
- Display analysis results in the terminal
- Generate `weekly_steps_chart.png` (bar chart)
- Export `weekly_summary.csv` (detailed weekly statistics)

### Using Your Own Data

1. **Prepare your CSV file** with the following format:
   ```csv
   date,steps
   2024-01-01,8432
   2024-01-02,12658
   2024-01-03,15234
   ```

2. **Run with custom file:**
   ```bash
   python step_analyzer.py your_data.csv
   ```

### CSV File Requirements

Your CSV file must contain:
- **`date`** column: Date in YYYY-MM-DD format
- **`steps`** column: Daily step count (integer)

Example:
```csv
date,steps
2024-01-01,8432
2024-01-02,12658
2024-01-03,15234
2024-01-04,11987
```

## Output Files

The script generates three output files:

### 1. `weekly_steps_chart.png`
- High-quality bar chart showing weekly step totals
- Includes average line and value labels
- Ready for presentations or reports

### 2. `weekly_summary.csv`
- Detailed weekly statistics including:
  - Week starting date
  - Total steps for the week
  - Average daily steps
  - Number of days recorded
  - Minimum and maximum daily steps

### 3. Terminal Output
- Summary statistics
- Weekly breakdown
- Data validation messages

## Example Output

```
🚶 Step Count Analyzer
========================================
✓ Loaded data from steps.csv
✓ Data loaded successfully: 28 records
✓ Calculated weekly summary for 4 weeks

============================================================
STEP COUNT ANALYSIS SUMMARY
============================================================
📊 Analysis Period: 2024-01-01 to 2024-01-28
📅 Total Days: 28
📈 Total Weeks: 4

🚶 OVERALL STATISTICS:
   Total Steps: 356,234
   Daily Average: 12,723 steps/day
   Weekly Average: 89,059 steps/week

📊 WEEKLY BREAKDOWN:
   Week 1 (2024-01-01): 89,666 steps
   Week 2 (2024-01-08): 95,313 steps
   Week 3 (2024-01-15): 94,567 steps
   Week 4 (2024-01-22): 76,688 steps

============================================================
✓ Chart saved as 'weekly_steps_chart.png'
✓ Weekly summary exported to 'weekly_summary.csv'

✅ Analysis complete! Files generated:
   📊 Chart: weekly_steps_chart.png
   📄 Summary: weekly_summary.csv
```

## Sample Data

The included `steps.csv` contains 4 weeks of realistic step count data (28 days) for testing and demonstration purposes.

## Troubleshooting

### Common Issues

1. **"Could not find file"**: Ensure your CSV file exists in the same directory
2. **"CSV file must contain a 'date' column"**: Check your CSV headers
3. **Date parsing errors**: Ensure dates are in YYYY-MM-DD format
4. **Import errors**: Install required packages with `pip install -r requirements.txt`

### Dependencies

- **Python 3.7+**
- **pandas**: Data manipulation and analysis
- **matplotlib**: Chart generation and visualization
- **numpy**: Numerical computing (dependency of pandas)

## Customization

The script can be easily modified to:
- Change chart colors and styling
- Add more statistical measures
- Support different date formats
- Include additional data columns
- Generate different chart types

## License

This project is open source and available under the MIT License.
