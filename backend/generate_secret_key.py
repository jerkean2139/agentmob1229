#!/usr/bin/env python3
"""
Generate a secure SECRET_KEY for Vybekoderz Fix-It Pro

Usage:
    python generate_secret_key.py
"""
import secrets

def generate_secret_key():
    """Generate a cryptographically secure random key"""
    key = secrets.token_urlsafe(32)
    print("\n" + "="*60)
    print("🔐 SECURE SECRET KEY GENERATED")
    print("="*60)
    print(f"\nSECRET_KEY={key}")
    print("\n" + "="*60)
    print("\n⚠️  IMPORTANT:")
    print("   1. Copy this key to your .env file or Railway variables")
    print("   2. Never commit this key to version control")
    print("   3. Keep it secret and secure")
    print("   4. Generate a new one for each environment")
    print("\n" + "="*60 + "\n")
    return key

if __name__ == "__main__":
    generate_secret_key()
