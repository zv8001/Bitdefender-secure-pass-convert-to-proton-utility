
import csv
from pathlib import Path

InputPath = Path(input("Bitdefender CSV path: ").strip().strip('"'))
OutputPath = InputPath.with_name("ProtonPass.csv")

Headers = [
    "name", "url", "email", "username",
    "password", "note", "totp", "vault"
]

Converted = 0
Skipped = 0

with InputPath.open("r", encoding="utf-8-sig", newline="") as InputFile:
    Reader = csv.DictReader(InputFile)

    if "website_password_password" not in (Reader.fieldnames or []):
        print("Unrecognized Bitdefender CSV format.")
        print("Detected headers:", Reader.fieldnames)
        raise SystemExit(1)

    with OutputPath.open("x", encoding="utf-8", newline="") as OutputFile:
        Writer = csv.DictWriter(OutputFile, fieldnames=Headers)
        Writer.writeheader()

        for Row in Reader:
            if Row.get("type") != "website_password":
                Skipped += 1
                continue

            Writer.writerow({
                "name": Row.get("website_password_title", ""),
                "url": Row.get("website_password_url", ""),
                "email": "",
                "username": Row.get("website_password_username", ""),
                "password": Row.get("website_password_password", ""),
                "note": Row.get("website_password_notes", ""),
                "totp": "",
                "vault": "Personal"
            })

            Converted += 1

print(f"Converted: {Converted}")
print(f"Skipped: {Skipped}")
print(f"Saved to: {OutputPath}")
