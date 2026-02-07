from enum import Enum
from typing import List, Dict

class Role(str, Enum):
    ADMIN = "ADMIN"
    USER = "USER"
    GUEST = "GUEST"

class Permission(str, Enum):
    UPLOAD_FILE = "UPLOAD_FILE"
    DOWNLOAD_FILE = "DOWNLOAD_FILE"
    CREATE_LINK = "CREATE_LINK"
    DELETE_FILE = "DELETE_FILE"
    VIEW_AUDIT_LOGS = "VIEW_AUDIT_LOGS"
    MANAGE_USERS = "MANAGE_USERS"

# Access Control Matrix
ACL: Dict[Role, List[Permission]] = {
    Role.ADMIN: [
        Permission.UPLOAD_FILE,
        Permission.DOWNLOAD_FILE,
        Permission.CREATE_LINK,
        Permission.DELETE_FILE,
        Permission.VIEW_AUDIT_LOGS,
        Permission.MANAGE_USERS
    ],
    Role.USER: [
        Permission.UPLOAD_FILE,
        Permission.DOWNLOAD_FILE, # Own files
        Permission.CREATE_LINK,
        Permission.DELETE_FILE
    ],
    Role.GUEST: [
        # Minimal permissions, maybe just view public links?
    ]
}

def check_permission(user_role: str, permission: Permission) -> bool:
    # Default to USER role if role is None or empty
    if not user_role:
        user_role = "USER"
    try:
        role_enum = Role(user_role)
    except ValueError:
        return False
        
    return permission in ACL.get(role_enum, [])
