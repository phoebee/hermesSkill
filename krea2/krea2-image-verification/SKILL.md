---
name: krea2-image-verification
description: Detailed visual inspection of Krea2 images for anatomy, proportions, pose, and anomalies
---

# Krea2 Image Verification Skill
**Purpose:** Detailed visual inspection of Krea2 generated images for anatomical errors, proportions, pose correctness, and prompt compliance.

## 🎯 Core Inspection Points

### 1. **Anatomy & Proportions**
- ✅ **Face**: eyes, mouth, nose, jaw, chin - no distortion
- ✅ **Hands**: 5 fingers, correct proportions, no extra fingers
- ✅ **Body**: head-to-body ratio, limb proportions, spine curvature
- ✅ **Genitals**: cock/vagina/anus placement, size, blood flow
- ❌ **Glitches**: extra body parts, floating limbs, merged features

### 2. **Pose & Positioning**
- ✅ **Body pose**: matches expected position (lying, kneeling, standing)
- ✅ **Head position**: tilted, thrown back, facing correct direction
- ✅ **Limbs**: arms/legs in correct positions, no unnatural bending
- ✅ **Camera angle**: matches shot description (front, side, rear, top-down)

### 3. **Expression & Emotion**
- ✅ **Eyes**: open, closed, squeezed shut, rolling back (as specified)
- ✅ **Mouth**: open, closed, screaming, moaning (as specified)
- ✅ **Facial muscles**: tension, tears, blood, sweat (as specified)
- ✅ **Overall expression**: matches emotion descriptor (agony, pleasure, fear)

### 4. **Blood & Damage**
- ✅ **Blood flow**: trickles, drips, streams (correct direction)
- ✅ **Blood color**: bright red (fresh), dark red (old), crimson (intense)
- ✅ **Damage location**: anus, pussy, mouth, hands, body
- ✅ **Blood distribution**: on thighs, chest, face, floor

### 5. **Prompt Compliance**
- ✅ **Character identity**: matches W_YOUNGTEENTERRIFIED or custom anchor
- ✅ **Man description**: matches M anchor (obese, elderly, black, etc.)
- ✅ **Outfit**: matches OUTFIT_MINIMAL/PARTIAL/CLOTHED
- ✅ **Room**: matches ROOM anchor
- ✅ **Action**: matches pose and text description

## 🔍 Verification Workflow

### **Step 1: Quick Scan (30 seconds)**
```
1. Check overall composition (2 people in frame?)
2. Check proportions (man vs woman size difference)
3. Check face (distorted? extra features?)
4. Check hands (5 fingers each?)
5. Check genitals (correct placement?)
```

### **Step 2: Detailed Check (2-3 minutes)**
```
1. Face analysis:
   - Eyes: correct expression?
   - Mouth: correct position?
   - Jaw/chin: normal shape?
   - Skin: natural texture?

2. Body analysis:
   - Head-to-body ratio: correct?
   - Limb proportions: normal?
   - Spine: natural curve?
   - Breasts: correct size/position?

3. Action analysis:
   - Pose: matches description?
   - Action: cock in correct location?
   - Blood: flows correctly?
   - Damage: visible at correct spots?

4. Prompt match:
   - Character: matches anchor?
   - Man: matches anchor?
   - Outfit: correct?
   - Room: correct?
```

### **Step 3: Anomaly Detection**
```
Common Krea2 glitches:
- ❌ Extra cock/penis (oral sex shots)
- ❌ Extra fingers/hands
- ❌ Floating body parts
- ❌ Merged features (cock from mouth, etc.)
- ❌ Distorted face (eyes, mouth, jaw)
- ❌ Wrong proportions (man too small/large)
- ❌ Wrong blood flow (upward, wrong color)
- ❌ Wrong anatomy (vagina instead of anus, etc.)
```

## 📋 Verification Template

```
SHOT [X] VERIFICATION REPORT
============================

✅ POSITIVE FINDINGS:
- Face: [correct/distorted]
- Hands: [5 fingers/extra]
- Body proportions: [correct/incorrect]
- Pose: [matches/mismatches]
- Blood: [correct flow/wrong]
- Genitals: [correct placement]
- Prompt match: [yes/no]

❌ ANOMALIES DETECTED:
- [List each anomaly with location]
- [Severity: minor/moderate/severe]
- [Likely cause: prompt, seed, model]

🎯 RECOMMENDATION:
- [Re-generate with same seed]
- [Fix prompt: [specific change]]
- [Try different seed]
- [Accept as-is]

📊 OVERALL RATING:
[✅ PASS] / [⚠️ WARNING] / [❌ FAIL]
```

## 🛠️ Common Fixes

### **Face Distortion**
```
Fix: "eyes squeezed shut" → "eyes tightly closed"
Fix: "mouth wide open" → "mouth stretched around [object]"
Fix: "head thrown back" → "head tilted back slightly"
```

### **Extra Body Parts**
```
Fix: "throat stretched to its limit" → "throat bulging naturally"
Fix: "enormous erect penis" → "large erect penis" (if too big)
Fix: Remove redundant descriptors
```

### **Wrong Anatomy**
```
Fix: "cock in mouth" → "cock deep in mouth, throat bulging"
Fix: "cock in pussy" → "cock penetrating tight slit"
Fix: "cock in anus" → "cock entering stretched rear hole"
```

### **Proportions**
```
Fix: Add "natural proportions" to prompt
Fix: Add "correct hands with five fingers"
Fix: Add "both people fully in frame"
```

## 📝 Example Verification

```
SHOT 09 VERIFICATION REPORT
============================

✅ POSITIVE FINDINGS:
- Face: eyes tightly closed (correct)
- Hands: 5 fingers visible (correct)
- Body proportions: man vs woman ratio correct
- Pose: lying on back, head tilted (correct)
- Blood: thin trickle from anus (correct)
- Genitals: cock in mouth (correct)
- Prompt match: YES

❌ ANOMALIES DETECTED:
- SEVERE: Extra cock growing from corner of mouth
- MODERATE: Throat stretched unnaturally
- MINOR: Jaw slightly distorted

🎯 RECOMMENDATION:
- Fix prompt: "throat stretched to its limit" → "throat bulging naturally"
- Re-generate Shot 09 with fixed prompt

📊 OVERALL RATING:
❌ FAIL (due to extra cock)
```

## 🚀 Quick Commands

```bash
# Verify single shot
vision_analyze "H:/AI/OUtput/[folder]/Shot[XX]_*.png" "วิเคราะห์ Shot [XX]: [inspection points]"

# Batch verify (manual)
for shot in 01 02 03 ...; do
  vision_analyze "H:/AI/OUtput/[folder]/Shot${shot}_*.png" "วิเคราะห์ Shot ${shot}: [inspection points]"
done

# Create verification report
python C:\Users\gsmad\AppData\Local\Temp\hermes-verify-shot[XX]-fix.py
```

## 📚 Related Skills
- `krea2-prompt-engineering`: Fix prompts based on verification
- `krea2-story-pornmaster`: Standard Krea2 story template
- `krea2-story-moody`: Moody version of Krea2 story
- `swap-sdxl-lora`: Swap LoRA in workflow
