#!/usr/bin/env python3
"""
Test script for Statsig API integration

Usage:
    export STATSIG_CONSOLE_API_KEY='your-api-key'
    python3 test_statsig_api.py
"""

import os
import sys
import json
from serve_visualizer import (
    fetch_statsig_api,
    get_statsig_experiments,
    get_statsig_layers,
    STATSIG_API_KEY
)

def test_api_connection():
    """Test basic API connection"""
    print("=" * 60)
    print("Testing Statsig API Connection")
    print("=" * 60)
    
    if not STATSIG_API_KEY:
        print("✗ ERROR: STATSIG_CONSOLE_API_KEY environment variable not set")
        print("\nPlease set it with:")
        print("  export STATSIG_CONSOLE_API_KEY='your-api-key'")
        return False
    
    print(f"✓ API Key found: {STATSIG_API_KEY[:10]}...{STATSIG_API_KEY[-4:]}")
    print()
    
    return True

def test_list_experiments():
    """Test listing experiments"""
    print("=" * 60)
    print("Testing: List Experiments (with pagination)")
    print("=" * 60)
    
    # Test first page
    result = fetch_statsig_api('/experiments?page=1&limit=100')
    
    if 'error' in result:
        print(f"✗ Error: {result['error']}")
        return False
    
    if 'data' not in result:
        print("✗ No 'data' field in response")
        print(f"Response: {json.dumps(result, indent=2)}")
        return False
    
    experiments = result['data']
    pagination = result.get('pagination', {})
    
    print(f"✓ Found {len(experiments)} experiments on page 1")
    
    if pagination:
        print(f"  Pagination info:")
        print(f"    Current page: {pagination.get('page', 1)}")
        print(f"    Total pages: {pagination.get('totalPages', 'unknown')}")
        print(f"    Total items: {pagination.get('totalCount', 'unknown')}")
    print()
    
    if len(experiments) > 0:
        print("Sample experiment (first one):")
        exp = experiments[0]
        print(f"  Name: {exp.get('name')}")
        print(f"  ID: {exp.get('id')}")
        print(f"  Status: {exp.get('status')}")
        print(f"  Layer ID: {exp.get('layerID')}")
        print(f"  Start Time: {exp.get('startTime')}")
        print(f"  End Time: {exp.get('endTime')}")
        print(f"  Allocation: {exp.get('allocation')}%")
        print(f"  Owner: {exp.get('owner', {}).get('ownerName')}")
        print(f"  Groups: {len(exp.get('groups', []))}")
        print()
    
    return True

def test_transform_experiments():
    """Test transformation to our format"""
    print("=" * 60)
    print("Testing: Transform Experiments")
    print("=" * 60)
    
    experiments = get_statsig_experiments()
    
    if not experiments:
        print("✗ No experiments returned")
        return False
    
    print(f"✓ Transformed {len(experiments)} experiment phases")
    print()
    
    if len(experiments) > 0:
        print("Sample transformed experiment:")
        exp = experiments[0]
        print(f"  Experiment: {exp.get('experiment')}")
        print(f"  Phase: {exp.get('phase')}")
        print(f"  Target: {exp.get('target')}")
        print(f"  Start: {exp.get('start')}")
        print(f"  End: {exp.get('end')}")
        print(f"  Allocation: {exp.get('allocation')}")
        print(f"  Layer: {exp.get('layer')}")
        print(f"  Creator: {exp.get('creator')}")
        print()
    
    return True

def test_get_layers():
    """Test getting layers"""
    print("=" * 60)
    print("Testing: Get Layers")
    print("=" * 60)
    
    layers = get_statsig_layers()
    
    if not layers:
        print("✗ No layers returned")
        return False
    
    print(f"✓ Found {len(layers)} layers:")
    for layer in layers:
        print(f"  - {layer.get('name')} (id: {layer.get('id')})")
    print()
    
    return True

def main():
    """Run all tests"""
    print()
    print("╔═════════════════════════════════════════════════════════╗")
    print("║       Statsig API Integration Test                     ║")
    print("╚═════════════════════════════════════════════════════════╝")
    print()
    
    # Test API connection
    if not test_api_connection():
        sys.exit(1)
    
    # Run tests
    tests = [
        test_list_experiments,
        test_transform_experiments,
        test_get_layers
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            if test():
                passed += 1
            else:
                failed += 1
        except Exception as e:
            print(f"✗ Test failed with exception: {e}")
            import traceback
            traceback.print_exc()
            failed += 1
        print()
    
    # Summary
    print("=" * 60)
    print("Test Summary")
    print("=" * 60)
    print(f"✓ Passed: {passed}")
    print(f"✗ Failed: {failed}")
    print()
    
    if failed == 0:
        print("🎉 All tests passed! Ready to run live mode.")
        print()
        print("Start the server with:")
        print("  ./start.sh")
        print()
        print("Or:")
        print("  python3 serve_visualizer.py")
    else:
        print("⚠️  Some tests failed. Please fix issues before running live mode.")
        sys.exit(1)

if __name__ == '__main__':
    main()

