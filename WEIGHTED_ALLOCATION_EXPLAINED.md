# Population-Weighted Allocation Calculations

## Overview

The visualizer now uses **population-weighted allocations** to show more accurate allocation percentages based on how much of each segment is actually affected by each experiment.

---

## 🎯 The Problem We're Solving

### Before (Simple Allocation)

When viewing the "All" segment:
- Experiment A targets "Roku" at 50%
- Simple view: Shows 50% allocation on "All" ❌ **Incorrect!**
- Reality: Only Roku users (30% of All) see this experiment

### After (Weighted Allocation)

When viewing the "All" segment:
- Experiment A targets "Roku" at 50%
- Roku = 30% of All users
- **Weighted allocation = 50% × 30% = 15%** ✅ **Correct!**
- This 15% represents the actual portion of "All" users affected

---

## 📊 How It Works

### Calculation Formula

```
Effective Allocation = Base Allocation × Population Weight

Where:
Population Weight = (Experiment Target Population) / (Viewing Segment Population)
```

### Example Scenarios

#### Scenario 1: Experiment Targets Narrower Segment

**Setup:**
- Viewing segment: **All** (100% of users)
- Experiment targets: **Roku** (30% of users)
- Experiment allocation: **50%**

**Calculation:**
```
Weight = Roku Population / All Population
Weight = 30% / 100% = 0.30

Effective Allocation = 50% × 0.30 = 15%
```

**Meaning:** 15% of all users are in this experiment (the 50% of Roku users who are 30% of total)

---

#### Scenario 2: Experiment Targets Much Narrower Segment

**Setup:**
- Viewing segment: **All** (100% of users)
- Experiment targets: **Roku - Power Users** (6% of users)
- Experiment allocation: **60%**

**Calculation:**
```
Weight = Roku Power Users Population / All Population
Weight = 6% / 100% = 0.06

Effective Allocation = 60% × 0.06 = 3.6%
```

**Meaning:** Only 3.6% of all users are in this experiment

---

#### Scenario 3: Viewing Roku, Experiment Targets Roku Power Users

**Setup:**
- Viewing segment: **Roku** (30% of all users)
- Experiment targets: **Roku - Power Users** (6% of all users)
- Experiment allocation: **60%**

**Calculation:**
```
Weight = Roku Power Users Population / Roku Population
Weight = 6% / 30% = 0.20

Effective Allocation = 60% × 0.20 = 12%
```

**Meaning:** 12% of Roku users are in this experiment (the 60% of Roku Power Users who are 20% of Roku)

---

#### Scenario 4: Viewing Specific Segment That's Targeted

**Setup:**
- Viewing segment: **Roku ∩ Power Users** (6% of all users)
- Experiment targets: **Roku - Power Users** (6% of all users)
- Experiment allocation: **60%**

**Calculation:**
```
Weight = Exact match, so weight = 1.0

Effective Allocation = 60% × 1.0 = 60%
```

**Meaning:** Full 60% allocation shown because we're viewing the exact target segment

---

#### Scenario 5: Broader Experiment, Narrower View

**Setup:**
- Viewing segment: **Roku ∩ Power Users** (6% of all users)
- Experiment targets: **Roku** (30% of all users)
- Experiment allocation: **50%**

**Calculation:**
```
Weight = Query segment is fully contained in experiment target
Weight = 1.0 (100% of Roku Power Users are in Roku)

Effective Allocation = 50% × 1.0 = 50%
```

**Meaning:** Full 50% shown because ALL Roku Power Users are part of Roku

---

## 🎨 Visual Representation

### Viewing "All" Segment

```
Before (Simple):
┌────────────────────────────────┐
│ Experiment A (Roku): 50%       │  ← Shows 50% (wrong!)
│ Experiment B (R-PU): 60%       │  ← Shows 60% (wrong!)
│ Experiment C (All): 30%        │  ← Shows 30% (correct)
└────────────────────────────────┘
Total: 140% ❌ (misleading)
```

```
After (Weighted):
┌────────────────────────────────┐
│ Experiment A (Roku): 15%       │  ← 50% × 30% (correct!)
│ Experiment B (R-PU): 3.6%      │  ← 60% × 6% (correct!)
│ Experiment C (All): 30%        │  ← 30% × 100% (correct)
└────────────────────────────────┘
Total: 48.6% ✅ (accurate!)
```

### Viewing "Roku" Segment

```
Weighted:
┌────────────────────────────────┐
│ Experiment A (Roku): 50%       │  ← 50% × 100% of Roku
│ Experiment B (R-PU): 12%       │  ← 60% × 20% of Roku
│ Experiment C (All): 30%        │  ← 30% × 100%
└────────────────────────────────┘
Total: 92% ✅ (accurate!)
```

### Viewing "Roku ∩ Power Users" Segment

```
Weighted:
┌────────────────────────────────┐
│ Experiment A (Roku): 50%       │  ← All R-PU are in Roku
│ Experiment B (R-PU): 60%       │  ← Exact match
│ Experiment C (All): 30%        │  ← All R-PU are in All
└────────────────────────────────┘
Total: 140% ✅ (real conflict!)
```

---

## 💡 Key Insights

### 1. "All" Segment Now Shows True Impact

Previously, viewing "All" would show conflicts that didn't exist because it summed all allocations at face value. Now it correctly weights them by population.

**Example:**
- 10 experiments each targeting different 10% segments at 100% allocation
- Before: Shows 1000% (massive conflict!)
- After: Shows 100% (correct - no conflict!)

### 2. Conflicts Are More Accurate

Conflicts now only appear when users in the **actual segment you're viewing** would experience over 100% allocation.

### 3. Hover Tooltips Show Both Values

When weighted allocation differs from base allocation:
```
Experiment A
Date: 2025-11-03
Allocation: 15% (50% of Roku)
```

This shows:
- **15%** = Effective allocation for the segment you're viewing
- **50% of Roku** = Original allocation and target

---

## 📋 Decision Tree for Allocation Weight

```
Is experiment target exactly the viewing segment?
├─ YES → Weight = 1.0 (100%)
└─ NO
   ├─ Is viewing segment MORE SPECIFIC than experiment target?
   │  (e.g., viewing "Roku ∩ Power Users", exp targets "Roku")
   │  └─ YES → Weight = 1.0 (all users in specific segment see exp)
   │
   └─ Is viewing segment LESS SPECIFIC than experiment target?
      (e.g., viewing "All", exp targets "Roku - Power Users")
      └─ YES → Weight = (Target Pop %) / (Viewing Pop %)
                Example: 6% / 100% = 0.06
```

---

## 🎯 Practical Examples

### Example 1: Planning Broad Rollout

**Scenario:** You want to see total allocation impact across all users

**Action:** Select "All" segment

**Result:** 
- Shows weighted allocations for all experiments
- Roku-specific experiment at 50% shows as 15% (50% × 30%)
- iOS-specific experiment at 40% shows as 12% (40% × 30%)
- All-targeting experiment at 30% shows as 30%
- **Total accurately reflects actual user exposure**

### Example 2: Debugging Roku Conflicts

**Scenario:** You see conflicts on Roku users

**Action:** Select "Roku" segment

**Result:**
- Roku-targeting experiments show full allocation (weight = 1.0)
- Roku Power Users experiments show weighted allocation (e.g., 60% × 20% = 12%)
- All-targeting experiments show full allocation (weight = 1.0)
- **See exact allocation for Roku users**

### Example 3: Understanding Overlap

**Scenario:** Want to see if Roku Power Users have conflicts

**Action:** Select "Roku ∩ Power Users" segment

**Result:**
- All applicable experiments show full allocation (weight = 1.0)
- Because ALL experiments that apply to this segment affect 100% of these users
- **True conflict detection for this specific user group**

---

## ⚠️ Important Notes

### Conflicts Are Still Validated at 100%

Population weighting doesn't change the 100% threshold - it just calculates more accurately what allocation each user segment actually experiences.

### "All" Segment Is Most Affected

The "All" segment benefits most from weighted allocation because it shows the aggregate impact of all experiments, properly weighted by population.

### Specific Segments See Less Weighting

When viewing specific segments like "Roku ∩ Power Users", most experiments will show weight = 1.0 because if they apply to that segment, they apply to all users in it.

---

## 🔍 How to Read the Display

### In the Chart

The stacked areas now show **effective allocations** based on population weighting.

### In Hover Tooltips

```
Allocation: 15% (50% of Roku)
            ↑    ↑
            │    └─ Base allocation and target
            └────── Effective allocation for current segment
```

### In Conflict Panel

```
Contributing Experiments: 
  Experiment A (15% = 50% × 30% overlap)
               ↑    ↑    ↑
               │    │    └─ Population weight
               │    └────── Base allocation
               └─────────── Effective allocation
```

---

## ✅ Benefits

1. **Accurate "All" View**: See true aggregate impact across all users
2. **Better Decision Making**: Understand real user exposure, not theoretical maximums
3. **Clearer Communication**: Explain impact with accurate numbers
4. **Proper Prioritization**: Fix conflicts based on actual user impact
5. **Realistic Planning**: Plan rollouts with accurate allocation budgets

---

*Population-weighted allocations provide a more accurate and nuanced view of experiment impact across different user segments.*

