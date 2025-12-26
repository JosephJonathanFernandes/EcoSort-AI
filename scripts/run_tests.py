#!/usr/bin/env python3
"""
Test runner script for Waste Segregation AI
"""

import os
import sys
import unittest
import coverage
from datetime import datetime

def run_tests_with_coverage():
    """Run tests with coverage analysis"""
    print("🧪 Running Waste Segregation AI tests with coverage...")

    # Start coverage
    cov = coverage.Coverage()
    cov.start()

    try:
        # Discover and run tests
        test_loader = unittest.TestLoader()
        test_suite = test_loader.discover('tests', pattern='test_*.py')

        test_runner = unittest.TextTestRunner(verbosity=2)
        result = test_runner.run(test_suite)

        # Stop coverage
        cov.stop()
        cov.save()

        # Generate coverage report
        print("\n📊 Generating coverage report...")
        cov.report()
        cov.html_report(directory='coverage_html_report')
        cov.xml_report(outfile='coverage.xml')

        # Print summary
        print(f"\n✅ Tests completed: {result.testsRun} tests")
        print(f"✅ Failures: {len(result.failures)}")
        print(f"✅ Errors: {len(result.errors)}")

        if result.wasSuccessful():
            print("🎉 All tests passed!")
            return 0
        else:
            print("❌ Some tests failed!")
            return 1

    except Exception as e:
        print(f"❌ Error running tests: {str(e)}")
        return 1

def run_tests_without_coverage():
    """Run tests without coverage analysis"""
    print("🧪 Running Waste Segregation AI tests...")

    try:
        # Discover and run tests
        test_loader = unittest.TestLoader()
        test_suite = test_loader.discover('tests', pattern='test_*.py')

        test_runner = unittest.TextTestRunner(verbosity=2)
        result = test_runner.run(test_suite)

        # Print summary
        print(f"\n✅ Tests completed: {result.testsRun} tests")
        print(f"✅ Failures: {len(result.failures)}")
        print(f"✅ Errors: {len(result.errors)}")

        if result.wasSuccessful():
            print("🎉 All tests passed!")
            return 0
        else:
            print("❌ Some tests failed!")
            return 1

    except Exception as e:
        print(f"❌ Error running tests: {str(e)}")
        return 1

def main():
    """Main entry point"""
    # Add src to path
    sys.path.insert(0, os.path.abspath('src'))

    # Parse command line arguments
    with_coverage = '--coverage' in sys.argv or '-c' in sys.argv

    if with_coverage:
        return run_tests_with_coverage()
    else:
        return run_tests_without_coverage()

if __name__ == '__main__':
    sys.exit(main())
