import urllib.request
import json

# Test cases
test_cases = [
    (1, "USD", "INR"),
    (100, "USD", "INR"),
    (1000, "INR", "USD"),
    (50, "EUR", "USD")
]

API_URL = "https://api.exchangerate-api.com/v4/latest/"

print("=" * 60)
print("CURRENCY CONVERTER API TESTING")
print("=" * 60)

for amount, from_curr, to_curr in test_cases:
    try:
        url = f"{API_URL}{from_curr}"
        response = urllib.request.urlopen(url)
        data = json.loads(response.read())
        rate = data['rates'][to_curr]
        result = amount * rate
        
        print(f"\nTest: {amount} {from_curr} → {to_curr}")
        print(f"  Exchange Rate: 1 {from_curr} = {rate} {to_curr}")
        print(f"  Converted Amount: {result:.2f} {to_curr}")
    except Exception as e:
        print(f"\nError for {from_curr} → {to_curr}: {e}")

print("\n" + "=" * 60)
print("All tests completed!")
print("=" * 60)