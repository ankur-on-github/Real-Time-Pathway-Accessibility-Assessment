# Security options for wheelchair route assessment

[Release plan](roadmap.md#proposed-release-plan) | [Contribution guide](../CONTRIBUTING.md)

**Approach A selected for M19.** Options 1, 2 and 6 are available in [secure live mode](../secure_live.py). The original design below is a proposal. The implementation uses local mutual TLS, signed JSON status messages and a fixed profile per session. It does not use HTTP or transmit images. M5.2 remains pending.

## Which problem should we solve?

| Option | Project benefit and demonstration | What to measure | Relative effort |
| --- | --- | --- | --- |
| 1. Signed, time-limited route decisions | A separate display checks that guidance came from its paired processor and still matches the chair and camera setup. Switch profiles while a result is queued. | Invalid results displayed, valid results suppressed, time to clear, p95 latency | Medium |
| 2. Signed model and calibration files | Check an approved manifest before loading weights, calibration or thresholds. Show a mismatched calibration being refused. | Mismatches missed, valid loads refused, startup overhead | Low to medium |
| 3. Encrypted incident recordings | Keep saved video and route logs private using authenticated encryption with keys outside the recording folder. Demonstrate authorised playback and recovery. | Playback success, write speed, storage overhead | Medium |
| 4. Paired devices and access control | Allow an approved display to read results while reserving profile changes for an authorised operator. Remove a device and verify access ends. | Incorrect permissions, revocation delay, connection time | Medium |
| 5. Privacy-preserving video export | Keep frames local by default. Share route geometry or a redacted clip when a reviewer needs evidence. | Identifiers left visible on labelled samples, bytes shared, processing time | Medium to high |
| 6. Verifiable decision history | Link event records by digest and keep signed checkpoints separately so reviewers can verify the recorded sequence. | Missing or changed records detected up to a checkpoint, verification time | Medium |
| 7. Protected wheelchair profiles | Encrypt stored dimensions and margins, restrict edits and require confirmation before activating a new profile. | Unauthorised changes accepted, recovery success, switch time | Low to medium |
| 8. Dataset and experiment provenance | Sign a manifest of dataset splits, model versions and evaluation settings for teammates reproducing a result. | Unexpected inputs detected, verification time, reproducible runs | Low |

## Recommended experiment

**Question.** How often does a display show an authentic but obsolete clearance decision after a wheelchair profile or camera calibration changes? How much latency does checking the active configuration add?

Consider a simulated 90 cm opening with 5 cm clearance required on each side. A 70 cm chair needs 80 cm. A 90 cm chair needs 100 cm. A result for the first chair could still be within its time limit when the user selects the second. The display should immediately withdraw the first result and wait for a matching assessment. This simplified example ignores measurement error and turning space.

The prototype already checks frame freshness locally. The proposed extension adds a receiver across a network boundary. Its research contribution would be evaluating whether binding each decision to the active mobility and camera settings improves display behaviour beyond existing timeout checks. Establish novelty through a literature review before claiming it.

### Minimum implementation

1. Run the processor and display as two local processes first. Send only the route decision, bottleneck width, uncertainty, device and session IDs, sequence number, capture time, expiry and a digest of the versioned configuration. Include chair width, margins, calibration and model identity in that configuration.
2. Use [TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446.html) for the connection. Pair devices with trusted keys outside the repository. Use a maintained [HTTP Message Signatures](https://www.rfc-editor.org/rfc/rfc9421.html) library with Ed25519. Cover the method, target and [content digest](https://www.rfc-editor.org/rfc/rfc9530.html), and verify the digest against the received body.
3. Verify the authorised sender, signature, current session, increasing sequence number, time window and locally approved configuration before displaying guidance. Establish a fresh session after restart. Define clock tolerance and an expiry budget before testing. Never extend the capture deadline when a queued result arrives.
4. Clear the previous overlay on expiry, disconnect, failed verification or a configuration change, even if no further message arrives. Show **No verified guidance** separately from the vision outcomes **Blocked** and **Uncertain**.

### Comparison protocol

Use identical recorded decisions and schedules across all variants. Keep transport protection, sender pairing and the existing frame timeout fixed.

| Variant | Additional receiver checks |
| --- | --- |
| A. Transport baseline | None |
| B. Signed decision | Verify the signed message and its body |
| C. Context-aware decision | B plus session, ordering, expiry and active configuration checks, with immediate withdrawal on changes |

Use labelled software fixtures for normal deliveries, queued results after profile and calibration changes, duplicates, out-of-order delivery, expired results, invalid signatures, restarts and silence. Include valid new decisions after each change. Record whether a prior overlay remains visible as well as whether a new result is accepted. Use the same hardware and report trial counts and timing conditions.

- Report invalid clearances displayed divided by invalid clearance cases, separately for each case type. Report valid results suppressed divided by valid deliveries.
- Measure time from invalidation to overlay removal, median and p95 end-to-end delay, bytes per decision and frames per second. Compare C with A and B. Include raw counts and mark empty denominators as unavailable.
- Keep vision false-clearance rates separate. A correctly signed prediction can still be wrong. These checks cannot establish physical clearance, correct a compromised processor or guarantee network availability.

For a short review, prioritise the profile-switch demonstration and the three-way comparison. Option 2 is a smaller standalone alternative if the project stays entirely on one computer. No benchmark results are claimed here.
