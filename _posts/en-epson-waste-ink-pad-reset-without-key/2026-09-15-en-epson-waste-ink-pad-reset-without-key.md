---
title: "Epson Waste Ink Counter Reset Without a Key: L3106 Case and Model Checks"
date: 2026-09-15
modified: 2026-12-10
last_modified_at: 2026-12-10
tags: ["Epson", "L3100", "L3106", "L3110", "L3150", "L3160", "L1110", "L5190", "Waste Ink Pad Reset", "WIC Reset Alternative", "reinkpy", "Mac Epson Reset", "DIY Printer Repair"]
archive_search_terms:
  - "L3156"
  - "AdjProg"
  - "waste ink pad reset utility"

permalink: /en-epson-waste-ink-pad-reset-without-key/
layout: default
legacy_asset_url: /posts/en-epson-waste-ink-pad-reset-without-key/
description: "An L3106 waste ink pad service and open-source counter-reset account. Model compatibility is not universal; verify the exact printer and maintain the physical pads before resetting."
excerpt: "A first-person Epson L3106 waste ink pad and counter-reset record. The reinkpy-fix project does not document confirmed operation for the 34 L-series names listed here; check your own printer."
seo:
  title: "Epson Waste Ink Counter Reset Without a Key: L3106 Notes and Compatibility Limits"
  description: "Epson waste ink pad maintenance and reinkpy-fix reset notes from an L3106 case. Compatibility across the 34 L-series names in the article has not been verified; use Epson model-specific service guidance."
  keywords:
    - Epson waste ink pad reset
    - Epson printer reset key free
    - Epson Mac waste ink counter reset
    - Epson L3100 ink pad replacement
    - Epson L3106 reset
    - Epson L3110 waste ink
    - Epson L3150 reset counter
    - Epson L3160 reset
    - Epson L1110 reset
    - Epson L5190 reset
    - WIC Reset alternative free
    - reinkpy fix tutorial
    - A printer ink pad is at the end of its service life
    - It is time to reset the ink levels
    - Epson error code E-11
    - Epson ink pad nearing the end of its service life
canonical: /en-epson-waste-ink-pad-reset-without-key/
image: /en-epson-waste-ink-pad-reset-without-key/epson-printer.jpg
lang: en
alternate_lang: ko
alternate_url: /epson-waste-ink-pad-reset-without-key/
faq_schema: true
faq:
  - q: "Can I wash and reuse the old waste ink felt pads with water?"
    a: "Cleaning used ink pads can release waste ink and is not recommended. But not every Epson model permits owner replacement of the absorber. Check the model-specific Epson guidance before any disassembly; consult authorized service for non-user-replaceable parts. The price shown in the article is historical, not a current repair quote."
  - q: "The red ink and paper lights are still alternately flashing after running the reset script."
    a: "If the warning persists, do not run the reset again. Confirm the exact model and actual pad service requirements and consult an Epson service provider. The sample script's success message is only text output; it does not independently verify a changed printer counter or safe operation."
  - q: "What is the technical difference between paid WIC Reset keys and open-source reinkpy-fix?"
    a: "The available sources do not establish that WIC Reset and reinkpy-fix use identical procedures across all Epson models. The open-source fork states confirmed operation for the L3060 series and similar printers only. Verify your exact model, service needs, and software support before attempting a counter write."
---

## If your printer is an L3100, L3150 or L3156 {#if-your-printer-is-an-l3100-or-l3156}

The steps below come from my L3106 work record. I have not verified that `reinkpy-fix` can reset an L3100, L3150 or L3156. Changing the model name in the sample code would be an untested counter write. Check [Epson's waste-ink-pad guidance](https://epson.com/support/epson-ink-pad-reset-utility-faqs) and the service instructions for your exact printer first. Resetting a counter cannot replace maintenance of the ink absorber. For the L3156, [Epson Korea's model-specific maintenance FAQ](https://www.epson.co.kr/faq/SPT_C11CG86512~EKL_FAQ_1236) says ink-pad replacement requires a service inspection rather than user replacement. It does not establish compatibility with counter-reset software.

<nav class="epson-reader-routes" aria-label="Jump to model-specific Epson guidance">
  <p class="epson-reader-route-title">Start with your exact printer model</p>
  <div class="epson-reader-route-grid">
    <a href="#if-your-printer-is-an-l3100-or-l3156"><strong>L3100 · L3150 · L3156</strong><span>Tool compatibility unverified</span></a>
    <a href="#epson-l3106-korea-service"><strong>L3106 in South Korea</strong><span>Original Epson service guidance</span></a>
    <a href="#epson-l3106-historical-work"><strong>L3106 work record</strong><span>Read only after checking service and support</span></a>
  </div>
</nav>

<p style="background: rgba(0, 120, 212, 0.08); border-left: 4px solid #0078d4; padding: 10px 14px; margin-bottom: 24px; border-radius: 4px; font-size: 0.95rem;">
  🇰🇷 <strong>한국어 안내:</strong> 한국어 가이드 및 국내 호환 부품 구매 안내는 <a href="/epson-waste-ink-pad-reset-without-key/"><strong>엡손 잉크패드 리셋: L3106 작업 사례와 모델별 주의 (한국어)</strong></a> 포스팅을 참고하세요.
</p>

> **Manufacturer cross-check (15 Nov 2026):** The [reinkpy-fix repository](https://github.com/LeFZdev/reinkpy-fix) describes a tool for some Epson printers, with confirmed operation on the L3060 series and similar devices. It does not verify all 34 L-series names listed here. The L3106 sequence below is the author's original account. [Epson's official ink-pad explanation](https://epson.com/support/epson-ink-pad-reset-utility-faqs) states that physical waste pads contain ink from cleaning and printing and may require maintenance or replacement. A software counter reset cannot replace servicing the physical ink pads. Some models do not have user-replaceable waste pads; consult the exact model's service guidance.

<span class="epson-route-anchor" id="epson-l3106-korea-service"></span>
## Epson Korea support for L3106 owners

[Epson Korea's L3106 power-cleaning FAQ](https://www.epson.co.kr/faq/SPT_C11CG88513~EKL_FAQ_0871) explains that cleaning sends waste ink to the pads and that pads requiring replacement must be handled through service rather than direct user replacement. It is **not a counter-reset guide** and does not prove compatibility with other printer models. For service options in South Korea, use [Epson Korea customer support](https://www.epson.co.kr/cs). The steps below remain a record of the author's L3106 work, not an Epson-authorized repair procedure.

## Exact Epson Waste Ink Pad Error Messages & Symptoms

<picture>
  <source type="image/webp" srcset="epson-printer-400.webp 400w, epson-printer-800.webp 800w, epson-printer.webp 1200w" sizes="(max-width: 690px) calc(100vw - 40px), (max-width: 768px) 650px, 660px">
  <img src="epson-printer.jpg" srcset="epson-printer-400.jpg 400w, epson-printer-800.jpg 800w, epson-printer.jpg 1200w" sizes="(max-width: 690px) calc(100vw - 40px), (max-width: 768px) 650px, 660px" alt="Epson EcoTank Inkjet Printer" width="1200" height="901" fetchpriority="high" loading="eager" decoding="async">
</picture>
<p style="font-size:0.8em; color:#888; margin-top:-10px;">Epson EcoTank Printer (Photo: Santeri Viinamäki, CC BY-SA 4.0 via Wikimedia Commons)</p>

Waste ink pad warnings vary by printer model and pad type. [Epson's official L3110 light-status guide](https://files.support.epson.com/docid/cpd5/cpd55457/source/troubleshooting/reference/l3110/problem_light_status_l3110.html) distinguishes **simultaneous flashing** of the power and paper lights (an ink pad service-life warning) from **alternating flashing** (a borderless printing ink pad warning). With the second warning, borderless printing is unavailable until the pad is replaced; Epson says printing may continue if the computer offers that option. Check the light-status instructions for your exact model before using the L3106 repair notes.

Depending on your driver version and OS, EPSON Status Monitor 3 will throw one of these **exact verbatim warning messages**:

> **Message 1 (Final Service Lockout - Most Common):**  
> *"A printer's ink pad is at the end of its service life. Please contact Epson Support."*  
> *(Or: "The printer's ink pads are at the end of their service life.")*

> **Message 2 (Pre-lockout Warning):**  
> *"A printer's ink pad is nearing the end of its service life. Please contact Epson Support."*

> **Message 3 (Status Code on LCD / Utility):**  
> **Error Code: `E-11`** *(Ink pad life expired / Service required)*

If you found this page after receiving an ink-pad service alert, the steps below document one reported approach. Your model may require professional service, and resetting a counter cannot replace saturated ink pads.

When searching for solutions online, users typically hit two frustrating roadblocks:
1. **Software and platform limits**: Commercial reset utilities may charge for a key. Some free alternatives are Windows `.exe` files, which may be difficult to run directly on macOS or Linux. Check vendor documentation and the exact model before selecting software.
2. **Model-specific parts and cost**: Some cases allow replacing an absorber without discarding the housing, but other designs have non-user-replaceable pads or different service requirements. Verify model compatibility before buying parts or opening the printer.

In the documented case, felt-pad work and an open-source counter-reset attempt were used. The reported cost was about $4–$5 and the process took roughly 10 minutes for that case. Neither the timing nor compatibility is established for other models.

---

## 1. Cost & Waste Comparison: Full Assembly vs. Felt Pads Only

<picture>
  <source type="image/webp" srcset="epson-maintenance-box-400.webp 400w, epson-maintenance-box-800.webp 800w, epson-maintenance-box.webp 895w" sizes="(max-width: 690px) calc(100vw - 40px), (max-width: 768px) 650px, 660px">
  <img src="epson-maintenance-box.jpg" srcset="epson-maintenance-box-400.jpg 400w, epson-maintenance-box-800.jpg 800w, epson-maintenance-box.jpg 895w" sizes="(max-width: 690px) calc(100vw - 40px), (max-width: 768px) 650px, 660px" alt="Epson Ink Maintenance Box with waste ink" width="895" height="1200" loading="lazy" decoding="async">
</picture>
<p style="font-size:0.8em; color:#888; margin-top:-10px;">Epson Ink Maintenance Box / Waste ink absorber (Photo: Ll1324, CC0 Public Domain via Wikimedia Commons)</p>

A maintenance box or waste ink pad assembly can differ by printer model. Felt pads collect discarded ink, and the owner should not assume every casing is reusable or every ink pad is a user-serviceable part.

<div class="overflow-table" markdown="1" role="region" tabindex="0" aria-label="Maintenance parts and cost comparison">

| Aspect | Full Maintenance Box Assembly | Felt Absorber Pads Only (model-dependent) |
| :--- | :--- | :--- |
| **Typical Cost** | \$7 – \$10 + shipping | **\$4 – \$5 (Free shipping available online)** |
| **Hardware Work** | Remove 1 screw, swap box | Remove 1 screw, swap inner felt pads |
| **Time in the example** | ~3 minutes | ~5 minutes |
| **Eco Impact** | Throws away durable plastic | Reuses plastic housing, zero extra plastic waste |

</div>

Replacement pads and access procedures differ by model. Verify whether the service is intended for users before purchasing parts or opening the printer. The costs shown above are historical examples, not current prices.

---

<span class="epson-route-anchor" id="epson-l3106-historical-work"></span>
## 2. Hardware Replacement (L3106 Historical Case)

The disassembly sequence below records the author's L3106 case, not a validated procedure for other Epson models. Do not assume the same screws or waste-pad assembly are present. Follow model-specific service instructions; leave parts designated non-user-replaceable to authorized service providers.

**Items needed**: Cross-head screwdriver, disposable gloves (or tweezers), paper towels, new felt pads.

1. **Power Off**: Disconnect the power cord and USB cable.
2. **Remove Outer Screw**: Locate the single screw on the lower right back panel of the printer. Unscrew it and slide the small plastic cover downwards to remove it.
3. **Slide Out Ink Box**: Remove the inner screw securing the waste ink container. Slide the container out gently towards the right.
4. **Swap Sponges**: Wearing gloves, pull out the ink-soaked sponges and discard them into a trash bag. Wipe the inside of the plastic casing with a paper towel, then insert the new, clean felt pads in the exact same orientation.
5. **Reassemble**: Slide the box back into the printer, tighten both screws, and reattach the cover.

---

## 3. Software counter reset: Open-source tool support and limits

Physical waste pads collect real discarded ink, while software counters provide service information. Resetting a counter does **not** inspect, empty, replace, or establish the safety of the pads. Even after appropriate physical servicing, any counter adjustment depends on the printer's exact model and supported service procedure. See [Epson's ink-pad service explanation](https://epson.com/support/epson-ink-pad-reset-utility-faqs).

The documented case referenced **`reinkpy-fix`**. Its [README](https://github.com/LeFZdev/reinkpy-fix) reports operation for the L3060 series and similar devices, with fixes focused on LAN/SNMP. The USB procedure below is a historical L3106 case description, not independent proof that the same commands work for another model.

The AI coding assistant prompt below is intended for reviewing setup and model support. It instructs the assistant to stop before writing to the printer and ask for separate confirmation after checking physical pad servicing and compatibility.

---

### 💡 Ready-to-use AI Agent Prompt (Copy & Paste)

Confirm the exact printer model and physical pad service requirements before using this prompt. It asks the coding assistant to stop for confirmation before resetting anything. Other models cannot be assumed compatible just by changing a model name:

````text
My Epson printer (model: L3106 / L3100 or ET-2710 series) is locked due to "waste ink pad at the end of its service life".
It is connected via USB to my macOS/Linux machine. Review the following steps, but do not send any reset command to the printer until the exact model's support and physical waste-pad servicing have been confirmed. Explain the findings and ask for my separate approval before any counter write:

1. Clone repository: https://github.com/LeFZdev/reinkpy-fix
2. Ensure libusb is installed (e.g. run 'brew install libusb' on macOS or 'apt-get install libusb-1.0-0-dev' on Linux).
3. Set up a virtualenv (python3 -m venv venv) and install dependencies:
   venv/bin/pip install pyusb pysnmp zeroconf
   venv/bin/pip install -e .
4. (CRITICAL BUG FIX) In reinkpy/__init__.py, find two occurrences of 'from usb import UsbIO' and replace them with 'from .usbtest import UsbIO'.
5. Replace reinkpy/main.py with this reset routine:
```python
import reinkpy
printer = reinkpy.Device.from_usb(manufacturer='EPSON')
driver = printer.epson
if not driver.spec.model:
    driver.configure("L3106")  # L3106 case only. Do not substitute an unverified model.
print("Connected Printer:", printer)
print("Configured Model:", driver.spec.model)
driver.reset_waste()
print("Reset function returned. Verify the counter and printer status separately.")
```
6. Do not run sudo venv/bin/python3 reinkpy/main.py yet. Wait until model support and physical pad service are confirmed and I authorize the counter write separately.
````

---

### 🛠 Step-by-Step Manual Terminal Guide

If you prefer executing the commands manually without an AI assistant:

### Step 1 — Clone the Repository

Clone the patched repository locally:

```bash
git clone https://github.com/LeFZdev/reinkpy-fix
cd reinkpy-fix
```

### Step 2 — Install libusb

`libusb` is required for raw USB device communication on macOS and Linux.

On macOS (via Homebrew):
```bash
brew install libusb
```

On Ubuntu/Debian Linux:
```bash
sudo apt-get install libusb-1.0-0-dev
```

### Step 3 — Create Virtual Environment & Install Dependencies

```bash
python3 -m venv venv
venv/bin/pip install pyusb pysnmp zeroconf
venv/bin/pip install -e .
```

### Step 4 — Fix Library Import Bug (Crucial Step!)

In the current `reinkpy-fix` repository commit, running the script immediately results in an `ImportError`. The underlying file `usb.py` was renamed to `usbtest.py`, but `reinkpy/__init__.py` was not updated.

Open `reinkpy/__init__.py` and search for `from usb import UsbIO`. You will find two occurrences. **Change both lines to:**

```python
# Before
from usb import UsbIO

# After
from .usbtest import UsbIO
```

*(If you are using an AI coding agent, simply tell it: "Fix the UsbIO import in reinkpy/__init__.py to import from .usbtest", and it will patch the file instantly.)*

### Step 5 — Replace main.py with USB Reset Routine

The sample below calls `driver.reset_waste()`, which attempts to write to the printer counter when run. Before using it, confirm that **reinkpy-fix supports your exact model and the physical waste pads have been serviced**. L3106 is the documented case; replacing its model name does not establish compatibility.

The following is the L3106 example for `reinkpy/main.py`. Do not execute it until those checks are complete:

```python
import reinkpy

# Discover connected EPSON USB printer
printer = reinkpy.Device.from_usb(manufacturer='EPSON')

driver = printer.epson
if not driver.spec.model:
    driver.configure("L3106")  # Documented L3106 case; verify other models separately

print("Connected Printer:", printer)
print("Configured Model:", driver.spec.model)

# Reset waste ink counter to 0%
driver.reset_waste()
print("Reset function returned. Verify the counter and printer status separately.")
```

### Step 6 — Execute with Elevated Privileges

**Before running:** This command executes `driver.reset_waste()` and attempts a counter write on the connected printer. Do not run it unless the exact model support and physical waste-pad servicing have been confirmed.

The documented command uses elevated privileges for raw USB access:

```bash
sudo venv/bin/python3 reinkpy/main.py
```

The script reports only that `reset_waste()` returned. [Upstream code](https://github.com/LeFZdev/reinkpy-fix/blob/588e2fb47fe4375ac2c258113ee6e5a801b9a02c/reinkpy/epson.py#L225-L236) can log `Operation unavailable` and return without running a counter-reset action. Check the actual printer status and model-specific service procedure before treating the operation as successful:
```text
Connected Printer: <Device EPSON ...>
Configured Model: L3106
Reset function returned. Verify the counter and printer status separately.
```

If the waste ink counter action appears successful but the alert remains, avoid repeating writes and check the service procedure for the exact printer. A software result alone does not establish that the physical pad has been serviced.

---

## Epson model names to check individually (not a verified compatibility list)

The earlier guide lists **34 L-series model names** below. All 34 names appear in the fork’s [model configuration](https://github.com/LeFZdev/reinkpy-fix/blob/588e2fb47fe4375ac2c258113ee6e5a801b9a02c/reinkpy/epson.toml), but those entries are **not 34 hardware-verified successful resets**. The maintainer documents confirmed work on the L3060 series and similar printers, so check actual support and Epson service instructions for the exact device.

### 1) L-series configuration entries (34 names; verify each model)
- **L3100 Models**: L3100, L3101, L3104, L3105, L3106, L3107, L3108, L3109
- **L3110 Models**: L3110, L3111, L3114, L3115, L3116, L3117, L3118, L3119
- **L3150 Models (Wi-Fi)**: L3150, L3151, L3152, L3153, L3156, L3158
- **L3160 Models (with LCD)**: L3160, L3161, L3163, L3165, L3166, L3168
- **L1110 Models (Single-function)**: L1110, L1118, L1119
- **L5190 Models (Fax / ADF)**: L5190, L5196, L5198

### 2) North American & European Models (EcoTank / ET Series)
EcoTank model names or similarities do not verify identical EEPROM layouts, firmware behavior, or counter-reset support. Check the model-specific information before attempting any writes.
- **ET-1110, ET-1118** (both names appear in the source model table)
- **ET-2710, ET-2728** (both names appear in the source model table)
- **ET-4700** (listed in the same source table)

> **Configuration warning:** Replacing `driver.configure("L3106")` with another model name in `main.py` does not prove the driver will target the correct memory register. Do not attempt the write before verifying that the tool actually supports that model.

---

## Important: Physical Disassembly Nuances by Model

Identical counter-reset behavior has not been established across these models. Physical teardown steps can also vary, and the relevant service documentation takes precedence:

- **L3100 ~ L3119 (including L3106)**: Similar-looking models may use different fasteners or service procedures. Do not assume the same one-screw removal method applies to each variant.
- **L3150 / L3160 Series**: Differences in housing, Wi-Fi and LCD assemblies mean the waste pad access procedure should be verified for each exact model.
- **L1110 Series (Compact Single-function)** / **L5190 Series (ADF / Fax)**: Different physical form factors. Screw locations and exterior casing latches may vary, so double-check your model's specific service casing layout before pulling the box out.

---

## Summary: Cost and time reported for this case

- **Reported felt-pad expense**: roughly $5 in the original case; not a current quote or a verified price for other printers.
- **Reported time**: about five minutes each for pad work and software reset in the original account. This is not a general repair estimate.
- **Practical limitation**: The software is open source, but the operating system, model compatibility, USB permissions and firmware may affect whether it works.

---

## Frequently Asked Questions (FAQ)

<details style="margin-bottom: 1rem; border: 1px solid rgba(128,128,128,0.2); border-radius: 6px; padding: 12px 16px;">
  <summary style="font-weight: 700; cursor: pointer; color: inherit;">Q1. Can I wash and reuse the old waste ink felt pads with water?</summary>
  <p style="margin-top: 8px; font-size: 0.95rem; line-height: 1.6;">
    <strong>Not recommended.</strong> Washing saturated pads can release waste ink. Check model-specific service instructions first, because some absorbers are not user-replaceable parts. The historical $5 absorber cost in this article is not a current quote or proof that DIY replacement is appropriate for another Epson model.
  </p>
</details>

<details style="margin-bottom: 1rem; border: 1px solid rgba(128,128,128,0.2); border-radius: 6px; padding: 12px 16px;">
  <summary style="font-weight: 700; cursor: pointer; color: inherit;">Q2. The red ink and paper lights are still alternately flashing after running the reset script.</summary>
  <p style="margin-top: 8px; font-size: 0.95rem; line-height: 1.6;">
    <strong>Do not run the reset again</strong> simply because the warning remains. Verify the exact model, follow Epson pad-service instructions and contact authorized support if necessary. The example reports that the reset function returned; it is not proof that the printer EEPROM changed or that the physical waste pads are safe.
  </p>
</details>

<details style="margin-bottom: 1rem; border: 1px solid rgba(128,128,128,0.2); border-radius: 6px; padding: 12px 16px;">
  <summary style="font-weight: 700; cursor: pointer; color: inherit;">Q3. What is the technical difference between paid WIC Reset keys and open-source reinkpy-fix?</summary>
  <p style="margin-top: 8px; font-size: 0.95rem; line-height: 1.6;">
    The public <code>reinkpy-fix</code> fork documents confirmed use for L3060-series and similar devices, not all Epson models. No source reviewed establishes protocol parity with WIC Reset across the models in this article. Check <a href="https://github.com/LeFZdev/reinkpy-fix">the repository</a> and <a href="https://epson.com/support/wa00369">Epson’s ink-pad servicing guidance</a> before attempting a counter write.
  </p>
</details>

<script src="/assets/js/epson-official-support-click.js" defer></script>
