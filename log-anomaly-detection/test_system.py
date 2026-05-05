"""
Test Script
Verifies that all dependencies are installed and working correctly
"""

import sys

def test_imports():
    """Test all required imports"""
    print("Testing package imports...")
    
    required_packages = {
        'numpy': 'NumPy',
        'pandas': 'Pandas',
        'sklearn': 'Scikit-learn',
        'matplotlib': 'Matplotlib',
        'seaborn': 'Seaborn',
        'joblib': 'Joblib',
        'scipy': 'SciPy'
    }
    
    failed = []
    
    for package, name in required_packages.items():
        try:
            __import__(package)
            print(f"  ✅ {name} - OK")
        except ImportError as e:
            print(f"  ❌ {name} - FAILED: {e}")
            failed.append(name)
    
    if failed:
        print(f"\n❌ Missing packages: {', '.join(failed)}")
        print("Install them with: pip install -r requirements.txt")
        return False
    else:
        print("\n✅ All packages installed successfully!")
        return True

def test_project_structure():
    """Test that all required files and directories exist"""
    import os
    
    print("\nTesting project structure...")
    
    required_items = {
        'src/generate_logs.py': 'file',
        'src/detect_anomalies.py': 'file',
        'src/preprocessing.py': 'file',
        'src/visualize.py': 'file',
        'data/': 'directory',
        'output/': 'directory',
        'models/': 'directory',
        'requirements.txt': 'file',
        'README.md': 'file'
    }
    
    missing = []
    
    for item, item_type in required_items.items():
        if item_type == 'file' and os.path.isfile(item):
            print(f"  ✅ {item} - Found")
        elif item_type == 'directory' and os.path.isdir(item):
            print(f"  ✅ {item} - Found")
        else:
            print(f"  ❌ {item} - Missing")
            missing.append(item)
    
    if missing:
        print(f"\n❌ Missing items: {', '.join(missing)}")
        return False
    else:
        print("\n✅ All required files and directories present!")
        return True

def test_python_version():
    """Test Python version"""
    print("Testing Python version...")
    
    version = sys.version_info
    print(f"  Current version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major >= 3 and version.minor >= 8:
        print("  ✅ Python version OK (>= 3.8)")
        return True
    else:
        print("  ❌ Python version too old (need >= 3.8)")
        return False

def test_data_generation():
    """Test log generation"""
    print("\nTesting log generation...")
    
    try:
        import subprocess
        result = subprocess.run(
            ['python', 'src/generate_logs.py'],
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode == 0:
            print("  ✅ Log generation successful")
            return True
        else:
            print(f"  ❌ Log generation failed: {result.stderr}")
            return False
    except Exception as e:
        print(f"  ❌ Error during log generation: {e}")
        return False

def test_anomaly_detection():
    """Test anomaly detection"""
    print("\nTesting anomaly detection...")
    
    try:
        import subprocess
        result = subprocess.run(
            ['python', 'src/detect_anomalies.py'],
            capture_output=True,
            text=True,
            timeout=60
        )
        
        if result.returncode == 0:
            print("  ✅ Anomaly detection successful")
            
            # Check if output files were created
            import os
            output_files = [
                'output/anomaly_visualization.png',
                'output/feature_importance.png',
                'output/confusion_matrix.png',
                'output/anomaly_report.csv',
                'models/isolation_forest_model.pkl'
            ]
            
            all_present = all(os.path.exists(f) for f in output_files)
            if all_present:
                print("  ✅ All output files generated")
                return True
            else:
                print("  ⚠️  Some output files missing")
                return False
        else:
            print(f"  ❌ Anomaly detection failed: {result.stderr}")
            return False
    except Exception as e:
        print(f"  ❌ Error during anomaly detection: {e}")
        return False

def main():
    print("="*70)
    print("LOG ANOMALY DETECTION - SYSTEM TEST")
    print("="*70)
    print()
    
    tests = [
        ("Python Version", test_python_version),
        ("Package Imports", test_imports),
        ("Project Structure", test_project_structure),
        ("Log Generation", test_data_generation),
        ("Anomaly Detection", test_anomaly_detection)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"\n❌ {test_name} crashed: {e}")
            results.append((test_name, False))
        print()
    
    # Summary
    print("="*70)
    print("TEST SUMMARY")
    print("="*70)
    
    for test_name, result in results:
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"{status:12} - {test_name}")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    print()
    print(f"Total: {passed}/{total} tests passed ({(passed/total)*100:.0f}%)")
    
    if passed == total:
        print("\n🎉 All tests passed! Your project is ready to use.")
        print("\nNext steps:")
        print("  1. Review the generated visualizations in output/")
        print("  2. Check the anomaly report: output/anomaly_report.csv")
        print("  3. Experiment with different parameters")
        print("  4. Try with your own log data")
    else:
        print("\n⚠️  Some tests failed. Please review the errors above.")
        print("Common issues:")
        print("  - Missing dependencies: pip install -r requirements.txt")
        print("  - Wrong directory: Make sure you're in the project root")
        print("  - Python version: Need Python 3.8 or higher")
    
    print("="*70)
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
