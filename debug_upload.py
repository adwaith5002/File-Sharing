import requests
import sys

# Try port 8001 (User) and 8000 (Me)
PORTS = [8001, 8000]

def test_upload():
    base_url = None
    
    # Find active port
    for port in PORTS:
        try:
            requests.get(f"http://127.0.0.1:{port}/openapi.json", timeout=1)
            base_url = f"http://127.0.0.1:{port}/api/v1"
            print(f"Connected to server on port {port}")
            break
        except:
            continue
            
    if not base_url:
        print("Could not connect to server on port 8000 or 8001.")
        return

    # 1. Login
    # We use the debug user created earlier or a new one
    email = "debug_test_upload@example.com"
    password = "password"
    
    # Register first just in case
    try:
        requests.post(f"{base_url}/auth/register", json={"email": email, "password": password})
    except:
        pass # Maybe exists
        
    # Login
    resp = requests.post(f"{base_url}/auth/login", data={"username": email, "password": password})
    if resp.status_code != 200:
        print(f"Login Failed: {resp.text}")
        return
        
    token = resp.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    # 2. Upload
    files = {'file': ('test.txt', 'This is a test content for secure upload.', 'text/plain')}
    resp = requests.post(f"{base_url}/files/upload", headers=headers, files=files)
    
    if resp.status_code == 200:
        print("Upload Successful!")
        print(resp.json())
    else:
        print(f"Upload Failed: {resp.status_code}")
        print(resp.text)

if __name__ == "__main__":
    test_upload()
