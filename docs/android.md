# Android display | M19.6

The laptop runs vision and the phone displays signed status updates. No camera frames, map coordinates, GPS or filenames cross the link. Keep the receiver awake and in the foreground. This research prototype has no physical safety validation.

## Prepare the receiver

Use a trusted private network or personal hotspot that permits device communication. Avoid public Wi-Fi. The listener stays off until you specify both a laptop address and a phone certificate. Keep the firewall enabled. Use TCP 8443 only on a trusted private network and restrict access to your phone.

From the project root with the environment active, run `python main.py phone-kit`. It creates `results/pathway.pyz` for the simulation and prints a SHA-256 digest. If the package already exists, use the existing verified package or choose a new filename with `--output`. For a custom profile, supply the same `--folder` used for [pairing](../README.md#secure-live-mode).

Install [Termux](https://github.com/termux/termux-app#installation) on Android. Transfer the package to the phone's Download folder over trusted USB. In Termux run

```sh
pkg install python python-cryptography
termux-setup-storage
cp ~/storage/downloads/pathway.pyz ~/pathway.pyz
sha256sum ~/pathway.pyz
```

Allow storage access when prompted. Compare the digest with the laptop's before executing the package. If it differs, stop. Then run

```sh
cd ~
python pathway.pyz init
cp phone.crt ~/storage/downloads/phone.crt
```

Transfer only **phone.crt** back to the laptop's Downloads folder via USB. Leave the private key in Termux. In PowerShell, compare the following digest with the phone's printed fingerprint before opening the listener.

```powershell
Get-FileHash "$HOME/Downloads/phone.crt" -Algorithm SHA256
```

## Connect

Find the laptop's IPv4 address in Wi-Fi properties. Replace the example address on both devices. On the laptop run

```powershell
python main.py simulate --phone-host 192.168.1.20 --phone-cert "$HOME/Downloads/phone.crt"
```

On Android run

```sh
python ~/pathway.pyz 192.168.1.20
```

Look for **Paired display authenticated** on the laptop. Compare both displays while the simulated box moves. Press Q on the laptop and confirm the phone shows **NO VERIFIED GUIDANCE**. Run the phone command again after reconnection. Press Ctrl+C to stop the receiver.

For a measured camera, replace `simulate` with `live` and include the paired `--setup`, `--empty`, `--folder` and any `--model`. Uncalibrated diagnostics cannot publish guidance.

## Verification scope

- Both devices retain their own private keys. The package contains receiver code and public trust data. Both endpoints require TLS 1.3 and authenticate the peer. One paired display connects at a time.
- Each reply signs a fresh phone challenge, session, profile digest, sequence, status and remaining capture lifetime with Ed25519. The phone subtracts the entire round trip from that lifetime. Monotonic clocks need no synchronisation. Certificate checks require correct calendar dates.
- Only verified and audited results feed the display. Multiple polls may refer to one camera assessment. Laptop logs cannot establish that a person saw a particular update.
- Testing used separate processes on laptop TCP loopback. Physical Android operation, wireless latency, screen lock and background behaviour remain unverified. M5.2 remains pending.
