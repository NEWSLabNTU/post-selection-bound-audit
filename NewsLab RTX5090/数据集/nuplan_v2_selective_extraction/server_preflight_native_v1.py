"""Use the existing Windows SSH identity; retain first-contact capture logic."""
import server_preflight_v1 as preflight

preflight.SSH = ["ssh.exe", "-i", r"C:\Users\12254\.ssh\id_ed25519",
                 "-o", "IdentitiesOnly=yes", "-o", "IdentityAgent=none", "-o", "BatchMode=yes",
                 "-o", "PasswordAuthentication=no", "-o", "KbdInteractiveAuthentication=no",
                 "-o", "StrictHostKeyChecking=yes", "-o", "ConnectTimeout=15", "thsxw@10.4.42.243"]

if __name__ == '__main__':
    raise SystemExit(preflight.main())
