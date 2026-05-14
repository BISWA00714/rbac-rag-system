def has_access(role, department, content, user_id=None):

    permissions = {
        "admin": {"finance": "full", "legal": "full", "hr": "full"},
        "manager": {"finance": "full", "legal": "summary", "hr": "full"},
        "employee": {"finance": "none", "legal": "none", "hr": "own"},
        "auditor": {"finance": "full", "legal": "full", "hr": "none"},
    }

    if role not in permissions:
        print(f"Unknown role: '{role}'. Valid roles: admin, manager, employee, auditor")
        return False

    access = permissions[role].get(department, "none")

    if access == "full":
        return True

    if access == "none":
        return False

    if access == "summary":
        return "summary" in content.lower()

    if access == "own":
        return str(user_id) in content

    return False