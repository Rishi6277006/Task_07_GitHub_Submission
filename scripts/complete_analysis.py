#!/usr/bin/env python3
"""
Complete Analysis Pipeline for Task 07: Ethical Decision Making
Runs the entire analysis pipeline from data generation to report creation.
"""

import os
import sys
import subprocess
import json
from datetime import datetime

def run_script(script_name, description):
    """Run a Python script and handle errors."""
    print(f"\n{'='*60}")
    print(f"Running: {description}")
    print(f"Script: {script_name}")
    print(f"{'='*60}")
    
    try:
        result = subprocess.run([sys.executable, script_name], 
                              capture_output=True, text=True, check=True)
        print("✓ Success!")
        if result.stdout:
            print("Output:", result.stdout.strip())
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error: {e}")
        if e.stdout:
            print("Output:", e.stdout)
        if e.stderr:
            print("Error:", e.stderr)
        return False

def main():
    """Run the complete analysis pipeline."""
    
    print("Task 07: Ethical Decision Making - Complete Analysis Pipeline")
    print("=" * 70)
    print(f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Change to the project directory
    project_dir = "/Users/rishithakker/Task_07_Decision_Making"
    os.chdir(project_dir)
    
    # Define the analysis pipeline
    pipeline = [
        ("scripts/generate_sample_data.py", "Sample Data Generation"),
        ("scripts/data_analysis.py", "Statistical Analysis and Validation"),
        ("scripts/uncertainty_analysis.py", "Uncertainty Quantification"),
        ("scripts/bias_fairness_analysis.py", "Bias and Fairness Analysis"),
        ("scripts/robustness_analysis.py", "Robustness and Sensitivity Testing")
    ]
    
    # Track success/failure
    results = {}
    
    # Run each script in the pipeline
    for script, description in pipeline:
        success = run_script(script, description)
        results[script] = success
        
        if not success:
            print(f"\n❌ Pipeline failed at: {description}")
            print("Stopping analysis pipeline.")
            break
    
    # Generate final summary
    print(f"\n{'='*70}")
    print("ANALYSIS PIPELINE SUMMARY")
    print(f"{'='*70}")
    
    total_scripts = len(pipeline)
    successful_scripts = sum(results.values())
    
    print(f"Total Scripts: {total_scripts}")
    print(f"Successful: {successful_scripts}")
    print(f"Failed: {total_scripts - successful_scripts}")
    print(f"Success Rate: {successful_scripts/total_scripts*100:.1f}%")
    
    if successful_scripts == total_scripts:
        print("\n🎉 All analyses completed successfully!")
        print("\nGenerated Files:")
        
        # List key output files
        output_files = [
            "data/player_performance.csv",
            "data/team_performance.csv", 
            "data/analysis_results.json",
            "data/uncertainty_analysis.json",
            "data/bias_fairness_analysis.json",
            "data/robustness_analysis.json",
            "reports/performance_analysis.png",
            "reports/uncertainty_analysis.png",
            "reports/bias_fairness_analysis.png",
            "reports/robustness_analysis.png",
            "reports/stakeholder_decision_report.md"
        ]
        
        for file_path in output_files:
            if os.path.exists(file_path):
                file_size = os.path.getsize(file_path)
                print(f"  ✓ {file_path} ({file_size:,} bytes)")
            else:
                print(f"  ✗ {file_path} (missing)")
        
        print(f"\n📊 Analysis Complete!")
        print(f"📁 All files saved to: {project_dir}")
        print(f"📋 Final report: reports/stakeholder_decision_report.md")
        print(f"📧 Submit repository link to: jrstrome@syr.edu")
        
    else:
        print("\n⚠️  Pipeline completed with errors.")
        print("Please review error messages above and rerun failed scripts.")
    
    print(f"\nCompleted: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    return successful_scripts == total_scripts

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
