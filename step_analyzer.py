#!/usr/bin/env python3
"""
Step Count Analyzer

This script loads step count data from a CSV file, calculates weekly totals and averages,
and creates visualizations and summaries of the data.
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime, timedelta
import os
import sys


class StepAnalyzer:
    def __init__(self, csv_file):
        """Initialize the analyzer with a CSV file path."""
        self.csv_file = csv_file
        self.data = None
        self.weekly_summary = None
    
    def load_data(self):
        """Load step count data from CSV file."""
        try:
            self.data = pd.read_csv(self.csv_file)
            print(f"✓ Loaded data from {self.csv_file}")
            
            # Convert date column to datetime
            if 'date' in self.data.columns:
                self.data['date'] = pd.to_datetime(self.data['date'])
            else:
                raise ValueError("CSV file must contain a 'date' column")
            
            if 'steps' not in self.data.columns:
                raise ValueError("CSV file must contain a 'steps' column")
            
            # Sort by date
            self.data = self.data.sort_values('date').reset_index(drop=True)
            print(f"✓ Data loaded successfully: {len(self.data)} records")
            
        except FileNotFoundError:
            print(f"❌ Error: Could not find file '{self.csv_file}'")
            sys.exit(1)
        except Exception as e:
            print(f"❌ Error loading data: {e}")
            sys.exit(1)
    
    def calculate_weekly_summary(self):
        """Calculate weekly totals and averages."""
        if self.data is None:
            raise ValueError("Data not loaded. Call load_data() first.")
        
        # Add week information
        self.data['week_start'] = self.data['date'].dt.to_period('W').dt.start_time
        self.data['week_number'] = self.data['date'].dt.isocalendar().week
        self.data['year'] = self.data['date'].dt.year
        
        # Group by week and calculate summary statistics
        weekly_groups = self.data.groupby(['year', 'week_number', 'week_start'])
        
        self.weekly_summary = weekly_groups.agg({
            'steps': ['sum', 'mean', 'count', 'min', 'max']
        }).round(0)
        
        # Flatten column names
        self.weekly_summary.columns = ['total_steps', 'avg_daily_steps', 'days_recorded', 'min_daily_steps', 'max_daily_steps']
        self.weekly_summary = self.weekly_summary.reset_index()
        
        # Create a readable week label
        self.weekly_summary['week_label'] = self.weekly_summary['week_start'].dt.strftime('%Y-%m-%d')
        
        print(f"✓ Calculated weekly summary for {len(self.weekly_summary)} weeks")
        
        return self.weekly_summary
    
    def create_bar_chart(self, output_file='weekly_steps_chart.png'):
        """Create and save a bar chart of weekly step totals."""
        if self.weekly_summary is None:
            raise ValueError("Weekly summary not calculated. Call calculate_weekly_summary() first.")
        
        plt.figure(figsize=(12, 8))
        
        # Create bar chart
        bars = plt.bar(range(len(self.weekly_summary)), 
                      self.weekly_summary['total_steps'],
                      color='steelblue', 
                      alpha=0.8,
                      edgecolor='navy',
                      linewidth=1)
        
        # Customize the chart
        plt.title('Weekly Step Totals', fontsize=16, fontweight='bold', pad=20)
        plt.xlabel('Week', fontsize=12, fontweight='bold')
        plt.ylabel('Total Steps', fontsize=12, fontweight='bold')
        
        # Set x-axis labels
        week_labels = [f"Week {i+1}\n{date}" for i, date in enumerate(self.weekly_summary['week_label'])]
        plt.xticks(range(len(self.weekly_summary)), week_labels, rotation=45, ha='right')
        
        # Add value labels on bars
        for i, bar in enumerate(bars):
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2., height + height*0.01,
                    f'{int(height):,}',
                    ha='center', va='bottom', fontweight='bold')
        
        # Add horizontal line for average
        avg_steps = self.weekly_summary['total_steps'].mean()
        plt.axhline(y=avg_steps, color='red', linestyle='--', alpha=0.7, 
                   label=f'Average: {int(avg_steps):,} steps/week')
        
        # Format y-axis to show thousands
        plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x/1000:.0f}K'))
        
        # Add legend and grid
        plt.legend()
        plt.grid(axis='y', alpha=0.3)
        
        # Adjust layout to prevent label cutoff
        plt.tight_layout()
        
        # Save the chart
        plt.savefig(output_file, dpi=300, bbox_inches='tight')
        print(f"✓ Chart saved as '{output_file}'")
        
        # Show the chart
        plt.show()
    
    def export_weekly_summary(self, output_file='weekly_summary.csv'):
        """Export weekly summary to CSV file."""
        if self.weekly_summary is None:
            raise ValueError("Weekly summary not calculated. Call calculate_weekly_summary() first.")
        
        # Create a clean version for export
        export_data = self.weekly_summary.copy()
        export_data = export_data[['week_label', 'total_steps', 'avg_daily_steps', 
                                  'days_recorded', 'min_daily_steps', 'max_daily_steps']]
        
        # Rename columns for clarity
        export_data.columns = ['Week Starting', 'Total Steps', 'Average Daily Steps', 
                              'Days Recorded', 'Min Daily Steps', 'Max Daily Steps']
        
        export_data.to_csv(output_file, index=False)
        print(f"✓ Weekly summary exported to '{output_file}'")
    
    def print_summary_stats(self):
        """Print summary statistics to console."""
        if self.weekly_summary is None:
            raise ValueError("Weekly summary not calculated.")
        
        print("\n" + "="*60)
        print("STEP COUNT ANALYSIS SUMMARY")
        print("="*60)
        
        print(f"📊 Analysis Period: {self.data['date'].min().strftime('%Y-%m-%d')} to {self.data['date'].max().strftime('%Y-%m-%d')}")
        print(f"📅 Total Days: {len(self.data)}")
        print(f"📈 Total Weeks: {len(self.weekly_summary)}")
        
        print(f"\n🚶 OVERALL STATISTICS:")
        print(f"   Total Steps: {self.data['steps'].sum():,}")
        print(f"   Daily Average: {self.data['steps'].mean():.0f} steps/day")
        print(f"   Weekly Average: {self.weekly_summary['total_steps'].mean():.0f} steps/week")
        
        print(f"\n📊 WEEKLY BREAKDOWN:")
        for i, week in self.weekly_summary.iterrows():
            print(f"   Week {i+1} ({week['week_label']}): {int(week['total_steps']):,} steps")
        
        print("\n" + "="*60)


def main():
    """Main function to run the step count analysis."""
    # Default input file
    input_file = 'steps.csv'
    
    # Check if custom file provided as command line argument
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
    
    print("🚶 Step Count Analyzer")
    print("=" * 40)
    
    # Initialize analyzer
    analyzer = StepAnalyzer(input_file)
    
    # Run analysis
    analyzer.load_data()
    analyzer.calculate_weekly_summary()
    analyzer.print_summary_stats()
    
    # Create visualizations and exports
    analyzer.create_bar_chart('weekly_steps_chart.png')
    analyzer.export_weekly_summary('weekly_summary.csv')
    
    print(f"\n✅ Analysis complete! Files generated:")
    print(f"   📊 Chart: weekly_steps_chart.png")
    print(f"   📄 Summary: weekly_summary.csv")


if __name__ == "__main__":
    main()
