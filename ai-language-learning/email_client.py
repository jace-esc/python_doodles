import email
import imaplib
import os
import re
import smtplib
from email.header import decode_header
from email.mime.text import MIMEText
from email.utils import make_msgid

import env_config  # noqa: F401  (loads .env into os.environ)

EMAIL_ADDRESS = "84401976+locket-hub@users.noreply.github.com"
EMAIL_PASSWORD = os.environ["EMAIL_PASSWORD"]

SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 587
IMAP_HOST = "imap.gmail.com"
IMAP_PORT = 993


def send_email(to_address, subject, body, in_reply_to=None):
    """Send an email and return the Message-ID it was sent with."""
    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = to_address
    message_id = make_msgid(domain="ai-language-learning")
    msg["Message-ID"] = message_id
    if in_reply_to:
        msg["In-Reply-To"] = in_reply_to
        msg["References"] = in_reply_to

    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
        server.starttls()
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        server.sendmail(EMAIL_ADDRESS, [to_address], msg.as_string())

    return message_id


def _decode(value):
    if value is None:
        return ""
    parts = decode_header(value)
    out = []
    for text, enc in parts:
        if isinstance(text, bytes):
            out.append(text.decode(enc or "utf-8", errors="replace"))
        else:
            out.append(text)
    return "".join(out)


QUOTE_MARKER = re.compile(r"\r?\n\s*On .{0,120}\bwrote:\s*\r?\n", re.IGNORECASE)


def _strip_quoted_reply(body):
    """Cut off the quoted original message that email clients append below a reply."""
    match = QUOTE_MARKER.search(body)
    if match:
        return body[: match.start()].strip()
    lines = body.splitlines()
    trimmed = []
    for line in lines:
        if line.strip().startswith(">"):
            break
        trimmed.append(line)
    return "\n".join(trimmed).strip()


def _extract_body(msg):
    if msg.is_multipart():
        for part in msg.walk():
            if part.get_content_type() == "text/plain" and not part.get(
                "Content-Disposition"
            ):
                charset = part.get_content_charset() or "utf-8"
                return part.get_payload(decode=True).decode(charset, errors="replace")
        return ""
    charset = msg.get_content_charset() or "utf-8"
    return msg.get_payload(decode=True).decode(charset, errors="replace")


def find_reply(in_reply_to_message_id, mailbox="INBOX"):
    """Search the mailbox for a reply threaded to the given Message-ID.

    Gmail sends a reply-to-self back into the same inbox, so we search
    for any message whose References/In-Reply-To header contains our
    original Message-ID rather than relying on subject/date heuristics.
    """
    with imaplib.IMAP4_SSL(IMAP_HOST, IMAP_PORT) as imap:
        imap.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        imap.select(mailbox)

        needle = in_reply_to_message_id.strip("<>")
        status, data = imap.search(None, "HEADER", "References", needle)
        if status != "OK" or not data or not data[0]:
            status, data = imap.search(None, "HEADER", "In-Reply-To", needle)

        if status != "OK" or not data or not data[0]:
            return None

        uid = data[0].split()[-1]
        status, msg_data = imap.fetch(uid, "(RFC822)")
        if status != "OK" or not msg_data or msg_data[0] is None:
            return None

        raw_email = msg_data[0][1]
        msg = email.message_from_bytes(raw_email)

        return {
            "from": _decode(msg.get("From")),
            "subject": _decode(msg.get("Subject")),
            "date": msg.get("Date"),
            "body": _strip_quoted_reply(_extract_body(msg)),
        }
