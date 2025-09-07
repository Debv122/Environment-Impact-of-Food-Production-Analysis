"""
Streamlit App Launcher
=====================
Simple launcher script for the Food Recommendation System Streamlit app.
"""

import subprocess
import sys
import os

def install_requirements():
    """Install required packages if not already installed."""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Requirements installed successfully!")
    except subprocess.CalledProcessError:
        print("❌ Error installing requirements. Please install manually:")
        print("pip install -r requirements.txt")

def run_streamlit_app():
    """Run the Streamlit app."""
    try:
        print("🚀 Starting Food Recommendation System...")
        print("📱 The app will open in your default web browser")
        print("🌐 If it doesn't open automatically, go to: http://localhost:8501")
        print("\n" + "="*50)
        
        subprocess.run([sys.executable, "-m", "streamlit", "run", "streamlit_app.py"])
    except KeyboardInterrupt:
        print("\n👋 App stopped by user")
    except Exception as e:
        print(f"❌ Error running app: {e}")

def main():
    """Main launcher function."""
    print("🌱 Food Recommendation System - Streamlit Frontend")
    print("=" * 50)
    
    # Check if data file exists
    if not os.path.exists("Food_Production (1).csv"):
        print("❌ Error: Data file 'Food_Production (1).csv' not found!")
        print("Please ensure the data file is in the same directory as this script.")
        return
    
    # Install requirements
    print("📦 Checking and installing requirements...")
    install_requirements()
    
    # Run the app
    run_streamlit_app()

if __name__ == "__main__":
    main()
