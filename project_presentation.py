"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║              SECURESHARE - SECURE FILE SHARING APPLICATION                   ║
║                         PROJECT PRESENTATION                                  ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝

This script provides an interactive walkthrough of the SecureShare application,
explaining each security feature and how it's implemented.

Run: python project_presentation.py
"""

import os
import sys
import time

# Colors for terminal output
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_title(text):
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'═' * 70}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN}  {text}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN}{'═' * 70}{Colors.END}\n")

def print_section(text):
    print(f"\n{Colors.BOLD}{Colors.GREEN}▶ {text}{Colors.END}")
    print(f"{Colors.GREEN}{'─' * 60}{Colors.END}")

def print_code(code, language="python"):
    print(f"{Colors.YELLOW}```{language}")
    print(code)
    print(f"```{Colors.END}")

def wait():
    input(f"\n{Colors.BLUE}[Press Enter to continue...]{Colors.END}")

def type_text(text, delay=0.02):
    """Simulate typing effect for emphasis."""
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

# =============================================================================
# PRESENTATION SECTIONS
# =============================================================================

def slide_intro():
    clear_screen()
    print("""
    ╔══════════════════════════════════════════════════════════════════════╗
    ║                                                                      ║
    ║   ███████╗███████╗ ██████╗██╗   ██╗██████╗ ███████╗                  ║
    ║   ██╔════╝██╔════╝██╔════╝██║   ██║██╔══██╗██╔════╝                  ║
    ║   ███████╗█████╗  ██║     ██║   ██║██████╔╝█████╗                    ║
    ║   ╚════██║██╔══╝  ██║     ██║   ██║██╔══██╗██╔══╝                    ║
    ║   ███████║███████╗╚██████╗╚██████╔╝██║  ██║███████╗                  ║
    ║   ╚══════╝╚══════╝ ╚═════╝ ╚═════╝ ╚═╝  ╚═╝╚══════╝                  ║
    ║                                                                      ║
    ║   ███████╗██╗  ██╗ █████╗ ██████╗ ███████╗                           ║
    ║   ██╔════╝██║  ██║██╔══██╗██╔══██╗██╔════╝                           ║
    ║   ███████╗███████║███████║██████╔╝█████╗                             ║
    ║   ╚════██║██╔══██║██╔══██║██╔══██╗██╔══╝                             ║
    ║   ███████║██║  ██║██║  ██║██║  ██║███████╗                           ║
    ║   ╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝                           ║
    ║                                                                      ║
    ║         A Secure File Sharing Application with End-to-End            ║
    ║              Security Features for Cyber Security Course             ║
    ║                                                                      ║
    ╚══════════════════════════════════════════════════════════════════════╝
    """)
    
    print(f"""
    {Colors.BOLD}Student Project - Cyber Security Course{Colors.END}
    
    {Colors.CYAN}Technologies Used:{Colors.END}
    • Backend:  Python, FastAPI, SQLAlchemy
    • Database: SQLite
    • Frontend: HTML, CSS, JavaScript, Jinja2 Templates
    • Security: AES-256 Encryption, RSA Signatures, JWT, MFA
    """)
    wait()


def slide_overview():
    clear_screen()
    print_title("PROJECT OVERVIEW")
    
    print("""
    ┌─────────────────────────────────────────────────────────────────────────┐
    │                        WHAT DOES THIS APP DO?                           │
    ├─────────────────────────────────────────────────────────────────────────┤
    │                                                                         │
    │   SecureShare is a web application that allows users to:                │
    │                                                                         │
    │   1. 📤 UPLOAD files securely (encrypted at rest)                       │
    │   2. 📥 DOWNLOAD their files (decrypted on demand)                      │
    │   3. 🔗 CREATE shareable links (with password, expiry, click limits)    │
    │   4. 📱 SCAN QR codes to share links easily                             │
    │   5. 🔐 PROTECT accounts with MFA (Two-Factor Authentication)           │
    │                                                                         │
    └─────────────────────────────────────────────────────────────────────────┘
    """)
    
    print_section("Security Features Implemented")
    print("""
    ┌────────────────────────────────────────────────────────────────────────┐
    │  FEATURE                     │  TECHNOLOGY                             │
    ├────────────────────────────────────────────────────────────────────────┤
    │  Password Hashing            │  PBKDF2-SHA256                          │
    │  User Authentication         │  JWT (JSON Web Tokens) with HS256       │
    │  Access Control              │  Role-Based Access Control (RBAC)       │
    │  File Encryption             │  AES-256-CTR (Symmetric)                │
    │  Digital Signatures          │  RSA-PSS with SHA-256                   │
    │  Multi-Factor Auth (MFA)     │  TOTP (Time-based One-Time Password)    │
    │  QR Code Generation          │  For MFA setup & shareable links        │
    │  Audit Logging               │  Immutable security event logs          │
    └────────────────────────────────────────────────────────────────────────┘
    """)
    wait()


def slide_architecture():
    clear_screen()
    print_title("SYSTEM ARCHITECTURE")
    
    print("""
    
                                  USER'S BROWSER
                                 ┌──────────────────┐
                                 │   HTML/CSS/JS    │
                                 │ (login, upload,  │
                                 │  dashboard, etc) │
                                 └────────┬─────────┘
                                          │
                            HTTP/HTTPS Requests (REST API)
                                          │
                                          ▼
    ┌─────────────────────────────────────────────────────────────────────────┐
    │                         FASTAPI WEB SERVER                               │
    ├─────────────────────────────────────────────────────────────────────────┤
    │                                                                         │
    │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐    │
    │  │   auth.py   │  │  files.py   │  │  links.py   │  │   mfa.py    │    │
    │  │ (Login/     │  │ (Upload/    │  │ (Shareable  │  │ (2FA Setup/ │    │
    │  │  Register)  │  │  Download)  │  │  Links/QR)  │  │  Verify)    │    │
    │  └──────┬──────┘  └──────┬──────┘  └──────┬──────┘  └──────┬──────┘    │
    │         │                │                │                │           │
    │         └────────────────┼────────────────┼────────────────┘           │
    │                          │                │                             │
    │                          ▼                ▼                             │
    │              ┌─────────────────┐  ┌─────────────────┐                   │
    │              │   ENCRYPTION    │  │     RBAC        │                   │
    │              │   SERVICE       │  │  (Permissions)  │                   │
    │              │  • AES-256      │  │  • ADMIN        │                   │
    │              │  • RSA Signing  │  │  • USER         │                   │
    │              └────────┬────────┘  │  • GUEST        │                   │
    │                       │           └─────────────────┘                   │
    │                       ▼                                                 │
    │              ┌─────────────────┐           ┌─────────────────┐          │
    │              │     STORAGE     │           │     AUDIT       │          │
    │              │  (File System)  │           │    LOGGING      │          │
    │              └────────┬────────┘           └─────────────────┘          │
    │                       │                                                 │
    └───────────────────────┼─────────────────────────────────────────────────┘
                            │
              ┌─────────────┴─────────────┐
              │                           │
              ▼                           ▼
    ┌─────────────────┐         ┌─────────────────┐
    │   uploads/      │         │   SQLite DB     │
    │  (Encrypted     │         │  (Users, Files, │
    │   Files)        │         │   Links, Logs)  │
    └─────────────────┘         └─────────────────┘
    """)
    wait()


def slide_password_hashing():
    clear_screen()
    print_title("SECURITY FEATURE 1: PASSWORD HASHING")
    
    print(f"""
    {Colors.BOLD}Problem:{Colors.END} How do we store passwords securely?
    
    {Colors.RED}❌ BAD: Store plain text password{Colors.END}
       Database leak = All passwords exposed!
    
    {Colors.GREEN}✅ GOOD: Store hashed password{Colors.END}
       Database leak = Attackers only get hashes (cannot reverse)
    """)
    
    print_section("Implementation")
    print_code("""
# File: app/core/security.py

from passlib.context import CryptContext

# PBKDF2-SHA256 with automatic salt
pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)
""")
    
    print_section("How PBKDF2-SHA256 Works")
    print("""
    Input: "mypassword123"
           │
           ▼
    ┌──────────────────────────────────────────────────────────────┐
    │                    PBKDF2-SHA256 ALGORITHM                    │
    │                                                               │
    │  1. Generate random SALT (prevents rainbow table attacks)     │
    │  2. Combine: password + salt                                  │
    │  3. Apply SHA-256 hash                                        │
    │  4. REPEAT step 3 many times (100,000+ iterations)           │
    │     ↳ This makes brute-force attacks VERY slow               │
    │  5. Output: salt + final_hash                                 │
    │                                                               │
    └──────────────────────────────────────────────────────────────┘
           │
           ▼
    Output: "$pbkdf2-sha256$29000$salt...$hash..."
            ↑              ↑       ↑        ↑
         Algorithm    Iterations  Salt    Hash
    """)
    wait()


def slide_jwt_authentication():
    clear_screen()
    print_title("SECURITY FEATURE 2: JWT AUTHENTICATION")
    
    print(f"""
    {Colors.BOLD}Problem:{Colors.END} After login, how does the server know who you are?
    
    {Colors.BOLD}Solution:{Colors.END} JSON Web Token (JWT) - A cryptographically signed "ID card"
    """)
    
    print_section("JWT Structure")
    print("""
    eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxIiwiZXhwIjoxNzA3...}.abc123signature...
    └────────┬────────┘ └──────────────┬───────────────┘ └────────┬────────┘
           │                          │                          │
         HEADER                    PAYLOAD                   SIGNATURE
         (Algorithm)              (User Data)              (Proof of Authenticity)
    
    
    HEADER:  {"alg": "HS256", "typ": "JWT"}
             ↳ Tells the server which algorithm was used to sign
    
    PAYLOAD: {"sub": "1", "exp": 1707123456}
             ↳ sub = User ID, exp = Expiration time
    
    SIGNATURE: HMAC-SHA256(header.payload, SECRET_KEY)
               ↳ Server's cryptographic seal - proves token is genuine
    """)
    
    print_section("Implementation")
    print_code("""
# File: app/core/security.py

from jose import jwt
ALGORITHM = "HS256"

def create_access_token(subject, expires_delta=None):
    expire = datetime.utcnow() + expires_delta
    to_encode = {"exp": expire, "sub": str(subject)}
    
    # Sign the payload with our secret key
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt
""")
    
    print_section("Authentication Flow")
    print("""
    ┌─────────────────────────────────────────────────────────────────────────┐
    │                                                                         │
    │  1. User sends email + password                                         │
    │                          │                                              │
    │                          ▼                                              │
    │  2. Server verifies password hash                                       │
    │                          │                                              │
    │                          ▼                                              │
    │  3. Server creates JWT: sign(user_id, SECRET_KEY)                       │
    │                          │                                              │
    │                          ▼                                              │
    │  4. Server sends JWT to user                                            │
    │                          │                                              │
    │  5. User stores JWT in localStorage                                     │
    │                          │                                              │
    │  6. On each request: User sends "Authorization: Bearer <JWT>"           │
    │                          │                                              │
    │                          ▼                                              │
    │  7. Server verifies JWT signature using SECRET_KEY                      │
    │     └─ If valid → User is authenticated!                                │
    │     └─ If invalid → Reject request (401 Unauthorized)                   │
    │                                                                         │
    └─────────────────────────────────────────────────────────────────────────┘
    """)
    wait()


def slide_rbac():
    clear_screen()
    print_title("SECURITY FEATURE 3: ROLE-BASED ACCESS CONTROL (RBAC)")
    
    print(f"""
    {Colors.BOLD}Problem:{Colors.END} Not all users should have the same permissions!
    
    {Colors.BOLD}Solution:{Colors.END} Assign ROLES and check PERMISSIONS before every action
    """)
    
    print_section("Roles & Permissions Matrix")
    print("""
    ┌─────────────────────────────────────────────────────────────────────────┐
    │                                                                         │
    │          Permission          │   ADMIN   │   USER    │   GUEST         │
    │  ────────────────────────────┼───────────┼───────────┼─────────        │
    │  UPLOAD_FILE                 │     ✅    │     ✅    │     ❌          │
    │  DOWNLOAD_FILE               │     ✅    │     ✅    │     ❌          │
    │  CREATE_LINK                 │     ✅    │     ✅    │     ❌          │
    │  DELETE_FILE                 │     ✅    │     ✅    │     ❌          │
    │  VIEW_AUDIT_LOGS             │     ✅    │     ❌    │     ❌          │
    │  MANAGE_USERS                │     ✅    │     ❌    │     ❌          │
    │                                                                         │
    └─────────────────────────────────────────────────────────────────────────┘
    """)
    
    print_section("Implementation")
    print_code("""
# File: app/core/rbac.py

class Role(str, Enum):
    ADMIN = "ADMIN"
    USER = "USER"
    GUEST = "GUEST"

class Permission(str, Enum):
    UPLOAD_FILE = "UPLOAD_FILE"
    DOWNLOAD_FILE = "DOWNLOAD_FILE"
    CREATE_LINK = "CREATE_LINK"
    # ... more permissions

# Access Control Matrix
ACL = {
    Role.ADMIN: [Permission.UPLOAD_FILE, Permission.DOWNLOAD_FILE, 
                 Permission.VIEW_AUDIT_LOGS, Permission.MANAGE_USERS, ...],
    Role.USER: [Permission.UPLOAD_FILE, Permission.DOWNLOAD_FILE, ...],
    Role.GUEST: []  # No permissions
}

def check_permission(user_role: str, permission: Permission) -> bool:
    return permission in ACL.get(Role(user_role), [])
""")
    
    print_section("Usage in Endpoints")
    print_code("""
# File: app/api/endpoints/files.py

@router.post("/upload")
def upload_file(
    file: UploadFile,
    current_user: User = Depends(get_current_active_user),
    _ = Depends(RoleChecker(Permission.UPLOAD_FILE))  # <-- Permission check!
):
    # If user doesn't have UPLOAD_FILE permission, 
    # RoleChecker raises 403 Forbidden BEFORE this code runs
    ...
""")
    wait()


def slide_file_encryption():
    clear_screen()
    print_title("SECURITY FEATURE 4: FILE ENCRYPTION (AES-256-CTR)")
    
    print(f"""
    {Colors.BOLD}Problem:{Colors.END} If someone steals the server/disk, they could read all files!
    
    {Colors.BOLD}Solution:{Colors.END} Encrypt files with AES-256 before storing
    """)
    
    print_section("AES-256-CTR Encryption")
    print("""
    ┌─────────────────────────────────────────────────────────────────────────┐
    │                          ENCRYPTION PROCESS                              │
    ├─────────────────────────────────────────────────────────────────────────┤
    │                                                                          │
    │   User uploads: report.pdf (1 MB)                                        │
    │                      │                                                   │
    │                      ▼                                                   │
    │   ┌─────────────────────────────────────────────────────────────────┐   │
    │   │  1. Generate random 256-bit KEY (32 bytes)                      │   │
    │   │  2. Generate random 128-bit NONCE/IV (16 bytes)                 │   │
    │   │  3. For each 64KB block of the file:                            │   │
    │   │     • Increment counter: NONCE + counter                        │   │
    │   │     • Generate keystream: AES_ENCRYPT(NONCE+counter, KEY)       │   │
    │   │     • XOR plaintext with keystream = ciphertext                 │   │
    │   └─────────────────────────────────────────────────────────────────┘   │
    │                      │                                                   │
    │                      ▼                                                   │
    │   Stored on disk: uploads/a1b2c3d4-uuid (encrypted)                      │
    │   Stored in DB:   KEY (Base64), filename, size, signature               │
    │                                                                          │
    └─────────────────────────────────────────────────────────────────────────┘
    
    
    WHY AES-256-CTR?
    ────────────────
    • AES-256: 256-bit key = 2^256 possible keys (unbreakable in our lifetime)
    • CTR mode: Turns block cipher into stream cipher
      ↳ Can encrypt/decrypt any part independently
      ↳ Parallel processing possible
      ↳ No padding needed
    """)
    
    print_section("Implementation")
    print_code("""
# File: app/services/encryption.py

class EncryptionService:
    def __init__(self, key: bytes):  # 32-byte key for AES-256
        self.key = key

    def encrypt_stream(self, file_stream):
        nonce = os.urandom(16)  # Random IV
        yield nonce  # Prepend IV to encrypted output
        
        cipher = Cipher(algorithms.AES(self.key), modes.CTR(nonce))
        encryptor = cipher.encryptor()
        
        while True:
            chunk = file_stream.read(64 * 1024)  # 64KB chunks
            if not chunk:
                break
            yield encryptor.update(chunk)
        yield encryptor.finalize()
""")
    wait()


def slide_digital_signatures():
    clear_screen()
    print_title("SECURITY FEATURE 5: DIGITAL SIGNATURES (RSA-PSS)")
    
    print(f"""
    {Colors.BOLD}Problem:{Colors.END} How do we prove a file hasn't been tampered with?
    
    {Colors.BOLD}Solution:{Colors.END} Sign a hash of the file with RSA private key
    """)
    
    print_section("How Digital Signatures Work")
    print("""
    ┌─────────────────────────────────────────────────────────────────────────┐
    │                        SIGNING (at upload time)                          │
    ├─────────────────────────────────────────────────────────────────────────┤
    │                                                                          │
    │   Original File                                                          │
    │        │                                                                 │
    │        ▼                                                                 │
    │   SHA-256 Hash ──────► 256-bit digest (unique "fingerprint")            │
    │                              │                                           │
    │                              ▼                                           │
    │                   RSA-PSS Sign with PRIVATE KEY                          │
    │                              │                                           │
    │                              ▼                                           │
    │                   SIGNATURE (stored in database)                         │
    │                                                                          │
    └─────────────────────────────────────────────────────────────────────────┘
    
    ┌─────────────────────────────────────────────────────────────────────────┐
    │                     VERIFICATION (at download time)                      │
    ├─────────────────────────────────────────────────────────────────────────┤
    │                                                                          │
    │   Downloaded File                                                        │
    │        │                                                                 │
    │        ▼                                                                 │
    │   SHA-256 Hash ──────► New digest                                        │
    │                              │                                           │
    │                              ▼                                           │
    │                   RSA-PSS Verify with PUBLIC KEY                         │
    │                              │                                           │
    │                   ┌──────────┴──────────┐                                │
    │                   ▼                     ▼                                │
    │             ✅ MATCH                ❌ NO MATCH                          │
    │         File is authentic        File was tampered!                      │
    │                                                                          │
    └─────────────────────────────────────────────────────────────────────────┘
    """)
    
    print_section("Implementation")
    print_code("""
# File: app/services/encryption.py

from cryptography.hazmat.primitives.asymmetric import rsa, padding

# Server key pair (generated at startup)
SERVER_PRIVATE_KEY = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)
SERVER_PUBLIC_KEY = SERVER_PRIVATE_KEY.public_key()

def sign_digest(digest: bytes) -> str:
    signature = SERVER_PRIVATE_KEY.sign(
        digest,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        Prehashed(hashes.SHA256())
    )
    return base64.b64encode(signature).decode()
""")
    wait()


def slide_mfa():
    clear_screen()
    print_title("SECURITY FEATURE 6: MULTI-FACTOR AUTHENTICATION (MFA)")
    
    print(f"""
    {Colors.BOLD}Problem:{Colors.END} If password is stolen, account is compromised!
    
    {Colors.BOLD}Solution:{Colors.END} Require a SECOND factor - something the user HAS
                (like their phone with an authenticator app)
    """)
    
    print_section("TOTP (Time-based One-Time Password)")
    print("""
    ┌─────────────────────────────────────────────────────────────────────────┐
    │                            MFA SETUP FLOW                                │
    ├─────────────────────────────────────────────────────────────────────────┤
    │                                                                          │
    │   1. User requests MFA setup                                             │
    │                 │                                                        │
    │                 ▼                                                        │
    │   2. Server generates random BASE32 SECRET                               │
    │      (e.g., "JBSWY3DPEHPK3PXP")                                         │
    │                 │                                                        │
    │                 ▼                                                        │
    │   3. Server creates QR code with secret                                  │
    │      otpauth://totp/SecureShare:user@email.com?secret=...               │
    │                 │                                                        │
    │                 ▼                                                        │
    │   4. User scans QR with Google Authenticator / Authy                     │
    │                 │                                                        │
    │                 ▼                                                        │
    │   5. User enters 6-digit code to verify → Server saves secret            │
    │                                                                          │
    └─────────────────────────────────────────────────────────────────────────┘
    
    ┌─────────────────────────────────────────────────────────────────────────┐
    │                          MFA LOGIN FLOW                                  │
    ├─────────────────────────────────────────────────────────────────────────┤
    │                                                                          │
    │   Both server and authenticator app have the SAME SECRET                 │
    │                                                                          │
    │   TOTP Algorithm (runs every 30 seconds):                                │
    │   ┌───────────────────────────────────────────────────────────────┐     │
    │   │   current_time = floor(unix_timestamp / 30)                   │     │
    │   │   code = HMAC-SHA1(secret, current_time) → 6 digits          │     │
    │   └───────────────────────────────────────────────────────────────┘     │
    │                                                                          │
    │   1. User enters email + password                                        │
    │   2. Server says: "Enter MFA code"                                       │
    │   3. User opens authenticator app, sees: 483291                          │
    │   4. User enters: 483291                                                 │
    │   5. Server calculates expected code using same algorithm                │
    │   6. If codes match → Login successful!                                  │
    │                                                                          │
    └─────────────────────────────────────────────────────────────────────────┘
    """)
    
    print_section("Implementation")
    print_code("""
# File: app/api/endpoints/mfa.py

import pyotp

@router.post("/setup")
def setup_mfa(current_user: User):
    secret = pyotp.random_base32()  # e.g., "JBSWY3DPEHPK3PXP"
    
    provisioning_uri = pyotp.totp.TOTP(secret).provisioning_uri(
        name=current_user.email,
        issuer_name="SecureFileShare"
    )
    return {"secret": secret, "provisioning_uri": provisioning_uri}

@router.post("/verify")
def verify_mfa(otp: str, secret: str, current_user: User, db: Session):
    totp = pyotp.TOTP(secret)
    if not totp.verify(otp):
        raise HTTPException(status_code=400, detail="Invalid code")
    
    # Save secret to enable MFA for this user
    current_user.mfa_secret = secret
    db.commit()
    return {"msg": "MFA enabled successfully"}
""")
    wait()


def slide_shareable_links():
    clear_screen()
    print_title("SECURITY FEATURE 7: SHAREABLE LINKS & QR CODES")
    
    print(f"""
    {Colors.BOLD}Feature:{Colors.END} Share files with anyone via secure links
    
    {Colors.BOLD}Security Controls:{Colors.END}
    • Optional password protection
    • Expiration time (e.g., link expires in 24 hours)
    • Click limit / "Burn after reading" (e.g., delete after 3 downloads)
    • Revocation (owner can disable link anytime)
    """)
    
    print_section("Link Model")
    print_code("""
# File: app/models/link.py

class Link(Base):
    token = Column(String)        # Random URL slug: "xK9_mN3-pQ7rS5tU"
    file_id = Column(Integer)     # Which file this links to
    password_hash = Column(String) # Optional password (hashed)
    expires_at = Column(DateTime)  # When link becomes invalid
    max_clicks = Column(Integer)   # Burn after N downloads
    click_count = Column(Integer)  # Current download count
    is_active = Column(Boolean)    # Can be revoked by owner
""")
    
    print_section("Link Validation Flow")
    print("""
    User clicks: https://secureshare.com/share/xK9_mN3-pQ7rS5tU
                                │
                                ▼
               ┌────────────────────────────────────┐
               │         VALIDATION CHECKS          │
               │                                    │
               │  1. Does link exist?               │
               │     └─ No → 404 Not Found          │
               │                                    │
               │  2. Is link active (not revoked)?  │
               │     └─ No → 410 Gone               │
               │                                    │
               │  3. Is link expired?               │
               │     └─ Yes → 410 Gone              │
               │                                    │
               │  4. Max clicks exceeded?           │
               │     └─ Yes → 410 Gone              │
               │                                    │
               │  5. Password required?             │
               │     └─ Yes → Prompt for password   │
               │                                    │
               │  ALL CHECKS PASSED?                │
               │     └─ Increment click_count       │
               │     └─ Decrypt file                │
               │     └─ Stream to user              │
               │                                    │
               └────────────────────────────────────┘
    """)
    
    print_section("QR Code Generation")
    print_code("""
# File: app/api/endpoints/links.py

@router.get("/{token}/qr")
def get_link_qr(token: str, request: Request):
    link = _get_valid_link(db, token)
    
    # Build download URL
    link_url = f"{request.base_url}api/v1/links/{token}/download"
    
    # Generate QR code image
    img = qrcode.make(link_url)
    buf = io.BytesIO()
    img.save(buf)
    buf.seek(0)
    
    return StreamingResponse(buf, media_type="image/png")
""")
    wait()


def slide_audit_logging():
    clear_screen()
    print_title("SECURITY FEATURE 8: AUDIT LOGGING")
    
    print(f"""
    {Colors.BOLD}Purpose:{Colors.END} Keep an immutable record of all security-relevant actions
    
    {Colors.BOLD}Why it matters:{Colors.END}
    • Forensics: Investigate security incidents
    • Compliance: Regulatory requirements (GDPR, HIPAA)
    • Accountability: Who did what and when
    """)
    
    print_section("Audit Log Model")
    print_code("""
# File: app/models/audit.py

class AuditLog(Base):
    id = Column(Integer, primary_key=True)
    action = Column(String)       # "UPLOAD", "DOWNLOAD", "REVOKE_LINK"
    user_id = Column(Integer)     # Who performed the action
    ip_address = Column(String)   # From where
    resource_id = Column(String)  # File ID or Link token
    details = Column(String)      # Additional info
    timestamp = Column(DateTime)  # When
""")
    
    print_section("What Gets Logged")
    print("""
    ┌─────────────────────────────────────────────────────────────────────────┐
    │  ACTION           │  DESCRIPTION                    │  LOGGED INFO     │
    ├─────────────────────────────────────────────────────────────────────────┤
    │  UPLOAD           │  User uploads a file            │  File ID, name   │
    │  DOWNLOAD_AUTH    │  Authenticated download         │  User, File ID   │
    │  DOWNLOAD_LINK    │  Anonymous download via link    │  Link token      │
    │  CREATE_LINK      │  New share link created         │  File ID, token  │
    │  REVOKE_LINK      │  Link deactivated               │  Token           │
    └─────────────────────────────────────────────────────────────────────────┘
    """)
    
    print_section("Implementation")
    print_code("""
# File: app/services/audit.py

class AuditService:
    @staticmethod
    def log(db: Session, action: str, ip_address: str, 
            user_id: int = None, resource_id: str = None, details: str = None):
        
        audit_entry = models.AuditLog(
            action=action,
            user_id=user_id,
            ip_address=ip_address,
            resource_id=resource_id,
            details=details
        )
        db.add(audit_entry)
        db.commit()

# Usage in endpoints:
audit_service.log(
    db=db,
    action="UPLOAD",
    ip_address=request.client.host,
    user_id=current_user.id,
    resource_id=str(file_record.id),
    details=f"Filename: {file_record.filename}"
)
""")
    wait()


def slide_summary():
    clear_screen()
    print_title("SUMMARY: ALL SECURITY FEATURES")
    
    print("""
    ┌─────────────────────────────────────────────────────────────────────────┐
    │                     SECURITY FEATURES SUMMARY                            │
    ├─────────────────────────────────────────────────────────────────────────┤
    │                                                                          │
    │   ✅ PASSWORD HASHING (PBKDF2-SHA256)                                   │
    │      → Passwords stored as irreversible hashes                           │
    │                                                                          │
    │   ✅ JWT AUTHENTICATION (HS256)                                         │
    │      → Stateless, cryptographically signed tokens                        │
    │                                                                          │
    │   ✅ ROLE-BASED ACCESS CONTROL (RBAC)                                   │
    │      → ADMIN, USER, GUEST with different permissions                     │
    │                                                                          │
    │   ✅ FILE ENCRYPTION (AES-256-CTR)                                      │
    │      → Files encrypted at rest with 256-bit keys                         │
    │                                                                          │
    │   ✅ DIGITAL SIGNATURES (RSA-PSS)                                       │
    │      → File integrity verification                                       │
    │                                                                          │
    │   ✅ MULTI-FACTOR AUTHENTICATION (TOTP)                                 │
    │      → Time-based one-time passwords for extra security                  │
    │                                                                          │
    │   ✅ SHAREABLE LINKS with QR                                            │
    │      → Password, expiry, click limits, revocation                        │
    │                                                                          │
    │   ✅ AUDIT LOGGING                                                      │
    │      → Immutable record of all security events                           │
    │                                                                          │
    └─────────────────────────────────────────────────────────────────────────┘
    
    
    TECHNOLOGIES USED:
    ══════════════════
    
    • Python 3.8+
    • FastAPI (Web Framework)
    • SQLAlchemy (ORM)
    • SQLite (Database)
    • Cryptography (AES, RSA)
    • PyOTP (TOTP/MFA)
    • QRCode (QR Generation)
    • Jinja2 (HTML Templates)
    • Passlib (Password Hashing)
    • python-jose (JWT)
    """)
    
    wait()
    
    print("""
    
    ╔══════════════════════════════════════════════════════════════════════════╗
    ║                                                                          ║
    ║                    THANK YOU FOR YOUR ATTENTION!                         ║
    ║                                                                          ║
    ║                   Questions are welcome! 🙏                              ║
    ║                                                                          ║
    ╚══════════════════════════════════════════════════════════════════════════╝
    """)


# =============================================================================
# MAIN
# =============================================================================

def main():
    slides = [
        ("Introduction", slide_intro),
        ("Project Overview", slide_overview),
        ("System Architecture", slide_architecture),
        ("Password Hashing", slide_password_hashing),
        ("JWT Authentication", slide_jwt_authentication),
        ("RBAC", slide_rbac),
        ("File Encryption", slide_file_encryption),
        ("Digital Signatures", slide_digital_signatures),
        ("MFA", slide_mfa),
        ("Shareable Links", slide_shareable_links),
        ("Audit Logging", slide_audit_logging),
        ("Summary", slide_summary),
    ]
    
    print("\n" + "=" * 70)
    print(" SECURESHARE PROJECT PRESENTATION")
    print(" Run each slide, or type 'all' to run all slides sequentially")
    print("=" * 70)
    print("\nAvailable slides:")
    for i, (name, _) in enumerate(slides, 1):
        print(f"  {i}. {name}")
    print(f"\n  Type a number (1-{len(slides)}), 'all', or 'q' to quit")
    
    while True:
        choice = input("\n> ").strip().lower()
        
        if choice == 'q':
            print("\nGoodbye!")
            break
        elif choice == 'all':
            for name, func in slides:
                func()
            break
        else:
            try:
                idx = int(choice) - 1
                if 0 <= idx < len(slides):
                    slides[idx][1]()
                else:
                    print(f"Please enter 1-{len(slides)}")
            except ValueError:
                print("Invalid input. Enter a number, 'all', or 'q'")


if __name__ == "__main__":
    main()
