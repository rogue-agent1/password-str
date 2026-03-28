#!/usr/bin/env python3
"""password_str - Check password strength."""
import sys, re, math
def entropy(pw):
    pool = 0
    if re.search(r"[a-z]", pw): pool += 26
    if re.search(r"[A-Z]", pw): pool += 26
    if re.search(r"\d", pw): pool += 10
    if re.search(r"[^a-zA-Z0-9]", pw): pool += 32
    return len(pw) * math.log2(pool) if pool else 0
def strength(pw):
    e = entropy(pw)
    issues = []
    if len(pw) < 8: issues.append("too short (<8)")
    if not re.search(r"[A-Z]", pw): issues.append("no uppercase")
    if not re.search(r"\d", pw): issues.append("no digits")
    if not re.search(r"[^a-zA-Z0-9]", pw): issues.append("no symbols")
    if e < 28: level = "Very Weak"
    elif e < 36: level = "Weak"
    elif e < 60: level = "Fair"
    elif e < 80: level = "Strong"
    else: level = "Very Strong"
    return level, e, issues
if __name__ == "__main__":
    if len(sys.argv) < 2: print("Usage: password_str <password>"); sys.exit(1)
    l, e, i = strength(sys.argv[1])
    print(f"Strength: {l} ({e:.0f} bits)")
    if i: print(f"Issues: {', '.join(i)}")
