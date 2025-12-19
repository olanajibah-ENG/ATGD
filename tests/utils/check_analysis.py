import requests
import time

BASE_URL = "http://localhost:8002/api/analysis"

# Check the Python analysis results
print("Checking Python analysis results...")
response = requests.get(f"{BASE_URL}/analysis-results/6940206ff1e892ef7f64b7e2/")
if response.status_code == 200:
    result = response.json()
    print("Analysis result found:")
    print(f"Status: {result.get('status')}")
    print(f"Features: {result.get('extracted_features')}")

    if result.get('class_diagram_data'):
        classes = result['class_diagram_data'].get('classes', [])
        print(f"Classes found: {len(classes)}")
        for cls in classes:
            print(f"- {cls['name']}: {len(cls.get('methods', []))} methods")
else:
    print(f"Failed to get analysis result: {response.status_code}")

print("\nChecking Java analysis results...")
response2 = requests.get(f"{BASE_URL}/analysis-results/694189f28392fa509c1213c1/")
if response2.status_code == 200:
    result2 = response2.json()
    print("Java analysis result found:")
    print(f"Status: {result2.get('status')}")
    print(f"Features: {result2.get('extracted_features')}")

    if result2.get('class_diagram_data'):
        classes2 = result2['class_diagram_data'].get('classes', [])
        print(f"Classes found: {len(classes2)}")
        for cls in classes2:
            print(f"- {cls['name']}: {len(cls.get('methods', []))} methods, {len(cls.get('attributes', []))} attributes")
else:
    print(f"Failed to get Java analysis result: {response2.status_code}")

print("\nDone checking analysis results.")
