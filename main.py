import requests
import json

OPA_URL = "http://localhost:8181/v1/data/auth"


def check_access(source="client", method="GET", path="8080", debug=True):
    input_data = {
        "input": {
            "source_ip": source,
            "method": method,
            "path": [path],
            "debug": debug
        }
    }

    try:
        response = requests.post(OPA_URL, json=input_data, timeout=10)

        if response.status_code == 200:
            result = response.json()
            allowed = result.get("result", {}).get("allow", False)
            status = "✅ ALLOWED" if allowed else "❌ DENIED"
            print(f"Access from {source} ({method}) → {status}")

            # Show full response for debugging
            if debug:
                print("Full OPA Response:", json.dumps(result, indent=2))
                print("-" * 60)
            return allowed
        else:
            print(f"OPA Error {response.status_code}: {response.text}")
            return False

    except Exception as e:
        print(f"Connection Error to OPA: {e}")
        return False


if __name__ == "__main__":
    print("=== Self-Healing Zero Trust DEBUG TEST ===\n")

    print("Testing different sources...\n")

    check_access("client", "GET", "8080")
    check_access("attacker", "GET", "8080")
    check_access("webserver1", "GET", "8080")

    print("\nDebug test complete. Ab hum dekh sakte hain kya issue hai.")