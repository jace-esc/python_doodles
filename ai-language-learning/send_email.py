import os
import subprocess
import sys

# Ensure the virtual environment's site-packages are in sys.path
venv_path = "/home/hephaestus/python_doodles/ai-language-learning/venv"
site_packages_path = os.path.join(venv_path, "lib", f"python{sys.version_info.major}.{sys.version_info.minor}", "site-packages")
if site_packages_path not in sys.path:
    sys.path.insert(0, site_packages_path)

# Add the venv/bin to PATH for himalaya to be found
os.environ["PATH"] = os.path.join(venv_path, "bin") + os.pathsep + os.environ["PATH"]

def send_email(to_address, subject, body, config_path):
    command = [
        os.path.join(venv_path, "bin", "himalaya"), # Use the executable directly
        "--config", config_path,
        "send",
        "--to", to_address,
        "--subject", subject,
        "--text", body
    ]
    
    # Debugging: print the command that will be executed
    print(f"Executing command: {' '.join(command)}")

    try:
        result = subprocess.run(command, capture_output=True, text=True, check=True, env=os.environ)
        print("Email sent successfully!")
        print("STDOUT:", result.stdout)
        print("STDERR:", result.stderr)
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error sending email: {e}")
        print("STDOUT:", e.stdout)
        print("STDERR:", e.stderr)
        return False

if __name__ == "__main__":
    # Test sending an email
    config_file = "/home/hephaestus/python_doodles/ai-language-learning/himalaya_config.toml"
    recipient = "84401976+locket-hub@users.noreply.github.com"
    test_subject = "Hermes Test Email (via Python script)"
    test_body = "This is a test email sent from Hermes using a Python script and himalaya."

    print(f"Attempting to send a test email to {recipient}...")
    send_email(recipient, test_subject, test_body, config_file)
