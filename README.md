# gesture-cracker

A simple brute-force tool to crack Android `gesture.key` files.

## How it works

Android stores the pattern lock as an **unsalted SHA-1 hash** of the gesture sequence in `/data/system/gesture.key`.

The gesture grid is a 3×3 matrix of nodes numbered **0 to 8**:

```
[0][1][2]
[3][4][5]
[6][7][8]
```

Since there are only ~389K valid patterns (sequences of 4–9 nodes respecting adjacency constraints), all of them can be hashed and compared in seconds.

## Requirements

- Python 3.x
- No external dependencies

## Usage

```bash
python crack.py <path_to/gesture.key>
```

### Example

```bash
python crack.py gesture.key
```

```
Target hash : 7e2b8119c2e186c8e1c1b0c83a4d9def4cdd6a3f

Generating and testing all valid patterns...
Total patterns to test: 389112

 ==> Pattern found: [0, 1, 2, 4, 6, 7, 8]
```

## Getting gesture.key

The file is located at `/data/system/gesture.key` on the Android device. Retrieving it requires either:

- **ADB** with USB debugging enabled:
  ```bash
  adb pull /data/system/gesture.key
  ```
- **Root access** or a custom recovery (TWRP, etc.)

> ⚠️ Only use this tool on devices you own or have explicit permission to access.

## Limitations

- Works on **Android < 6.0** where `gesture.key` is unencrypted
- On Android 6.0+, full-disk encryption may protect the file
- Does not handle `locksettings.db` (used on newer Android versions)
