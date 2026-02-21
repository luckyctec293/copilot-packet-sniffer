import sys
import os

# Add project root to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from sniffer import redact_sensitive


def test_email_redaction():
    text = "email me at test@email.com"
    assert "[REDACTED_EMAIL]" in redact_sensitive(text)


def test_password_redaction():
    text = "password=12345"
    assert "password=[REDACTED]" in redact_sensitive(text)
